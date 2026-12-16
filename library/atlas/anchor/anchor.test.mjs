import test from "node:test";
import assert from "node:assert/strict";
import {openElection,nominationEnd,roundMs,advance,pick,totals} from "./election.mjs";
import {pst,sunlight} from "./solar.mjs";
function sample(n){const s=openElection();for(let i=0;i<n;i++){const id="p"+i;s.proposals[id]={status:"eligible"};pick(s,"v"+i,0,id);}return s;}
test("Pacific winter and summer clock remain fixed, solar position follows longitude and season",()=>{
 assert.match(pst(Date.parse("2026-07-20T20:00:00Z")),/12:00 PM PST/);
 assert.match(pst(Date.parse("2026-01-20T20:00:00Z")),/12:00 PM PST/);
 const p={lat:47.68,lon:-123.83};const sun=t=>sunlight(Date.parse(t),p);
 assert(sun("2026-06-21T20:00Z").altitude>60);assert(sun("2026-12-21T20:00Z").altitude<20);
 assert.equal(sun("2026-12-21T08:00Z").phase,"night");
 assert(sun("2026-03-20T16:00Z").east>0);assert(sun("2026-03-21T01:00Z").east<0);
 assert.equal(sunlight(Date.parse("2026-03-20T20:00Z"),null).anchored,false);
});
test("five narrow to three, then two, then one with a real final; abstention is stage-specific",()=>{
 const s=sample(5);pick(s,"visitor",0,"abstain");assert.throws(()=>pick(s,"visitor",0,"p0"));
 assert.equal(advance(s,nominationEnd-1),false);advance(s,nominationEnd);assert.equal(s.places,3);
 const cast=counts=>counts.forEach((n,i)=>{for(let j=0;j<n;j++)pick(s,i+"-"+j,s.stage,s.field[i]);});
 cast([5,4,3,2,1]);advance(s,s.until);assert.equal(s.field.length,3);
 cast([4,3,2]);advance(s,s.until);assert.equal(s.field.length,2);assert.equal(s.phase,"ballot");
 pick(s,"visitor",s.stage,s.field[0]);pick(s,"visitor",s.stage,s.field[0]);assert.deepEqual(totals(s),{p0:1});
 assert.throws(()=>pick(s,"late",0,s.field[1]));advance(s,s.until);assert.equal(s.phase,"elected");assert.equal(s.winner,"p0");
});
test("a cutoff tie holds its certain qualifier; empty and tied finals return to the voters",()=>{
 const s=sample(4);advance(s,nominationEnd);
 for(const [v,id] of [["a","p0"],["b","p0"],["c","p1"],["d","p2"]])pick(s,v,1,id);
 advance(s,s.until);assert.deepEqual(s.held,["p0"]);assert.deepEqual(s.field,["p1","p2"]);
 pick(s,"v",s.stage,"p2");advance(s,s.until);assert.deepEqual(s.field,["p0","p2"]);
 advance(s,s.until);assert.equal(s.winner,null);assert.equal(s.field.length,2);
 pick(s,"v",s.stage,"p0");pick(s,"w",s.stage,"p2");advance(s,s.until);assert.equal(s.winner,null);
});
test("write-ins finish review, single nominee needs confirmation, no nominee opens a fresh period",()=>{
 const s=sample(1);s.proposals.p0.status="pending";advance(s,nominationEnd);assert.equal(s.phase,"review");
 assert.equal(advance(s,nominationEnd+1),false);s.proposals.p0.status="eligible";advance(s,nominationEnd+42);
 assert.equal(s.until,nominationEnd+42+roundMs);assert.deepEqual(s.field,["p0","reopen"]);
 pick(s,"v",s.stage,"reopen");advance(s,s.until);assert.equal(s.phase,"nominations");
 const empty=sample(0);advance(empty,nominationEnd);assert.equal(empty.phase,"nominations");assert.equal(empty.winner,null);
});
