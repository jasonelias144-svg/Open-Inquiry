import catalogue from "./stars.json" with {type:"json"};
import {sunlight} from "../anchor/solar.mjs";
const rad=Math.PI/180, mas=rad/3600000;
const clamp=n=>Math.max(-1,Math.min(1,n));
const round=n=>Math.round(n*1000)/1000;
export const catalogSize=catalogue.length;

export function skyAt(lat,lon,when){
  if(!Number.isFinite(lat)||Math.abs(lat)>90||!Number.isFinite(lon)||Math.abs(lon)>180)throw RangeError("Latitude or longitude is outside the globe.");
  const epoch=Math.floor(when/1000),ms=epoch*1000;
  if(!Number.isFinite(ms)||ms<Date.UTC(1900,0,1)||ms>=Date.UTC(2101,0,1))throw RangeError("Choose an instant from 1900 through 2100 UTC.");
  const days=ms/86400000+2440587.5-2451545,centuries=days/36525,years=centuries*100;
  const sidereal=(280.46061837+360.98564736629*days+.000387933*centuries**2-centuries**3/38710000+lon)*rad;
  // IAU 1976 precession, J2000.0 to mean equator and equinox of observation.
  const zeta=(2306.2181*centuries+.30188*centuries**2+.017998*centuries**3)*rad/3600;
  const z=(2306.2181*centuries+1.09468*centuries**2+.018203*centuries**3)*rad/3600;
  const theta=(2004.3109*centuries-.42665*centuries**2-.041833*centuries**3)*rad/3600;
  const cp=Math.cos(lat*rad),sp=Math.sin(lat*rad),ct=Math.cos(theta),st=Math.sin(theta);
  const stars=[];
  for(const [id,name,constellation,magnitude,raHours,decDeg,pmRA,pmDec] of catalogue){
    // HYG pmRA is mu_alpha*cos(delta), in milliarcseconds per year.
    const dec0=decDeg*rad,dec=dec0+pmDec*mas*years;
    const ra=raHours*15*rad+pmRA*mas*years/Math.cos(dec0);
    const a=Math.cos(dec)*Math.sin(ra+zeta);
    const b=ct*Math.cos(dec)*Math.cos(ra+zeta)-st*Math.sin(dec);
    const c=st*Math.cos(dec)*Math.cos(ra+zeta)+ct*Math.sin(dec);
    const hour=sidereal-Math.atan2(a,b)-z;
    const cosDec=Math.hypot(a,b);
    const east=-cosDec*Math.sin(hour),north=cp*c-sp*cosDec*Math.cos(hour);
    const up=sp*c+cp*cosDec*Math.cos(hour);
    if(up>0)stars.push({id,name,constellation,magnitude,altitudeDeg:round(Math.asin(clamp(up))/rad),azimuthDeg:round((Math.atan2(east,north)/rad+360)%360)%360});
  }
  const altitude=sunlight(ms,{lat,lon}).altitude;
  const daylight=altitude>=0?"daylight":altitude>=-6?"civil twilight":altitude>=-12?"nautical twilight":altitude>=-18?"astronomical twilight":"night";
  return {observer:{lat,lon},observedAt:new Date(ms).toISOString(),epoch,daylight,sunAltitudeDeg:round(altitude),catalogSize,stars};
}
