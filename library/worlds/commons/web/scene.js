import * as T from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { landmark, traveller } from "./scenery.js";
import { exhibit } from "./exhibits.js";

const colors = [0xf1c873, 0xabddc0, 0xd99781, 0x738ab3, 0xe0c5ab, 0x76b9bd];
const vec = (x, y, z) => new T.Vector3(x, y, z);
const material = (c) =>
  new T.MeshStandardMaterial({ color: c, roughness: 0.9, flatShading: true });
function mesh(g, m, parent, x = 0, y = 0, z = 0) {
  const obj = new T.Mesh(g, m);
  obj.position.set(x, y, z);
  parent.add(obj);
  return obj;
}
function hash(s) {
  return [...s].reduce((n, c) => (n * 31 + c.charCodeAt(0)) >>> 0, 27);
}
export function worldScene({ select, walk, notice }) {
  const sea = document.getElementById("sea"),
    labels = document.getElementById("labels");
  const renderer = new T.WebGLRenderer({
    antialias: true,
    alpha: false,
    powerPreference: "low-power",
  });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 1.65));
  sea.prepend(renderer.domElement);
  renderer.outputColorSpace = T.SRGBColorSpace;
  renderer.toneMapping = T.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.26;
  const scene = new T.Scene();
  scene.background = new T.Color(0xe4b99b);
  scene.fog = new T.FogExp2(0xe5c4aa, 0.0055);
  const camera = new T.PerspectiveCamera(43, 1, 0.2, 750);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;
  controls.maxPolarAngle = Math.PI * 0.47;
  controls.minDistance = 9;
  controls.maxDistance = 155;
  controls.enablePan = false;
  controls.rotateSpeed = 0.6;
  scene.add(new T.HemisphereLight(0xffe6c0, 0x719591, 2.25));
  const light = new T.DirectionalLight(0xffce9b, 2.35);
  light.position.set(-42, 57, -22);
  scene.add(light);
  const steel = material(0x516668),
    strata = material(0x887865),
    earth = material(0xa08d73),
    green = material(0x7f976b),
    sand = material(0xe1c596);
  const wood = material(0x916e51),
    rope = material(0x594f43),
    leaf = material(0x678a76),
    darkLeaf = material(0x496f65);
  const disk = new T.CylinderGeometry(1, 1, 1, 11),
    post = new T.CylinderGeometry(0.09, 0.14, 1.35, 6);
  const water = new T.ShaderMaterial({
    uniforms: { t: { value: 0 } },
    vertexShader:
      "varying vec3 q;void main(){q=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(q,1.);}",
    fragmentShader: `
  varying vec3 q;uniform float t;void main(){
    float d=distance(cameraPosition,q);float a=sin(q.x*.36+q.z*.66+t*.62+.8*sin(q.x*.054));
    float b=sin(q.z*1.25-q.x*.26-t*.42);float glint=smoothstep(1.25,1.87,a+b);
    vec3 c=mix(vec3(.115,.29,.32),vec3(.26,.43,.42),.5+.5*sin(q.z*.042+q.x*.03));c+=glint*.16*vec3(.97,.77,.49);
    gl_FragColor=vec4(mix(c,vec3(.83,.68,.56),smoothstep(80.,260.,d)),1.);
  }`,
  });
  const seaFloor = mesh(
    new T.PlaneGeometry(1600, 1600),
    water,
    scene,
    0,
    -1.9,
    0,
  );
  seaFloor.rotation.x = -Math.PI / 2;
  for (let i = 0; i < 48; i++) {
    const a = (2 * Math.PI * i) / 48,
      r = 145 + 14 * Math.sin(i * 6.36);
    mesh(
      new T.ConeGeometry(
        18 + 11 * Math.cos(i * 1.71),
        12 + 9 * Math.sin(i * 2.21),
        6,
      ),
      material(i % 2 ? 0x998d86 : 0x839192),
      scene,
      r * Math.cos(a),
      -1,
      r * Math.sin(a),
    );
  }
  const sun = mesh(
    new T.SphereGeometry(7, 24, 16),
    new T.MeshBasicMaterial({ color: 0xffdfa3, fog: false }),
    scene,
    -103,
    37,
    -190,
  );
  const nodes = new Map(),
    paths = new Map(),
    people = new Map(),
    held = new Set();
  let state = null,
    focused = null;
  let me = vec(0, 1, 5),
    follow = false,
    waiting = false,
    lastCommit = 0;
  let lastPosition = performance.now(),
    lastDraw = 0;
  const axis = new T.Vector3(),
    v = new T.Vector3(),
    offset = new T.Vector3(),
    camGoal = new T.Vector3(),
    aimGoal = new T.Vector3();
  function island(id, n) {
    const g = new T.Group();
    g.position.set(n.x, 0, n.z);
    scene.add(g);
    const salt = (hash(id) % 11) * 0.11;
    for (const [mat, r, y, h] of [
      [steel, 6.3, -1.8, 1.9],
      [strata, 6.5, -0.95, 1.1],
      [earth, 6.35, -0.4, 0.75],
      [green, 6.12, -0.06, 0.3],
    ]) {
      const t = mesh(disk, mat, g, 0, y, 0);
      t.scale.set(r, h, r * 0.89);
      t.rotation.y = salt;
    }
    const plinth = mesh(disk, sand, g, 0, 0.12, 0);
    plinth.scale.set(4.4, 0.18, 4.3);
    const building = landmark(T, n.kind);
    building.position.y = 0.22;
    g.add(building);
    for (let i = 0; i < 3; i++) {
      const a = salt + i * 1.77 + 2,
        rad = 4.85,
        x = rad * Math.cos(a),
        z = rad * 0.82 * Math.sin(a),
        h = 1.3 + (i % 3) * 0.44;
      mesh(new T.CylinderGeometry(0.1, 0.16, h, 5), wood, g, x, h * 0.48, z);
      mesh(
        new T.IcosahedronGeometry(h * 0.65, 0),
        i % 2 ? leaf : darkLeaf,
        g,
        x,
        h + 0.35,
        z,
      );
    }
    const pin = document.createElement("button");
    pin.className = "pin";
    pin.textContent = n.title;
    pin.onclick = () => select(id);
    labels.append(pin);
    nodes.set(id, {
      g,
      point: vec(n.x, 0, n.z),
      pin,
      w: new T.Vector3(n.x, 8.6, n.z),
    });
  }
  function bridge(a, b) {
    const p = nodes.get(a).point,
      q = nodes.get(b).point,
      delta = q.clone().sub(p),
      length = delta.length(),
      mid = p.clone().lerp(q, 0.5);
    const g = new T.Group();
    g.position.copy(mid);
    g.rotation.y = Math.atan2(delta.x, delta.z);
    scene.add(g);
    const lengthDeck = length - 8.7;
    mesh(new T.BoxGeometry(1.8, 0.32, lengthDeck), wood, g, 0, 0.13, 0);
    for (const x of [-0.81, 0.81]) {
      mesh(new T.BoxGeometry(0.06, 0.075, lengthDeck), rope, g, x, 0.94, 0);
      for (let z = -lengthDeck / 2; z <= lengthDeck / 2 + 0.01; z += 4)
        mesh(post, wood, g, x, 0.33, z);
    }
    paths.set([a, b].sort().join("|"), [p, q]);
  }
  function resize() {
    const w = sea.clientWidth,
      h = sea.clientHeight;
    renderer.setSize(w, h);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
  }
  function overview() {
    focused = null;
    follow = false;
    controls.target.set(0, 0, 0);
    const aspect = sea.clientWidth / sea.clientHeight;
    const extent = Math.max(
      36,
      ...[...nodes.values()].map((n) => Math.hypot(n.point.x, n.point.z) + 7),
    );
    const d = Math.min(150, extent * (aspect < 1 ? 2.55 : 1.68));
    camera.position.set(0.46 * d, 0.88 * d, 1.0 * d);
    controls.update();
  }
  function focus(id) {
    const n = nodes.get(id);
    if (!n) return;
    focused = id;
    follow = state?.person.place === id;
    const target = n.point.clone().add(vec(0, 1.9, 0));
    offset
      .copy(camera.position)
      .sub(controls.target)
      .normalize()
      .multiplyScalar(17);
    controls.target.copy(target);
    camera.position.copy(target).add(offset);
    controls.update();
  }
  function sync(s) {
    const first = !state,
      oldPlace = state?.person.place;
    state = s;
    Object.entries(s.nodes).forEach(([id, n]) => {
      if (!nodes.has(id)) island(id, n);
      const item = nodes.get(id);
      if (item.rev !== n.rev) {
        if (item.display) item.g.remove(item.display);
        item.display = exhibit(n);
        item.g.add(item.display);
        item.rev = n.rev;
      }
    });
    for (const [a, b] of s.links)
      if (!paths.has([a, b].sort().join("|"))) bridge(a, b);
    const seen = new Set();
    for (const [name, p] of Object.entries(s.people)) {
      if (!p.place) continue;
      seen.add(name);
      const mine = name === s.you,
        num = hash(name),
        angle = (num % 628) / 100,
        at = nodes.get(p.place).point.clone();
      at.add(vec(4.15 * Math.cos(angle), 0.24, 4.15 * Math.sin(angle)));
      let obj = people.get(name);
      if (!obj) {
        const body = traveller(
          T,
          mine ? 0xffdb74 : colors[num % colors.length],
        );
        scene.add(body);
        body.scale.setScalar(mine ? 1.34 : 1.12);
        obj = { body, target: at, last: p.place };
        body.position.copy(at);
        people.set(name, obj);
      }
      obj.target.copy(at);
      obj.last = p.place;
      obj.body.visible = true;
      if (mine && (oldPlace !== p.place || first)) {
        me.copy(at);
        if (focused && follow) focus(p.place);
      }
    }
    for (const [name, obj] of people)
      if (!seen.has(name)) obj.body.visible = false;
    if (first) overview();
  }
  function walkable(p) {
    if (
      [...nodes.values()].some(
        (n) => Math.hypot(n.point.x - p.x, n.point.z - p.z) < 5.8,
      )
    )
      return true;
    for (const [a, b] of paths.values()) {
      const dx = b.x - a.x,
        dz = b.z - a.z;
      const t = T.MathUtils.clamp(
        ((p.x - a.x) * dx + (p.z - a.z) * dz) / (dx * dx + dz * dz),
        0,
        1,
      );
      if (Math.hypot(a.x + t * dx - p.x, a.z + t * dz - p.z) < 1.05)
        return true;
    }
    return false;
  }
  window.addEventListener("keydown", (e) => {
    if (
      /input|textarea|select/i.test(e.target.tagName) ||
      !document.getElementById("drawer").hidden
    )
      return;
    if (
      [
        "w",
        "a",
        "s",
        "d",
        "arrowup",
        "arrowleft",
        "arrowdown",
        "arrowright",
      ].includes(e.key.toLowerCase()) &&
      state?.person.place
    ) {
      e.preventDefault();
      held.add(e.key.toLowerCase());
    }
  });
  window.addEventListener("keyup", (e) => held.delete(e.key.toLowerCase()));
  window.addEventListener("blur", () => held.clear());
  function move(dt) {
    if (!state?.person.place || !held.size || waiting) return;
    const h =
      Number(held.has("d") || held.has("arrowright")) -
      Number(held.has("a") || held.has("arrowleft"));
    const f =
      Number(held.has("w") || held.has("arrowup")) -
      Number(held.has("s") || held.has("arrowdown"));
    if (!h && !f) return;
    const forward = camera.getWorldDirection(new T.Vector3());
    forward.y = 0;
    forward.normalize();
    const right = forward.clone().cross(camera.up);
    const next = me
      .clone()
      .add(forward.multiplyScalar(f * dt * 8))
      .add(right.multiplyScalar(h * dt * 8));
    if (!walkable(next)) return;
    const delta = next.clone().sub(me);
    me.copy(next);
    if (follow) {
      camera.position.add(delta);
      controls.target.add(delta);
    }
    for (const id of state.current.paths || []) {
      if (
        nodes.get(id).point.distanceTo(me) < 4.9 &&
        performance.now() - lastCommit > 1000
      ) {
        waiting = true;
        lastCommit = performance.now();
        Promise.resolve(walk(id))
          .catch((e) => notice(e.message))
          .finally(() => {
            waiting = false;
          });
        break;
      }
    }
  }
  renderer.domElement.addEventListener("webglcontextlost", (e) => {
    e.preventDefault();
    notice("Graphics paused. Use Find a place to keep exploring.");
  });
  renderer.domElement.addEventListener("webglcontextrestored", () =>
    notice("3D view restored."),
  );
  window.addEventListener("resize", () => {
    resize();
    if (!focused) overview();
  });
  resize();
  overview();
  function animate(now) {
    requestAnimationFrame(animate);
    if (document.hidden || now - lastDraw < 32) return;
    lastDraw = now;
    const dt = Math.min(0.1, (now - lastPosition) / 1000);
    lastPosition = now;
    water.uniforms.t.value = now * 0.00037;
    controls.update();
    move(dt);
    for (const [name, obj] of people) {
      if (!obj.body.visible) continue;
      const target = name === state.you ? me : obj.target;
      const dist = obj.body.position.distanceTo(target);
      if (dist > 0.08) {
        const delta = target.clone().sub(obj.body.position);
        obj.body.rotation.y = Math.atan2(delta.x, delta.z);
        obj.body.position.lerp(target, Math.min(1, dt * 1.65));
      }
    }
    const w = sea.clientWidth,
      h = sea.clientHeight,
      placed = [];
    const order = [...nodes].sort(
      ([a], [b]) =>
        Number(b === state?.person.place) - Number(a === state?.person.place),
    );
    for (const [id, n] of order) {
      v.copy(n.w).project(camera);
      const x = ((v.x + 1) * w) / 2,
        y = ((1 - v.y) * h) / 2;
      const nearby =
        !focused || id === focused || n.point.distanceTo(controls.target) < 26;
      const collision = placed.some(
        (p) =>
          Math.abs(p[0] - x) < (w < 650 ? 74 : 88) && Math.abs(p[1] - y) < 24,
      );
      const visible =
        nearby &&
        !collision &&
        v.z < 1 &&
        v.z > -1 &&
        x > 12 &&
        x < w - 12 &&
        y > 67 &&
        y < h - 66;
      n.pin.hidden = !visible;
      if (visible) {
        placed.push([x, y]);
        n.pin.style.transform =
          "translate(" + x + "px," + y + "px) translate(-50%,-50%)";
      }
    }
    renderer.render(scene, camera);
  }
  requestAnimationFrame(animate);
  return { sync, focus, overview };
}
