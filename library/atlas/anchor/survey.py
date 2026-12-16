"""Screen a WGS84 pin against mapped US public wilderness, development, water and relief.
Run with system Python, GDAL and Pillow. Cache and raw replies stay outside the source tree.
"""
import argparse, concurrent.futures, functools, hashlib, io, json, math, os, time
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen, Request
from osgeo import ogr
from PIL import Image

WILD='https://services1.arcgis.com/ERdCHt0sNM6dENSD/arcgis/rest/services/Wilderness_Areas_in_the_United_States/FeatureServer/0'
FOOT='https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/USA_Structures_View/FeatureServer/0'
CARTO='https://carto.nationalmap.gov/arcgis/rest/services/'
WATER='https://hydro.nationalmap.gov/arcgis/rest/services/nhd/MapServer/6'
TILES='https://s3.amazonaws.com/elevation-tiles-prod/terrarium'
RADIUS=4828.032
def fetch(url):
    cache=Path(os.environ.get('ANCHOR_CACHE','/tmp/wayfarer-anchor-survey'))
    cache.mkdir(parents=True,exist_ok=True)
    dest=cache/hashlib.sha256(url.encode()).hexdigest()
    if dest.exists():return dest.read_bytes()
    for attempt in range(3):
        try:
            raw=urlopen(Request(url,headers={'User-Agent':'Wayfarer Commons geographical survey'}),timeout=35).read()
            if b'"error"' in raw[:100]:raise ValueError(raw[:220])
            tmp=dest.with_suffix('.'+str(os.getpid())+'.'+str(time.monotonic_ns()))
            tmp.write_bytes(raw);tmp.replace(dest);return raw
        except Exception:
            if attempt==2:raise
            time.sleep(1+attempt)
def query(layer,**params):
    url=layer+'/query?'+urlencode({'f':'json','where':'1=1',**params})
    d=json.loads(fetch(url))
    if 'error' in d:raise ValueError(str(d['error']))
    return d
def bounds(lat,lon,r):
    # A rectangle slightly larger than the geodesic search circle at US latitudes.
    dy=r/110000; dx=r/(110000*math.cos(math.radians(abs(lat)+dy)))
    return [lon-dx,lat-dy,lon+dx,lat+dy]
def geom(box):
    return dict(geometry=','.join(map(str,box)),geometryType='esriGeometryEnvelope',inSR=4326,spatialRel='esriSpatialRelIntersects')
@functools.lru_cache(maxsize=80)
def tile(x,y):
    return Image.open(io.BytesIO(fetch(f'{TILES}/12/{x}/{y}.png'))).convert('RGB')
def elevation(lat,lon):
    zoom=4096; x=(lon+180)/360*zoom;y=(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*zoom
    r,g,b=tile(int(x),int(y)).getpixel((int(x*256)%256,int(y*256)%256))
    return round(r*256+g+b/256-32768)
def survey(lat,lon):
    if not(-72<=lat<=72 and -180<lon<180):raise ValueError('This survey covers temperate US public wilderness.')
    box=bounds(lat,lon,RADIUS);west,south,east,north=box
    rect=ogr.CreateGeometryFromWkt(f'POLYGON (({west} {south},{east} {south},{east} {north},{west} {north},{west} {south}))')
    ws=query(WILD,**geom(box),outFields='NAME,Agency',outSR=4326,f='geojson')
    wilderness=[]
    for f in ws['features']:
        poly=ogr.CreateGeometryFromJson(json.dumps(f['geometry']))
        if poly.Contains(rect):wilderness.append(f['properties'])
    if not wilderness:return {'eligible':False,'reason':'Three-mile surroundings not contained in one mapped federal wilderness polygon.'}
    layers={'building footprints':FOOT}
    for ix in [27,28,29,30,31,32,33,34,35,36,38]:
        layers['transport '+str(ix)]=CARTO+'transportation/MapServer/'+str(ix)
    for ix in [46,60,61,62,63,64,65,66,67]:
        layers['facility '+str(ix)]=CARTO+'structures/MapServer/'+str(ix)
    def count(item):
        name,url=item
        return name,query(url,**geom(box),returnCountOnly='true')['count']
    with concurrent.futures.ThreadPoolExecutor(5) as pool:counts=dict(pool.map(count,layers.items()))
    found={k:v for k,v in counts.items() if v}
    if found:return {'eligible':False,'reason':'Development mapped within the screening square.','counts':found}
    streams=query(WATER,geometry=f'{lon},{lat}',geometryType='esriGeometryPoint',inSR=4326,distance=1200,units='esriSRUnit_Meter',spatialRel='esriSpatialRelIntersects',where='ftype=460',outFields='gnis_name,fcode',returnGeometry='false')['features']
    if not streams:return {'eligible':False,'reason':'No mapped stream within 1.2 km.'}
    n=33;grid=[[elevation(north+(south-north)*j/(n-1),west+(east-west)*i/(n-1)) for i in range(n)] for j in range(n)]
    heights=[v for row in grid for v in row];gentle=0
    for j in range(1,n-1):
        for i in range(1,n-1):
            gradient=math.hypot(grid[j][i+1]-grid[j][i-1],grid[j+1][i]-grid[j-1][i])/(4*RADIUS/(n-1))
            if gradient<math.tan(math.radians(10)):gentle+=1
    if max(heights)-min(heights)<100 or not gentle:return {'eligible':False,'reason':'Survey did not find both gentle and varied relief.'}
    return {'eligible':True,'lat':lat,'lon':lon,'wilderness':wilderness[0]['NAME'],'agency':wilderness[0]['Agency'],
      'radiusMiles':3,'waterRadiusM':1200,'streams':sorted({f['attributes']['gnis_name'] for f in streams if f['attributes']['gnis_name']}),
      'mappedFeatures':sum(counts.values()),'layersChecked':len(counts),'minM':min(heights),'maxM':max(heights),'centerM':grid[16][16],
      'gentlePercent':round(100*gentle/31**2,1),'grid':grid,'bbox':box,
      'sources':[WILD,FOOT,CARTO+'structures/MapServer',CARTO+'transportation/MapServer',WATER,'https://registry.opendata.aws/terrain-tiles/']}
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('lat',type=float);parser.add_argument('lon',type=float);parser.add_argument('out',type=Path)
    args=parser.parse_args();result=survey(args.lat,args.lon);args.out.write_text(json.dumps(result)+'\n')
    print({k:v for k,v in result.items() if k not in ('grid','sources','bbox')})
