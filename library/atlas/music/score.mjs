import { melody } from "./notes.mjs";

export const rooms = { circle: { name: "Drum circle", bpm: 104 }, ensemble: { name: "Ensemble studio", bpm: 96 } };
export const sounds = ["frame drum", "hand drum", "shaker", "piano", "flute", "pluck", "bowed string", "singing voice"];
export const touches = ["gentle", "even", "bright"];
export const beats = 8;
export const loopMs = room => beats * 60000 / rooms[room].bpm;
export const nextBarPair = (room, now) => (Math.floor((now + 1800) / loopMs(room)) + 1) * loopMs(room);

export function part(input) {
  if (!sounds.includes(input?.instrument) || !touches.includes(input.touch)) throw Error("Choose an instrument and a touch.");
  if (typeof input.score !== "string" || input.score.length > 320) throw Error("Use a short two-bar phrase.");
  const score = input.score.trim().replace(/\s+/g, " ");
  const events = melody(score);
  if (events.reduce((sum, e) => sum + e.beats, 0) > beats) throw Error("There are eight beats in this score. Shorter phrases end in a rest.");
  if (events.some(e => e.notes.length > 4)) throw Error("Use up to four notes at a time.");
  return {instrument:input.instrument, touch:input.touch, score};
}
export function sounding(state, time) {
  return state.voices.map(v => {
    const selected = time >= v.changeAt ? v.next : v.before;
    return selected && { player:v.player, name:v.name, ...selected };
  }).filter(Boolean);
}
export function noteEvents(phrase, bpm) {
  let beat = 0;
  const out = [];
  for (const event of melody(phrase.score)) {
    for (const {midi} of event.notes) out.push({midi, start:beat*60/bpm, duration:event.beats*60/bpm, gain:1/Math.sqrt(event.notes.length)});
    beat += event.beats;
  }
  return out;
}
