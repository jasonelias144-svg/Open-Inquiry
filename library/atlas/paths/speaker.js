import {sample} from "./output.mjs";
// A short queue follows the same timestamped PCM function as the headless receiver.
export function speaker(){
  let ctx,timer,next=0,voices=[],offset=0,epoch=0;
  function stop(){
    epoch++;clearInterval(timer);timer=null;
    if(ctx){ctx.close().catch(()=>{});ctx=null;}
  }
  function pump(){
    if(!ctx||ctx.state!=="running")return;
    next=Math.max(next,ctx.currentTime+.01);
    while(next<ctx.currentTime+.13){
      const n=Math.ceil(ctx.sampleRate*.06),buf=ctx.createBuffer(1,n,ctx.sampleRate),out=buf.getChannelData(0);
      const start=Date.now()+offset+(next-ctx.currentTime)*1000;
      if(voices.length)for(let i=0;i<n;i++)out[i]=sample(voices,start+i*1000/ctx.sampleRate);
      const node=ctx.createBufferSource();node.buffer=buf;node.connect(ctx.destination);node.onended=()=>node.disconnect();node.start(next);next+=buf.duration;
    }
  }
  return {set(list,serverOffset){voices=list;offset=serverOffset;},stop,async start(){
    stop();const mark=epoch;const audio=ctx=new AudioContext();
    try{await audio.resume();}catch(e){if(epoch===mark)stop();throw e;}
    if(epoch!==mark)return;
    next=audio.currentTime+.015;pump();timer=setInterval(pump,45);
  }};
}
