import {vector} from "../rotation/faces.mjs";
import {dot} from "./geometry.mjs";

export const center="C";
export const msPerRadius=6000;
export const nodeId=/^(A|P|[NF][1-5]|C)$/;
const stopName=id=>id===center?"Center":id;
export {stopName};

export function routeGraph(mesh){
  const points=Object.fromEntries(mesh.nodes.map(n=>[n.id,vector(n)]));
  points[center]=[0,0,0];
  const exits=Object.fromEntries(Object.keys(points).map(id=>[id,[]]));
  function link(from,to,kind,length){exits[from].push({from,to,kind,length});}
  for(const n of mesh.nodes){
    for(const other of n.neighbors){
      const cosine=dot(points[n.id],points[other]);
      link(n.id,other,"surface",Math.acos(Math.min(1,Math.max(-1,cosine))));
    }
    link(n.id,center,"spoke",1);link(center,n.id,"spoke",1);
    const opposite=mesh.nodes.find(p=>dot(points[n.id],points[p.id])< -1+1e-12);
    if(!opposite)throw Error("Missing antipode for "+n.id);
    link(n.id,opposite.id,"diameter",2);
  }
  return {networkId:mesh.networkId,points,exits};
}
export function itineraries(graph,from,to){
  if(!Object.hasOwn(graph.exits,from)||!Object.hasOwn(graph.exits,to))throw Error("Unknown waypoint.");
  if(from===to)return [];
  const plans=[];
  function add(kind,stops){
    const legs=stops.slice(1).map((id,i)=>graph.exits[stops[i]].find(e=>e.to===id));
    plans.push({kind,stops,moves:legs.length,length:legs.reduce((s,e)=>s+e.length,0),legs});
  }
  if(from===center||to===center){add("spoke",[from,to]);return plans;}
  // Breadth-first distances back from the destination. Every descending
  // neighbor yields one shortest surface route, in the mesh's stable order.
  const distance=new Map([[to,0]]),queue=[to];
  for(const id of queue)for(const e of graph.exits[id]){
    if(e.kind==="surface"&&!distance.has(e.to)){distance.set(e.to,distance.get(id)+1);queue.push(e.to);}
  }
  function follow(id,stops){
    if(id===to){add("surface",stops);return;}
    for(const e of graph.exits[id])if(e.kind==="surface"&&distance.get(e.to)===distance.get(id)-1)follow(e.to,[...stops,e.to]);
  }
  follow(from,[from]);add("via center",[from,center,to]);
  if(graph.exits[from].some(e=>e.to===to&&e.kind==="diameter"))add("diameter",[from,to]);
  return plans;
}
export function vectorAlong(graph,leg,t){
  const a=graph.points[leg.from],b=graph.points[leg.to];
  if(t<=0)return a;if(t>=1)return b;
  if(leg.kind==="diameter")return a.map(v=>v*(1-2*t)||0);
  if(leg.kind==="spoke")return a.map((v,i)=>v*(1-t)+b[i]*t);
  const theta=leg.length;
  return a.map((v,i)=>(Math.sin((1-t)*theta)*v+Math.sin(t*theta)*b[i])/Math.sin(theta));
}
export function journey(graph,row,now){
  const leg=row?.leg,rev=row?.rev??0;
  if(leg&&now<leg.arrives){
    const fraction=Math.max(0,(now-leg.departs)/(leg.arrives-leg.departs));
    return {rev,at:null,xyz:vectorAlong(graph,leg,fraction),leg,fraction,exits:[]};
  }
  const at=leg?.to??"A";
  return {rev,at,xyz:graph.points[at],leg:null,exits:graph.exits[at]};
}
export function depart(graph,row,command,now){
  const reject=(message,status=409)=>Object.assign(Error(message),{status});
  const {id,from,to,rev}=command;
  if(typeof id!=="string"||!/^[\da-f]{8}-[\da-f]{4}-[\da-f]{4}-[\da-f]{4}-[\da-f]{12}$/i.test(id)||!Number.isSafeInteger(rev)||rev<0||!nodeId.test(from)||!nodeId.test(to))throw reject("Supply the waypoints, revision and an action UUID.",422);
  const prior=row?.receipts.find(r=>r.id===id);
  if(prior){
    if(prior.rev!==rev||prior.from!==from||prior.to!==to)throw reject("This action ID was already used.");
    return row;
  }
  const state=journey(graph,row,now);
  if(state.rev!==rev||state.at!==from)throw reject("Read your current stop and revision.");
  const edge=state.exits.find(e=>e.to===to);
  if(!edge)throw reject("These waypoints have no direct connection.",422);
  return {...(row?.learnedAt!=null?{learnedAt:row.learnedAt}:{}),rev:rev+1,leg:{...edge,departs:now,arrives:now+Math.round(msPerRadius*edge.length)},receipts:[...(row?.receipts??[]).slice(-15),{id,from,to,rev}]};
}
