const rad=Math.PI/180;
const dot=(u,v)=>u.reduce((a,x,i)=>a+x*v[i],0);
export function vector(p){
  const phi=p.lat*rad,lambda=p.lon*rad;
  return [Math.cos(phi)*Math.cos(lambda),Math.cos(phi)*Math.sin(lambda),Math.sin(phi)];
}
// The three tangent planes adjacent to an icosahedral triangle intersect at one
// corner of the surrounding dodecahedron. Each plane has equation n · x = 1.
export function shell(nodes){
  const vertices=[],edges=[],owners=new Map();
  for(let i=0;i<nodes.length;i++)for(let j=i+1;j<nodes.length;j++){
    if(!nodes[i].neighbors.includes(nodes[j].id))continue;
    for(let k=j+1;k<nodes.length;k++){
      if(!nodes[i].neighbors.includes(nodes[k].id)||!nodes[j].neighbors.includes(nodes[k].id))continue;
      const ids=[i,j,k],ns=ids.map(m=>vector(nodes[m]));
      const sum=ns[0].map((v,a)=>v+ns[1][a]+ns[2][a]),factor=dot(ns[0],sum);
      const vertex=vertices.length;
      vertices.push({xyz:sum.map(v=>v/factor),faces:ids.map(m=>nodes[m].id)});
      for(const pair of [[i,j],[j,k],[i,k]]){
        const key=pair.join("/");if(owners.has(key))edges.push([owners.get(key),vertex]);else owners.set(key,vertex);
      }
    }
  }
  return {vertices,edges};
}
export function projectedEdge(start,end){
  // Interpolating the straight shell edge and projecting every ray to the sphere
  // gives the spherical face boundary. The two endpoints have equal radius.
  return Array.from({length:33},(_,i)=>{
    const t=i/32,[x,y,z]=start.map((v,j)=>(1-t)*v+t*end[j]);
    return [Math.atan2(y,x)/rad,Math.atan2(z,Math.hypot(x,y))/rad];
  });
}
