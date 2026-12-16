import * as T from "three";
import {body} from "./scene.js";
import {forms} from "./model.mjs";
export function portrait(canvas){
  const renderer=new T.WebGLRenderer({canvas,antialias:true,alpha:true,powerPreference:"low-power"});
  renderer.setPixelRatio(Math.min(devicePixelRatio,2));renderer.setSize(150,130,false);
  const scene=new T.Scene(),camera=new T.PerspectiveCamera(37,150/130,.1,30);
  camera.position.set(2.3,2.1,4.2);camera.lookAt(0,1.1,0);
  scene.add(new T.HemisphereLight(0xfff2d8,0x71866c,2.15));
  const sun=new T.DirectionalLight(0xffdaae,2.5);sun.position.set(-4,7,2);scene.add(sun);
  let obj,key;
  return (visual,time,signal)=>{
    const next=JSON.stringify([visual?.look,visual?.field]);
    if(key!==next){
      if(obj){scene.remove(obj);obj.traverse(n=>{if(n.isMesh&&!n.userData.shared){n.geometry.dispose();n.material.dispose();}});obj=null;}
      if(visual && forms[visual.look.form]){
        obj=body(visual.look,visual.field??undefined);
        if(visual.look.form==="walker")obj.children[0].traverse(n=>{n.userData.shared=true;});
        scene.add(obj);
      }
      key=next;
    }
    if(obj){
      const wave=matchMedia("(prefers-reduced-motion: reduce)").matches?0:Math.sin((time-(signal?.at??0))/375);
      obj.rotation.z=visual.gesture==="wave"?wave*.23:0;
      obj.scale.setScalar(({small:.78,medium:1,large:1.28}[visual.look.size])*(visual.gesture==="flash"?1+.1*wave:1));
    }
    renderer.render(scene,camera);
  };
}
