import {partition,seeds} from "./geometry.mjs";
export function describe(id,mesh){
  const seed=seeds.find(s=>s.id===id);
  if(seed)return seed.nodes.join(" · ");
  const p=partition(mesh,id);return p.quarters.map(q=>q.nodes.join(" · ")).join(" / ");
}
export function planetMaterials(board,seat,order){
  const ids=order(board.field,seat,board.stage),mesh={nodes:board.nodes};
  const menu=Object.fromEntries(ids.map((id,i)=>["option"+(i+1),id]));menu.abstain="abstain";
  const directory=board.nodes.map(n=>n.id+" "+n.surface+" ("+n.lat.toFixed(1)+", "+n.lon.toFixed(1)+")").join("; ");
  const rows=ids.map((id,i)=>"option"+(i+1)+" = "+describe(id,mesh));
  const prompt="You are "+seat.name+", whose interests include "+seat.interest+". The twelve district locations around "+board.anchor.name+" have been elected. Their shared thirteenth location is the whole spherical planet. Four regions will each connect three districts and cover a quarter of the globe. "+
    (board.topic==="seed"?"Choose two neighboring districts to join home (A) as the first triangle. A second ballot will choose the rest.":"The first triangle has been chosen. Choose how the other nine districts are grouped. Each forward or reverse arrangement gives the same equal areas.")+
    "\nElected districts: "+directory+"\n"+rows.join("\n")+"\nabstain = abstain this round. Choose a listed key and optionally give a short reason.";
  return {menu,prompt};
}
