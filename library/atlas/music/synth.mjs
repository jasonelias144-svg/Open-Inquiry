import { beats, noteEvents } from "./score.mjs";
const tau=2*Math.PI;
const touchLevel={gentle:0.19,even:0.30,bright:0.40};

// A deterministic score renderer is shared by the room, exported WAVs and resident clients.
function addNote(buffer,rate,sound,touch,note) {
  const start=Math.round(note.start*rate), frequency=440*2**((note.midi-69)/12);
  const hit=["shaker","frame drum","hand drum"].includes(sound);
  const seconds=hit ? Math.min(note.duration, sound==="shaker"?.15:.70) : note.duration*.96;
  const end=Math.min(buffer.length,start+Math.ceil(seconds*rate));
  const attack=hit?.004:({"flute":.045,"singing voice":.07,"bowed string":.06}[sound]||.009);
  const level=touchLevel[touch]*note.gain;
  let random=1+note.midi*101+start, prevNoise=0;
  for(let i=start;i<end;i++){
    const t=(i-start)/rate, envelope=Math.min(1,t/attack,(seconds-t)/Math.min(.09,seconds/4));
    const phase=tau*frequency*t;
    let sample;
    if(hit){
      random=(Math.imul(1664525,random)+1013904223)>>>0;
      const noise=random/2147483648-1, high=(noise-prevNoise)/2;prevNoise=noise;
      if(sound==="shaker") sample=high*Math.exp(-t*23);
      else {
        const base=(sound==="frame drum"?79:155)*2**((note.midi-60)/36);
        const p=tau*base*(t+.022*(1-Math.exp(-t*36)));
        sample=(Math.sin(p)+.33*Math.sin(p*1.53)+.17*noise*Math.exp(-t*45))*Math.exp(-t*(sound==="frame drum"?5:9));
      }
    } else if(sound==="singing voice" || sound==="bowed string"){
      const p=phase+.003*frequency*Math.min(1,t/.18)*Math.sin(tau*5.3*t);
      if(sound==="singing voice"){
        // Voiced open vowel with fixed formants and a gentle vibrato.
        sample=.36*Math.sin(p);
        for(let k=2;k<=12 && k*frequency<rate*.45;k++){
          const hz=k*frequency;
          const formant=Math.exp(-((hz-800)**2)/60000)+.72*Math.exp(-((hz-1200)**2)/90000);
          sample+=.58*formant*Math.sin(k*p)/Math.sqrt(k);
        }
      } else sample=.65*Math.sin(p)+.27*Math.sin(2*p)+.20*Math.sin(3*p)+.11*Math.sin(5*p);
    } else if(sound==="flute") sample=.85*Math.sin(phase)+.11*Math.sin(phase*2)+.045*Math.sin(phase*3);
    else if(sound==="pluck") sample=(Math.sin(phase)+.33*Math.sin(2*phase)+.22*Math.sin(3*phase))*Math.exp(-t*6);
    else sample=.72*Math.sin(phase)*Math.exp(-t*1.7)+.3*Math.sin(2*phase)*Math.exp(-t*4)+.18*Math.sin(3*phase)*Math.exp(-t*6);
    buffer[i]+=level*sample*envelope;
  }
}
export function render(voices,bpm,rate=24000) {
  const buffer=new Float32Array(Math.round(beats*60/bpm*rate));
  for(const voice of voices) for(const n of noteEvents(voice,bpm)) addNote(buffer,rate,voice.instrument,voice.touch,n);
  for(let i=0;i<buffer.length;i++) buffer[i]=Math.tanh(buffer[i]);
  return buffer;
}
export function wav(samples,rate) {
  const data=new Uint8Array(44+2*samples.length), view=new DataView(data.buffer);
  function word(i,s){for(let j=0;j<s.length;j++)data[i+j]=s.charCodeAt(j);}
  word(0,"RIFF");view.setUint32(4,data.length-8,true);word(8,"WAVE");word(12,"fmt ");
  view.setUint32(16,16,true);view.setUint16(20,1,true);view.setUint16(22,1,true);
  view.setUint32(24,rate,true);view.setUint32(28,rate*2,true);view.setUint16(32,2,true);
  view.setUint16(34,16,true);word(36,"data");view.setUint32(40,data.length-44,true);
  samples.forEach((v,i)=>view.setInt16(44+2*i,Math.round(Math.max(-1,Math.min(1,v))*32767),true));
  return data;
}
