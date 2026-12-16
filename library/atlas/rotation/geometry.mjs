import map from "./coasts.json" with {type:"json"};

const rad=Math.PI/180, scale=1_000_000, period=72*scale;
const wrap=x=>((x+180)%360+360)%360-180;
const ringDistance=Math.acos(1/Math.sqrt(5));
export const seeds=[0,12,24,36,48,60];
export const mapData=map;
export function angleId(degrees){
  const value=String(degrees).trim();
  if(!/^[+-]?\d{1,3}(?:\.\d{1,6})?$/.test(value)||Math.abs(Number(value))>360)
    throw Error("Use a bearing from −360° to 360°, with up to six decimal places.");
  const raw=Math.round(Number(value)*scale);
  return "r"+(((raw%period)+period)%period);
}
export function bearing(id){
  if(typeof id!=="string"||!/^r(?:0|[1-9]\d{0,7})$/.test(id)||Number(id.slice(1))>=period)throw Error("Invalid orientation.");
  return Number(id.slice(1))/scale;
}
function insideRing(x,y,ring){
  let inside=false;
  for(let i=1;i<ring.length;i++){
    const [ax,ay]=ring[i-1],[bx,by]=ring[i];
    if((ay>y)!==(by>y)&&x<(bx-ax)*(y-ay)/(by-ay)+ax)inside=!inside;
  }
  return inside;
}
function areas(polygons){
  return polygons.map(rings=>{
    let w=Infinity,s=Infinity,e=-Infinity,n=-Infinity;
    for(const [x,y] of rings[0]){w=Math.min(w,x);s=Math.min(s,y);e=Math.max(e,x);n=Math.max(n,y);}
    return {w,s,e,n,rings};
  });
}
const land=areas(map.land),lakes=areas(map.lakes);
function contains(areas,x,y){
  return areas.some(a=>x>=a.w&&x<=a.e&&y>=a.s&&y<=a.n&&insideRing(x,y,a.rings[0])&&!a.rings.slice(1).some(r=>insideRing(x,y,r)));
}
export function surface(lat,lon){
  const x=lon*1e4,y=lat*1e4;
  if(contains(lakes,x,y))return "inland water";
  return contains(land,x,y)?"land":"ocean";
}
// The outward normals of the twelve tangent planes form a unit icosahedron.
// At the anchor, east and true north are an orthonormal basis of its tangent plane.
function destination(anchor,distance,azimuth){
  const p=anchor.lat*rad,l=anchor.lon*rad,b=azimuth*rad;
  const front=Math.cos(distance),north=Math.sin(distance)*Math.cos(b),east=Math.sin(distance)*Math.sin(b);
  const horizontal=front*Math.cos(p)-north*Math.sin(p);
  const x=horizontal*Math.cos(l)-east*Math.sin(l),y=horizontal*Math.sin(l)+east*Math.cos(l);
  const z=front*Math.sin(p)+north*Math.cos(p);
  return {lat:Math.atan2(z,Math.hypot(x,y))/rad,lon:wrap(Math.atan2(y,x)/rad)};
}
export function network(anchor,id,status="preview"){
  if(!anchor||!Number.isFinite(anchor.lat)||!Number.isFinite(anchor.lon)||Math.abs(anchor.lat)>90||Math.abs(anchor.lon)>180)throw Error("An anchor is required.");
  const degrees=bearing(id),nodes=[];
  function add(key,point,links){
    const {lat,lon}=point;nodes.push({id:key,lat,lon,surface:surface(lat,lon),neighbors:links});
  }
  const near=i=>"N"+((i+5)%5+1),far=i=>"F"+((i+5)%5+1);
  add("A",anchor,Array.from({length:5},(_,i)=>near(i)));
  for(let i=0;i<5;i++)add(near(i),destination(anchor,ringDistance,degrees+72*i),["A",near(i-1),near(i+1),far(i-1),far(i)]);
  for(let i=0;i<5;i++)add(far(i),destination(anchor,Math.PI-ringDistance,degrees+36+72*i),["P",far(i-1),far(i+1),near(i),near(i+1)]);
  add("P",{lat:-anchor.lat,lon:wrap(anchor.lon+180)},Array.from({length:5},(_,i)=>far(i)));
  return {format:"open-worlds.face-network.v1",status,networkId:"faces-v1/"+anchor.lat+","+anchor.lon+"/"+id,
    anchor:{name:anchor.name,lat:anchor.lat,lon:anchor.lon},bearingDegrees:degrees,
    frame:"Unit sphere using geographic latitude and longitude; clockwise from true north to N1.",
    surfaceSource:map.source,nodes};
}
export function proposal(degrees,anchor){
  const id=angleId(degrees),a=bearing(id),n=network(anchor,id);
  const other=n.nodes.slice(1),land=other.filter(p=>p.surface==="land").length;
  return {id,degrees:a,name:a+"°",status:"eligible",land,water:other.length-land};
}
export function worldCard(mesh,id,url){
  if(mesh.status!=="elected"||!mesh.nodes.some(n=>n.id===id))throw Error("Choose a node in the elected network.");
  let u;try{u=new URL(url);}catch{throw Error("Enter a complete HTTPS world address.");}
  if(u.protocol!=="https:"||u.username||u.password||u.href.length>2048)throw Error("Use a complete HTTPS world address without credentials.");
  return {format:"open-worlds.world-link.v1",networkId:mesh.networkId,node:id,url:u.href};
}
export function readCard(mesh,card){
  if(card?.format!=="open-worlds.world-link.v1"||card.networkId!==mesh.networkId)throw Error("This world card is for a different network.");
  return worldCard(mesh,card.node,card.url);
}
