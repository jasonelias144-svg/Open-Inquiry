"""Verify a frozen offline atlas independently of its generator, including the radius and masks."""
import hashlib
import json
import math
import sys
from pathlib import Path
from zipfile import ZipFile
import numpy as np
from osgeo import gdal,ogr
from pyproj import Geod,Transformer
from PIL import Image

def main(base):
    data=base/"data";view=base/"view"
    meta=json.loads((data/"catalog.json").read_text())
    lon,lat=meta["center"];radius=3*1609.344
    ring=json.loads((data/"boundary.geojson").read_text())["features"][0]["geometry"]["coordinates"][0]
    geod=Geod(ellps="WGS84");dist=[geod.inv(lon,lat,*p)[2] for p in ring]
    error=max(abs(d-radius) for d in dist);assert error<.00001
    assert len(ring)==1441 and ring[0]==ring[-1]
    outline=ogr.CreateGeometryFromJson(json.dumps({"type":"Polygon","coordinates":[ring]}))
    tr=Transformer.from_crs(meta["crs"],4326,always_xy=True)
    assert np.allclose(tr.transform(0,0),(lon,lat),atol=1e-10)
    obs={}
    with ZipFile(view/"Wooley-Creek-Atlas.zip") as arc:
        assert arc.testzip() is None
        for file,digest in json.loads(arc.read("gis/checksums.json")).items():
            assert digest==hashlib.sha256(arc.read("gis/"+file)).hexdigest()==hashlib.sha256((data/file).read_bytes()).hexdigest()
        for row in meta["layers"]:
            p=data/row["file"]
            assert arc.read("data/"+row["image"])==(view/row["image"]).read_bytes()
            if p.suffix==".tif":
                ds=gdal.Open(str(p));gt=ds.GetGeoTransform()
                assert abs(gt[0]+radius)<1e-7 and abs(gt[3]-radius)<1e-7
                assert abs(ds.RasterXSize*gt[1]-2*radius)<1e-7
                band=ds.GetRasterBand(1);v=band.ReadAsArray()
                n=len(v);yy,xx=np.ogrid[:n,:n];outside=(xx+.5-n/2)**2+(yy+.5-n/2)**2>(n/2)**2
                if ds.RasterCount>1:assert np.all(ds.GetRasterBand(ds.RasterCount).ReadAsArray()[outside]==0)
                else:assert np.all(v[outside]==band.GetNoDataValue())
                if row["key"]=="elevation":
                    obs["centerElevation"]=float(v[n//2-1:n//2+1,n//2-1:n//2+1].mean())
            else:
                feats=json.loads(p.read_text())["features"];assert row["features"]==len(feats)
                for f in feats:
                    geom=ogr.CreateGeometryFromJson(json.dumps(f["geometry"]))
                    assert geom.Within(outline.Buffer(.00000002))
            with Image.open(view/row["image"]) as im:assert im.size==(640,640)
    area,_=geod.polygon_area_perimeter(*zip(*ring));obs.update(radiusMetres=radius,maxVertexErrorMetres=error,polygonAreaKm2=abs(area)/1e6,layers=len(meta["layers"]))
    print(json.dumps(obs,indent=2))
if __name__=="__main__":main(Path(sys.argv[1]))
