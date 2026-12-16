import assert from "node:assert/strict";
import test from "node:test";
import {network} from "../rotation/geometry.mjs";
import {routeGraph,itineraries,vectorAlong,journey,depart,msPerRadius} from "./routes.mjs";
const home={id:"home",name:"Survey anchor",lat:41.4671,lon:-123.2705};
const mesh=network(home,"r0"),g=routeGraph(mesh),start=100000;
const action=(from,to,rev)=>({id:crypto.randomUUID(),networkId:g.networkId,from,to,rev});
test("the twelve districts have five surface neighbors, one spoke and one reciprocal diameter each",()=>{
  for(const frame of [g,routeGraph(network({lat:90,lon:179.9},"r39200202"))]){
    const links=Object.values(frame.exits).flat();
    for(const [kind,expected] of [["surface",30],["spoke",12],["diameter",6]])assert.equal(links.filter(l=>l.kind===kind).length,2*expected);
    for(const leg of links){
      assert(frame.exits[leg.to].some(r=>r.to===leg.from&&r.kind===leg.kind));
      if(leg.kind==="surface")assert(Math.abs(leg.length-Math.acos(1/Math.sqrt(5)))<1e-12);
      for(const f of [0,.25,.5,.75,1]){
        const r=Math.hypot(...vectorAlong(frame,leg,f));
        assert(Math.abs(r-(leg.kind==="surface"?1:leg.kind==="diameter"?Math.abs(1-2*f):leg.from==="C"?f:1-f))<1e-12);
      }
    }
    for(const [from,edges] of Object.entries(frame.exits))for(const to of Object.keys(frame.exits)){
      const plans=itineraries(frame,from,to);
      if(from===to){assert.deepEqual(plans,[]);continue;}
      assert(plans.every(p=>p.stops[0]===from&&p.stops.at(-1)===to&&p.moves+1===p.stops.length));
      const surface=plans.filter(p=>p.kind==="surface"),through=edges.some(e=>e.to===to&&e.kind==="diameter");
      if(from==="C"||to==="C"){assert.equal(plans.length,1);assert.equal(plans[0].length,1);}
      else{
        assert.equal(surface.length,through?10:edges.some(e=>e.to===to)?1:2);
        assert(surface.every(p=>p.moves===(through?3:edges.some(e=>e.to===to)?1:2)));
        assert.equal(plans.filter(p=>p.kind==="diameter").length,Number(through));
        assert.equal(plans.find(p=>p.kind==="via center").length,2);
      }
    }
  }
});
test("passing through the origin gives no hub turn; arriving there opens twelve exits and permits a different onward destination",()=>{
  const cmd=action("A","P",0),row=depart(g,null,cmd,start);
  assert.equal(depart(g,row,cmd,start+1),row);
  const middle=journey(g,row,start+msPerRadius);
  assert.equal(middle.at,null);assert.deepEqual(middle.xyz,[0,0,0]);assert.deepEqual(middle.exits,[]);
  assert.throws(()=>depart(g,row,action("C","F2",1),start+msPerRadius));
  assert.equal(journey(g,row,start+2*msPerRadius).at,"P");
  const spoke=depart(g,null,action("A","C",0),start),atHub=journey(g,spoke,start+msPerRadius);
  assert.deepEqual(atHub.xyz,middle.xyz);assert.equal(atHub.at,"C");assert.equal(atHub.exits.length,12);
  const next=depart(g,spoke,action("C","F2",1),start+msPerRadius);assert.equal(journey(g,next,start+2*msPerRadius).at,"F2");
  assert.throws(()=>depart(g,null,action("A","F1",0),start));assert.throws(()=>depart(g,row,{...cmd,to:"C"},start));
});
