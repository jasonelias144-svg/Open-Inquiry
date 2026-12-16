export const nominationEnd=Date.parse("2026-12-04T17:00:00Z");
export const roundMs=60*60*1000;
export const abstain="abstain", reopen="reopen";
const problem=(message,status=422)=>Object.assign(Error(message),{status});
export function openElection(){return {stage:0,phase:"nominations",until:nominationEnd,proposals:{},decisions:{},history:[],field:[],held:[],places:0,winner:null};}
export function pinId(lat,lon){return "p"+Math.round(lat*10000)+"_"+Math.round(lon*10000);}
export function pick(s,actor,stage,value){
  if(stage!==s.stage||!["nominations","ballot"].includes(s.phase))throw problem("This stage has closed. Refresh the assembly.",409);
  if(Object.hasOwn(s.decisions,actor)){
    if(s.decisions[actor]===value)return;
    throw problem("Your decision for this stage is already recorded.",409);
  }
  if(value!==abstain && (s.phase==="nominations"?!Object.hasOwn(s.proposals,value):!s.field.includes(value)))throw problem("Choose a location offered in this stage.");
  s.decisions[actor]=value;
}
function ballot(s,ids,places,held,now){
  s.stage++;s.phase="ballot";s.field=ids;s.places=places;s.held=held;s.decisions={};s.until=now+roundMs;
}
function next(s,ids,now){
  if(ids.length===1){s.phase="elected";s.winner=ids[0];s.field=[];s.held=[];s.decisions={};s.until=null;return;}
  ballot(s,ids,Math.ceil(ids.length/2),[],now);
}
export function advance(s,now){
  if(s.phase==="elected"||s.until&&now<s.until)return false;
  const values=Object.values(s.decisions);
  if(s.phase==="nominations"||s.phase==="review"){
    const ids=[...new Set(values.filter(x=>x!==abstain))];
    if(ids.some(id=>s.proposals[id].status==="pending")){
      if(s.phase==="review")return false;
      s.phase="review";s.until=null;return true;
    }
    const eligible=ids.filter(id=>s.proposals[id].status==="eligible").sort();
    s.history.push({stage:s.stage,phase:"nominations",counts:totals(s),eligible,closedAt:now});
    if(eligible.length===0){s.stage++;s.phase="nominations";s.until=now+roundMs;s.decisions={};return true;}
    if(eligible.length===1)ballot(s,[eligible[0],reopen],1,[],now);
    else next(s,eligible,now);
    return true;
  }
  const counts=totals(s);
  const ranked=s.field.slice().sort((a,b)=>(counts[b]||0)-(counts[a]||0));
  const threshold=counts[ranked[s.places-1]]||0;
  const above=ranked.filter(x=>(counts[x]||0)>threshold),equal=ranked.filter(x=>(counts[x]||0)===threshold);
  const remaining=s.places-above.length;
  s.history.push({stage:s.stage,phase:"ballot",field:s.field,held:s.held,counts,closedAt:now});
  if(equal.length>remaining){
    ballot(s,equal,remaining,[...s.held,...above],now);
  }else{
    const survivors=[...s.held,...above,...equal];
    if(survivors.length===1&&survivors[0]===reopen){
      s.stage++;s.phase="nominations";s.decisions={};s.field=[];s.held=[];s.until=now+roundMs;
    }else next(s,survivors,now);
  }
  return true;
}
export function totals(s){const counts={};for(const value of Object.values(s.decisions))counts[value]=(counts[value]||0)+1;return counts;}
export function publicView(s,actor){
  const proposals=Object.values(s.proposals).map(({grid,...p})=>p);
  return {phase:s.phase,stage:s.stage,until:s.until,field:s.field,held:s.held,places:s.places,winner:s.winner,
    history:s.history,proposals,participation:Object.keys(s.decisions).length,
    nominations:["nominations","review"].includes(s.phase)?totals(s):null,
    mine:actor?s.decisions[actor]??null:null,canAct:!!actor};
}
