import {district,coordinatesAt,inDistrict} from "../atlas/district.mjs";
export const radius=district.radius;
export const steps=10, spacing=radius/steps, side=2*steps+1;
export const source="https://www.ncei.noaa.gov/products/etopo-global-relief-model";
export const dataset="https://coastwatch.pfeg.noaa.gov/erddap/griddap/ETOPO_2022_v1_15s";
export const nodePattern=/^(A|P|[NF][1-5])$/;
export function grid(center){
  const points=[];
  for(let j=-steps;j<=steps;j++)for(let i=-steps;i<=steps;i++){
    if(i*i+j*j<=steps*steps)points.push({i,j,index:(j+steps)*side+i+steps,...coordinatesAt(center,i*spacing,j*spacing)});
  }
  return points;
}
export function relief(node,values){
  if(!Array.isArray(values)||values.length!==side*side)throw Error("Invalid survey dimensions.");
  const points=grid(node),mask=new Set(points.map(p=>p.index));
  for(const [i,v] of values.entries())if(v!==null&&(!mask.has(i)||!Number.isInteger(v)||v< -12000||v>9000))throw Error("Invalid elevation.");
  const elevations=points.map(p=>values[p.index]).filter(v=>v!==null);
  const center=values[steps*side+steps],coverage=elevations.length/points.length;
  const hasFloor=node.surface==="ocean"&&center!==null&&center<0&&coverage>=0.9;
  return {coverage,sampled:elevations.length,requested:points.length,center,minimum:elevations.length?Math.min(...elevations):null,
    maximum:elevations.length?Math.max(...elevations):null,hasFloor,mode:node.surface==="ocean"?(hasFloor?"surface and seafloor":"surface only"):node.surface};
}
export function location(node,survey,i=0,j=0,layer){
  if(!Number.isInteger(i)||!Number.isInteger(j)||!inDistrict(i*spacing,j*spacing))throw Error("The three-mile boundary is here.");
  const elevation=survey?.values[(j+steps)*side+i+steps]??null;
  const ocean=node.surface==="ocean",mappedGround=ocean&&elevation!==null&&elevation>=0;
  layer??=ocean&&!mappedGround?"surface":"terrain";
  if(layer==="floor"&&(!survey?.summary.hasFloor||elevation===null||elevation>=0))throw Error("No mapped seafloor at this position.");
  if(!["surface","floor","terrain"].includes(layer)||(layer==="terrain"?ocean&&!mappedGround:!ocean))throw Error("Layer unavailable.");
  if(layer==="surface"&&elevation!==null&&elevation>=0)throw Error("Mapped ground interrupts the water here.");
  return {...coordinatesAt(node,i*spacing,j*spacing),i,j,layer,metres:layer==="surface"?0:elevation};
}
export function elevator(node,survey,pos,fraction){
  if(!survey?.summary.hasFloor||pos.i!==0||pos.j!==0||!["floor","surface"].includes(pos.layer))throw Error("Board at the surveyed central anchor.");
  if(!Number.isFinite(fraction)||fraction<0||fraction>1)throw Error("Invalid elevator position.");
  const depth=survey.summary.center;
  return {lat:node.lat,lon:node.lon,metres:(pos.layer==="surface"?fraction:1-fraction)*depth||0};
}
export function boundary(node){
  const segments=[[]];
  for(let i=0;i<=360;i++){
    const r=(i%360)*Math.PI/180,p=coordinatesAt(node,radius*Math.sin(r),-radius*Math.cos(r)),coord=[p.lon,p.lat];
    const line=segments.at(-1),previous=line.at(-1);
    if(previous&&Math.abs(coord[0]-previous[0])>180){
      const edge=previous[0]>=0?180:-180,unwrapped=coord[0]+2*edge;
      const lat=previous[1]+(coord[1]-previous[1])*(edge-previous[0])/(unwrapped-previous[0]||1);
      line.push([edge,lat]);segments.push([[-edge,lat]]);
    }
    segments.at(-1).push(coord);
  }
  return {type:"Feature",properties:{id:node.id,center:[node.lon,node.lat],radiusMetres:radius,datum:"WGS84",surface:node.surface},
    geometry:segments.length===1?{type:"LineString",coordinates:segments[0]}:{type:"MultiLineString",coordinates:segments}};
}
