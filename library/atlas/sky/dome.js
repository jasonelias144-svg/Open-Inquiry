import * as T from "three";
import {skyAt,catalogSize} from "./chart.mjs";
const rad=Math.PI/180;

// Positions are camera-centred at render time so walking cannot introduce parallax.
export function stellarDome(scene){
  const buffer=new T.Float32BufferAttribute(new Float32Array(catalogSize*3),3);
  const geometry=new T.BufferGeometry();
  geometry.setAttribute("position",buffer);geometry.setDrawRange(0,0);
  const points=new T.Points(geometry,new T.PointsMaterial({color:0xe7edf5,size:1.8,sizeAttenuation:false,fog:false,transparent:true,depthWrite:false}));
  points.frustumCulled=false;points.renderOrder=-20;scene.add(points);
  points.onBeforeRender=(_r,_s,camera)=>{points.position.copy(camera.position);points.scale.setScalar(camera.far*.9);points.updateMatrixWorld();};
  return (ms,anchor,sun)=>{
    points.visible=!!anchor&&sun.altitude< -2;if(!points.visible)return;
    const limit=Math.min(4,(-2-sun.altitude)*.32);
    const {stars}=skyAt(anchor.lat,anchor.lon,ms);
    let i=0;
    for(const s of stars){if(s.magnitude>limit)break;
      const az=s.azimuthDeg*rad,alt=s.altitudeDeg*rad,c=Math.cos(alt);
      buffer.setXYZ(i++,Math.sin(az)*c,Math.sin(alt),-Math.cos(az)*c);}
    buffer.needsUpdate=true;geometry.setDrawRange(0,i);
  };
}
