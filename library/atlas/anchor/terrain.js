import * as T from "three";
import {OrbitControls} from "three/addons/controls/OrbitControls.js";
import {attachSky} from "./sky.js";

// Metres relative to the elected pin. East is +x, north is −z and height is +y.
export function terrainViewer(canvas){
  const renderer=new T.WebGLRenderer({canvas,antialias:true,powerPreference:"low-power"});
  renderer.setPixelRatio(Math.min(devicePixelRatio||1,1.6));
  const scene=new T.Scene();scene.background=new T.Color("#c6d9d2");
  const camera=new T.PerspectiveCamera(44,1,5,90000);
  const orbit=new OrbitControls(camera,canvas);orbit.enableDamping=false;orbit.maxPolarAngle=Math.PI*.49;
  orbit.minDistance=400;orbit.maxDistance=32000;
  const ambient=new T.HemisphereLight(0xffedd0,0x718074,1.8),sun=new T.DirectionalLight(0xffddaf,2);
  scene.add(ambient,sun);
  const group=new T.Group();scene.add(group);
  const draw=()=>{const w=canvas.clientWidth,h=canvas.clientHeight;if(!w||!h)return;
    renderer.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix();renderer.render(scene,camera);};
  orbit.addEventListener("change",draw);new ResizeObserver(draw).observe(canvas);
  const setSkySite=attachSky(scene,ambient,sun,{redraw:draw});
  return t=>{
    setSkySite({lat:t.lat,lon:t.lon,name:t.name});
    for(const obj of [...group.children]){group.remove(obj);obj.geometry.dispose();obj.material.dispose();}
    const [west,south,east,north]=t.bbox,zScale=111132,xScale=111320*Math.cos(t.lat*Math.PI/180);
    const base=Math.min(...t.grid.flat()),top=Math.max(...t.grid.flat()),pos=[],colors=[],idx=[];
    const point=(x,y)=>[(west+(east-west)*x/32-t.lon)*xScale,t.grid[y][x]-base,(t.lat-north+(north-south)*y/32)*zScale];
    for(let y=0;y<33;y++)for(let x=0;x<33;x++){
      pos.push(...point(x,y));const h=(t.grid[y][x]-base)/(top-base||1);
      const tint=new T.Color().setHSL(.33-.22*h,.22,.33+.36*h);colors.push(tint.r,tint.g,tint.b);
      if(x<32&&y<32){const a=y*33+x;idx.push(a,a+33,a+1,a+1,a+33,a+34);}
    }
    const geo=new T.BufferGeometry();geo.setAttribute("position",new T.Float32BufferAttribute(pos,3));geo.setAttribute("color",new T.Float32BufferAttribute(colors,3));geo.setIndex(idx);geo.computeVertexNormals();
    group.add(new T.Mesh(geo,new T.MeshStandardMaterial({vertexColors:true,side:T.DoubleSide})));
    for(const mark of t.markers){const peg=new T.Mesh(new T.ConeGeometry(45,120,8),new T.MeshStandardMaterial({color:0xf4d884}));peg.position.fromArray(point(mark.x,mark.y));peg.position.y+=60;group.add(peg);}
    orbit.target.set(0,t.grid[16][16]-base,0);camera.position.copy(orbit.target).add(new T.Vector3(7200,6300,7900));orbit.update();draw();
  };
}
