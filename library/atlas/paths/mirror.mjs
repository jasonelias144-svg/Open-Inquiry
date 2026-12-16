import {position} from "./model.mjs";
import {presenceMs,soundAt} from "./output.mjs";
import {freshField} from "./projection.mjs";
export function reflect(row,now,listener){
  const until=row.until??row.seen+presenceMs;
  if(row.visible===false||!(now<until))return {visual:null,audio:[],text:null};
  const p=position(row,now),distance=listener?Math.hypot(p.x-listener.x,p.z-listener.z):0;
  const gesture=row.signal && now-row.signal.at>=0 && now-row.signal.at<6000?row.signal.kind:null;
  return {visual:{name:row.name,look:row.look,field:row.look.form==="sphere"?(row.field??freshField()):null,position:p,gesture},
    audio:soundAt(row,now,distance),text:row.output?.text??null};
}
