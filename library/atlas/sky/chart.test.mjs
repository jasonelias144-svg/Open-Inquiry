import test from "node:test";
import assert from "node:assert/strict";
import {skyAt} from "./chart.mjs";
const when=Date.parse("2026-12-05T06:00:00Z");
// Independent PyEphem 4.2.1 (libastro), ephem.star(name), Observer.pressure=0.
test("Bright-star positions match independent northern and southern reference skies",()=>{
  const west=skyAt(41.4671,-123.2705,when),east=skyAt(-41.4671,56.7295,when);
  assert.equal(west.daylight,"night");assert.equal(east.daylight,"daylight");
  for(const [chart,name,alt,az] of [[west,"Sirius",9.1582,122.1461],[west,"Polaris",42.0833,.0941],[west,"Vega",6.3967,317.9507],[east,"Canopus",15.5889,211.1658]]){
    const s=chart.stars.find(s=>s.name===name);assert(s);assert(Math.abs(s.altitudeDeg-alt)<.03);assert(Math.abs(s.azimuthDeg-az)<.03);
  }
  assert.equal(west.stars.length+east.stars.length,523);assert(!east.stars.some(s=>s.name==="Polaris"));
});
