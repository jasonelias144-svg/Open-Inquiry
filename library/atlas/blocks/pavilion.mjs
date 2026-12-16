// x,z locate a fixture on the floor. The central cross and the outside doors stay clear.
const zones = {
  hall: [2, 2],
  courtyard: [14, 2],
  garden: [2, 14],
  porch: [14, 14],
};
export const forms = {
  table: [
    [0, 1, 0],
    [0, 2, 0],
    [1, 2, 0],
    [1, 1, 0],
  ],
  bench: [
    [0, 1, 0],
    [1, 1, 0],
    [0, 2, 1],
    [1, 2, 1],
  ],
  planter: [
    [0, 1, 0],
    [1, 1, 0],
    [0, 2, 0, "leaf"],
  ],
  lantern: [
    [0, 1, 0],
    [0, 2, 0],
    [0, 3, 0, "lamp"],
  ],
  screen: [
    [0, 1, 0],
    [0, 2, 0],
    [1, 2, 0],
    [0, 3, 0],
    [1, 3, 0],
  ],
  stage: [
    [0, 1, 0],
    [1, 1, 0],
    [0, 1, 1],
    [1, 1, 1],
  ],
  shelf: [
    [0, 1, 0],
    [1, 1, 0],
    [0, 2, 0],
    [0, 3, 0],
    [1, 3, 0],
  ],
};
export function fixtures(stations) {
  const counts = {};
  return stations.map((s) => {
    const i = counts[s.place] ?? 0;
    counts[s.place] = i + 1;
    const [left, top] = zones[s.place];
    // Up to 30 people may build in the same zone. Stacked galleries use an upper floor.
    const x = left + 3 * (i % 3),
      z = top + 3 * (Math.floor(i / 3) % 3),
      y = 4 * Math.floor(i / 9);
    return {
      ...s,
      at: [x, y + 1, z],
      blocks: forms[s.fixture].map(([dx, dy, dz, m]) => [
        x + dx,
        y + dy,
        z + dz,
        m || s.material,
      ]),
    };
  });
}
export function buildPavilion(set, stations) {
  for (let z = 0; z < 24; z++)
    for (let x = 0; x < 24; x++) {
      const walk = x === 11 || x === 12 || z === 11 || z === 12;
      const mat = walk
        ? "sand"
        : z < 11
          ? x < 11
            ? "wood"
            : "clay"
          : x < 11
            ? "turf"
            : "wood";
      set(x, 0, z, mat);
      // The posts and open sides leave all four areas accessible.
      if ((x === 0 || x === 23) && (z === 0 || z === 23))
        for (let y = 1; y < 5; y++) set(x, y, z, "stone");
    }
  for (const f of fixtures(stations)) {
    const [x, y, z] = f.at;
    if (y > 1)
      for (let dx = 0; dx <= 1; dx++)
        for (let dz = 0; dz <= 1; dz++) set(x + dx, y - 1, z + dz, "wood");
    for (const [x, y, z, m] of f.blocks) set(x, y, z, m);
  }
}
