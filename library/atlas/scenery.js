// Original procedural models for Wayfarer Commons, dedicated to the public domain (CC0).
// Geometry is batched by finish so a distant district costs only a few draw calls.
const C = {
  stone: 0xb3a58f,
  step: 0x897d70,
  cream: 0xf0d8a5,
  ivory: 0xe9dfc0,
  brass: 0xc6a16a,
  copper: 0xba7659,
  darkCopper: 0x774d43,
  timber: 0x664d43,
  charcoal: 0x373e49,
  slate: 0x4a666e,
  roof: 0x496e71,
  green: 0x699885,
  tide: 0x79aaa4,
  turquoise: 0xa7c3ae,
  glass: 0x83b8ad,
  warm: 0xffcb75,
  red: 0xb8574b,
  wine: 0x843e3e,
  blue: 0x718e9b,
  dark: 0x354953,
  leaf: 0x779a66,
};
const CACHE = new WeakMap();

function studio(T) {
  const surfaces = new Map();
  const up = new T.Vector3(0, 1, 0);
  function put(geometry, color, xyz, rotation = null, light = false) {
    const original = geometry;
    if (geometry.index) geometry = geometry.toNonIndexed();
    const transform = new T.Matrix4().compose(
      new T.Vector3(...xyz),
      rotation || new T.Quaternion(),
      new T.Vector3(1, 1, 1),
    );
    geometry.applyMatrix4(transform);
    const tag = color + "/" + light;
    if (!surfaces.has(tag)) surfaces.set(tag, { color, light, vertices: [] });
    const points = geometry.getAttribute("position").array;
    const dest = surfaces.get(tag).vertices;
    for (let i = 0; i < points.length; i++) dest.push(points[i]);
    geometry.dispose();
    if (original !== geometry) original.dispose();
  }
  function turn(rx = 0, ry = 0, rz = 0) {
    return new T.Quaternion().setFromEuler(new T.Euler(rx, ry, rz));
  }
  function box(x, y, z, w, h, d, c, rx = 0, ry = 0, rz = 0, light = false) {
    put(new T.BoxGeometry(w, h, d), c, [x, y, z], turn(rx, ry, rz), light);
  }
  function drum(x, y, z, rb, rt, h, c, sides = 12, light = false) {
    put(new T.CylinderGeometry(rt, rb, h, sides), c, [x, y, z], null, light);
  }
  function rod(a, b, r, c, n = 8, rt = r) {
    const start = new T.Vector3(...a),
      end = new T.Vector3(...b);
    const direction = end.clone().sub(start);
    const middle = start.add(end).multiplyScalar(0.5);
    put(
      new T.CylinderGeometry(rt, r, direction.length(), n),
      c,
      middle.toArray(),
      new T.Quaternion().setFromUnitVectors(up, direction.normalize()),
    );
  }
  function face(points, c) {
    const g = new T.BufferGeometry();
    const vertices = [];
    for (let i = 1; i < points.length - 1; i++)
      vertices.push(...points[0], ...points[i], ...points[i + 1]);
    g.setAttribute("position", new T.Float32BufferAttribute(vertices, 3));
    put(g, c, [0, 0, 0]);
  }
  function hip(y, w, d, cap, rise, c, x = 0, z = 0) {
    // A square tapered roof, with its flat cap left available for another tier.
    const lo = [
      [-w, -d],
      [w, -d],
      [w, d],
      [-w, d],
    ].map(([a, b]) => [x + a, y, z + b]);
    const hi = [
      [-cap, -cap],
      [cap, -cap],
      [cap, cap],
      [-cap, cap],
    ].map(([a, b]) => [x + a, y + rise, z + b]);
    for (let i = 0; i < 4; i++)
      face([lo[i], lo[(i + 1) % 4], hi[(i + 1) % 4], hi[i]], c);
    face(hi, c);
    box(x, y - 0.06, z, 2 * w, 0.12, 2 * d, c);
  }
  function window(x, y, z, w, h, onSide = false, glow = true) {
    const depth = 0.08;
    if (onSide) {
      box(x, y, z, depth, h + 0.18, w + 0.18, C.timber);
      box(
        x + Math.sign(x) * 0.045,
        y,
        z,
        depth,
        h,
        w,
        glow ? C.warm : C.glass,
        0,
        0,
        0,
        glow,
      );
      box(x + Math.sign(x) * 0.09, y, z, depth, h, 0.06, C.timber);
    } else {
      box(x, y, z, w + 0.18, h + 0.18, depth, C.timber);
      box(x, y, z + 0.045, w, h, depth, glow ? C.warm : C.glass, 0, 0, 0, glow);
      box(x, y, z + 0.09, 0.06, h, depth, C.timber);
    }
  }
  function steps(z, width = 2) {
    for (let i = 0; i < 3; i++)
      box(
        0,
        0.06 + i * 0.055,
        z - i * 0.21,
        width,
        0.12 + i * 0.11,
        0.34,
        C.stone,
      );
  }
  function finish() {
    const root = new T.Group();
    for (const { color, light, vertices } of surfaces.values()) {
      const g = new T.BufferGeometry();
      g.setAttribute("position", new T.Float32BufferAttribute(vertices, 3));
      g.computeVertexNormals();
      g.computeBoundingSphere();
      const m = new T.MeshStandardMaterial({
        color,
        roughness: 0.84,
        side: T.DoubleSide,
        emissive: light ? color : 0x000000,
        emissiveIntensity: light ? 0.4 : 0,
      });
      const mesh = new T.Mesh(g, m);
      mesh.castShadow = true;
      mesh.receiveShadow = true;
      root.add(mesh);
    }
    return root;
  }
  return { box, drum, rod, face, hip, window, steps, finish };
}

