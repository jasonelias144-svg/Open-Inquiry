import {faceNames,normals} from "../paths/projection.mjs";
import {vector} from "../rotation/faces.mjs";
import {dot} from "./geometry.mjs";

const unit = v => v.map(n => n / Math.hypot(...v));
const volume = ([a,b,c]) => a[0]*(b[1]*c[2]-b[2]*c[1]) + a[1]*(b[2]*c[0]-b[0]*c[2]) + a[2]*(b[0]*c[1]-b[1]*c[0]);

export function alignAvatar(world) {
  const aligned = [...world.partition.quarters];
  // Preserve the home and far faces. Swapping the side faces when needed makes
  // this a physical rotation of the avatar, including in a mirrored layout.
  if (volume(aligned.map(q => q.normal)) * volume(normals) < 0)
    [aligned[1],aligned[2]] = [aligned[2],aligned[1]];
  const points = new Map(world.nodes.map(n => [n.id,vector(n)]));
  return aligned.map((q,i) => {
    const corners = [];
    for (const [j,other] of aligned.entries()) {
      if (j === i) continue;
      // Vertex j is opposite face j. Its nearest district on this triangle
      // has the smallest dot product with the outward normal of face j.
      const node = q.nodes.reduce((best,id) => dot(points.get(id),other.normal) < dot(points.get(best),other.normal) ? id : best);
      corners.push({control:faceNames[j],node,xyz:points.get(node)});
    }
    return {face:faceNames[i],quarter:q.id,normal:q.normal,corners};
  });
}

function validate(face,levels){
  if(!faceNames.includes(face)||!Array.isArray(levels)||levels.length!==4||
      !Array.from(levels).every(n=>Number.isInteger(n)&&n>=0&&n<=100))
    throw Error("Choose a face A–D and four whole-number levels from 0 to 100 in A–D order.");
}
export function aimCompass(alignment,face,levels) {
  validate(face,levels);
  const selected = alignment.find(q => q.face === face);
  const raw = selected.corners.map(c => levels[faceNames.indexOf(c.control)]);
  const sum = raw.reduce((a,b) => a+b,0);
  const weights = raw.map(n => sum ? n/sum : 0);
  const corners = selected.corners.map((c,i) => ({control:c.control,node:c.node,weight:weights[i]}));
  const base = {face,quarter:selected.quarter,corners,heading:null,nearest:[],target:null};
  if (!sum) return base;
  const xyz = unit([0,1,2].map(k => selected.corners.reduce((a,c,i) => a+weights[i]*c.xyz[k],0)));
  // The three districts are equidistant. The largest weight identifies the
  // nearest district exactly, including two- and three-way ties.
  const nearest = corners.filter((_,i) => raw[i] === Math.max(...raw)).map(c => c.node);
  // For a unit regular tetrahedron, the four outer products sum to (4/3)I.
  // These same projections therefore recover the ray in the avatar's own frame.
  const avatarXYZ=[0,1,2].map(k=>.75*alignment.reduce((sum,q,i)=>sum+dot(xyz,q.normal)*normals[i][k],0));
  return {...base,heading:{xyz,avatarXYZ,lat:Math.atan2(xyz[2],Math.hypot(xyz[0],xyz[1]))*180/Math.PI,
    lon:Math.atan2(xyz[1],xyz[0])*180/Math.PI},nearest,target:nearest.length===1 ? nearest[0] : null};
}
