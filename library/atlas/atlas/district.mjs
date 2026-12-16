// WGS84 ellipsoid. x is east and z is south in metres in the district's azimuthal equidistant frame.
export const district=Object.freeze({id:"wooley-creek",lat:41.4671,lon:-123.2705,radius:4828.032});
export const scale=Object.freeze({metresPerUnit:1,referenceHeight:1.9304,doorWidth:1,doorHeight:2.10});
const radians=Math.PI/180, a=6378137, f=1/298.257223563, b=a*(1-f);
export const inDistrict=(x,z)=>Number.isFinite(x)&&Number.isFinite(z)&&Math.hypot(x,z)<=district.radius+1e-8;

// Vincenty's direct solution. At this range the series converges in a few iterations.
export function coordinates(x,z){
  if(!inDistrict(x,z))throw RangeError("Choose a point inside the three-mile district.");
  return direct(x,z);
}
export function coordinatesAt(center,x,z){
  if(!inDistrict(x,z))throw RangeError("Outside the three-mile district.");
  return direct(x,z,center);
}
function direct(x,z,center=district){
  const distance=Math.hypot(x,z), bearing=Math.atan2(x,-z);
  if(!distance)return {lat:center.lat,lon:center.lon};
  const u=Math.atan((1-f)*Math.tan(center.lat*radians));
  const sinU=Math.sin(u),cosU=Math.cos(u),sinA=cosU*Math.sin(bearing);
  const cos2A=1-sinA*sinA, u2=cos2A*(a*a-b*b)/(b*b);
  const A=1+u2/16384*(4096+u2*(-768+u2*(320-175*u2)));
  const B=u2/1024*(256+u2*(-128+u2*(74-47*u2)));
  const sigma1=Math.atan2(Math.tan(u),Math.cos(bearing));
  let sig=distance/(b*A);
  for(let i=0;i<10;i++){
    const c=Math.cos(2*sigma1+sig),s=Math.sin(sig),t=Math.cos(sig);
    const d=B*s*(c+B/4*(t*(-1+2*c*c)-B/6*c*(-3+4*s*s)*(-3+4*c*c)));
    const next=distance/(b*A)+d; if(Math.abs(next-sig)<1e-14){sig=next;break;}sig=next;
  }
  const s=Math.sin(sig),t=Math.cos(sig),c=Math.cos(2*sigma1+sig),tmp=sinU*s-cosU*t*Math.cos(bearing);
  const lat=Math.atan2(sinU*t+cosU*s*Math.cos(bearing),(1-f)*Math.hypot(sinA,tmp));
  const lambda=Math.atan2(s*Math.sin(bearing),cosU*t-sinU*s*Math.cos(bearing));
  const C=f/16*cos2A*(4+f*(4-3*cos2A));
  const L=lambda-(1-C)*f*sinA*(sig+C*s*(c+C*t*(-1+2*c*c)));
  const lon=center.lon+L/radians;
  return {lat:lat/radians,lon:lon>180?lon-360:lon< -180?lon+360:lon};
}

// A square spiral tiles the disk without gaps. Partial cells on the rim are included.
export const spacing=250;
function surveyCells(){
  const cells=[],limit=Math.ceil(district.radius/spacing+.5);
  function add(col,row){
    const x=col*spacing,z=row*spacing,half=spacing/2;
    const nearX=Math.sign(x)*Math.max(0,Math.abs(x)-half),nearZ=Math.sign(z)*Math.max(0,Math.abs(z)-half);
    if(Math.hypot(nearX,nearZ)>=district.radius)return;
    // On partial rim cells pick an interior point on the segment from the nearest corner to the centre.
    let t=1;
    while(!inDistrict(nearX+t*(x-nearX),nearZ+t*(z-nearZ)))t/=2;
    cells.push({index:cells.length,col,row,x:nearX+t*(x-nearX),z:nearZ+t*(z-nearZ)});
  }
  add(0,0);
  for(let k=1;k<=limit;k++){
    for(let n=k-1;n>=-k;n--)add(k,n);
    for(let n=k-1;n>=-k;n--)add(n,-k);
    for(let n=-k+1;n<=k;n++)add(-k,n);
    for(let n=-k+1;n<=k;n++)add(n,k);
  }
  return cells;
}
export const cells=surveyCells();

// Invert the direct solution for nearby terrain samples, including ones outside the survey.
export function gridInDistrict(bounds,col,row){
  const [west,south,east,north]=bounds;
  const lon=west+(east-west)*col/32,lat=north+(south-north)*row/32;
  let x=0,z=0;
  for(let i=0;i<6;i++){
    const here=direct(x,z);
    x+=(lon-here.lon)*radians*a*Math.cos(district.lat*radians);
    z-=(lat-here.lat)*radians*a;
  }
  return inDistrict(x,z);
}

export function groundOffset(x,z){
  if(!inDistrict(x,z))throw RangeError("Point outside the district.");
  const pixel=v=>Math.max(0,Math.min(799,Math.floor((v/district.radius+1)*400)));
  return (pixel(z)*800+pixel(x))*4;
}
export function groundReading(data){
  const dm=data[0]+256*data[1];
  if(dm===65535)return null;
  return {elevationMetresNAVD88:dm/10,landcoverCode:data[2],slopeDegrees:data[3]===255?null:data[3],gridMetres:2*district.radius/800};
}
