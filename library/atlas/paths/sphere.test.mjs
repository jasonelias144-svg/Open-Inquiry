import test from "node:test";
import assert from "node:assert/strict";
import {normals,weights,mix,pigments,validateField,freshField} from "./projection.mjs";
import {first,restore,apply,position,choices} from "./model.mjs";
const dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0);
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const unit=a=>a.map(v=>v/Math.hypot(...a));
const close=(x,y)=>assert.ok(Math.abs(x-y)<1e-10,x+" vs "+y);
test("Four exact spherical triangles; isolated centers, two-light seams and three-light corners",()=>{
  for(let i=0;i<4;i++){
    const n=normals[i],other=normals.filter((_,j)=>j!==i);
    close(dot(n,n),1);
    for(const m of other)close(dot(n,m),-1/3);
    const [a,b,c]=other.map(n=>n.map(v=>-v));
    const omega=2*Math.atan2(Math.abs(dot(a,cross(b,c))),1+dot(a,b)+dot(b,c)+dot(c,a));
    close(omega,Math.PI);
    const w=weights(...n);close(w[i],1);
    weights(...n.map(v=>-v)).forEach((v,j)=>close(v,i===j?0:1/3));
    for(let j=i+1;j<4;j++){
      const m=normals[j],w=weights(...unit(n.map((x,k)=>x+m[k])));
      close(w[i],.5);close(w[j],.5);
    }
  }
  const f={levels:[100,100,0,0],colors:["#ff0000","#0000ff","#ffffff","#ffffff"]};
  assert.deepEqual(mix([.5,.5,0,0],pigments(f)),[.5,0,.5]);
  assert.deepEqual(mix([0,0,.5,.5],pigments(f)),[0,0,0]);
  assert.throws(()=>validateField({...f,levels:[0,0,-1,0]}));
});
test("Old defaults migrate only with sufficient history, preserving chosen forms and ambiguous walkers",()=>{
  const legacy={...first(),look:{...first().look,form:"walker"},lookSource:undefined};
  const receipt=op=>({fingerprint:JSON.stringify({op})});
  for(const ops of [[],["join","go"]])assert.equal(restore({...legacy,rev:ops.length,receipts:ops.map(receipt)}).look.form,"sphere");
  for(const [rev,ops] of [[2,["join","wear"]],[24,Array(16).fill("join")]])assert.equal(restore({...legacy,rev,receipts:ops.map(receipt)}).look.form,"walker");
  assert.equal(restore({...legacy,look:{...legacy.look,form:"heron"}}).look.form,"heron");
  const r=first();apply(r,{op:"wear",look:legacy.look},0);assert.equal(restore(r).look.form,"walker");
});
