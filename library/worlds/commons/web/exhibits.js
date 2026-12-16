import * as T from "three";
const palette = new Map(),
  geometry = new Map();
function made(shape, color, scale, pos, g) {
  if (!palette.has(color))
    palette.set(
      color,
      new T.MeshStandardMaterial({ color, flatShading: true, roughness: 0.8 }),
    );
  if (!geometry.has(shape))
    geometry.set(
      shape,
      shape === "box"
        ? new T.BoxGeometry(1, 1, 1)
        : shape === "tree"
          ? new T.ConeGeometry(0.5, 1, 6)
          : new T.IcosahedronGeometry(0.5, 1),
    );
  const m = new T.Mesh(geometry.get(shape), palette.get(color));
  m.position.set(...pos);
  m.scale.set(...scale);
  g.add(m);
  return m;
}
// Each workbench is a small three-dimensional display of the room referee's latest state.
export function exhibit(n) {
  const g = new T.Group(),
    e = n.exhibit;
  g.position.set(0, 0.48, 3.72);
  if (n.kind === "hub") return g;
  made("box", 0x815e47, [3.5, 0.23, 1.65], [0, 0, 0], g);
  if (n.kind === "shadow") {
    made("box", 0xf0dbae, [3.2, 2.16, 0.12], [0, 1.13, 0], g);
    const points = e.plate,
      xx = points.map((p) => p[0]),
      yy = points.map((p) => p[1]);
    const dx = Math.min(...xx),
      dy = Math.min(...yy);
    for (const [x, y] of points)
      made(
        "box",
        0x48565a,
        [0.16, 0.16, 0.04],
        [
          (x - dx - (Math.max(...xx) - dx) / 2) * 0.22,
          0.27 + (y - dy) * 0.22,
          0.09,
        ],
        g,
      );
  } else if (n.kind === "garden") {
    for (const b of e.beds) {
      const x = (((b.bed - 1) % 3) - 1) * 0.95,
        z = b.bed > 3 ? 0.38 : -0.37;
      made("box", 0x785c48, [0.85, 0.12, 0.62], [x, 0.13, z], g);
      for (let i = 0; i < Math.min(5, b.nearby_roots); i++)
        made(
          "tree",
          i % 2 ? 0x65b9a2 : 0xe8b46d,
          [0.28, 0.3 + b.water * 0.7, 0.27],
          [x + Math.cos(i * 2) * 0.22, 0.38, z + Math.sin(i * 2) * 0.19],
          g,
        );
    }
  } else if (n.kind === "charge") {
    for (let i = 0; i <= 14; i++)
      made(
        "box",
        i % 2 ? 0x657b85 : 0xd8ae7f,
        [0.17, 0.065, 0.5],
        [(i - 7) * 0.2, 0.18, 0],
        g,
      );
    for (const [i, c] of [
      [e.beads.a, 0xd4846a],
      [e.beads.b, 0x75b8b3],
    ])
      made("ball", c, [0.28, 0.31, 0.28], [(i - 7) * 0.2, 0.41, 0], g);
  } else if (n.kind === "foley") {
    e.cuts["booth-a"].forEach((_, i) =>
      made("ball", 0xf1c179, [0.3, 0.28, 0.3], [i * 0.5 - 0.6, 0.3, -0.3], g),
    );
    e.cuts["booth-b"].forEach((_, i) =>
      made("ball", 0x94c8c0, [0.3, 0.28, 0.3], [i * 0.5 - 0.6, 0.3, 0.3], g),
    );
  } else if (n.kind === "poetry") {
    for (let i = 0; i < 1 + Math.min(5, e.poems); i++)
      made(
        "box",
        i % 2 ? 0xaba98d : 0xf2dfa9,
        [1.5, 0.09, 0.9],
        [0, 0.18 + i * 0.085, 0],
        g,
      );
  } else if (n.kind === "post") {
    made("box", 0xf2deaf, [1.9, 0.1, 0.85], [0, 0.2, 0], g);
    made("ball", 0xc06048, [0.24, 0.12, 0.24], [0.34, 0.3, 0], g);
  }
  return g;
}
