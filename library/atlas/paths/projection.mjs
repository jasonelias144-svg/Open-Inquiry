// A regular tetrahedron with circumradius 1 has these opposite vertices (-n)
// and face planes n·x = 1/3. A ray leaves through the face maximizing n·u.
const a=Math.sqrt(8/9), b=Math.sqrt(2/3);
export const normals=[[0,1,0],[a,-1/3,0],[-a/2,-1/3,b],[-a/2,-1/3,-b]];
export const faceNames=["A","B","C","D"];
export const freshField=()=>({colors:["#ffc062","#fe776b","#47d9bf","#968dff"],levels:[80,80,80,80]});
export function validateField(value){
  if(!value||!Array.isArray(value.colors)||!Array.isArray(value.levels)||
     value.colors.length!==4||value.levels.length!==4||
     !value.colors.every(c=>typeof c==="string"&&/^#[0-9a-f]{6}$/i.test(c))||
     !value.levels.every(v=>Number.isInteger(v)&&v>=0&&v<=100))
    throw Error("Give all four faces a hex color and a whole-number brightness from 0 to 100.");
  return {colors:value.colors.map(c=>c.toLowerCase()),levels:[...value.levels]};
}
export function weights(x,y,z){
  const dots=normals.map(([u,v,w])=>u*x+v*y+w*z);
  const peak=Math.max(...dots);
  const contributions=dots.map(d=>Math.max(0,1-(peak-d)/0.55)**2);
  const sum=contributions.reduce((a,b)=>a+b,0);
  return contributions.map(w=>w/sum);
}
export function pigments(field){
  return field.colors.map((hex,i)=>[1,3,5].map(at=>{
    const c=parseInt(hex.slice(at,at+2),16)/255;
    return (c<=.04045?c/12.92:((c+.055)/1.055)**2.4)*field.levels[i]/100;
  }));
}
export function mix(w,colors){
  return [0,1,2].map(c=>w.reduce((v,part,i)=>v+part*colors[i][c],0));
}
export const describeField=f=>faceNames.map((face,i)=>face+" "+f.colors[i]+" "+f.levels[i]+"%").join(" · ");
