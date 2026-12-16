import {faceNames,freshField} from "../paths/projection.mjs";
import {alignAvatar,aimCompass} from "./compass.mjs";

const $ = id => document.getElementById(id);
const corners = [[150,27],[48,144],[252,144]];
function draw(aim) {
  const ctx = $("aim-dial").getContext("2d");
  if (!ctx) return;
  ctx.clearRect(0,0,300,175);
  ctx.beginPath(); corners.forEach(([x,y],i) => i ? ctx.lineTo(x,y) : ctx.moveTo(x,y)); ctx.closePath();
  ctx.fillStyle="#dfebe3"; ctx.fill(); ctx.lineWidth=2; ctx.strokeStyle="#39655b"; ctx.stroke();
  ctx.textAlign="center"; ctx.font="14px system-ui";
  aim.corners.forEach(({control,node},i) => {
    const [x,y]=corners[i];
    ctx.fillStyle="#263e3b"; ctx.beginPath(); ctx.arc(x,y,4,0,2*Math.PI); ctx.fill();
    ctx.fillText(control+" · "+node,x,i ? y+20 : y-10);
  });
  if (!aim.heading) return;
  const [x,y]=[0,1].map(k => aim.corners.reduce((s,c,i) => s+c.weight*corners[i][k],0));
  ctx.beginPath(); ctx.arc(x,y,7,0,2*Math.PI); ctx.fillStyle="#ffbf56"; ctx.fill(); ctx.stroke();
}
export function compassDesk(point,chooseGoal) {
  let alignment,aim,canPlan=false;
  const defaults=freshField().levels;
  const prefix="#compass=";
  const raw=location.hash.startsWith(prefix) ? location.hash.slice(prefix.length) : null;
  if(raw) $("compass").scrollIntoView({block:"start"});
  const levels=/^\d{1,3}(,\d{1,3}){3}$/.test(raw) && raw.split(",").every(n=>Number(n)<=100) ? raw.split(",").map(Number) : defaults;
  function enable(){ $("aim-route").disabled=!aim?.target || !canPlan; }
  function update(){
    if (!alignment) return;
    const face=$("aim-face").value;
    aim=aimCompass(alignment,face,levels);
    for (const [i,c] of aim.corners.entries()) {
      const name=faceNames.indexOf(c.control);
      $("control-"+i).textContent="Face "+c.control+" toward "+c.node;
      $("weight-"+i).value=String(levels[name]); $("level-"+i).textContent=String(levels[name]);
    }
    $("aim-result").textContent=aim.target ? "Target "+aim.target : aim.heading ? "Equal pull toward "+aim.nearest.join(" and ") : "At rest. Raise a weight to aim.";
    $("aim-coordinates").textContent=aim.heading ? "Heading "+aim.heading.lat.toFixed(3)+"°, "+aim.heading.lon.toFixed(3)+"°" : "";
    $("aim-face").style.borderLeftColor=freshField().colors[faceNames.indexOf(face)];
    enable(); draw(aim); point(aim.heading?.xyz??null);
  }
  $("aim-face").onchange=update;
  for(let i=0;i<3;i++) $("weight-"+i).oninput=e=>{
    levels[faceNames.indexOf(aim.corners[i].control)]=Number(e.target.value); update();
  };
  $("aim-route").onclick=()=>{
    if(aim?.target && chooseGoal(aim.target)) {
      document.getElementById("passages").scrollIntoView({block:"start"});
      $("route-type").focus({preventScroll:true});
    }
  };
  return {availability(value){canPlan=value;enable();},bind(world,elected){
    alignment=alignAvatar(world);
    const prev=$("aim-face").value||"A";
    $("aim-face").replaceChildren(...alignment.map(q=>new Option("Face "+q.face+" · "+q.quarter+" · "+q.corners.map(c=>c.node).join(" / "),q.face)));
    $("aim-face").value=prev;
    $("aim-frame").textContent=elected?"Elected alignment":"Rehearsal alignment";
    update();
  }};
}
