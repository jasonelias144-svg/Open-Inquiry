import test from "node:test";
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {gridHeight,platePoint,radiusM,sameFootprint,sketchPoint,spacingM,surveyMatchesFrame} from "./placement.mjs";
import {styles} from "./styles.mjs";
import {visionAnchors} from "./overlay.mjs";

const json = name => JSON.parse(readFileSync(new URL("../assets/visions/" + name + ".json",import.meta.url)));
const atlas = json("manifest"), survey = json("survey");
const near = (actual, expected) => assert.ok(Math.abs(actual - expected) < 1e-8, actual + " != " + expected);

test("orthographic plate projection places land and seabed motifs at the sampled height", () => {
  const eastM = 3*spacingM, northM = 4*spacingM;
  for (const [id,elevation,y] of [["A",772,369.99236083483686],["P",-4717,343.6215231554314]]) {
    const node = atlas.nodes.find(n => n.id === id);
    const height = gridHeight(survey.nodes[id],eastM,northM);
    assert.equal(height,elevation);
    const [px,py] = platePoint(atlas.transform,node,900,600,eastM,northM,height);
    near(px,753.5314176*.75); near(py,y*.75);
    assert.equal(gridHeight(survey.nodes[id],eastM+1,northM),null);
    assert.equal(platePoint(atlas.transform,node,900,600,eastM,northM,null),null);
  }
  for (const node of atlas.nodes) for (const style of styles) {
    for (const {eastM,northM} of visionAnchors(style.id)) {
      const h = gridHeight(survey.nodes[node.id],eastM,northM);
      assert.ok(Number.isFinite(h));
      const [x,y] = platePoint(atlas.transform,node,1200,800,eastM,northM,h);
      assert.ok(x>0 && y>0 && x<1200 && y<800);
    }
  }
});

test("sketch preserves north, east and real three-mile scale; a survey must match the elected frame", () => {
  assert.deepEqual(sketchPoint(900,600,0,0),[450,300]);
  near(sketchPoint(900,600,radiusM,0)[0],642);
  near(sketchPoint(900,600,0,radiusM)[1],108);
  const {id,lat,lon,surface} = atlas.nodes[0], node = {id,lat,lon,surface};
  const geo = {nodeId:id,lat,lon,surface,radiusMetres:radiusM,datum:"WGS84",networkId:"verified-network"};
  const record = {status:"elected",networkId:geo.networkId,radiusMetres:radiusM,node,
    survey:{nodeId:id,lat,lon,values:survey.nodes[id]}};
  assert.ok(sameFootprint(node,radiusM,geo));
  assert.ok(surveyMatchesFrame(record,geo));
  for (const changed of [{nodeId:"N3"},{lat:lat+1},{radiusMetres:4828},{datum:"other"},{surface:"ocean"}])
    assert.ok(!sameFootprint(node,radiusM,{...geo,...changed}));
  for (const changed of [{status:"preview"},{networkId:"old"},{node:undefined},
    {survey:{...record.survey,lat:lat+.1}},{survey:{...record.survey,values:[]}}])
    assert.ok(!surveyMatchesFrame({...record,...changed},geo));
});
