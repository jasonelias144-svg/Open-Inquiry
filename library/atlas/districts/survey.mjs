// Run with Node in the authenticated collector. NOAA requests carry no Commons credentials.
import {execFile} from "node:child_process";
import {promisify} from "node:util";
import {grid,side,dataset,relief} from "./model.mjs";
const run=promisify(execFile);
function pixel(lat,lon){
  return [Math.max(0,Math.min(43199,Math.floor((lat+90)*240))),Math.max(0,Math.min(86399,Math.floor((lon+180)*240)))];
}
async function readTile(url){
  const {stdout}=await run("curl",["--globoff","--fail","--silent","--show-error","--max-time","22",url],{maxBuffer:4*1024*1024});
  return JSON.parse(stdout).table;
}
export async function sample(node,read=readTile){
  const values=Array(side*side).fill(null),groups=new Map(),queries=[];
  for(const p of grid(node)){
    const [row,col]=pixel(p.lat,p.lon),tile=Math.floor(row/64)+"/"+Math.floor(col/64);
    if(!groups.has(tile))groups.set(tile,[]);
    groups.get(tile).push({row,col,index:p.index});
  }
  for(const points of groups.values()){
    const rows=points.map(p=>p.row),cols=points.map(p=>p.col);
    const query=dataset+".json?z["+Math.min(...rows)+":1:"+Math.max(...rows)+"]["+Math.min(...cols)+":1:"+Math.max(...cols)+"]";
    const table=await read(query);
    if(table?.columnNames?.join(",")!=="latitude,longitude,z"||!Array.isArray(table.rows))throw Error("Unexpected NOAA response.");
    const observed=new Map();
    for(const [lat,lon,z] of table.rows){
      if(Number.isFinite(lat)&&Number.isFinite(lon)&&Number.isFinite(z)&&z>=-12000&&z<=9000)
        observed.set(pixel(lat,lon).join("/"),Math.round(z));
    }
    for(const p of points)values[p.index]=observed.get(p.row+"/"+p.col)??null;
    queries.push(query);
  }
  return {nodeId:node.id,lat:node.lat,lon:node.lon,observedAt:new Date().toISOString(),dataset,queries,values,summary:relief(node,values)};
}
