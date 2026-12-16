// Sound and text are independent actuators. Only this whitelist reaches neighbours.
export const waves=["sine","triangle","square","sawtooth"];
export const earshot=18;
export const presenceMs=120000;
export function readOutput(value){
  if(!value||typeof value!=="object"||Array.isArray(value)||Object.keys(value).length===0||
     Object.keys(value).some(k=>!["tone","text"].includes(k)))throw Error("Give a tone, text, or both.");
  const out={};
  if("text" in value){
    const t=value.text;
    if(t!==null&&(typeof t!=="string"||[...t].length>240||/[\u0000-\u0009\u000b-\u001f\u007f]/u.test(t)))throw Error("Use up to 240 characters of plain text.");
    out.text=t===""?null:t;
  }
  if("tone" in value){
    const t=value.tone;
    if(t!==null&&(!t||!waves.includes(t.wave)||!Number.isInteger(t.hz)||t.hz<40||t.hz>2400||
      !Number.isInteger(t.level)||t.level<1||t.level>100||!Number.isInteger(t.seconds)||t.seconds<0||t.seconds>60))throw Error("Choose a waveform, 40–2400 Hz, level 1–100 and duration 0–60 seconds (0 holds).");
    out.tone=t===null?null:{wave:t.wave,hz:t.hz,level:t.level,seconds:t.seconds};
  }
  return out;
}
export function applyOutput(row,cmd,now,update){
  if(cmd.op==="away"){row.output={};return;}
  if(!update)return;
  row.output={...row.output};
  if("text" in update)row.output.text=update.text;
  if("tone" in update)row.output.tone=update.tone&&{...update.tone,at:now};
}
export function soundAt(row,now,distance){
  const voices=[];
  if(distance>earshot)return voices;
  const until=row.until??row.seen+presenceMs;
  const gain=1/(1+distance*.15),tone=row.output?.tone;
  if(tone){
    const end=Math.min(until,tone.seconds?tone.at+tone.seconds*1000:Infinity);
    if(tone.at<=now&&now<end)voices.push({wave:tone.wave,hz:tone.hz,at:tone.at,end,gain:gain*.14*tone.level/100});
  }
  if(row.signal?.kind==="chime"){
    const at=row.signal.at,end=Math.min(until,at+650);
    if(at<=now&&now<end)voices.push({wave:"sine",hz:659.25,at,end,gain:gain*.12,chime:true});
  }
  return voices;
}
// Render the same signal for a browser speaker and a headless PCM receiver.
export function sample(voices,time){
  let value=0;
  for(const v of voices){
    if(time<v.at||time>=v.end)continue;
    const elapsed=(time-v.at)/1000;
    const p=(elapsed*v.hz)%1;
    const wave=v.wave==="sine"?Math.sin(p*2*Math.PI):v.wave==="triangle"?1-4*Math.abs(p-.5):v.wave==="square"?(p<.5?1:-1):2*p-1;
    const envelope=Math.min(1,elapsed*125,(v.end-time)/8)*(v.chime?Math.exp(-11*elapsed):1);
    value+=wave*envelope*v.gain;
  }
  return Math.max(-1,Math.min(1,value));
}
export function wav(voices,now){
  const rate=16000,bytes=new Uint8Array(44+rate*2),d=new DataView(bytes.buffer);
  function tag(at,s){for(let n=0;n<s.length;n++)bytes[at+n]=s.charCodeAt(n);}
  tag(0,"RIFF");d.setUint32(4,bytes.length-8,true);tag(8,"WAVE");tag(12,"fmt ");
  d.setUint32(16,16,true);d.setUint16(20,1,true);d.setUint16(22,1,true);d.setUint32(24,rate,true);
  d.setUint32(28,rate*2,true);d.setUint16(32,2,true);d.setUint16(34,16,true);tag(36,"data");d.setUint32(40,rate*2,true);
  for(let i=0;i<rate;i++)d.setInt16(44+i*2,Math.round(32767*sample(voices,now+i*1000/rate)),true);
  return bytes;
}