function beacon(s) {
  const { drum, rod, box } = s;
  for (const [y, a, b, h, c] of [
    [0.13, 2.35, 2.35, 0.26, C.step],
    [0.34, 1.95, 2.1, 0.22, C.stone],
    [1.68, 1.14, 0.89, 2.55, C.cream],
    [3.55, 0.9, 0.73, 1.25, C.red],
    [4.74, 0.74, 0.61, 1.2, C.ivory],
    [5.52, 1.13, 1.19, 0.22, C.slate],
    [5.68, 1.17, 1.08, 0.13, C.brass],
    [6.18, 0.52, 0.51, 0.88, C.warm],
    [6.79, 1.19, 0.1, 0.63, C.roof],
    [7.2, 0.12, 0.035, 0.5, C.brass],
  ])
    drum(0, y, 0, a, b, h, c, 12, c === C.warm);
  for (let i = 0; i < 8; i++) {
    const a = (Math.PI * i) / 4,
      x = Math.sin(a) * 0.86,
      z = Math.cos(a) * 0.86;
    rod([x, 5.63, z], [x, 6.52, z], 0.058, C.charcoal);
  }
  for (let i = 0; i < 3; i++)
    box(0, 1.5 + i * 1.05, 0.97 - i * 0.11, 0.22, 0.38, 0.08, C.dark);
  box(0, 0.68, 1.08, 0.58, 0.8, 0.06, C.timber);
  rod([0, 7.3, 0], [0, 7.8, 0], 0.04, C.brass);
  s.face(
    [
      [0, 7.76, 0],
      [0.82, 7.57, 0.04],
      [0, 7.4, 0],
    ],
    C.red,
  );
}

function post(s) {
  const { box, rod, face, window, steps } = s;
  box(0, 0.19, 0, 5.15, 0.38, 3.4, C.stone);
  box(0, 1.47, 0, 4.6, 2.18, 3.05, C.ivory);
  for (const x of [-1.65, 1.65]) window(x, 1.51, 1.55, 0.74, 0.87);
  box(0, 1.04, 1.54, 1.14, 1.38, 0.08, C.dark);
  box(0, 1.25, 1.61, 0.74, 0.11, 0.04, C.brass);
  // Interlocking wings of a giant folded envelope.
  face(
    [
      [-2.66, 2.48, 1.84],
      [0.07, 3.62, 0.24],
      [2.66, 2.48, 1.84],
      [0, 2.08, 2.06],
    ],
    C.cream,
  );
  face(
    [
      [-2.66, 2.48, 1.84],
      [-2.55, 2.54, -1.68],
      [0.15, 4.43, -0.94],
      [0.07, 3.62, 0.24],
    ],
    C.turquoise,
  );
  face(
    [
      [0.07, 3.62, 0.24],
      [0.15, 4.43, -0.94],
      [2.6, 2.54, -1.68],
      [2.66, 2.48, 1.84],
    ],
    C.green,
  );
  rod([-0.05, 2.14, 2.04], [-2.58, 2.48, 1.88], 0.045, C.copper);
  rod([-0.05, 2.14, 2.04], [2.58, 2.48, 1.88], 0.045, C.copper);
  steps(2.27);
  // A brass pigeon of folded paper perched at the ridge.
  face(
    [
      [-0.15, 4.4, -0.85],
      [0.25, 4.62, -0.8],
      [0.74, 5.17, -1.22],
      [0.52, 4.52, -0.55],
    ],
    C.brass,
  );
  face(
    [
      [0.25, 4.62, -0.8],
      [-0.76, 5.11, -0.51],
      [-0.4, 4.54, -0.68],
    ],
    C.cream,
  );
}

