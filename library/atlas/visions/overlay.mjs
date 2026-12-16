import {styles} from "./styles.mjs";
import {spacingM} from "./placement.mjs";

function marks(ctx, motif, rng) {
  function stroke(points, close=false) {
    ctx.beginPath(); ctx.moveTo(...points[0]);
    for (const point of points.slice(1)) ctx.lineTo(...point);
    if (close) ctx.closePath();
    ctx.stroke();
  }
  function arc(x,y,r,a=0,b=2*Math.PI) {
    ctx.beginPath(); ctx.arc(x,y,r,a,b); ctx.stroke();
  }
  function dot(x,y,r=1.4) {
    ctx.beginPath(); ctx.arc(x,y,r,0,2*Math.PI); ctx.fill();
  }
  switch (motif) {
    case "ripple":
      for (const r of [5,10,15]) arc(1,-2,r,0.14*Math.PI,0.88*Math.PI);
      dot(1,-2,2.4); break;
    case "rays":
      for (let i=0;i<12;i++) {
        const a=i*Math.PI/6; stroke([[6*Math.cos(a),6*Math.sin(a)],[14*Math.cos(a),14*Math.sin(a)]]);
      }
      arc(0,0,4); break;
    case "arc":
      for (const r of [5,9,13]) arc(0,3,r,Math.PI,2*Math.PI);
      stroke([[-13,4],[13,4]]); dot(0,7); break;
    case "kite":
      stroke([[0,-13],[8,-3],[0,5],[-8,-3]],true);
      stroke([[0,5],[2,8],[-1,11],[3,14]]); break;
    case "orbit":
      for (const r of [6,12]) arc(0,0,r);
      dot(6,0,2); dot(0,-12,2); break;
    case "pipes":
      for (const [i,h] of [8,14,22,17,10].entries()) ctx.strokeRect(i*4-10,10-h,3,h);
      break;
    case "court":
      ctx.strokeRect(-10,-10,20,20); ctx.strokeRect(-5,-5,10,10);
      stroke([[-10,-10],[-5,-5]]); stroke([[5,5],[10,10]]); break;
    case "flotilla":
      for (const x of [-7,7]) {
        const y=x<0?3:-3;
        stroke([[x-6,y],[x+6,y],[x+3,y+3],[x-3,y+3]],true);
        dot(x,y-4,1.8);
      }
      break;
    case "facets":
      stroke([[-11,3],[-7,-6],[2,-12],[10,-5],[10,4],[0,12]],true);
      stroke([[2,-12],[-1,1],[0,12]]); stroke([[-11,3],[-1,1],[10,-5]]); break;
    case "strings":
      stroke([[-12,7],[-6,-11],[12,-5]]);
      for (let i=0;i<5;i++) stroke([[-6+i*4,-10+i],[-10+i*4,9-i]]);
      break;
    case "weave":
      for (const i of [-7,0,7]) {
        stroke([[-10,i-3],[0,i+2],[10,i-3]]); stroke([[i-3,-10],[i+2,0],[i-3,10]]);
      }
      break;
    case "constellation": {
      const points=[[-11,2],[-4,-8],[2,-3],[11,-7],[5,8]].map(([x,y])=>[x+2*rng(),y+2*rng()]);
      stroke(points);
      for (const [x,y] of points) dot(x,y,1.6);
      break;
    }
  }
}


// Fixed pairs of east and north survey-grid steps. The mask uses i²+j²≤64,
// leaving at least two survey steps between any center and the district rim.
const layouts = {
  "creek-lanterns": [[-6,4],[-3,3],[0,1],[2,-1],[4,-3],[5,-5],[-2,-3]],
  "polar-sundial": [[0,0],[0,7],[5,5],[7,0],[5,-5],[0,-7],[-5,-5],[-7,0],[-5,5]],
  "echo-bells": [[-6,-2],[-4,2],[-2,4],[0,5],[2,4],[4,2],[6,-2]],
  "pelagic-kites": [[-5,-4],[-3,-1],[-1,3],[2,6],[5,3],[3,0],[5,-4]],
  "coral-orrery": [[0,0],[3,2],[4,-1],[0,-4],[-4,-1],[-5,3],[0,7],[7,0]],
  "tide-organ": [[-6,-4],[-4,-2],[-2,1],[0,5],[2,2],[4,0],[6,-3]],
  "shade-court": [[-4,4],[0,4],[4,4],[4,0],[4,-4],[0,-4],[-4,-4],[-4,0]],
  "lantern-flotilla": [[-6,2],[-3,3],[0,4],[3,5],[-4,-3],[-1,-2],[2,-1],[5,0]],
  "ice-library": [[-5,3],[-1,3],[3,3],[-3,0],[1,0],[5,0],[-5,-3],[-1,-3],[3,-3]],
  "rain-harps": [[-6,4],[-5,0],[-3,5],[-2,-2],[0,4],[1,-3],[3,3],[4,-4]],
  "monsoon-loom": [[-4,4],[0,4],[4,4],[-4,0],[0,0],[4,0],[-4,-4],[0,-4],[4,-4]],
  "abyss-observatory": [[-6,1],[-4,5],[-1,2],[1,6],[4,3],[6,-1],[2,-4],[-2,-5]]
};

export function visionAnchors(styleId) {
  if (!Object.hasOwn(layouts,styleId)) return [];
  return layouts[styleId].map(([i,k]) => ({eastM:i*spacingM,northM:k*spacingM}));
}

// The caller projects district coordinates through its actual map or terrain
// camera. A null projected point omits that motif (e.g. missing elevation).
export function paintVisionOverlay(ctx, width, height, styleId, signature, project) {
  const style=styles.find(s=>s.id===styleId);
  if (!style || typeof signature!=="string" || !signature || typeof project!=="function" ||
      !Number.isFinite(width) || width<=0 || !Number.isFinite(height) || height<=0) return false;
  let seed=2166136261;
  for (const char of signature) seed=Math.imul(seed^char.charCodeAt(0),16777619);
  const size=Math.min(width,height)/460;
  let painted=false;
  ctx.save();
  try {
    ctx.strokeStyle=style.accent; ctx.fillStyle=style.accent;
    ctx.lineWidth=1.6; ctx.lineJoin="round"; ctx.lineCap="round";
    for (const [i, point] of visionAnchors(styleId).entries()) {
      const pixel=project(point.eastM,point.northM);
      if (!pixel || !Number.isFinite(pixel[0]) || !Number.isFinite(pixel[1])) continue;
      let detail=(seed^Math.imul(i+1,2654435761))>>>0;
      const rng=()=>(detail=(Math.imul(detail,1664525)+1013904223)>>>0)/4294967296;
      ctx.save();
      try {
        ctx.translate(pixel[0],pixel[1]); ctx.scale(size,size);
        ctx.globalAlpha=0.72+0.12*rng();
        marks(ctx,style.motif,rng);
        painted=true;
      } finally { ctx.restore(); }
    }
  } finally { ctx.restore(); }
  return painted;
}
