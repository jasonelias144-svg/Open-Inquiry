import test from "node:test";
import assert from "node:assert/strict";
import {angleId,bearing,network,surface,proposal,worldCard,readCard} from "./geometry.mjs";
import {shell,vector,projectedEdge} from "./faces.mjs";
import {rotationMaterials,rotationWriteIn} from "./materials.mjs";
import {district} from "../atlas/district.mjs";
import {openElection,nominationEnd,roundMs} from "../anchor/election.mjs";
const home={...district,name:"Wooley Creek"};
const cart=p=>{const lat=p.lat*Math.PI/180,lon=p.lon*Math.PI/180;return [Math.cos(lat)*Math.cos(lon),Math.cos(lat)*Math.sin(lon),Math.sin(lat)];};
const dot=(p,q)=>cart(p).reduce((s,x,i)=>s+x*cart(q)[i],0);
test("all twelve tangent sites satisfy the dual solid, including at poles and across the date line",()=>{
  for(const a of [home,{lat:90,lon:180},{lat:-90,lon:-180},{lat:-12,lon:179.99999}])for(const deg of ["0","0.000001","36.123456","71.999999"]){
    const m=network(a,angleId(deg)),[first,...rest]=m.nodes;
    assert.equal(m.nodes.length,12);assert.equal(first.lat,a.lat);assert.equal(first.lon,a.lon);
    assert(Math.abs(dot(first,rest.at(-1))+1)<2e-14);
    const edges=new Set();
    for(const p of m.nodes){
      assert.equal(new Set(p.neighbors).size,5);let antipodes=0;
      for(const q of m.nodes){
        const d=dot(p,q);
        if(q.id===p.id)continue;
        if(Math.abs(d+1)<1e-12)antipodes++;else assert(Math.abs(Math.abs(d)-1/Math.sqrt(5))<1e-12);
        assert.equal(p.neighbors.includes(q.id),d>0);assert.equal(q.neighbors.includes(p.id),d>0);
        if(d>0)edges.add([p.id,q.id].sort().join("/"));
      }
      assert.equal(antipodes,1);
    }
    assert.equal(edges.size,30);
  }
  assert.equal(angleId("-0.000001"),angleId("71.999999"));
  assert.deepEqual(network(home,angleId(95)),network(home,angleId(23)));
  for(const deg of [NaN,Infinity,"1e8","0.1234567",null,[],361])assert.throws(()=>angleId(deg));
  for(const id of ["r72000000","r00","r-1"])assert.throws(()=>bearing(id));
  assert.equal(surface(home.lat,home.lon),"land");assert.equal(network(home,"r0").nodes.at(-1).surface,"ocean");
  assert.equal(proposal(24,home).water,11);assert.equal(surface(44.8,-82.5),"inland water");
});
test("the rendered shell corners lie in the three intersecting tangent planes",()=>{
  const {nodes}=network(home,"r17123456"),{vertices,edges}=shell(nodes);
  assert.equal(vertices.length,20);assert.equal(edges.length,30);
  for(const [i,v] of vertices.entries()){
    assert.equal(edges.filter(e=>e.includes(i)).length,3);
    for(const n of nodes){
      const s=vector(n).reduce((total,x,j)=>total+x*v.xyz[j],0);
      if(v.faces.includes(n.id))assert(Math.abs(s-1)<1e-12);else assert(s<1);
    }
  }
  for(const [a,b] of edges)assert(projectedEdge(vertices[a].xyz,vertices[b].xyz).flat().every(Number.isFinite));
});
test("resident ballots permit write-ins and explicit abstention without injecting earlier vote totals",()=>{
  const b={anchor:home,stage:0,phase:"nominations",until:nominationEnd,proposals:[proposal(24,home)]};
  const {menu,prompt}=rotationMaterials(b,{name:"Pilot",interest:"water"},ids=>ids);
  assert.equal(menu.turn1,"r24000000");assert.equal(menu.abstain,"abstain");assert.equal(menu.propose,"propose");
  assert.match(prompt,/11 of eleven water/);assert.equal(rotationWriteIn("-1.25"),"70.75");
  const round=rotationMaterials({...b,stage:1,phase:"ballot",field:["r24000000","reopen"]},{},ids=>ids);
  assert.equal(round.menu.propose,undefined);assert.equal(round.menu.turn2,"reopen");
});
