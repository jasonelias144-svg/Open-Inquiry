import {coordinates,inDistrict} from "../atlas/district.mjs";
import {freshField,validateField} from './projection.mjs';

import {readOutput,applyOutput,presenceMs} from "./output.mjs";

// Positions are metres on the shared landscape. Both the renderer and residents sample the same curves.
export const places = {
  planetarium:{name:"Planetary sphere",x:34,z:-41,kind:"post",detail:"The globe desk opens onto all twelve districts and their four planetary quarters."},
  field:{name:"Wooley Creek survey",x:12,z:-10,kind:"post",detail:"The atlas shows observations at this virtual survey position."},
  center:{name:"Community Center",x:0,z:0,kind:"hub",detail:"A bell hangs beneath the pavilion roof."},
  orchard:{name:"Orchard Green",x:-48,z:8,kind:"post",detail:"An orchard borders a common lawn."},
  library:{name:"Library",x:-10,z:-49,kind:"poetry",detail:"Stone steps lead from the path to the reading room."},
  listening:{name:"Listening Room",x:45,z:-22,kind:"foley",detail:"The listening room has one door towards the green and another towards the drums."},
  circle:{name:"Drum Circle",x:49,z:25,kind:"crossings",detail:"An instrument basket stands beside the open circle."},
  blockfields:{name:"Blockfields",x:-7,z:52,kind:"workshop",detail:"A patchwork of building plots stretches past the gate."},
};
export const paths = [
  ["center","field","Survey walk",6,-5,"The field desk opens onto the three-mile survey.","The compass rose marks the survey desk."],
  ["center","orchard","Orchard lane",-24,-6,"A low stone wall curls around a little orchard.","The apple trees separate into two rows below."],
  ["center","library","Alder walk",-19,-25,"The path bends around three silver trunks.","A gap in the alder canopy frames the library steps."],
  ["center","listening","Lantern path",24,-3,"Amber lanterns hang from the long arm of a post.","The lanterns trace a curve toward the listening room."],
  ["listening","circle","Reed walk",58,0,"Reeds crowd the outside bend. Colored ribbons mark the turn toward the circle.","The ribbon pole stands above a crescent of reeds."],
  ["center","circle","Festival green",16,27,"A ring of seats surrounds a wide patch of grass.","The benches form an open ring on the grass."],
  ["center","blockfields","Makers’ way",8,24,"Three timber frames stand beside the road.","The timber frames make three squares against the grass."],
  ["orchard","blockfields","Kitchen garden path",-41,41,"A wind vane turns above the kitchen beds.","Garden beds make stripes beside the wind vane."],
  ["orchard","library","Willow bend",-44,-40,"Willow branches reach toward a narrow footbridge.","A pale footbridge crosses beneath the willow."],
  ["field","planetarium","Meridian walk",32,-22,"The globe rises into view from the survey desk.","The twelve district markers come into view."],
];
export const forms = {
  sphere:{name:"Tetrahedral light sphere",pace:2.8,lift:0.8,mode:"Float"},
  walker:{name:"Walker",pace:2.3,lift:0,mode:"Walk"},
  light:{name:"Ball of light",pace:3.0,lift:1.8,mode:"Float"},
  kite:{name:"Faceted kite",pace:2.7,lift:3.5,mode:"Glide"},
  heron:{name:"Heron",pace:3.2,lift:3.0,mode:"Fly"},
  cycle:{name:"Bicycle",pace:4.0,lift:0,mode:"Ride"},
  saucer:{name:"Flying saucer",pace:3.6,lift:4.2,mode:"Hover"},
};
export const marks=["plain","halo","pennant"];
export const sizes=["small","medium","large"];
export const signals=["wave","chime","flash"];
export const baseLook={form:"sphere",color:"#de965e",mark:"plain",size:"medium"};
export const first = () => ({look:{...baseLook},lookSource:"default",field:freshField(),place:"center",leg:null,signal:null,visible:false,seen:0,rev:0});
// An old walker may have been chosen explicitly. Only migrate a proven default.
export function restore(row){
  if(row.lookSource)return row;
  const matches=Object.entries({...baseLook,form:"walker"}).every(([key,v])=>row.look?.[key]===v);
  let inherited=false;
  if(matches && row.rev===(row.receipts?.length??0)){
    try{inherited=(row.receipts??[]).every(r=>{const op=JSON.parse(r.fingerprint).op;return typeof op==="string"&&op!=="wear";});}catch{}
  }
  return {...row,look:inherited?{...baseLook}:row.look,lookSource:inherited?"default":"legacy",field:freshField()};
}
const limit = v=>Math.max(0,Math.min(1,v));
export function edge(a,b){return paths.find(([s,t])=>(s===a&&t===b)||(s===b&&t===a));}
export function choices(place){return paths.filter(([a,b])=>a===place||b===place).map(([a,b])=>a===place?b:a);}
export function point(path,t){
  const [from,to,,cx,cz]=path,a=places[from],b=places[to],s=1-t;
  return {x:s*s*a.x+2*s*t*cx+t*t*b.x,z:s*s*a.z+2*s*t*cz+t*t*b.z};
}
function span(path){
  const [a,b,,cx,cz]=path;
  return Math.hypot(places[a].x-cx,places[a].z-cz)+Math.hypot(places[b].x-cx,places[b].z-cz);
}
function sample(row,now){
  const leg=row.leg;
  if(!leg)return {place:row.place,progress:0,moving:false,...places[row.place],...(row.place==="field"?row.fieldPoint:{})};
  const path=edge(leg.from,leg.to);
  const stop=leg.stopAt??1;
  const progress=Math.min(stop,limit(leg.start+(leg.moving?Math.max(0,now-leg.at)/leg.duration:0)));
  if(progress>=1)return {place:leg.to,progress:1,moving:false,...places[leg.to],...(leg.to==="field"?row.fieldPoint:{})};
  const t=path[0]===leg.from?progress:1-progress;
  const xy=row.fieldPoint&&path.includes("field")?{x:row.fieldPoint.x*t,z:row.fieldPoint.z*t}:point(path,t);
  return {...xy,place:null,progress,moving:leg.moving&&progress<stop,path:path[2],from:leg.from,to:leg.to};
}
export function position(row,now){
  const p=sample(row,now);
  return {...p,gps:coordinates(p.x,p.z)};
}
export function observe(row,now){
  const pos=position(row,now);
  if(pos.place)return places[pos.place].detail;
  if(pos.progress<.2)return places[pos.from].name+" is still close behind you.";
  if(pos.progress>.8)return "The entrance to "+places[pos.to].name+" is ahead.";
  return edge(pos.from,pos.to)[forms[row.look.form].lift>=2?6:5];
}
export function apply(row,cmd,now){
  const update=cmd.output===undefined?null:readOutput(cmd.output);
  if(cmd.op==="output"&&!update)throw Error("Supply a sound or text change.");
  const field=cmd.field===undefined?null:validateField(cmd.field);
  if((field||cmd.op==="glow") && (cmd.op==="wear"?cmd.look?.form:row.look.form)!=="sphere")throw Error("Wear a sphere to use its lights.");
  if(cmd.op==="glow" && !field)throw Error("Give the sphere four lights.");
  if(cmd.stopAt!==undefined && (cmd.op!=="go"||!Number.isFinite(cmd.stopAt)||cmd.stopAt<=0||cmd.stopAt>1))throw Error("Choose a stopping fraction above zero and at most one.");
  if(row.rev===0 && ["wear","join"].includes(cmd.op) && cmd.at && Object.hasOwn(places,cmd.at))row.place=cmd.at;
  const pos=position(row,now);
  if(pos.place){row.place=pos.place;row.leg=null;}
  else {row.leg.start=pos.progress;row.leg.at=now;row.leg.moving=pos.moving;}
  switch(cmd.op){
    case "survey":{
      if(!inDistrict(cmd.x,cmd.z))throw Error("Choose a position in the three-mile survey.");
      row.place="field";row.fieldPoint={x:cmd.x,z:cmd.z};row.leg=null;break;
    }
    case "wear":{
      const v=cmd.look;
      if(!v||!Object.hasOwn(forms,v.form)||!/^#[0-9a-f]{6}$/i.test(v.color)||!marks.includes(v.mark)||!sizes.includes(v.size))throw Error("Choose a catalog form, color, size and marking.");
      row.look={form:v.form,color:v.color.toLowerCase(),size:v.size,mark:v.mark};row.lookSource="chosen";break;
    }
    case "go":{
      const path=edge(pos.place,cmd.to);
      if(!pos.place||!path)throw Error("Choose a path from your current doorway.");
      if(cmd.to==="field")delete row.fieldPoint;
      row.leg={from:pos.place,to:cmd.to,start:0,at:now,moving:true,...(cmd.stopAt?{stopAt:cmd.stopAt}:{})};break;
    }
    case "pause": case "resume": case "turn":{
      if(!row.leg)throw Error("You are at a doorway.");
      delete row.leg.stopAt;
      if(cmd.op==="turn"){
        const {from,to}=row.leg;
        row.leg={...row.leg,from:to,to:from,start:1-pos.progress};
      }else row.leg.moving=cmd.op==="resume";
      break;
    }
    case "signal":
      if(!signals.includes(cmd.signal))throw Error("Choose a wave, chime or flash.");
      row.signal={kind:cmd.signal,at:now};break;
    case "output": case "glow": case "join": break;
    case "away":
      if(row.leg)row.leg.moving=false;
      break;
    default:throw Error("Unknown path action.");
  }
  if(row.rev && now-row.seen>=presenceMs){row.output={};if(cmd.op!=="signal")row.signal=null;}
  applyOutput(row,cmd,now,update);
  if(field)row.field=field;
  if(row.leg){
    const route=edge(row.leg.from,row.leg.to);
    const metres=row.fieldPoint&&route.includes("field")?Math.hypot(row.fieldPoint.x,row.fieldPoint.z):span(route);
    row.leg.duration=Math.max(1,1000*metres/forms[row.look.form].pace);
  }
  row.visible=cmd.op!=="away";row.seen=now;row.rev++;
  return row;
}
