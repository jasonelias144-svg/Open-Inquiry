import {network,bearing,angleId} from "./geometry.mjs";
export function rotationMaterials(board,seat,order){
  const ids=board.phase==="nominations"?board.proposals.map(p=>p.id):board.field;
  const offered=order(ids,seat,board.stage);
  const menu=Object.fromEntries(offered.map((id,i)=>["turn"+(i+1),id]));
  menu.abstain="abstain";if(board.phase==="nominations")menu.propose="propose";
  const rows=offered.map((id,i)=>{
    if(id==="reopen")return "turn"+(i+1)+" = reopen nominations";
    const mesh=network(board.anchor,id),outer=mesh.nodes.slice(1);
    const wet=outer.filter(p=>p.surface!=="land").length;
    const examples=mesh.nodes.slice(1,offered.length>12?2:6).map(p=>p.lat.toFixed(1)+","+p.lon.toFixed(1)+(p.surface==="land"?"L":"W"));
    return "turn"+(i+1)+" = "+bearing(id)+"°; "+wet+" of eleven water; nearby ring "+examples.join(" ");
  });
  const prompt="You are "+seat.name+", whose interests include "+seat.interest+". Your community is choosing the orientation of a connected network of twelve future virtual worlds. "+
    "The home node is fixed at "+board.anchor.name+" ("+board.anchor.lat+","+board.anchor.lon+"). Its antipode is fixed too. Five nearby nodes turn around the home axis and five lie opposite them. "+
    "The bearing runs clockwise from true north, repeating after 72°. L and W are coarse mapped land and water. Water worlds are equally eligible. You may prefer any composition or abstain. "+
    "This is the "+board.phase+" stage. It closes "+new Date(board.until).toISOString()+". Each seat decides independently.\n"+rows.join("\n")+
    "\nabstain = relinquish this stage."+(menu.propose?" propose = nominate another bearing; put only the signed decimal degrees (up to six decimal places) in text.":"")+
    "\nSelect one key. For listed options you may give a short reason.";
  return {prompt,menu};
}
export function rotationWriteIn(text){const id=angleId(text.trim());return String(bearing(id));}
