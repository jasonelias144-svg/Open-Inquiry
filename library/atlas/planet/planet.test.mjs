import test from "node:test";
import assert from "node:assert/strict";
import {seeds,choices,partition,dot,quarterAt} from "./geometry.mjs";
import {shell,vector} from "../rotation/faces.mjs";
import {network} from "../rotation/geometry.mjs";
const home={name:"Fixture anchor",lat:41.4671,lon:-123.2705};
const unit=v=>v.map(x=>x/Math.hypot(...v));
function area(a,b,c){
  const cross=[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
  return 2*Math.atan2(Math.abs(dot(cross,c)),1+dot(a,b)+dot(b,c)+dot(c,a));
}
test("five adjacent home wedges each have exactly two tetrahedral completions, independently enumerated",()=>{
 const mesh=network(home,"r0"),faces=shell(mesh.nodes).vertices.map(v=>({...v,n:unit(v.xyz)}));
 const all=new Set();
 function choose(prefix,from){
   if(prefix.length===4){all.add(prefix.map(i=>faces[i].faces.join(",")).sort().join("/"));return;}
   for(let i=from;i<faces.length;i++)if(prefix.every(j=>Math.abs(dot(faces[i].n,faces[j].n)+1/3)<1e-12))choose([...prefix,i],i+1);
 }
 choose([],0);assert.equal(all.size,10);
 const offered=seeds.flatMap(s=>choices(s.id).map(id=>partition(mesh,id).quarters.map(q=>q.nodes.join(",")).sort().join("/")));
 assert.deepEqual(new Set(offered),all);
 assert.throws(()=>partition(mesh,"t1"));
});
test("each district is interior to its own projected face; spherical excess is pi and boundaries belong to both neighbors",()=>{
 for(const a of [home,{lat:90,lon:180},{lat:-89.99,lon:-179.99}])for(const angle of ["r0","r12345678"]){
   const mesh=network(a,angle);
   for(const s of seeds)for(const id of choices(s.id)){
     const p=partition(mesh,id);assert.equal(new Set(p.quarters.flatMap(q=>q.nodes)).size,12);
     for(const [i,q] of p.quarters.entries()){
       const corners=p.quarterCorners[i].map(j=>p.vertices[j]);
       assert(Math.abs(area(...corners)-Math.PI)<1e-12);
       assert.equal(quarterAt(p.quarters,corners[0]).length,3);
       const edge=unit(corners[0].map((v,j)=>v+corners[1][j]));assert.equal(quarterAt(p.quarters,edge).length,2);
       const v=q.nodes.map(id=>vector(mesh.nodes.find(n=>n.id===id)));
       assert(Math.abs(area(...v)-Math.PI/5)<1e-12); // 1/20 of the sphere.
       for(const point of v)assert.deepEqual(quarterAt(p.quarters,point),[q.id]);
     }
   }
 }
});
