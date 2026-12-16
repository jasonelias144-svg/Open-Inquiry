const rad=Math.PI/180;
export function pst(when){return new Intl.DateTimeFormat("en-US",{timeZone:"Etc/GMT+8",month:"short",day:"numeric",hour:"numeric",minute:"2-digit"}).format(when)+" PST";}
export function sunlight(when,anchor){
  const ms=Number(when),utc=new Date(ms),hours=utc.getUTCHours()+utc.getUTCMinutes()/60+utc.getUTCSeconds()/3600;
  let east,up,north;
  if(anchor){
    // Solar declination and equation of time, NOAA fractional-year approximation.
    const year=utc.getUTCFullYear(),start=Date.UTC(year,0,1),days=(Date.UTC(year+1,0,1)-start)/86400000;
    const day=Math.floor((ms-start)/86400000);
    const g=2*Math.PI/days*(day+(hours-12)/24);
    const eq=229.18*(.000075+.001868*Math.cos(g)-.032077*Math.sin(g)-.014615*Math.cos(2*g)-.040849*Math.sin(2*g));
    const decl=.006918-.399912*Math.cos(g)+.070257*Math.sin(g)-.006758*Math.cos(2*g)+.000907*Math.sin(2*g)-.002697*Math.cos(3*g)+.00148*Math.sin(3*g);
    const h=(hours*15+eq/4+anchor.lon-180)*rad,lat=anchor.lat*rad;
    up=Math.sin(lat)*Math.sin(decl)+Math.cos(lat)*Math.cos(decl)*Math.cos(h);
    east=-Math.cos(decl)*Math.sin(h);north=Math.cos(lat)*Math.sin(decl)-Math.sin(lat)*Math.cos(decl)*Math.cos(h);
  }else{
    const h=(hours-8-12)*15*rad;up=Math.cos(h)*.7;east=-Math.sin(h);north=-Math.cos(h)*Math.sqrt(1-.7**2);
  }
  const altitude=Math.asin(Math.min(1,Math.max(-1,up)))/rad;
  return {east,north,up,altitude,phase:altitude < -6?"night":altitude<0?"twilight":"day",anchored:!!anchor};
}
