"""A printable district plate with GIS registration shared by every image."""
from PIL import Image,ImageDraw,ImageFont
from collect import BASE,DATA
import json
from pathlib import Path
from osgeo import gdal

def plate(out):
    view=BASE/"view"
    def pic(name):return Image.open(view/(name+".png")).convert("RGBA")
    picmap=Image.blend(pic("hillshade"),pic("aerial"),.50)
    for name in ("contours","streams","trails"):
        p=pic(name)
        if name=="contours":p.putalpha(p.getchannel("A").point(lambda x:round(x*.36)))
        picmap.alpha_composite(p)
    img=Image.new("RGB",(860,1024),"#f5f1e6");g=ImageDraw.Draw(img)
    fontbase=Path("/usr/share/fonts/truetype/dejavu")
    font=lambda n,name="DejaVuSans":ImageFont.truetype(str(fontbase/(name+".ttf")),n)
    ink="#253e34";g.text((44,28),"WAYFARER COMMONS   /   FIELD ATLAS",fill="#486954",font=font(17))
    g.text((40,51),"Wooley Creek",fill=ink,font=font(56,"DejaVuSerif"))
    g.text((44,131),"Marble Mountain Wilderness, California",fill=ink,font=font(22))
    start,top,span=52,190,756
    layer=picmap.resize((span,span),Image.Resampling.LANCZOS)
    img.paste(layer,(start,top),layer)
    g.ellipse((start,top,start+span-1,top+span-1),outline="#586e55",width=2)
    cx,cy=start+span//2,top+span//2
    g.ellipse((cx-6,cy-6,cx+6,cy+6),fill="#e48257",outline="white",width=2)
    g.text((start,top+5),"N ↑",fill=ink,font=font(19));a=round(span*1000/9656.064);g.line((start,top+span,start+a,top+span),fill=ink,width=4);g.text((start,top+span-26),"1 km",fill=ink,font=font(15))
    g.text((43,967),"41.4671° N, 123.2705° W  ·  radius 3.000 mi  ·  100 m contours",fill=ink,font=font(18))
    g.text((44,996),"Blue: mapped streams. Gold: trails. Base: USGS / USDA imagery and USGS 3DEP.",fill="#496052",font=font(14))
    img.save(out,optimize=True)
