import test from "node:test";
import assert from "node:assert/strict";
import {first,apply,position,observe,places,paths,choices,forms} from "./model.mjs";

test("Every doorway is reachable; every avatar can traverse and reverse a path without jumping",()=>{
  const reached=new Set(["center"]);for(const p of reached)for(const next of choices(p))reached.add(next);
  assert.equal(reached.size,Object.keys(places).length);
  for(const form of Object.keys(forms))for(const [from,to] of paths){
    const row=first();apply(row,{op:"wear",at:from,look:{...row.look,form}},0);
    apply(row,{op:"go",to},0);
    const at=row.leg.duration*.4,p=position(row,at);
    assert.ok(p.moving);assert.ok(Math.hypot(p.x-places[from].x,p.z-places[from].z)>2);
    apply(row,{op:"pause"},at);assert.deepEqual(position(row,at+5000),{...p,moving:false});
    apply(row,{op:"turn"},at+5000);
    const back=position(row,at+5000);assert.ok(Math.hypot(back.x-p.x,back.z-p.z)<1e-9);
    apply(row,{op:"resume"},at+7000);assert.equal(position(row,at+7000+row.leg.duration).place,from);
  }
});
test("A change of form preserves the physical position and changes the vantage and remaining travel time",()=>{
  const r=first();apply(r,{op:"go",to:"listening"},0);
  const t=r.leg.duration/2,before=position(r,t),view=observe(r,t),duration=r.leg.duration;
  apply(r,{op:"wear",look:{form:"heron",color:"#a0b091",mark:"halo",size:"large"}},t);
  assert.deepEqual(position(r,t),before);assert.notEqual(observe(r,t),view);assert.ok(r.leg.duration<duration);
  apply(r,{op:"away"},t+1);assert.equal(position(r,t+7000).moving,false);
  assert.equal(r.visible,false);assert.equal(r.look.form,"heron");
});
