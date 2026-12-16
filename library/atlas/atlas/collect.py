"""Freeze the Wooley Creek survey. Requires GDAL, PROJ, NumPy, Pillow and requests.
Usage: /usr/bin/python3 atlas/collect.py DIRECTORY. Raw responses are cached outside the package.
"""
import concurrent.futures as cf
import hashlib
import json
import math
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import requests
from osgeo import gdal, ogr, osr
from pyproj import CRS, Geod, Transformer

gdal.UseExceptions()
R = 4828.032
LAT, LON = 41.4671, -123.2705
PROJ = f"+proj=aeqd +lat_0={LAT} +lon_0={LON} +ellps=WGS84 +units=m +no_defs"
CRS_M = CRS.from_proj4(PROJ)
GEOD = Geod(ellps="WGS84")
VERTICES = 1440
RING = [list(GEOD.fwd(LON, LAT, i*360/VERTICES, R)[:2]) for i in reversed(range(VERTICES))]
RING.append(RING[0])
BOX = [min(p[0] for p in RING)-.00002,min(p[1] for p in RING)-.00002,
       max(p[0] for p in RING)+.00002,max(p[1] for p in RING)+.00002]
BASE = Path(sys.argv[1])
DATA = BASE/"data"
CACHE = BASE/"raw"
DATA.mkdir(exist_ok=True,parents=True)
CACHE.mkdir(exist_ok=True)
HYDRO = "https://hydro.nationalmap.gov/arcgis/rest/services/"
CARTO = "https://carto.nationalmap.gov/arcgis/rest/services/"
WILD = "https://services1.arcgis.com/ERdCHt0sNM6dENSD/arcgis/rest/services/Wilderness_Areas_in_the_United_States/FeatureServer/0"
VECTORS = {
 "geology":("Generalized rock types","California Geological Survey, Geologic Map of California, 1:750,000","https://gis.conservation.ca.gov/server/rest/services/CGS/Geologic_Map_of_California/MapServer/12"),
 "contacts":("Geologic contacts and faults","California Geological Survey, Geologic Map of California","https://gis.conservation.ca.gov/server/rest/services/CGS/Geologic_Map_of_California/MapServer/8"),
 "county":("County boundary","US Census Bureau, TIGERweb","https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/State_County/MapServer/1"),
 "streams":("Streams and flowlines","USGS NHD",HYDRO+"nhd/MapServer/6"),
 "waterbodies":("Lakes and ponds","USGS NHD",HYDRO+"nhd/MapServer/12"),
 "water_areas":("Areal surface water","USGS NHD",HYDRO+"nhd/MapServer/9"),
 "watersheds":("HUC12 subwatersheds","USGS WBD",HYDRO+"wbd/MapServer/6"),
 "wetlands":("Wetland habitat","USFWS National Wetlands Inventory","https://fwspublicservices.wim.usgs.gov/wetlandsmapservice/rest/services/Wetlands/MapServer/0"),
 "trails":("Mapped trails","USGS National Map",CARTO+"transportation/MapServer/37"),
 "local_roads":("Mapped local roads","USGS National Map",CARTO+"transportation/MapServer/32"),
 "four_wheel_roads":("Mapped 4WD roads","USGS National Map",CARTO+"transportation/MapServer/35"),
 "landforms":("Named landforms","USGS GNIS",CARTO+"geonames/MapServer/5"),
 "creek_names":("Named stream mouths","USGS GNIS",CARTO+"geonames/MapServer/6"),
 "wilderness":("Federal wilderness","Wilderness Connect, federal land management agencies",WILD),
 "fires":("Mapped wildfire perimeters","NIFC WFIGS","https://services3.arcgis.com/T4QMspbfLg3qTGWY/arcgis/rest/services/WFIGS_Interagency_Perimeters/FeatureServer/0"),
 "buildings":("Mapped building footprints","FEMA USA Structures","https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/USA_Structures_View/FeatureServer/0"),
}
DEM="https://prd-tnm.s3.amazonaws.com/StagedProducts/Elevation/13/TIFF/current/n42w124/USGS_13_n42w124.tif"
NAIP="https://imagery.nationalmap.gov/arcgis/rest/services/USGSNAIPPlus/ImageServer"
COVER="https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N39W126_Map.tif"

