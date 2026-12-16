import {district} from "../atlas/district.mjs";
import {stellarDome} from "../sky/dome.js";
import {sunlight,pst} from "./solar.mjs";

// A shared UTC instant drives all views.
export function attachSky(scene,hemisphere,light,{disc,redraw,clock}={}){
  const daylight=scene.background.clone(),night=daylight.clone().set("#172743");
  const twilight=daylight.clone().set("#aa837e");
  const dayIntensity=light.intensity,ambient=hemisphere.intensity;
  const stars=stellarDome(scene);
  const provisional={lat:district.lat,lon:district.lon,name:"Wooley Creek survey · provisional"};
  let anchor=provisional,viewed=null,offset=0;
  function paint(){
    const now=Date.now()+offset,here=viewed??anchor,sun=sunlight(now,here);
    const mix=Math.max(0,Math.min(1,(sun.altitude+8)/22));
    scene.background.copy(mix<.42?night:twilight).lerp(mix<.42?twilight:daylight,mix<.42?mix/.42:(mix-.42)/.58);
    if(scene.fog)scene.fog.color.copy(scene.background);
    hemisphere.intensity=ambient*(.24+.76*mix);
    light.intensity=dayIntensity*Math.max(0,Math.min(1,(sun.altitude+1)/12));
    light.position.copy(light.target.position);
    light.position.x+=55*sun.east;light.position.y+=55*sun.up;light.position.z-=55*sun.north;
    if(disc){disc.visible=sun.up>-.015;disc.position.set(210*sun.east,210*sun.up,-210*sun.north);}
    if(clock)clock.textContent=pst(now)+" · "+sun.phase+(" · "+here.name);
    stars(now,here,sun);
    redraw?.();
  }
  paint();
  const timer=setInterval(paint,15000);
  addEventListener("pagehide",e=>{if(!e.persisted)clearInterval(timer);},{once:true});
  return site=>{viewed=site;paint();};
}
