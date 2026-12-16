import test from "node:test";
import assert from "node:assert/strict";
import {network} from "../rotation/geometry.mjs";
import {district,coordinatesAt} from "../atlas/district.mjs";
import {boundary,grid,elevator,relief,location,radius,side} from "./model.mjs";
import sample from "./rehearsal.json" with {type:"json"};
const {node,survey}=sample;
test("every elected face has its own closed WGS84 rim; crossings of 180 degrees are split",()=>{
 for(const anchor of [district,{lat:-80,lon:179.9999},{lat:90,lon:80}]){
  const mesh=network(anchor,"r24000000","elected");
  for(const n of mesh.nodes){
    const ring=boundary(n),g=ring.geometry;assert.equal(ring.properties.radiusMetres,4828.032);
    const lines=g.type==="LineString"?[g.coordinates]:g.coordinates;
    assert.deepEqual(lines[0][0],lines.at(-1).at(-1));
    for(const line of lines)for(let i=1;i<line.length;i++){
      assert(line[i].every(Number.isFinite));assert(Math.abs(line[i][0]-line[i-1][0])<=180);
    }
    assert(grid(n).every(p=>p.lon>=-180&&p.lon<=180&&Math.abs(p.lat)<=90));
  }
 }
 assert.equal(boundary({id:"A",surface:"ocean",lat:0,lon:179.999}).geometry.type,"MultiLineString");
 assert.throws(()=>coordinatesAt(node,radius+1,0));
});
test("surface, column and seafloor agree at the surveyed anchor and respect the disk",()=>{
 assert.deepEqual(survey.summary,relief(node,survey.values));assert.equal(survey.summary.requested,317);
 const surface=location(node,survey),floor=location(node,survey,0,0,"floor");
 for(const p of [surface,floor])assert.deepEqual([p.lat,p.lon],[node.lat,node.lon]);
 assert.equal(floor.metres,-4712);assert.equal(elevator(node,survey,surface,.5).metres,-2356);
 assert.equal(elevator(node,survey,floor,1).metres,0);
 assert.throws(()=>elevator(node,survey,location(node,survey,0,1),1));assert.throws(()=>location(node,survey,8,8));
});
test("missing data, land below sea level, inland lakes and coast disagreement cannot open an elevator",()=>{
 for(const surface of ["land","inland water"])assert.equal(relief({...node,surface},survey.values).hasFloor,false);
 const blank=Array(side*side).fill(null),s={values:blank,summary:relief(node,blank)};
 assert.equal(location(node,s).metres,0);assert.equal(s.summary.center,null);assert.throws(()=>location(node,s,0,0,"floor"));
 const coastal=survey.values.slice();coastal[220]=3;const c={values:coastal,summary:relief(node,coastal)};
 assert.equal(c.summary.hasFloor,false);assert.equal(location(node,c).layer,"terrain");
 const low=survey.values.slice();for(const p of grid(node).slice(0,40))low[p.index]=null;assert.equal(relief(node,low).hasFloor,false);
});
test("fractional NOAA elevations are rounded at ingestion and null stays missing",async()=>{
  const {sample}=await import("./survey.mjs");
  const points=grid(node),p=points[0],q=points.find(x=>Math.abs(x.lat-p.lat)>.015);
  const tile=async()=>({columnNames:["latitude","longitude","z"],rows:[[p.lat,p.lon,-1444.37],[q.lat,q.lon,null]]});
  const result=await sample(node,tile);
  assert.equal(result.values[p.index],-1444);assert.equal(result.values[q.index],null);
});
