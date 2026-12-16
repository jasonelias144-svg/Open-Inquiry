import test from "node:test";
import assert from "node:assert/strict";
import {paintVisionOverlay, visionAnchors} from "./overlay.mjs";
import {grid} from "../districts/model.mjs";
import {coordinatesAt} from "../atlas/district.mjs";
import {spacingM, gridHeight, sketchPoint} from "./placement.mjs";
import {styles, styleIds} from "./styles.mjs";
test("style motifs are visually distinct, repeatable, and preserve the underlying illustration",()=>{
  function drawing(id,signature="reference"){
    const operations=[];
    const ctx=new Proxy({}, {get:(_,k)=>(...args)=>operations.push([k,...args]),set:(_,k,v)=>{operations.push([k,v]);return true;}});
    assert(paintVisionOverlay(ctx,400,250,id,signature,(east,north)=>sketchPoint(400,250,east,north)));
    assert.equal(operations[0][0],"save"); assert.equal(operations.at(-1)[0],"restore");
    assert(!operations.some(([k])=>k==="clearRect" || k==="fillRect"));
    return operations;
  }
  assert.equal(new Set(styles.map(s=>s.motif)).size,12);
  const drawings=styleIds.map(id=>JSON.stringify(drawing(id).filter(item=>!["strokeStyle","fillStyle"].includes(item[0]))));
  assert.equal(new Set(drawings).size,12);
  assert.deepEqual(drawing(styleIds[4]),drawing(styleIds[4]));
  assert.notDeepEqual(drawing(styleIds[4]),drawing(styleIds[4],"another district"));
  assert.equal(paintVisionOverlay({},100,100,"missing","x"),false);
});

test("all style anchors exactly coincide with NOAA sample locations and remain fixed through camera or edition changes",()=>{
  const center={lat:41.4671,lon:-123.2705};
  const rows=grid(center);
  const heights=new Array(441).fill(null);
  for (const {index} of rows) heights[index]=index;
  const layouts=new Set();
  for (const id of styleIds) {
    const anchors=visionAnchors(id);
    assert(anchors.length>=7); assert.equal(new Set(anchors.map(p=>JSON.stringify(p))).size,anchors.length);
    layouts.add(JSON.stringify(anchors));
    for (const {eastM,northM} of anchors) {
      const i=Math.round(eastM/spacingM),k=Math.round(northM/spacingM);
      assert.equal(eastM,i*spacingM); assert.equal(northM,k*spacingM); assert(i*i+k*k<=64);
      const row=rows.find(p=>p.i===i && p.j===-k);
      assert.deepEqual(coordinatesAt(center,eastM,-northM),{lat:row.lat,lon:row.lon});
      assert.equal(gridHeight(heights,eastM,northM),row.index);
    }
    for (const signature of ["official-signature","preview-signature"]) {
      const pixels=[], inputs=[];
      const ctx=new Proxy({}, {get:(_,k)=>k==="translate"?(x,y)=>pixels.push([x,y]):()=>{}});
      const project=(eastM,northM)=>{
        inputs.push({eastM,northM});
        return inputs.length===1?null:[10+northM/700,20-eastM/500];
      };
      assert(paintVisionOverlay(ctx,1000,600,id,signature,project));
      assert.deepEqual(inputs,anchors);
      assert.deepEqual(pixels,anchors.slice(1).map(p=>[10+p.northM/700,20-p.eastM/500]));
      assert.equal(paintVisionOverlay(ctx,1000,600,id,signature,()=>null),false);
    }
  }
  assert.equal(layouts.size,12);
  assert.deepEqual(visionAnchors("unknown"),[]);
});
