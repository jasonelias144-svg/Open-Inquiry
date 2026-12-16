import {shell} from "../rotation/faces.mjs";

export const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const unit=v=>v.map(x=>x/Math.hypot(...v));
const ring=k=>(k+5)%5+1;
export const seeds=Array.from({length:5},(_,k)=>({id:"t"+(k+1),nodes:["A","N"+(k+1),"N"+ring(k+1)]}));
export function choices(seed){
  if(!seeds.some(s=>s.id===seed))throw Error("Unknown home triangle.");
  return [seed+"-cw",seed+"-ccw"];
}
export function quarterAt(quarters,direction){
  const scores=quarters.map(q=>dot(q.normal,direction)),best=Math.max(...scores);
  return quarters.filter((_,i)=>best-scores[i]<1e-12).map(q=>q.id);
}
// The four normals aim through the node triples. Their negatives are the
// corners of the inscribed tetrahedron, just as in the default avatar.
export function partition(mesh,choice){
  const match=/^t([1-5])-(cw|ccw)$/.exec(choice);
  if(!match)throw Error("Unknown arrangement.");
  const k=Number(match[1])-1,seed=seeds[k],farId="F"+ring(k+(match[2]==="cw"?1:-1));
  const faces=shell(mesh.nodes).vertices.map(v=>({nodes:v.faces,normal:unit(v.xyz)}));
  const home=faces.find(f=>seed.nodes.every(id=>f.nodes.includes(id)));
  const far=faces.find(f=>f.nodes.includes("P")&&f.nodes.includes("F"+(k+1))&&f.nodes.includes(farId));
  const tetraPair=(u,v)=>Math.abs(dot(u.normal,v.normal)+1/3)<1e-10;
  const rest=faces.filter(f=>tetraPair(f,home)&&tetraPair(f,far));
  if(!tetraPair(home,far)||rest.length!==2||!tetraPair(...rest))throw Error("Network is not a regular face network.");
  const quarters=[home,...rest,far].map((f,i)=>({id:"Q"+(i+1),nodes:f.nodes,normal:f.normal,solidAngle:Math.PI}));
  const vertices=quarters.map(q=>q.normal.map(x=>-x));
  return {id:choice,seed:seed.id,quarters,vertices,quarterCorners:quarters.map((_,i)=>[0,1,2,3].filter(j=>j!==i))};
}
export function sphere(mesh,choice=null){
  return {id:"planetary-sphere",locationNumber:13,geometry:"sphere",center:"Earth’s center",frame:"Earth-centered unit sphere, x at 0°N 0°E, y at 0°N 90°E, z north",origin:[0,0,0],radius:1,
    networkId:mesh.networkId,networkStatus:mesh.status,anchor:mesh.anchor,nodes:mesh.nodes,partition:choice?partition(mesh,choice):null};
}
