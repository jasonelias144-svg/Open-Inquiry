import {routeGraph,vectorAlong} from "./routes.mjs";
import {mapData} from "../rotation/geometry.mjs";
import {vector} from "../rotation/faces.mjs";
import {dot,quarterAt} from "./geometry.mjs";
import {freshField} from "../paths/projection.mjs";
export const palette=freshField().colors;
const rad=Math.PI/180,mid=210,radius=191;
const rgb=palette.map(hex=>[1,3,5].map(i=>parseInt(hex.slice(i,i+2),16)));
let texture;
function coastline(){
  if(texture)return texture;
  const c=document.createElement("canvas");c.width=720;c.height=360;const ctx=c.getContext("2d");
  for(const [polygons,ink] of [[mapData.land,"white"],[mapData.lakes,"black"]]){
    ctx.fillStyle=ink;
    for(const shape of polygons){ctx.beginPath();for(const ring of shape){ring.forEach(([x,y],i)=>{const a=360+x/5000,b=180-y/5000;i?ctx.lineTo(a,b):ctx.moveTo(a,b);});ctx.closePath();}ctx.fill("evenodd");}
  }
  texture=ctx.getImageData(0,0,720,360).data;return texture;
}
export function paint(canvas,world,reverse,route=[],heading=null,traveler=null){
  const ctx=canvas.getContext("2d"),home=world.nodes.find(n=>n.id===(reverse?"P":"A"));
  const front=vector(home),lon=home.lon*rad,lat=home.lat*rad,east=[-Math.sin(lon),Math.cos(lon),0],north=[-Math.sin(lat)*Math.cos(lon),-Math.sin(lat)*Math.sin(lon),Math.cos(lat)];
  const quarters=world.partition.quarters,mask=coastline(),pixels=ctx.createImageData(420,420);
  function ray(px,py){
    const x=(px-mid)/radius,y=(mid-py)/radius,d=1-x*x-y*y;if(d<0)return null;
    const z=Math.sqrt(d);return front.map((f,i)=>f*z+east[i]*x+north[i]*y);
  }
  for(let y=18;y<=402;y++)for(let x=18;x<=402;x++){
    const u=ray(x,y);if(!u)continue;
    const tx=((Math.floor(360+Math.atan2(u[1],u[0])/rad*2)%720)+720)%720,ty=Math.max(0,Math.min(359,Math.floor(180-Math.asin(Math.max(-1,Math.min(1,u[2])))/rad*2)));
    const land=mask[(720*ty+tx)*4]/255;
    let best=-Infinity,next=-Infinity,id=0;
    for(let i=0;i<4;i++){const v=dot(u,quarters[i].normal);if(v>best){next=best;best=v;id=i;}else if(v>next)next=v;}
    const shade=(.50+.28*land)*(.79+.21*Math.sqrt(Math.max(0,dot(u,front)))),offset=4*(y*420+x);
    for(let c=0;c<3;c++)pixels.data[offset+c]=best-next<.012?245:Math.min(255,35+rgb[id][c]*shade+15*land);
    pixels.data[offset+3]=255;
  }
  ctx.putImageData(pixels,0,0);ctx.font="bold 14px system-ui";
  const graph=routeGraph(world);
  function drawArc(edge){
    let visible=false;ctx.beginPath();
    for(let i=0;i<=36;i++){
      const v=vectorAlong(graph,edge,i/36);
      if(dot(v,front)<0){visible=false;continue;}
      const x=mid+radius*dot(v,east),y=mid-radius*dot(v,north);
      if(visible)ctx.lineTo(x,y);else ctx.moveTo(x,y);visible=true;
    }
    ctx.stroke();
  }
  ctx.strokeStyle="rgba(248,251,240,.43)";ctx.lineWidth=1;
  for(const edges of Object.values(graph.exits))for(const edge of edges){
    if(edge.kind==="surface"&&edge.from<edge.to)drawArc(edge);
  }
  ctx.strokeStyle="#ffe570";ctx.lineWidth=3;
  for(const edge of route)if(edge.kind==="surface")drawArc(edge);
  for(const node of world.nodes){
    const v=vector(node);if(dot(v,front)<0)continue;
    const x=mid+radius*dot(v,east),y=mid-radius*dot(v,north);
    ctx.beginPath();ctx.arc(x,y,4,0,2*Math.PI);ctx.fillStyle="#fff";ctx.fill();ctx.strokeStyle="#172f36";ctx.lineWidth=2;ctx.stroke();
    ctx.lineWidth=3;ctx.strokeText(node.id,x+6,y-5);ctx.fillText(node.id,x+6,y-5);
  }
  if(traveler && dot(traveler,front)>=0){
    const u=traveler.map(n=>n/Math.hypot(...traveler));
    const x=mid+radius*dot(u,east),y=mid-radius*dot(u,north);
    ctx.beginPath();ctx.arc(x,y,5,0,2*Math.PI);ctx.fillStyle="#fff";ctx.fill();ctx.lineWidth=2;ctx.strokeStyle="#192c33";ctx.stroke();
  }
  if(heading && dot(heading,front)>=0){
    const x=mid+radius*dot(heading,east),y=mid-radius*dot(heading,north);
    ctx.beginPath();ctx.arc(x,y,8,0,2*Math.PI);ctx.strokeStyle="#243b3b";ctx.lineWidth=5;ctx.stroke();
    ctx.strokeStyle="#ffcf65";ctx.lineWidth=3;ctx.stroke();
  }
  return (x,y)=>{const v=ray(x,y);return v?{lat:Math.asin(v[2])/rad,lon:Math.atan2(v[1],v[0])/rad,regions:quarterAt(quarters,v)}:null;};
}