function foley(s) {
  const { box, drum, rod, window, steps } = s;
  box(0, 0.18, 0, 5.15, 0.36, 3.48, C.stone);
  box(0, 1.69, -0.13, 4.73, 2.73, 3.05, C.wine);
  box(0, 3.04, -0.14, 4.88, 0.21, 3.22, C.dark);
  box(0, 3.23, -0.12, 3.99, 0.22, 2.77, C.red);
  for (const x of [-1.82, 1.82]) {
    box(x, 1.8, 1.46, 0.34, 2.91, 0.37, C.copper);
    window(x, 1.66, 1.71, 0.27, 0.94, true);
  }
  for (const x of [-0.44, 0.44]) window(x, 1.08, 1.45, 0.62, 1.31);
  for (const x of [-2.37, 2.37])
    for (const z of [-0.86, 0.33]) window(x, 1.65, z, 0.62, 0.72, true, false);
  box(0, 2.48, 1.71, 3.7, 0.39, 1.24, C.cream);
  box(0, 2.36, 2.32, 3.9, 0.13, 0.12, C.brass);
  for (let i = -4; i <= 4; i++)
    drum(i * 0.36, 2.25, 2.34, 0.045, 0.045, 0.07, C.warm, 8, true);
  for (const x of [-0.78, 0.78]) {
    rod([x, 3.93, -0.14], [x, 3.93, 0.1], 0.69, C.charcoal, 16);
    for (let i = 0; i < 5; i++) {
      const a = (i * 2 * Math.PI) / 5;
      rod(
        [x + 0.4 * Math.cos(a), 3.93 + 0.4 * Math.sin(a), 0.11],
        [x + 0.4 * Math.cos(a), 3.93 + 0.4 * Math.sin(a), 0.16],
        0.127,
        C.cream,
        10,
      );
    }
    rod([x, 3.93, 0.11], [x, 3.93, 0.18], 0.09, C.copper);
  }
  steps(2.42);
}

function crossings(s) {
  const { box, rod, drum } = s;
  box(0, 0.18, 0, 4.85, 0.36, 4.6, C.slate);
  for (let i = -2; i <= 2; i++) {
    box(i * 0.92, 0.4, 0, 0.055, 0.08, 4.05, C.brass);
    box(0, 0.4, i * 0.92, 4.05, 0.08, 0.055, C.brass);
    for (let j = -2; j <= 2; j++)
      drum(i * 0.92, 0.47, j * 0.92, 0.1, 0.1, 0.08, C.ivory, 8);
  }
  // A high arched crossing and a lower transverse one, like a folded route diagram.
  for (const [height, horizontal, c] of [
    [2.55, true, C.copper],
    [1.38, false, C.green],
  ]) {
    for (const edge of [-0.23, 0.23]) {
      let previous;
      for (let i = 0; i <= 12; i++) {
        const a = (Math.PI * i) / 12;
        const pos = 2.1 * Math.cos(a);
        const p = horizontal
          ? [pos, 0.46 + height * Math.sin(a), edge]
          : [edge, 0.46 + height * Math.sin(a), pos];
        if (previous) rod(previous, p, 0.095, c);
        if (i % 3 === 0) rod([p[0], 0.42, p[2]], p, 0.035, C.brass);
        previous = p;
      }
    }
  }
  for (const [x, z] of [
    [-1.84, 1.84],
    [1.84, -1.84],
  ]) {
    drum(x, 1.5, z, 0.08, 0.08, 2.12, C.copper, 8);
    box(x + 0.19, 2.4, z, 0.5, 0.26, 0.055, C.red);
  }
}

