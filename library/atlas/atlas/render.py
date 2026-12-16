"""Build GIS derivatives and aligned previews from a completed survey for offline and Site use."""
import hashlib
import json
import subprocess
import sys
import shutil
import base64
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

import numpy as np
from osgeo import gdal, ogr
from PIL import Image, ImageDraw
from pyproj import Transformer
from collect import DATA, BASE, R, PROJ, RING, save, collection

ROOT=Path(__file__).resolve().parent
VIEW=BASE/"view"
VIEW.mkdir(exist_ok=True)
N=640
land={10:("#377454","Tree cover"),30:("#c4b874","Grassland"),60:("#b5a595","Bare or sparse vegetation"),80:("#4887bb","Permanent water")}
palette={"streams":"#59badd","trails":"#fdb24e","fire":"#f08866","fires":"#f08866","soils":"#c7b498","geology":"#c8a3e3","contacts":"#d58ec6","wetlands":"#64c49a","watersheds":"#c3e5ee","landforms":"#f8edce","creek_names":"#9ae3ee","waterbodies":"#65c6eb","contours":"#dcccb0","wilderness":"#97b590","county":"#d6ccd6"}
transform=Transformer.from_crs(4326,PROJ,always_xy=True)
def point(p):
    x,y=transform.transform(*p[:2]);return ((x/R+1)*N/2,(1-y/R)*N/2)

def rgba(color,alpha):
    return tuple(bytes.fromhex(color[1:]))+(alpha,)

def draw_geom(im,geometry,color):
    t=geometry["type"];coords=geometry.get("coordinates")
    if t=="GeometryCollection":
        for g in geometry["geometries"]:draw_geom(im,g,color)
    elif t.startswith("Multi"):
        for c in coords:draw_geom(im,{"type":t[5:],"coordinates":c},color)
    elif t=="Point":
        x,y=point(coords);ImageDraw.Draw(im).ellipse((x-2,y-2,x+2,y+2),fill=rgba(color,255))
    elif t=="LineString":
        ImageDraw.Draw(im).line(list(map(point,coords)),fill=rgba(color,220),width=1 if color==palette["contours"] else 2)
    elif t=="Polygon":
        part=Image.new("RGBA",im.size);d=ImageDraw.Draw(part)
        for i,ring in enumerate(coords):
            pts=list(map(point,ring))
            d.polygon(pts,fill=rgba(color,40 if not i else 0))
            d.line(pts,fill=rgba(color,205),width=1)
        im.alpha_composite(part)

