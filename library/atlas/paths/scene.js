import {referenceWalker} from "../atlas/human.js";
import {attachSky} from "../anchor/sky.js";
import * as T from "three";
import {OrbitControls} from "three/addons/controls/OrbitControls.js";
import {landmark} from "../scenery.js";
import {weights,mix,pigments,freshField} from "./projection.mjs";
import {paths,places,point,position,forms} from "./model.mjs";

const ink=0x344848,cream=0xf0ddb4, gold=0xf1bc6a;
function solid(group,geometry,color,x,y,z){
  const o=new T.Mesh(geometry,new T.MeshStandardMaterial({color,flatShading:true,roughness:.82}));
  o.position.set(x,y,z);group.add(o);return o;
}
function bar(g,a,b,r,c){
  const p=new T.Vector3(...a),q=new T.Vector3(...b),v=q.clone().sub(p);
  const m=solid(g,new T.CylinderGeometry(r,r,v.length(),7),c,0,0,0);
  m.position.copy(p.add(q).multiplyScalar(.5));m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),v.normalize());return m;
}
function ring(g,color,r,t,x,y,z){
  return solid(g,new T.TorusGeometry(r,t,6,24),color,x,y,z);
}
export function body(look,field=freshField()){
  const g=new T.Group(),c=look.color;
  const sphere=(r,col,x,y,z)=>solid(g,new T.SphereGeometry(r,12,8),col,x,y,z);
  switch(look.form){
    case "sphere":{
      const geo=new T.SphereGeometry(.91,64,40),normals=geo.attributes.normal;
      const palette=pigments(field),rgb=[];
      for(let i=0;i<normals.count;i++){
        const x=normals.getX(i),y=normals.getY(i),z=normals.getZ(i);
        const tint=mix(weights(x,y,z),palette);
        const shade=.7+.3*Math.max(0,-.35*x+.52*y+.78*z);
        rgb.push(...tint.map(c=>.012+c*shade));
      }
      geo.setAttribute("color",new T.Float32BufferAttribute(rgb,3));
      const orb=new T.Mesh(geo,new T.MeshBasicMaterial({vertexColors:true}));
      orb.position.y=.94;g.add(orb);break;
    }
    case "walker":{g.add(referenceWalker(c));break;}
    case "light":{
      const o=sphere(.65,c,0,.9,0);o.material.emissive.set(c);o.material.emissiveIntensity=.8;
      ring(g,cream,.92,.035,0,.9,0).rotation.x=1.1;break;
    }
    case "kite":{
      const o=solid(g,new T.OctahedronGeometry(.95),c,0,1,0);o.scale.set(.75,1.3,.55);
      bar(g,[0,.05,0],[-.36,-.28,-.35],.055,gold);break;
    }
    case "cycle":{
      for(const z of [-.86,.86])ring(g,ink,.55,.09,0,.65,z).rotation.y=Math.PI/2;
      const axle=[0,.66,-.86], hub=[0,.6,.04], seat=[0,1.4,-.32], head=[0,1.43,.57];
      for(const [a,b] of [[axle,hub],[hub,seat],[seat,axle],[seat,head],[hub,head],[head,[0,.65,.86]]])bar(g,a,b,.065,c);
      bar(g,[-.34,1.65,.63],[.34,1.65,.63],.07,ink);sphere(.17,ink,0,1.46,-.32);break;
    }
    case "heron":{
      const torso=sphere(.55,c,0,.9,0);torso.scale.set(.68,.75,1.6);
      for(const side of [-1,1]){
        bar(g,[0,1.05,0],[side*1.1,1.37,-.3],.16,c);
        bar(g,[side*1.1,1.37,-.3],[side*1.7,1.12,-.8],.085,cream);
      }
      bar(g,[0,1,.6],[0,1.65,.95],.135,c);sphere(.19,c,0,1.7,1);
      bar(g,[0,1.7,1.1],[0,1.65,1.65],.065,gold);break;
    }
    case "saucer":{
      const hull=sphere(1.05,c,0,.62,0);hull.scale.y=.29;
      const dome=sphere(.54,cream,0,.83,0);dome.scale.y=.75;
      ring(g,ink,.99,.045,0,.64,0).rotation.x=Math.PI/2;break;
    }
  }
  if(look.mark==="halo")ring(g,gold,.52,.055,0,2.7,0).rotation.x=Math.PI/2;
  if(look.mark==="pennant"){
    bar(g,[0,.7,-.48],[0,2.8,-.48],.035,ink);
    const flag=solid(g,new T.ConeGeometry(.28,.69,3),gold,.33,2.55,-.48);flag.rotation.z=-Math.PI/2;
  }
  g.scale.setScalar({small:.78,medium:1,large:1.28}[look.size]);return g;
}
function nameplate(text){
  const cv=document.createElement("canvas");cv.width=512;cv.height=80;
  const c=cv.getContext("2d");c.font="600 35px system-ui";c.textAlign="center";
  c.fillStyle="#253b38";c.fillRect(0,4,512,70);c.fillStyle="#fff1d1";c.fillText(text,256,52,484);
  const tex=new T.CanvasTexture(cv);tex.colorSpace=T.SRGBColorSpace;
  const s=new T.Sprite(new T.SpriteMaterial({map:tex,depthWrite:false}));s.scale.set(6.3,.98,1);return s;
}
export function landscape(canvas, selectedPlace=null){
  const renderer=new T.WebGLRenderer({canvas,antialias:true,powerPreference:"low-power"});
  renderer.setPixelRatio(Math.min(devicePixelRatio,1.75));
  const scene=new T.Scene(),camera=new T.PerspectiveCamera(42,1,.1,450),controls=new OrbitControls(camera,canvas);
  scene.background=new T.Color(0xd7d9c9);scene.fog=new T.FogExp2(0xd7d9c9,.009);
  const skyLight=new T.HemisphereLight(0xfff2d8,0x71866c,2.15);scene.add(skyLight);
  const sun=new T.DirectionalLight(0xffdaae,2.5);sun.position.set(-45,65,18);scene.add(sun);attachSky(scene,skyLight,sun);
  solid(scene,new T.CylinderGeometry(130,134,3,60),0x95a781,0,-1.5,0);
  for(let i=0;i<28;i++){
    const a=i*2.4,r=108+19*Math.sin(i*8.4);
    solid(scene,new T.ConeGeometry(15+i%14,10+i%8,7),i%2?0x819789:0x8da095,r*Math.cos(a),0,r*Math.sin(a));
  }
  const line=(path,t)=>point(path,t);
  function tree(x,z,h,tone){
    solid(scene,new T.CylinderGeometry(.17,.25,h*.55,6),0x7c654d,x,h*.25,z);
    const leaves=solid(scene,new T.IcosahedronGeometry(h*.32,0),tone,x,h*.66,z);leaves.scale.y=1.3;
  }
  for(const [i,path] of paths.entries()){
    const vertices=[],indices=[];
    for(let j=0;j<=36;j++){
      const t=j/36,p=line(path,t),q=line(path,Math.min(1,t+.001)),s=line(path,Math.max(0,t-.001));
      const dx=q.x-s.x,dz=q.z-s.z,l=Math.hypot(dx,dz),nx=-dz/l,nz=dx/l;
      for(const side of [-1,1])vertices.push(p.x+side*nx*1.65,.06,p.z+side*nz*1.65);
      if(j){const k=j*2;indices.push(k-2,k,k-1,k-1,k,k+1);}
      if(j%7===3){tree(p.x+nx*(4+j%3),p.z+nz*(4+j%3),3+(j+i)%4,i%2?0x637f62:0x72875f);}
    }
    const geo=new T.BufferGeometry();geo.setAttribute("position",new T.Float32BufferAttribute(vertices,3));geo.setIndex(indices);geo.computeVertexNormals();
    const strip=solid(scene,geo,0xd4bc91,0,0,0);strip.material.side=T.DoubleSide;
    const mid=line(path,.5),off=line(path,.52),len=Math.hypot(off.z-mid.z,off.x-mid.x);
    const g=new T.Group();g.position.set(mid.x-2.5*(off.z-mid.z)/len,0,mid.z+2.5*(off.x-mid.x)/len);scene.add(g);
    const timber=0x775b46;
    if(i===0){for(let n=0;n<5;n++)solid(g,new T.DodecahedronGeometry(.44),0x948e79,n*.68,.32,0);}
    if(i===1){for(let n=0;n<3;n++)solid(g,new T.CylinderGeometry(.14,.2,3+n*.4,7),0xc6c5ac,n*.65,1.5,-.2*n);}
    if(i===2||i===3||i===6){bar(g,[0,0,0],[0,3.2,0],.12,timber);bar(g,[-.65,3,0],[.65,3,0],.08,timber);
      for(const n of [-1,1])solid(g,i===2?new T.OctahedronGeometry(.3):new T.ConeGeometry(.24,.7,3),n>0?gold:0xba7059,n*.55,2.65,0);}
    if(i===4){for(let n=0;n<6;n++){const a=n*Math.PI/3;solid(g,new T.BoxGeometry(1,.42,.5),timber,2*Math.cos(a),.3,2*Math.sin(a)).rotation.y=-a;}}
    if(i===5||i===7){for(let n=0;n<3;n++){for(const side of [-1,1])bar(g,[side,0,n],[side,1.8,n],.085,timber);bar(g,[-1,1.8,n],[1,1.8,n],.085,timber);}}
  }
  for(const p of Object.values(places)){
    solid(scene,new T.CylinderGeometry(5,5.3,.22,24),0xd4bc91,p.x,.06,p.z);
    const b=landmark(T,p.kind);b.position.set(p.x-4,.15,p.z-4);scene.add(b);
    const tag=nameplate(p.name);tag.position.set(p.x-4,6.3,p.z-4);tag.scale.multiplyScalar(1.45);scene.add(tag);
  }
  let pinned=selectedPlace && places[selectedPlace];
  const marker=pinned ? ring(scene,0xf9b244,6.6,.28,pinned.x,.35,pinned.z) : null;
  if(marker)marker.rotation.x=Math.PI/2;
  controls.enablePan=false;controls.minDistance=5;controls.maxDistance=155;controls.maxPolarAngle=Math.PI*.47;
  const media=matchMedia("(prefers-reduced-motion: reduce)");
  let wide=media.matches,rows=[],mine=null,clock=()=>Date.now(),last=0,needsSnap=true;
  const models=new Map(),target=new T.Vector3(),delta=new T.Vector3(),priorTarget=new T.Vector3();
  function resetCamera(){const d=pinned?43:wide?115:16;camera.position.copy(controls.target).add(new T.Vector3(d*.56,d*.67,d));controls.update();}
  resetCamera();
  function discard(obj){
    obj.traverse(c=>{if(c.isSprite){c.material.map.dispose();c.material.dispose();}else if(c.isMesh && !c.userData.shared){c.geometry.dispose();c.material.dispose();}});
    scene.remove(obj);
  }
  function draw(time){
    requestAnimationFrame(draw);
    if(document.hidden||time-last<40)return;last=time;
    const w=canvas.clientWidth,h=canvas.clientHeight;
    if(!w||!h)return;
    if(canvas.width!==Math.floor(w*renderer.getPixelRatio())||canvas.height!==Math.floor(h*renderer.getPixelRatio())){
      renderer.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix();
    }
    const now=clock(), self=rows.find(r=>r.id===mine);
    for(const r of rows){
      const pos=position(r,now),k=JSON.stringify([r.look,r.name,r.field]),old=models.get(r.id);
      if(!old||old.userData.key!==k){
        if(old)discard(old);
        const m=new T.Group();const avatar=body(r.look,r.field);
        if(r.look.form==="walker")avatar.children[0].traverse(n=>{n.userData.shared=true;});
        m.add(avatar);const label=nameplate(r.name);label.position.y=3.9;m.add(label);
        const sign=nameplate(" ");sign.visible=false;sign.position.y=5;m.add(sign);m.userData.key=k;models.set(r.id,m);scene.add(m);
      }
      const m=models.get(r.id),f=forms[r.look.form];
      const phase=Array.from(String(r.id)).slice(-6).reduce((v,c)=>(v*31+c.charCodeAt(0))>>>0,7)*.01;
      m.position.set(pos.x+.88*Math.cos(phase),.18+f.lift,pos.z+.88*Math.sin(phase));
      if(pos.moving){const after=position(r,now+40);m.rotation.y=Math.atan2(after.x-pos.x,after.z-pos.z);}
      const active=r.signal&&now-r.signal.at<6000;
      if(active&&m.userData.stamp!==r.signal.at){
        const oldSign=m.children[2];const sign=nameplate(r.signal.kind);sign.position.copy(oldSign.position);
        m.remove(oldSign);oldSign.material.map.dispose();oldSign.material.dispose();m.add(sign);m.userData.stamp=r.signal.at;
      }
      m.children[2].visible=!!active;
      const avatar=m.children[0];
      const gesture=active&&!media.matches?Math.sin((now-r.signal.at)/375):0;
      avatar.rotation.z=active&&r.signal.kind==="wave"?gesture*.23:0;
      avatar.scale.setScalar(({small:.78,medium:1,large:1.28}[r.look.size])*(active&&r.signal.kind==="flash"?1+.1*gesture:1));
    }
    if(pinned){target.set(pinned.x,1,pinned.z);}else if(self&&!wide){const p=position(self,now);target.set(p.x,1.4+forms[self.look.form].lift,p.z);}else target.set(0,0,0);
    priorTarget.copy(controls.target);
    if(needsSnap||media.matches)controls.target.copy(target);else controls.target.lerp(target,.15);
    camera.position.add(delta.copy(controls.target).sub(priorTarget));needsSnap=false;
    controls.update();renderer.render(scene,camera);
  }
  requestAnimationFrame(draw);
  return {
    update(next,id,getTime){mine=id;clock=getTime;rows=next;const ids=new Set(rows.map(r=>r.id));for(const [k,m] of models)if(!ids.has(k)){discard(m);models.delete(k);}},
    pinned:()=>!!pinned,
    toggle(){if(pinned){pinned=null;marker.visible=false;}else wide=!wide;needsSnap=true;resetCamera();return wide;},wide:()=>wide
  };
}