function poetry(s) {
  const { box, drum, rod, hip, face, steps } = s;
  box(0, 0.19, 0, 4.5, 0.38, 3.8, C.stone);
  for (const x of [-1.72, 1.72])
    for (const z of [-1.44, 1.44]) {
      box(x, 1.48, z, 0.24, 2.27, 0.24, C.wine);
      box(x, 2.49, z, 0.56, 0.21, 0.56, C.copper);
    }
  box(0, 1.08, -1.45, 3.17, 1.52, 0.15, C.cream);
  hip(2.74, 2.48, 1.97, 0.96, 0.77, C.roof);
  box(0, 3.64, 0, 1.73, 0.4, 1.62, C.red);
  hip(3.93, 1.63, 1.54, 0.13, 1.06, C.green);
  drum(0, 5.12, 0, 0.13, 0.05, 0.24, C.copper);
  for (const x of [-1.36, 1.36]) {
    rod([x, 2.65, 1.46], [x, 2.28, 1.46], 0.022, C.timber);
    drum(x, 2.02, 1.46, 0.18, 0.22, 0.36, C.warm, 8, true);
  }
  box(0, 0.67, 0.26, 1.78, 0.19, 0.83, C.timber);
  face(
    [
      [-0.6, 0.9, 0.45],
      [-0.14, 1.04, 0.55],
      [0, 0.94, -0.04],
      [-0.56, 0.84, -0.12],
    ],
    C.ivory,
  );
  face(
    [
      [-0.14, 1.04, 0.55],
      [0.59, 0.89, 0.4],
      [0.54, 0.82, -0.12],
      [0, 0.94, -0.04],
    ],
    C.cream,
  );
  steps(2.31);
}

function shadow(s) {
  const { box, drum, rod } = s;
  box(0, 0.17, 0, 4.96, 0.34, 3.64, C.step);
  box(-0.29, 1.41, -0.19, 3.77, 2.31, 2.81, C.copper);
  box(-0.29, 2.61, -0.19, 4.09, 0.2, 3.05, C.darkCopper);
  for (let i = 0; i < 3; i++) s.window(-1.52 + i * 1.18, 1.51, 1.25, 0.6, 1);
  for (const [x, z, h, r] of [
    [1.8, -0.8, 4.8, 0.36],
    [1.37, 0.91, 3.62, 0.24],
  ]) {
    drum(x, h / 2, z, r * 1.28, r, h, C.darkCopper, 10);
    for (const y of [0.74, h - 0.27, h + 0.03])
      drum(x, y, z, r * 1.2, r * 1.2, 0.13, C.brass, 10);
    drum(x, h + 0.11, z, r * 0.82, r * 0.82, 0.03, C.charcoal, 10);
  }
  // Skeletal inverted casting lantern with diagonal braces.
  for (const x of [-1.35, 0.05])
    for (const z of [-0.96, 0.44]) {
      rod([x, 2.74, z], [x, 4.24, z], 0.065, C.charcoal);
      rod([x, 4.24, z], [-0.65, 4.68, -0.26], 0.06, C.copper);
    }
  for (const z of [-0.96, 0.44]) {
    rod([-1.35, 4.24, z], [0.05, 4.24, z], 0.065, C.charcoal);
    rod([-1.35, 2.74, z], [0.05, 4.24, z], 0.055, C.brass);
  }
  for (const x of [-1.35, 0.05])
    rod([x, 4.24, -0.96], [x, 4.24, 0.44], 0.065, C.charcoal);
  drum(-0.65, 3.33, -0.26, 0.27, 0.18, 0.73, C.warm, 8, true);
}

function garden(s) {
  const { box, rod, drum, face } = s;
  box(0, 0.2, 0, 5.12, 0.4, 3.78, C.stone);
  const w = 2.32,
    h = 2.52,
    r = 1.67;
  // A conservatory with a transparent-looking open frame; a few facets catch the sky.
  for (let k = 0; k < 4; k++) {
    const x = -w + (2 * w * k) / 3;
    const truss = [
      [x, 0.45, -r],
      [x, h, -r],
      [x, h + 0.95, -0.89],
      [x, h + 1.28, 0],
      [x, h + 0.95, 0.89],
      [x, h, r],
      [x, 0.45, r],
    ];
    for (let i = 1; i < truss.length; i++)
      rod(truss[i - 1], truss[i], 0.06, C.roof);
    if (k < 3 && k !== 1) {
      const b = x + (2 * w) / 3;
      face(
        [
          [x, h, -r],
          [b, h, -r],
          [b, h + 0.95, -0.89],
          [x, h + 0.95, -0.89],
        ],
        C.glass,
      );
    }
  }
  for (const [y, z] of [
    [h, -r],
    [h, r],
    [h + 1.28, 0],
    [h + 0.95, -0.89],
    [h + 0.95, 0.89],
  ])
    rod([-w, y, z], [w, y, z], 0.052, C.copper);
  function branch(a, angle, length, depth) {
    const end = [
      a[0] + Math.sin(angle) * length,
      a[1] + Math.cos(angle) * length,
      a[2] + 0.14 * Math.sin(depth * 2 + angle),
    ];
    rod(a, end, 0.045 + 0.03 * depth, depth === 2 ? C.timber : C.leaf, 6);
    if (depth) {
      branch(end, angle - 0.55, length * 0.69, depth - 1);
      branch(end, angle + 0.61, length * 0.7, depth - 1);
    } else drum(...end, 0.22, 0.03, 0.45, C.green, 5);
  }
  branch([-1.08, 0.42, -0.27], 0.06, 1.03, 2);
  branch([0.85, 0.42, -0.56], -0.14, 0.92, 2);
  for (const x of [-1.59, 1.59])
    drum(x, 0.56, 0.94, 0.25, 0.32, 0.31, C.copper, 8);
}