def main():
    meta=json.loads((DATA/"sources.json").read_text());layers=meta["layers"]
    elev=DATA/"elevation.tif"
    for key,label in [("hillshade","Shaded relief"),("slope","Slope in degrees"),("aspect","Downslope compass bearing")]:
        target=DATA/(key+".tif")
        gdal.DEMProcessing(str(target),str(elev),key,creationOptions=["COMPRESS=DEFLATE","TILED=YES"])
        layers.append(dict(key=key,title=label,file=target.name,derived="elevation",credit="Calculated from the local USGS 3DEP elevation grid",gridMetres=2*R/800))
    gpkg=BASE/"raw/contours.gpkg";gpkg.unlink(missing_ok=True)
    subprocess.run(["gdal_contour","-q","-i","100","-a","elev_m","-snodata","-9999","-f","GPKG",str(elev),str(gpkg)],check=True)
    (DATA/"contours.geojson").unlink(missing_ok=True)
    gdal.VectorTranslate(str(DATA/"contours.geojson"),str(gpkg),format="GeoJSON",dstSRS="EPSG:4326")
    contours=json.loads((DATA/"contours.geojson").read_text())["features"]
    clip=ogr.CreateGeometryFromJson(json.dumps({"type":"Polygon","coordinates":[RING]}));kept=[]
    for feature in contours:
        line=ogr.CreateGeometryFromJson(json.dumps(feature["geometry"])).Intersection(clip)
        if line and not line.IsEmpty():
            feature["geometry"]=json.loads(line.ExportToJson());kept.append(feature)
    save(DATA/"contours.geojson",collection(kept))
    layers.append(dict(key="contours",title="100-metre contours",file="contours.geojson",derived="elevation",credit="Calculated from the local USGS 3DEP elevation grid",features=len(kept)))
    yy,xx=np.ogrid[:N,:N];disk=(xx+.5-N/2)**2+(yy+.5-N/2)**2<=(N/2)**2
    for row in layers:
        k=row["key"];path=DATA/row["file"];img=Image.new("RGBA",(N,N))
        if path.suffix==".geojson":
            for ft in json.loads(path.read_text())["features"]:draw_geom(img,ft["geometry"],palette.get(k,"#a9c9c5"))
            row["color"]=palette.get(k,"#a9c9c5")
        else:
            ds=gdal.Open(str(path));data=ds.ReadAsArray(buf_xsize=N,buf_ysize=N)
            v=(data if data.ndim==2 else data[0]).astype(float)
            good=disk.copy()
            if data.ndim==3:good &= data[-1]>0
            nodata=ds.GetRasterBand(1).GetNoDataValue()
            if nodata is not None:good &= v!=nodata
            if k=="aerial":rgb=data[:3].transpose((1,2,0))
            elif k=="landcover":
                rgb=np.zeros((N,N,3),np.uint8)
                for code,(color,_) in land.items():rgb[v==code]=tuple(bytes.fromhex(color[1:]))
                row["legend"]={str(i):name for i,(_,name) in land.items()}
            else:
                import matplotlib.cm as cm
                if k=="hillshade":rgb=np.repeat(np.clip(v/255,0,1)[:,:,None],3,axis=2)*255
                else:
                    lo,hi,cmap={"aspect":(0,360,"twilight"),"elevation":(460,2080,"terrain"),"slope":(0,65,"magma")}[k]
                    rgb=cm.get_cmap(cmap)(np.clip((v-lo)/(hi-lo),0,1))[:,:,:3]*255
            img=Image.fromarray(np.dstack((rgb,good*255)).astype(np.uint8),"RGBA")
        # Keep edge strokes within the displayed disk.
        img.putalpha(Image.fromarray(np.where(disk,np.asarray(img.getchannel("A")),0).astype(np.uint8)))
        name=k+".png";img.save(VIEW/name,optimize=True);row["image"]=name
    meta["layers"]=sorted(layers,key=lambda x:x["key"]);save(DATA/"catalog.json",meta)
    save(VIEW/"catalog.json",meta)
    checks={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(DATA.iterdir()) if p.suffix in ('.tif','.geojson','.json') and p.name!="checksums.json"}
    save(DATA/"checksums.json",checks)
    dem=gdal.Open(str(elev)).ReadAsArray()
    cover= gdal.Open(str(DATA/"landcover.tif")).ReadAsArray()[0]
    slope=gdal.Open(str(DATA/"slope.tif")).ReadAsArray()
    grid=np.zeros((800,800,4),dtype=np.uint8)
    depth=np.where(dem[-1]>0,np.round(dem[0]*10),65535).astype("<u2")
    grid[:,:,0]=depth%256;grid[:,:,1]=depth//256;grid[:,:,2]=cover
    grid[:,:,3]=np.where(slope>=0,np.round(slope),255).astype(np.uint8)
    (VIEW/"ground.bin").write_bytes(grid.tobytes())
    for f in [DATA/"boundary.geojson",*(DATA/row["file"] for row in layers)]:
        shutil.copyfile(f,VIEW/f.name)
    from plate import plate
    plate(VIEW/"District-map.png")
    archive=VIEW/"Wooley-Creek-Atlas.zip"
    with ZipFile(archive,"w",ZIP_DEFLATED) as z:
        for filename in [*checks,"checksums.json"]:z.write(DATA/filename,"gis/"+filename)
        for row in layers:z.write(VIEW/row["image"],"data/"+row["image"])
        z.write(VIEW/"District-map.png","District-map.png")
        z.write(VIEW/"catalog.json","data/catalog.json")
        for file in ("index.html","map.js","style.css","district.mjs","README.md"):
            z.write(ROOT/file,file)
        # file:// browsers can block ES modules. The bundle reads local scripts and images without any network requests.
        z.writestr("offline.js","window.OFFLINE_GROUND="+json.dumps(base64.b64encode(grid.tobytes()).decode())+";window.OFFLINE_CATALOG="+json.dumps(meta,separators=(",",":"))+";\n")
        z.write(BASE/"qa/offline-app.js","offline-app.js")
    manifest={}
    for p in sorted(VIEW.iterdir()):
        manifest[p.name]=dict(sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size,type={".zip":"application/zip",".json":"application/json",".png":"image/png",".tif":"image/tiff",".geojson":"application/geo+json",".bin":"application/octet-stream"}[p.suffix])
        if p.suffix==".zip":
            content=p.read_bytes();parts=[]
            for n in range(0,len(content),2*1024*1024):
                chunk=content[n:n+2*1024*1024];parts.append({"bytes":len(chunk),"sha256":hashlib.sha256(chunk).hexdigest()})
            manifest[p.name]["parts"]=parts
    save(ROOT/"assets.json",manifest)
    print("Prepared",len(layers),"layers",archive.stat().st_size,"bytes")
if __name__=="__main__":main()
