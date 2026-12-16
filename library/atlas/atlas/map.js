import {district,cells,spacing,inDistrict,coordinates,groundOffset,groundReading} from "./district.mjs";
const $=id=>document.getElementById(id),offline=!!window.OFFLINE_CATALOG,R=district.radius;
const say=s=>$("status").textContent=s;
const entry=(tag,value)=>{const node=document.createElement(tag);node.textContent=value;return node;};
const localGround=window.OFFLINE_GROUND?Uint8Array.from(atob(window.OFFLINE_GROUND),c=>c.charCodeAt(0)):null;
let generation=0;
async function sample(x,z){
  const token=++generation;
  try{
    const i=groundOffset(x,z),val=groundReading(localGround.subarray(i,i+4));
    if(token!==generation)return;
    const kinds={10:"tree cover",30:"grassland",60:"bare or sparse vegetation",80:"permanent water"};
    $("ground").textContent=val?[val.elevationMetresNAVD88.toFixed(1)+" m elevation (NAVD88)",kinds[val.landcoverCode],val.slopeDegrees===null?"":val.slopeDegrees+"° slope"].filter(Boolean).join(" · "):"No terrain sample at this rim pixel.";
  }catch{if(token===generation)$("ground").textContent="Terrain sample unavailable.";}
}
let selected={x:0,z:0},nextIndex=0,images=new Map();
function locate(el,p){el.style.left=(50+50*p.x/R)+"%";el.style.top=(50+50*p.z/R)+"%";}
function select(x,z){
  if(!inDistrict(x,z))return false;
  selected={x,z};sample(x,z);locate($("pin"),selected);const p=coordinates(x,z);
  $("gps").textContent=p.lat.toFixed(7)+"°, "+p.lon.toFixed(7)+"°";
  $("metres").textContent=Math.hypot(x,z).toFixed(1)+" m from center · East "+x.toFixed(1)+" m · North "+(-z).toFixed(1)+" m"; return true;
}
$("map").onclick=e=>{const rect=$("map").getBoundingClientRect();if(!select(((e.clientX-rect.left)/rect.width*2-1)*R,((e.clientY-rect.top)/rect.height*2-1)*R))say("That point is beyond the three-mile circle.");else say("");};
$("map").onkeydown=e=>{const d={ArrowUp:[0,-1],ArrowDown:[0,1],ArrowLeft:[-1,0],ArrowRight:[1,0]}[e.key];if(d){e.preventDefault();const step=e.shiftKey?100:10;select(selected.x+d[0]*step,selected.z+d[1]*step);}};
function showSquare(){
  const cell=cells[nextIndex];if(!cell)return;
  select(cell.x,cell.z);nextIndex=(nextIndex+1)%cells.length;
  const s=$("square");s.hidden=false;locate(s,{x:(cell.col-.5)*spacing,z:(cell.row-.5)*spacing});
  s.style.width=s.style.height=(50*spacing/R)+"%";
}
$("pick").onclick=showSquare;
async function main(){
  select(0,0);const cat=window.OFFLINE_CATALOG;
  const bases=["aerial","hillshade","elevation","landcover","slope","aspect"];
  const labels={aerial:"USGS / USDA orthophoto mosaic",hillshade:"Northwest illumination",elevation:"Elevation in metres · USGS 3DEP",landcover:"Green · tree cover. Gold · grassland. Grey · bare or sparse. Blue · water.",slope:"Dark to bright · level to steep",aspect:"Cyclic color · compass bearing from true north"};
  const lookup=new Map(cat.layers.map(layer=>[layer.key,layer]));
  const stack=[...bases.map(k=>lookup.get(k)).filter(Boolean),...cat.layers.filter(l=>!bases.includes(l.key))];
  for(const row of stack){
    const k=row.key,img=document.createElement("img");img.alt="";img.src="data/"+row.image;img.hidden=true;
    $("layers").append(img);images.set(k,img);
    if(bases.includes(k))$("base").append(new Option(row.title,k));
    else{const label=entry("label",""),check=document.createElement("input");check.type="checkbox";check.checked=["streams","trails"].includes(k);img.hidden=!check.checked;
      check.onchange=()=>img.hidden=!check.checked;label.append(check,document.createTextNode(row.title+" ("+row.features+")"));$("toggles").append(label);}
    const li=entry("li",row.title+" · "+row.credit+(row.features!==undefined?" · "+row.features+" clipped records":" · "+row.gridMetres.toFixed(2)+" m grid"));
    const file=entry("a",row.file.endsWith(".tif")?"GeoTIFF":"GeoJSON");file.href=(offline?"gis/":"data/")+row.file;li.append(" · ",file);
    if(row.source){const a=entry("a","Source");a.href=row.source;li.append(" · ",a);}
    $("credits").append(li);
  }
  $("base").onchange=()=>{for(const k of bases)if(images.has(k))images.get(k).hidden=k!==$("base").value;$("legend").textContent=labels[$("base").value];};
  $("base").onchange();
  $("field").textContent=cells.length+" survey squares. Offline preview starts at the center.";
}
main().catch(err=>say(err.message));