function charge(s) {
  const { box, drum, rod } = s;
  box(0, 0.17, 0, 5.05, 0.34, 3.52, C.stone);
  box(0, 0.93, -0.12, 4.55, 1.2, 3.02, C.blue);
  box(0, 1.58, -0.12, 4.76, 0.19, 3.21, C.slate);
  for (const x of [-1.31, 1.31]) {
    const tint = x < 0 ? C.copper : C.green;
    drum(x, 2.65, -0.25, 0.11, 0.11, 2.15, C.brass);
    for (let i = 0; i < 6; i++) {
      drum(x, 1.85 + i * 0.24, -0.25, 0.33, 0.28, 0.1, tint, 12);
    }
    drum(x, 3.68, -0.25, 0.23, 0.11, 0.33, C.cream, 8);
    rod([x, 3.75, -0.25], [x * 0.77, 4.13, -0.25], 0.065, C.brass);
  }
  const spark = [
    [-0.95, 4.08, -0.25],
    [-0.48, 4.3, -0.25],
    [-0.56, 3.98, -0.25],
    [0.23, 4.26, -0.25],
    [0.14, 3.98, -0.25],
    [0.93, 4.11, -0.25],
  ];
  for (let i = 1; i < spark.length; i++)
    rod(spark[i - 1], spark[i], 0.043, C.warm, 6);
  for (let i = 0; i < 9; i++)
    box(
      -1.7 + i * 0.425,
      0.99,
      1.44,
      0.18,
      0.31,
      0.06,
      i % 2 ? C.copper : C.turquoise,
    );
}

const sites = {
  hub: beacon,
  post,
  foley,
  crossings,
  poetry,
  shadow,
  garden,
  charge,
};

function cached(T, key, build) {
  let entries = CACHE.get(T);
  if (!entries) {
    entries = new Map();
    CACHE.set(T, entries);
  }
  if (!entries.has(key)) {
    const s = studio(T);
    build(s);
    const group = s.finish();
    group.name = key;
    entries.set(key, group);
  }
  return entries.get(key).clone();
}

export function landmark(THREE, kind) {
  const builder = Object.hasOwn(sites, kind) ? sites[kind] : post;
  return cached(THREE, "landmark-" + kind, builder);
}

export function traveller(THREE, color) {
  const coat = new THREE.Color(color).getHex();
  return cached(THREE, "traveller-" + coat, (s) => {
    const { box, drum, rod, face } = s;
    for (const x of [-0.102, 0.102]) {
      box(x, 0.16, 0.015, 0.14, 0.3, 0.17, C.charcoal);
      box(x, 0.052, 0.07, 0.15, 0.1, 0.245, C.timber);
    }
    drum(0, 0.5, 0, 0.233, 0.19, 0.46, coat, 7);
    box(0.0, 0.62, -0.18, 0.27, 0.31, 0.18, C.timber);
    rod([-0.14, 0.68, 0], [-0.245, 0.37, 0.045], 0.077, coat, 6);
    rod([0.14, 0.67, 0], [0.24, 0.39, 0.07], 0.077, coat, 6);
    drum(0, 0.865, 0, 0.143, 0.158, 0.249, 0xc6926c, 8);
    drum(0, 1.005, 0, 0.197, 0.164, 0.067, C.charcoal, 9);
    drum(0, 1.074, -0.016, 0.146, 0.123, 0.097, coat, 8);
    drum(0, 0.753, 0, 0.183, 0.157, 0.1, C.cream, 8);
    face(
      [
        [-0.085, 0.78, -0.105],
        [-0.15, 0.7, -0.125],
        [-0.33, 0.51, -0.32],
        [-0.21, 0.55, -0.34],
      ],
      C.red,
    );
  });
}