def request(url,params=None,timeout=45):
    req=requests.Request("GET",url,params=params).prepare()
    key=hashlib.sha256(req.url.encode()).hexdigest()
    p=CACHE/key
    if p.exists():return p.read_bytes()
    for attempt in range(3):
        try:
            r=requests.get(req.url,timeout=timeout)
            r.raise_for_status()
            if b'"error"' in r.content[:100]:raise ValueError(r.text[:180])
            p.write_bytes(r.content)
            return r.content
        except (requests.RequestException,ValueError):
            if attempt==2:raise
            time.sleep(attempt+1)

def save(path,value):
    path.write_text(json.dumps(value,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n")

def collection(features):
    return {"type":"FeatureCollection","features":features}

def vector(key,title,credit,service):
    area={"geometry":",".join(map(str,BOX)),"geometryType":"esriGeometryEnvelope","inSR":4326,"spatialRel":"esriSpatialRelIntersects"}
    endpoint=service+"/query"
    ids=json.loads(request(endpoint,{"f":"json","where":"1=1",**area,"returnIdsOnly":"true"}))
    ids=sorted(set(ids["objectIds"] or []))
    boundary=ogr.CreateGeometryFromJson(json.dumps({"type":"Polygon","coordinates":[RING]}))
    features=[]
    for i in range(0,len(ids),32):
        group=ids[i:i+32]
        resp=json.loads(request(endpoint,{"f":"geojson","objectIds":",".join(map(str,group)),"outFields":"*","outSR":4326,"returnGeometry":"true"}))
        if len(resp["features"])!=len(group) or resp.get("exceededTransferLimit"):raise ValueError("Incomplete feature page")
        for f in resp["features"]:
            if not f.get("geometry"):raise ValueError("Missing geometry")
            geom=ogr.CreateGeometryFromJson(json.dumps(f["geometry"]))
            if not geom.IsValid():geom=geom.MakeValid()
            clipped=geom.Intersection(boundary)
            if clipped is None:raise ValueError("Intersection failed")
            if not clipped.IsEmpty():
                f["geometry"]=json.loads(clipped.ExportToJson())
                features.append(f)
    save(DATA/(key+".geojson"),collection(features))
    return dict(key=key,title=title,credit=credit,source=service,file=key+".geojson",features=len(features),bboxCandidates=len(ids))

def spatial_ref(epsg):
    s=osr.SpatialReference();s.ImportFromEPSG(epsg);s.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    return s

def raster(key):
    n=1024 if key=="aerial" else 800
    if key=="elevation":
        source="/vsicurl/"+DEM
        title="Ground elevation";url=DEM;credit="USGS 3DEP, 1/3 arc-second, metres (NAVD88)"
    elif key=="landcover":
        source="/vsicurl/"+COVER
        credit="ESA WorldCover 2021 v200, ESA WorldCover project partners, CC BY 4.0"
        title="2021 land cover";url=COVER
    else:
        url=NAIP;title="Aerial photograph"
        credit="USGS / USDA National Agriculture Imagery Program, National Map mosaic"
        tr=Transformer.from_crs(4326,32610,always_xy=True)
        xy=[tr.transform(x,y) for x in [BOX[0],BOX[2]] for y in [BOX[1],BOX[3]]]
        bbox=[min(x for x,y in xy)-40,min(y for x,y in xy)-40,max(x for x,y in xy)+40,max(y for x,y in xy)+40]
        kw={"bbox":",".join(map(str,bbox)),"bboxSR":32610,"imageSR":32610,"size":f"{n+32},{n+32}","format":"jpg","interpolation":"RSP_BilinearInterpolation","f":"json"}
        exp=json.loads(request(url+"/exportImage",kw))
        blob=request(exp["href"]);src=CACHE/(key+".jpg");src.write_bytes(blob)
        e=exp["extent"];box=[e[k] for k in ("xmin","ymax","xmax","ymin")]
        if e['spatialReference'].get('latestWkid',e['spatialReference'].get('wkid'))!=32610:raise ValueError("Unexpected image CRS")
        vrt=gdal.Translate(str(CACHE/(key+".vrt")),str(src),format="VRT",outputSRS="EPSG:32610",outputBounds=box)
        vrt=None;source=str(CACHE/(key+".vrt"))
    path=DATA/(key+".tif")
    out=gdal.Warp(str(path),source,dstSRS=CRS_M.to_wkt(),outputBounds=(-R,-R,R,R),width=n,height=n,
        dstAlpha=True,resampleAlg="near" if key=="landcover" else "bilinear",
        creationOptions=["TILED=YES","COMPRESS=DEFLATE"])
    yy,xx=np.ogrid[:n,:n];outside=((xx+.5-n/2)**2+(yy+.5-n/2)**2)>(n/2)**2
    alpha=out.GetRasterBand(out.RasterCount)
    a=alpha.ReadAsArray();a[outside]=0
    ok=a>0
    if ok.sum()<n*n*.65:raise ValueError("Insufficient raster coverage")
    alpha.WriteArray(a)
    for j in range(1,out.RasterCount):
        b=out.GetRasterBand(j);v=b.ReadAsArray();v[~ok]=-9999 if key=="elevation" else 0;b.WriteArray(v)
        if key=="elevation":b.SetNoDataValue(-9999)
    if key=='elevation':extra={'minM':float(v[ok].min()),'maxM':float(v[ok].max())}
    elif key=='landcover':extra={'codes':[int(x) for x in np.unique(v[ok])]}
    else:extra={}
    out=None
    return dict(key=key,title=title,credit=credit,source=url,file=path.name,gridMetres=2*R/n,validPixels=int(ok.sum()),**extra)

def soils():
    service="https://sdmdataaccess.sc.egov.usda.gov/Spatial/SDMWGS84Geographic.wfs"
    params={"SERVICE":"WFS","VERSION":"1.0.0","REQUEST":"GetFeature","TYPENAME":"MapunitPoly","BBOX":",".join(map(str,BOX)),"MAXFEATURES":5000}
    raw=request(service,params,60)
    p=CACHE/"soils.gml";p.write_bytes(raw)
    ds=ogr.Open(str(p));layer=ds.GetLayer(0)
    if layer.GetFeatureCount()>=5000:raise ValueError("Soil query reached feature limit")
    clip=ogr.CreateGeometryFromJson(json.dumps({"type":"Polygon","coordinates":[RING]}))
    features=[]
    for item in layer:
        geom=item.GetGeometryRef()
        if not geom.IsValid():geom=geom.MakeValid()
        g=geom.Intersection(clip)
        if g is None:raise ValueError("Soil intersection failed")
        if not g.IsEmpty():features.append({"type":"Feature","geometry":json.loads(g.ExportToJson()),"properties":item.items()})
    save(DATA/"soils.geojson",collection(features))
    return dict(key="soils",title="Soil survey map units",credit="USDA NRCS SSURGO",source=service,file="soils.geojson",features=len(features))

def main():
    boundary=collection([{"type":"Feature","properties":{"radius_m":R,"center_lon":LON,"center_lat":LAT,"datum":"WGS84"},"geometry":{"type":"Polygon","coordinates":[RING]}}])
    save(DATA/"boundary.geojson",boundary)
    receipts=[];failures=[]
    with cf.ThreadPoolExecutor(8) as pool:
        jobs={pool.submit(vector,k,*v):k for k,v in VECTORS.items()}
        jobs[pool.submit(soils)]="soils"
        jobs.update({pool.submit(raster,k):k for k in ("elevation","aerial","landcover")})
        for job in cf.as_completed(jobs):
            key=jobs[job]
            try:
                row=job.result();receipts.append(row);print(key,row.get("features",row.get("validPixels")),flush=True)
            except Exception as exc:
                failures.append({"key":key,"error":str(exc)[:200]});print(key,"FAILED",str(exc)[:160],flush=True)
    save(DATA/"sources.json",dict(asOf=datetime.now(timezone.utc).isoformat(),center=[LON,LAT],radiusMetres=R,
        crs=PROJ,segments=VERTICES,layers=sorted(receipts,key=lambda r:r["key"]),unavailable=failures))
if __name__=="__main__":main()
