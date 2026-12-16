import test from "node:test";
import assert from "node:assert/strict";
import {part,sounding,sounds} from "./score.mjs";
import {render,wav} from "./synth.mjs";
test("Every instrument makes a different reproducible waveform and preserves rests",()=>{
  const prints=new Set();
  for(const instrument of sounds){
    const p=part({instrument,touch:"gentle",score:"R D4:2 [F4,A4]"});
    const samples=render([p],96,16000);
    assert.equal(samples.length,80000);assert.ok(samples.subarray(0,10000).every(x=>x===0));
    assert.ok(samples.some(x=>Math.abs(x)>.03));assert.ok(samples.every(x=>Number.isFinite(x)&&Math.abs(x)<=1));
    prints.add(samples.slice(10200,10220).join(","));
    assert.equal(wav(samples,16000).length,160044);
  }
  assert.equal(prints.size,sounds.length);
  assert.throws(()=>part({instrument:"flute",touch:"gentle",score:"R:4 C4:4 G4"}));
});
