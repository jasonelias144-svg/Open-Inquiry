import * as T from "three";
import {scale} from "./district.mjs";
import {referenceWalker} from "./human.js";
const dims=location.hash.slice(1).split(",").map(Number);
const [w,h,d]=dims.length===3&&dims.every(v=>Number.isFinite(v)&&v>=2.1&&v<=80)?dims:[6,3,6];
const $=id=>document.getElementById(id);
$("dimensions").textContent=w+" m wide × "+d+" m deep × "+h+" m high. Each world unit is one metre.";
$("height").textContent="Standing height 1.9304 m (6′4″). The 1.00 m × 2.10 m clear doorway leaves 16.96 cm overhead. The eye-level view is set to 1.81 m.";
try{
  const renderer=new T.WebGLRenderer({canvas:$("room"),antialias:true});
  renderer.setPixelRatio(Math.min(window.devicePixelRatio||1,2));
  const scene=new T.Scene();scene.background=new T.Color("#d3daca");
  const camera=new T.PerspectiveCamera(55,1,.035,400);
  const amb=new T.HemisphereLight(0xfff7e8,0x899483,2);scene.add(amb);
  const sun=new T.DirectionalLight(0xffeecc,2);sun.position.set(-4,9,6);scene.add(sun);
  function panel(x,y,z,width,height,depth,color){
    const o=new T.Mesh(new T.BoxGeometry(width,height,depth),new T.MeshStandardMaterial({color}));o.position.set(x,y,z);scene.add(o);
  }
  panel(0,-.06,0,w,.12,d,0xb79f78);panel(-w/2-.05,h/2,0,.1,h,d,0xd8ddca);panel(0,h/2,-d/2-.05,w,h,.1,0xe4d9b9);
  const half=(w-scale.doorWidth)/2;
  for(const sign of [-1,1])panel(sign*(scale.doorWidth/2+half/2),h/2,d/2+.04,half,h,.08,0xa5b5a0);
  if(h>scale.doorHeight)panel(0,(h+scale.doorHeight)/2,d/2+.04,scale.doorWidth,h-scale.doorHeight,.08,0xa5b5a0);
  const model=referenceWalker("#687b86");model.position.z=d/2-.55;scene.add(model);
  const grid=new T.GridHelper(Math.max(w,d),Math.round(Math.max(w,d)),0x626d59,0xadab92);grid.position.y=.008;scene.add(grid);
  let eye=false;
  function draw(){
    const canvas=$("room"),a=canvas.clientWidth,b=canvas.clientHeight;renderer.setSize(a,b,false);camera.aspect=a/b;camera.updateProjectionMatrix();
    const t=Number($("walk").value)/100;
    if(eye){const z=d/2+.5-t*d;camera.position.set(0,1.81,z);camera.lookAt(0,1.72,z-4);}
    else{const span=Math.max(w,d,h,6);camera.position.set(span*.94,span*.70,span*1.2);camera.lookAt(0,h*.33,0);}
    model.visible=!eye;renderer.render(scene,camera);
    $("angle").textContent=eye?"See the whole room":"Stand in the doorway";
  }
  $("angle").onclick=()=>{eye=!eye;draw();};$("walk").oninput=()=>{eye=true;draw();};
  new ResizeObserver(draw).observe($("room"));draw();
}catch{$("room").hidden=$("angle").hidden=$("walk").hidden=true;$("status").textContent="The dimensions above are available on this device. The 3D view needs WebGL.";}
