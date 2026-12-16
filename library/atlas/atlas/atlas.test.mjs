import test from "node:test";
import assert from "node:assert/strict";
import {cells,coordinates,district,inDistrict,scale,spacing,gridInDistrict} from "./district.mjs";
import {apply,first,position} from "../paths/model.mjs";
test("WGS84 reference positions agree with PROJ, including the exact rim",()=>{
  for(const [x,z,lat,lon] of [[0,-4828.032,41.51057096682474,-123.2705],[4828.032,0,41.46708548173539,-123.21270585338792],[-1010,3040,41.43972743465364,-123.28258516452684]]){
    const p=coordinates(x,z);assert.ok(Math.abs(p.lat-lat)<1e-10&&Math.abs(p.lon-lon)<1e-10);
  }
  assert.throws(()=>coordinates(0,4828.03201));assert.throws(()=>coordinates(null,0));
  const b=[-123.33,41.42,-123.21,41.52];assert.equal(gridInDistrict(b,16,16),true);assert.equal(gridInDistrict(b,0,0),false);
});
test("Spiral covers all intersecting squares exactly once and stays inside the boundary",()=>{
  const unique=new Set(cells.map(c=>c.col+","+c.row));
  assert.equal(cells.length,unique.size);assert.deepEqual(cells[0],{index:0,col:0,row:0,x:0,z:0});
  for(const c of cells){assert.ok(inDistrict(c.x,c.z));assert.ok(Math.abs(c.x-c.col*spacing)<=spacing/2&&Math.abs(c.z-c.row*spacing)<=spacing/2);}
  for(let col=-21;col<=21;col++)for(let row=-21;row<=21;row++){
    const touches=Math.hypot(Math.max(0,Math.abs(col)-.5),Math.max(0,Math.abs(row)-.5))*spacing<district.radius;
    assert.equal(unique.has(col+","+row),touches);
  }
});
test("Legacy residents, travel, pauses and a saved field point keep their individual geodetic position",()=>{
  const row=first();assert.deepEqual(position(row,123).gps,coordinates(0,0));
  apply(row,{op:"survey",x:-1010,z:3040},0);apply(row,{op:"away"},1);
  assert.deepEqual(position(JSON.parse(JSON.stringify(row)),9e9).gps,coordinates(-1010,3040));
  assert.throws(()=>apply(structuredClone(row),{op:"survey",x:4829,z:0},2));
  apply(row,{op:"go",to:"center"},100);
  const t=100+row.leg.duration/2,s=position(row,t);
  assert.ok(Math.abs(s.x+505)<1e-9);assert.deepEqual(s.gps,coordinates(s.x,s.z));
  apply(row,{op:"pause"},t);assert.deepEqual(position(row,t+3000).gps,s.gps);
  apply(row,{op:"turn"},t+3000);apply(row,{op:"resume"},t+4000);
  assert.deepEqual(position(row,t+row.leg.duration+4100).gps,coordinates(-1010,3040));
});
