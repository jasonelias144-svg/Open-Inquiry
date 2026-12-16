import {faceNames,normals,freshField,weights,mix,pigments} from "./projection.mjs";

const turns=Math.PI/180;
const srgb=c=>255*(c<=.0031308?12.92*c:1.055*c**(1/2.4)-.055);
export function sphereEditor(root){
  const canvas=root.querySelector("canvas"),ctx=canvas.getContext("2d");
  const yaw=root.querySelector("#angle"),cut=root.querySelector("#cutaway");
  const rows=root.querySelector("#faces"),radius=71,cx=135,cy=88;
  let last="",scheduled=false;
  const inputs=faceNames.map((f,i)=>{
    const line=document.createElement("div");line.className="face";
    const id="face-"+f;
    line.innerHTML='<label for="'+id+'">Face '+f+'</label><input type="color" aria-label="Face '+f+' color"><input type="range" id="'+id+'" min="0" max="100" aria-label="Face '+f+' brightness"><output for="'+id+'"></output>';
    rows.append(line);
    const [color,level]=line.querySelectorAll("input");
    return {color,level,out:line.querySelector("output")};
  });
  function read(){return {colors:inputs.map(i=>i.color.value),levels:inputs.map(i=>Number(i.level.value))};}
  function render(){
    scheduled=false;if(root.hidden||!ctx)return;
    const field=read(),key=JSON.stringify([field,yaw.value,cut.checked]);
    if(key===last)return;last=key;
    const colors=pigments(field),angle=Number(yaw.value)*turns,tilt=.25;
    const ca=Math.cos(angle),sa=Math.sin(angle),ct=Math.cos(tilt),st=Math.sin(tilt);
    const img=ctx.createImageData(canvas.width,canvas.height);
    for(let py=cy-radius;py<=cy+radius;py++)for(let px=cx-radius;px<=cx+radius;px++){
      const x=(px-cx)/radius,y=(cy-py)/radius,r=x*x+y*y;if(r>1)continue;
      const z=Math.sqrt(1-r),v=y*ct+z*st,w=-y*st+z*ct;
      const rgb=mix(weights(ca*x-sa*w,v,sa*x+ca*w),colors);
      const light=.48+.45*Math.max(0,-x*.35+y*.52+z*.78);
      const i=(py*canvas.width+px)*4;
      for(let j=0;j<3;j++)img.data[i+j]=srgb(light*rgb[j]+.012+.035*(1-z)**3);
      img.data[i+3]=Math.min(255,(1-Math.sqrt(r))*radius*255);
    }
    ctx.putImageData(img,0,0);
    if(!cut.checked)return;
    function point([x,y,z],scale){
      const w=-sa*x+ca*z;
      return [cx+(ca*x+sa*z)*radius*scale,cy-(ct*y-st*w)*radius*scale];
    }
    function line(p,q,color,dash=[]){
      ctx.strokeStyle=color;ctx.setLineDash(dash);ctx.beginPath();ctx.moveTo(...p);ctx.lineTo(...q);ctx.stroke();
    }
    const vertices=normals.map(n=>point(n,-.77));
    ctx.lineWidth=1.3;
    for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)line(vertices[i],vertices[j],"rgba(23,32,37,.69)");
    for(let i=0;i<4;i++){
      const end=point(normals[i],1);
      line([cx,cy],end,"rgba(255,255,255,.8)",[2,3]);ctx.setLineDash([]);
      ctx.beginPath();ctx.arc(...end,6,0,2*Math.PI);ctx.fillStyle="#253936";ctx.fill();
      ctx.fillStyle="white";ctx.font="9px system-ui";ctx.textAlign="center";ctx.textBaseline="middle";ctx.fillText(faceNames[i],...end);
    }
  }
  function schedule(){
    inputs.forEach(({level,out})=>{out.textContent=level.value+"%";});
    if(!scheduled){scheduled=true;requestAnimationFrame(render);}
  }
  function set(field=freshField()){
    inputs.forEach(({color,level},i)=>{color.value=field.colors[i];level.value=field.levels[i];});schedule();
  }
  root.addEventListener("input",schedule);
  set();return {set,read,schedule};
}
