function clean(value, max) {
  if (typeof value !== "string" || !value.trim() || value.trim().length > max)
    throw Error("Enter between 1 and " + max + " characters.");
  return value.trim();
}
const accidentals = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 };
export function melody(text) {
  const tokens = clean(text, 1600).split(/\s+/);
  if (tokens.length > 160) throw Error("Use up to 160 score events.");
  return tokens.map((token) => {
    const event =
      /^(R|[A-G][#b]?[1-7]|\[[A-G#b1-7,]+\])(?::(0\.25|0\.5|1|1\.5|2|3|4))?$/.exec(
        token,
      );
    if (!event) throw Error("Check the score at " + token + ".");
    const names =
      event[1] === "R" ? [] : event[1].replace(/^\[|\]$/g, "").split(",");
    if (names.length > 8) throw Error("Use up to eight notes in a chord.");
    const notes = names.map((name) => {
      const match = /^([A-G])([#b]?)([1-7])$/.exec(name);
      if (!match) throw Error("Unknown note " + name + ".");
      const [, letter, acc, oct] = match;
      const midi =
        12 * (Number(oct) + 1) +
        accidentals[letter] +
        (acc === "#" ? 1 : acc === "b" ? -1 : 0);
      const step = "CDEFGAB".indexOf(letter) + (Number(oct) - 4) * 7;
      return { name, midi, step, acc };
    });
    return { notes, beats: Number(event[2] || 1) };
  });
}
