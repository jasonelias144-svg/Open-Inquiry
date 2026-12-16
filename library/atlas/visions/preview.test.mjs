import test from "node:test";
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
import {district} from "../atlas/district.mjs";
import {angleId,network} from "../rotation/geometry.mjs";
import {relief} from "../districts/model.mjs";
import manifest from "../assets/visions/manifest.json" with {type:"json"};
import survey from "../assets/visions/survey.json" with {type:"json"};

test("Wooley Creek preview matches the network, survey and paired image hashes", () => {
  const preview = network(district,angleId(0));
  assert.equal(manifest.status,"preview");
  assert.equal(manifest.networkId,preview.networkId);
  assert.equal(survey.networkId,preview.networkId);
  assert.equal(manifest.nodes.length,12);
  assert.deepEqual(Object.keys(survey.nodes).sort(),preview.nodes.map(n=>n.id).sort());
  for (const node of preview.nodes) {
    const card=manifest.nodes.find(n=>n.id===node.id);
    assert.equal(card.surface,node.surface);
    for (const axis of ["lat","lon"]) assert.ok(Math.abs(card[axis]-node[axis])<1e-8);
    const stats=relief(node,survey.nodes[node.id]);
    assert.equal(stats.sampled,317);
    assert.equal(stats.center,card.centerM);
    assert.equal(stats.minimum,card.minM);
    assert.equal(stats.maximum,card.maxM);
    for (const [kind,suffix] of [["image",""],["terrain","-terrain"]]) {
      const name=node.id+suffix+".webp";
      const data=readFileSync(new URL("../assets/visions/"+name,import.meta.url));
      assert.equal(createHash("sha256").update(data).digest("hex"),card[kind+"Sha256"]);
    }
  }
});
