import test from "node:test";
import assert from "node:assert/strict";
import {alignAvatar,aimCompass} from "./compass.mjs";
import {faceNames,normals} from "../paths/projection.mjs";
import {network} from "../rotation/geometry.mjs";
import {sphere,seeds,choices,dot,quarterAt} from "./geometry.mjs";

const frames=[{lat:41.4,lon:-123.2},{lat:90,lon:180},{lat:-85,lon:-179.8}];
const layouts=seeds.flatMap(s=>choices(s.id));
const close=(a,b)=>assert(Math.abs(a-b)<1e-10);
const cross=([a,b,c],[x,y,z])=>[b*z-c*y,c*x-a*z,a*y-b*x];
test("a single proper rotation aligns all four avatar normals for every partition; all twelve districts are independently reachable",()=>{
  for(const anchor of frames)for(const layout of layouts){
    const world=sphere(network(anchor,"r23456789"),layout),alignment=alignAvatar(world);
    const mapped=alignment.map(f=>f.normal);
    close(dot(cross(...mapped.slice(0,2)),mapped[2]),dot(cross(...normals.slice(0,2)),normals[2]));
    const reached=new Set();
    for(const f of alignment){
      const center=aimCompass(alignment,f.face,[60,60,60,60]);
      close(dot(f.normal,center.heading.xyz),1);close(dot(normals[faceNames.indexOf(f.face)],center.heading.avatarXYZ),1);
      assert.equal(center.target,null);assert.equal(center.nearest.length,3);
      for(const c of f.corners){
        const levels=[0,0,0,0];levels[faceNames.indexOf(c.control)]=100;
        const result=aimCompass(alignment,f.face,levels);
        assert.equal(result.target,c.node);reached.add(c.node);
        close(dot(c.xyz,result.heading.xyz),1);
        for(let j=0;j<4;j++)close(dot(mapped[j],result.heading.xyz),dot(normals[j],result.heading.avatarXYZ));
        assert.deepEqual(quarterAt(world.partition.quarters,result.heading.xyz),[f.quarter]);
      }
    }
    assert.equal(reached.size,12);
  }
});
test("the held face is independent, proportional inputs give the same ray, and ties and silence never choose a route",()=>{
  const faces=alignAvatar(sphere(network(frames[0],"r0"),"t1-cw"));
  const aim=x=>aimCompass(faces,"A",x);
  assert.deepEqual(aim([0,70,20,10]),aim([99,7,2,1]));
  const t=aim([100,55,55,0]);assert.equal(t.nearest.length,2);assert.equal(t.target,null);
  close(Math.hypot(...t.heading.xyz),1);
  assert.equal(aim([100,0,0,0]).heading,null);
  for(const w of [[NaN,0,1,0],[-1,1,0,0],[0,0,1.4,0],[0,0,101,0],[1,0,0],Array(4)])
    assert.throws(()=>aim(w));
});
