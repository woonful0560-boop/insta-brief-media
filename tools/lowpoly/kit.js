// Low-poly mystery scene kit (three.js). Builds a scene from window.SCENE (JSON) and renders one frame.
// Units: metres. +y up, camera usually looks toward -z. See tools/lowpoly/README.md for the scene format.
import * as THREE from 'three';

const S = window.SCENE;
const W = S.width || 1080, H = S.height || 1350;
let seed = S.seed || 7;
const rnd = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };

const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(window.devicePixelRatio || 1);
renderer.setSize(W, H);
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
const mood = Object.assign({ fog: 0.05, exposure: 0.9, ambient: 0.14, fog_color: '#071114', sky: '#2a6a74', ground: '#0a0b0d' }, S.mood || {});
renderer.toneMappingExposure = mood.exposure;
document.body.appendChild(renderer.domElement);

const scene = new THREE.Scene();
scene.background = new THREE.Color(mood.fog_color);
scene.fog = new THREE.FogExp2(mood.fog_color, mood.fog);
scene.add(new THREE.HemisphereLight(mood.sky, mood.ground, mood.ambient));

// ---------- helpers ----------
const C = {
  wall: '#252c31', wall2: '#22292e', floor: '#1b1e22', ceiling: '#15181b', wood: '#3a2618', wood2: '#2a1b12',
  metal: '#5b6168', cloth: '#3a4350', skin: '#8f7663', amber: '#f2a541', red: '#c0283a', teal: '#58c4ce', black: '#0c0d10'
};
const matCache = {};
function mat(color, o = {}) {
  const k = color + JSON.stringify(o);
  if (!matCache[k]) matCache[k] = new THREE.MeshStandardMaterial(Object.assign({ color, flatShading: true, roughness: 0.85, metalness: 0.05 }, o));
  return matCache[k];
}
function emissive(color, power = 2.5) {
  return new THREE.MeshStandardMaterial({ color: '#000000', emissive: color, emissiveIntensity: power, flatShading: true });
}
// facet a geometry: perturb shared vertices consistently so surfaces stay closed
function facet(geo, amt) {
  if (!amt) return geo;
  const p = geo.attributes.position, map = new Map();
  for (let i = 0; i < p.count; i++) {
    const key = `${p.getX(i).toFixed(3)},${p.getY(i).toFixed(3)},${p.getZ(i).toFixed(3)}`;
    if (!map.has(key)) map.set(key, [(rnd() - .5) * amt, (rnd() - .5) * amt, (rnd() - .5) * amt]);
    const d = map.get(key);
    p.setXYZ(i, p.getX(i) + d[0], p.getY(i) + d[1], p.getZ(i) + d[2]);
  }
  geo.computeVertexNormals();
  return geo;
}
function mesh(geo, m, pos = [0, 0, 0], shadow = true) {
  const o = new THREE.Mesh(geo, m); o.position.set(...pos); o.castShadow = shadow; o.receiveShadow = true; return o;
}
const box = (w, h, d, m, pos, jit = 0) => mesh(facet(new THREE.BoxGeometry(w, h, d, jit ? 2 : 1, jit ? 2 : 1, jit ? 2 : 1), jit), m, pos);
const deg = (d) => d * Math.PI / 180;

function addLight(L) {
  const color = L.color || C.amber;
  let l;
  if (L.type === 'spot') {
    l = new THREE.SpotLight(color, L.intensity ?? 40, L.dist ?? 12, deg(L.angle ?? 35), L.penumbra ?? .6, 2);
    l.target.position.set(...(L.target || [0, 0, 0])); scene.add(l.target);
  } else if (L.type === 'dir') {
    l = new THREE.DirectionalLight(color, L.intensity ?? 1.5); l.target.position.set(...(L.target || [0, 0, 0])); scene.add(l.target);
  } else {
    l = new THREE.PointLight(color, L.intensity ?? 6, L.dist ?? 8, 2);
  }
  l.position.set(...L.pos);
  if (L.shadow) { l.castShadow = true; l.shadow.mapSize.set(1024, 1024); l.shadow.bias = -0.002; l.shadow.radius = 4; }
  scene.add(l); return l;
}

// ---------- props ----------
function door(x, y, z, rotY = 0, o = {}) {
  const g = new THREE.Group();
  const w = o.w || 0.95, h = o.h || 2.1;
  g.add(box(w + .16, h + .08, .08, mat(o.frame || C.wood2), [0, h / 2, 0]));
  const slab = box(w, h, .06, mat(o.color || C.wood, { roughness: .6 }), [0, h / 2, .04], .01); g.add(slab);
  g.add(box(.04, .22, .05, mat('#b89a6a', { metalness: .8, roughness: .35 }), [w / 2 - .12, 1.0, .1]));      // handle plate
  g.add(box(.12, .03, .05, mat('#b89a6a', { metalness: .8, roughness: .35 }), [w / 2 - .16, 1.0, .13]));     // lever
  if (o.peephole !== false) g.add(mesh(new THREE.SphereGeometry(.018, 6, 4), emissive(C.amber, 1.5), [0, 1.55, .08], false));
  if (o.gap) { // light leaking under the door
    g.add(mesh(new THREE.BoxGeometry(w - .04, .015, .02), emissive(o.gap_color || C.amber, 6), [0, .01, .08], false));
    const l = new THREE.PointLight(o.gap_color || C.amber, 2.5, 2.5, 2); l.position.set(0, .05, .3); g.add(l);
  }
  g.position.set(x, y, z); g.rotation.y = deg(rotY); scene.add(g); return g;
}
function sconce(x, y, z, rotY = 0, power = 5) {
  const g = new THREE.Group();
  g.add(box(.14, .26, .1, emissive(C.amber, 1.8), [0, 0, .06]));
  g.add(box(.18, .08, .14, mat('#1a1a1a'), [0, -.18, .06]));
  const l = new THREE.PointLight(C.amber, power, 5, 2); l.position.set(0, 0, .35); g.add(l);
  g.position.set(x, y, z); g.rotation.y = deg(rotY); scene.add(g);
}
function ceilingLamp(x, y, z, power = 5, color = C.amber) {
  scene.add(mesh(new THREE.BoxGeometry(.4, .05, .4), emissive(color, 1.4), [x, y - .03, z], false));
  const l = new THREE.PointLight(color, power * .7, 6, 2); l.position.set(x, y - .35, z); scene.add(l);
}
function exitGlow(x, y, z, power = 4) {
  scene.add(mesh(new THREE.BoxGeometry(.35, .14, .04), emissive(C.red, 5), [x, y, z], false));
  const l = new THREE.PointLight(C.red, power, 6, 2); l.position.set(x, y - .3, z + .4); scene.add(l);
}
function plant(x, y, z) {
  scene.add(box(.32, .4, .32, mat('#2d353b'), [x, y + .2, z]));
  for (let i = 0; i < 7; i++) {
    const c = mesh(new THREE.ConeGeometry(.06, .55, 3), mat('#1e3a33'), [x, y + .6, z]);
    c.rotation.set((rnd() - .5) * 1.1, rnd() * 6, (rnd() - .5) * 1.1); scene.add(c);
  }
}
function bed(x, y, z, rotY = 0) {
  const g = new THREE.Group();
  g.add(box(1.5, .35, 2.1, mat(C.wood2), [0, .18, 0]));
  g.add(box(1.45, .22, 2.0, mat('#24303a'), [0, .45, 0]));
  const blanket = mesh(facet(new THREE.BoxGeometry(1.5, .25, 1.4, 6, 2, 6), .12), mat('#1f2d38'), [0, .62, .3]); g.add(blanket);
  g.add(box(.6, .15, .35, mat('#2e3944'), [-.35, .63, -.8], .03));
  g.add(box(1.5, .9, .1, mat(C.wood2), [0, .45, -1.05]));
  g.position.set(x, y, z); g.rotation.y = deg(rotY); scene.add(g);
}
function windowCity(x, y, z, rotY = 0, w = 1.2, h = 1.5) {
  const g = new THREE.Group();
  g.add(mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: '#16324a', fog: false }), [0, 0, -.02], false));
  for (let i = 0; i < 6; i++) { // building silhouettes with a few lit windows
    const bw = .15 + rnd() * .2, bh = .4 + rnd() * .9, bx = -w / 2 + .1 + i * w / 6;
    g.add(mesh(new THREE.PlaneGeometry(bw, bh), new THREE.MeshBasicMaterial({ color: '#0a1118', fog: false }), [bx, -h / 2 + bh / 2, -.01], false));
    for (let k = 0; k < 3; k++) if (rnd() > .4) g.add(mesh(new THREE.PlaneGeometry(.03, .04), new THREE.MeshBasicMaterial({ color: '#f2a541', fog: false }), [bx + (rnd() - .5) * bw * .7, -h / 2 + rnd() * bh * .9, 0], false));
  }
  g.add(box(w + .1, .06, .1, mat(C.black), [0, h / 2, .03])); g.add(box(w + .1, .06, .1, mat(C.black), [0, -h / 2, .03]));
  g.add(box(.06, h, .1, mat(C.black), [0, 0, .03]));
  const l = new THREE.PointLight('#4a8fb0', 1.5, 4, 2); l.position.set(0, 0, .8); g.add(l);
  g.position.set(x, y, z); g.rotation.y = deg(rotY); scene.add(g);
}
function key(x, y, z, rotZ = 0) {
  const g = new THREE.Group(), m = mat('#c9a96a', { metalness: .9, roughness: .3 });
  g.add(mesh(new THREE.TorusGeometry(.03, .008, 4, 8), m)); g.add(box(.09, .014, .006, m, [.07, 0, 0])); g.add(box(.012, .02, .006, m, [.1, -.012, 0]));
  g.position.set(x, y, z); g.rotation.z = deg(rotZ); scene.add(g); return g;
}
const PROPS = {
  door: (p) => door(...p.pos, p.rot || 0, p),
  sconce: (p) => sconce(...p.pos, p.rot || 0, p.power),
  lamp: (p) => ceilingLamp(...p.pos, p.power, p.color),
  exit: (p) => exitGlow(...p.pos, p.power),
  plant: (p) => plant(...p.pos),
  bed: (p) => bed(...p.pos, p.rot || 0),
  window: (p) => windowCity(...p.pos, p.rot || 0, p.w, p.h),
  key: (p) => key(...p.pos, p.rot || 0),
  box: (p) => { const b = box(...p.size, mat(p.color || C.wall, { roughness: p.rough ?? .85, metalness: p.metal ?? .05 }), p.pos, p.facet || 0); b.rotation.y = deg(p.rot || 0); scene.add(b); },
  glow: (p) => scene.add(mesh(new THREE.BoxGeometry(...p.size), emissive(p.color || C.amber, p.power || 3), p.pos, false)),
  puddle: (p) => { const m = mesh(new THREE.CircleGeometry(p.r || .35, 9), mat('#0a0c0e', { roughness: .05, metalness: .6 }), p.pos, false); m.rotation.x = -Math.PI / 2; m.position.y += .005; scene.add(m); },
  drops: (p) => { for (let i = 0; i < (p.n || 10); i++) scene.add(mesh(new THREE.SphereGeometry(.012, 5, 4), mat('#9fc3d0', { roughness: .05, metalness: .3 }), [p.pos[0] + (rnd() - .5) * .25, p.pos[1] - rnd() * (p.fall || 1), p.pos[2] + (rnd() - .5) * .1], false)); },
};

// ---------- environments ----------
function hallway(o = {}) {
  const w = o.width || 2.4, h = 2.7, len = o.length || 32, z0 = 4;
  const fl = mesh(new THREE.PlaneGeometry(w, len), mat(C.floor, { roughness: .28, metalness: .15 }), [0, 0, z0 - len / 2], false); fl.rotation.x = -Math.PI / 2; scene.add(fl);
  const ce = mesh(new THREE.PlaneGeometry(w, len), mat(C.ceiling), [0, h, z0 - len / 2], false); ce.rotation.x = Math.PI / 2; scene.add(ce);
  scene.add(box(.1, h, len, mat(C.wall), [-w / 2 - .05, h / 2, z0 - len / 2]));
  scene.add(box(.1, h, len, mat(C.wall), [w / 2 + .05, h / 2, z0 - len / 2]));
  scene.add(box(w, h, .1, mat(C.wall2), [0, h / 2, z0 - len]));
  scene.add(box(.02, .12, len, mat('#16191c'), [-w / 2 + .01, .06, z0 - len / 2])); scene.add(box(.02, .12, len, mat('#16191c'), [w / 2 - .01, .06, z0 - len / 2]));
  for (let z = z0 - 2; z > z0 - len + 2; z -= 4.5) {
    door(-w / 2 + .01, 0, z, 90, { peephole: true }); door(w / 2 - .01, 0, z - 2.2, -90, { peephole: true });
    sconce(-w / 2 + .02, 1.75, z - 1.1, 90, o.sconce ?? 1.4); sconce(w / 2 - .02, 1.75, z - 3.3, -90, o.sconce ?? 1.4);
  }
  for (let z = z0 - 1; z > z0 - len; z -= 5) ceilingLamp(0, h, z, o.lamp ?? 2.5);
  if (o.exit !== false) exitGlow(0, 2.35, z0 - len + .08, 5);
}
function room(o = {}) {
  const w = o.width || 4.2, d = o.depth || 4.5, h = 2.7;
  const fl = mesh(new THREE.PlaneGeometry(w, d), mat('#211a15', { roughness: .45 }), [0, 0, -d / 2 + 1], false); fl.rotation.x = -Math.PI / 2; scene.add(fl);
  const ce = mesh(new THREE.PlaneGeometry(w, d), mat(C.ceiling), [0, h, -d / 2 + 1], false); ce.rotation.x = Math.PI / 2; scene.add(ce);
  scene.add(box(.1, h, d, mat(C.wall), [-w / 2, h / 2, -d / 2 + 1])); scene.add(box(.1, h, d, mat(C.wall), [w / 2, h / 2, -d / 2 + 1]));
  scene.add(box(w, h, .1, mat(C.wall2), [0, h / 2, -d + 1]));
  if (o.window !== false) windowCity(-w / 2 + .06, 1.5, -1.2, 90);
  if (o.door !== false) door(w / 2 - .25, 0, -d + 1.06, 0, { gap: true });
  if (o.bed !== false) bed(-.8, 0, -.4, 0);
  if (o.shelf !== false) { scene.add(box(1.0, .05, .25, mat(C.wood2), [.2, 1.8, -d + 1.15])); for (let i = 0; i < 4; i++) scene.add(box(.06, .25 + rnd() * .1, .18, mat(['#2b3a44', '#3b2f2a', '#2d2d33'][i % 3]), [-.1 + i * .12, 1.95, -d + 1.15])); }
  if (o.plant !== false) plant(1.0, 0, -d + 1.3);
}
function elevator(o = {}) {
  const w = 1.7, d = 1.6, h = 2.4, m = mat('#4b525a', { metalness: .75, roughness: .35 });
  const fl = mesh(new THREE.PlaneGeometry(w, d), mat('#1d1f22', { roughness: .3, metalness: .3 }), [0, 0, -d / 2], false); fl.rotation.x = -Math.PI / 2; scene.add(fl);
  scene.add(box(.06, h, d, m, [-w / 2, h / 2, -d / 2])); scene.add(box(.06, h, d, m, [w / 2, h / 2, -d / 2])); scene.add(box(w, h, .06, m, [0, h / 2, -d]));
  scene.add(box(w, .06, d, mat('#1a1c1f'), [0, h, -d / 2]));
  scene.add(mesh(new THREE.BoxGeometry(.9, .03, .9), emissive('#ffe0b0', 1.6), [0, h - .04, -d / 2], false));
  const l = new THREE.PointLight('#ffd9a0', 4, 4, 2); l.position.set(0, h - .4, -d / 2); scene.add(l);
  scene.add(box(.22, .7, .03, mat('#2a2d31', { metalness: .6 }), [w / 2 - .05, 1.2, -.5]));
  for (let i = 0; i < 8; i++) { const on = (o.lit ?? 13) === i; scene.add(mesh(new THREE.CircleGeometry(.025, 8), on ? emissive(C.red, 6) : emissive('#f2c27a', .6), [w / 2 - .08, .95 + (i % 4) * .13, -.62 + Math.floor(i / 4) * .1], false)); }
  scene.children.slice(-8).forEach((c) => c.rotation.set(0, -Math.PI / 2, 0));
}
function stairwell() {
  const m = mat('#2a2f34'), step = .17, run = .28;
  const fl = mesh(new THREE.PlaneGeometry(4, 6), mat(C.floor, { roughness: .4 }), [0, 0, -1], false); fl.rotation.x = -Math.PI / 2; scene.add(fl);
  for (let i = 0; i < 12; i++) scene.add(box(1.4, step * (i + 1), run, m, [0, step * (i + 1) / 2, -1 - i * run]));
  scene.add(box(.05, .9, 3.6, mat(C.metal, { metalness: .7, roughness: .4 }), [.72, 1.5, -2.5])).rotation;
  scene.add(box(.1, 5, 6, mat(C.wall), [-.9, 2.5, -1])); scene.add(box(.1, 5, 6, mat(C.wall), [1.6, 2.5, -1])); scene.add(box(3, 5, .1, mat(C.wall2), [0, 2.5, -4.6]));
  ceilingLamp(0, 4.2, -3.5, 5, '#e7d6a8');
}
function basement() {
  const fl = mesh(new THREE.PlaneGeometry(8, 12), mat('#1c1e1f', { roughness: .35, metalness: .2 }), [0, 0, -4], false); fl.rotation.x = -Math.PI / 2; scene.add(fl);
  scene.add(box(.1, 2.6, 12, mat('#2a2c2b'), [-3, 1.3, -4])); scene.add(box(.1, 2.6, 12, mat('#2a2c2b'), [3, 1.3, -4])); scene.add(box(6, 2.6, .1, mat('#252726'), [0, 1.3, -10]));
  for (let i = 0; i < 3; i++) { const p = mesh(new THREE.CylinderGeometry(.07, .07, 12, 6), mat('#3d3a36', { metalness: .5 }), [-2.5 + i * .25, 2.4 - i * .1, -4]); p.rotation.x = Math.PI / 2; scene.add(p); }
  for (let i = 0; i < 5; i++) scene.add(box(.8 + rnd() * .4, .6 + rnd() * .5, .7, mat('#3a2e22'), [2.2, .35, -1 - i * 1.6], .05));
  scene.add(mesh(new THREE.SphereGeometry(.06, 6, 4), emissive('#ffcf7a', 4), [0, 2.2, -4], false));
  const l = new THREE.PointLight('#ffcf7a', 6, 7, 2); l.position.set(0, 2.1, -4); l.castShadow = true; l.shadow.mapSize.set(1024, 1024); scene.add(l);
}
function street() {
  const fl = mesh(new THREE.PlaneGeometry(20, 40), mat('#15181b', { roughness: .25, metalness: .2 }), [0, 0, -15], false); fl.rotation.x = -Math.PI / 2; scene.add(fl);
  scene.add(box(2.5, .15, 40, mat('#23272b'), [-3.5, .07, -15])); scene.add(box(2.5, .15, 40, mat('#23272b'), [3.5, .07, -15]));
  for (let i = 0; i < 6; i++) for (const s of [-1, 1]) {
    const bh = 6 + rnd() * 8, z = -2 - i * 6; scene.add(box(4, bh, 5, mat('#1b2126'), [s * 7, bh / 2, z]));
    for (let k = 0; k < 6; k++) if (rnd() > .55) scene.add(mesh(new THREE.BoxGeometry(.05, .5, .4), emissive(C.amber, 1.5), [s * 4.98, 1.5 + rnd() * (bh - 2), z + (rnd() - .5) * 4], false));
  }
  for (let i = 0; i < 4; i++) {
    const z = -3 - i * 8; scene.add(mesh(new THREE.CylinderGeometry(.05, .06, 4.5, 5), mat('#202326', { metalness: .6 }), [-2.6, 2.25, z]));
    scene.add(mesh(new THREE.BoxGeometry(.4, .1, .25), emissive('#ffc779', 4), [-2.3, 4.45, z], false));
    addLight({ type: 'spot', pos: [-2.3, 4.4, z], target: [-1.5, 0, z], intensity: 60, dist: 10, angle: 40, shadow: i === 0, color: '#ffc779' });
  }
}
function lobby() {
  const fl = mesh(new THREE.PlaneGeometry(7, 9), mat('#1a1c1f', { roughness: .22, metalness: .2 }), [0, 0, -3], false); fl.rotation.x = -Math.PI / 2; scene.add(fl);
  scene.add(box(.1, 3, 9, mat(C.wall), [-3.5, 1.5, -3])); scene.add(box(.1, 3, 9, mat(C.wall), [3.5, 1.5, -3])); scene.add(box(7, 3, .1, mat(C.wall2), [0, 1.5, -7.5]));
  for (let r = 0; r < 5; r++) for (let c = 0; c < 6; c++) scene.add(box(.3, .22, .05, mat('#6b6457', { metalness: .7, roughness: .35 }), [-3.44 + .03, .9 + r * .26, -2 - c * .34])).rotation;
  scene.children.slice(-30).forEach((m) => m.rotation.set(0, Math.PI / 2, 0));
  scene.add(mesh(new THREE.PlaneGeometry(1.8, 2.4), new THREE.MeshStandardMaterial({ color: '#0e2a33', emissive: '#0e3440', emissiveIntensity: 1, transparent: true, opacity: .85 }), [0, 1.2, -7.44], false));
  ceilingLamp(0, 3, -2, 5); ceilingLamp(0, 3, -5.5, 3);
}
const ENVS = { hallway, room, elevator, stairwell, basement, street, lobby, none: () => {} };

// ---------- characters ----------
// faceless faceted figure. pose: stand | reach | stop | hold | point | sit | phone
function figure(f) {
  const s = (f.h || 1.75) / 1.75, root = new THREE.Group(), body = new THREE.Group(); root.add(body);
  const cloth = mat(f.color || '#1c2027', { roughness: f.wet ? .15 : .8, metalness: f.wet ? .35 : .05 });
  const pants = mat(f.pants || '#15181d'), skin = mat(f.skin || '#4a3c33', { roughness: .7 });
  const fem = f.build === 'female', hood = f.build === 'hooded', sh = fem ? .19 : .23;
  const seg = (r1, r2, len, m, jit = .025) => { const g = new THREE.CylinderGeometry(r1, r2, len, 6, 2); g.translate(0, -len / 2, 0); return mesh(facet(g, jit), m); };
  // legs
  const legs = [];
  for (const sx of [-1, 1]) {
    const hip = new THREE.Group(); hip.position.set(sx * .1, .92, 0); body.add(hip);
    hip.add(seg(.085, .065, .46, pants)); const knee = new THREE.Group(); knee.position.y = -.46; hip.add(knee);
    knee.add(seg(.065, .05, .44, pants)); knee.add(box(.11, .07, .24, mat('#121316'), [0, -.46, .05])); legs.push([hip, knee]);
  }
  // torso + jacket (flattened, tapered, with rounded shoulders)
  const tg = new THREE.CylinderGeometry(sh * .78, fem ? .15 : .17, .6, 8, 3); tg.scale(1, 1, .62); tg.translate(0, -.3, 0);
  const torso = mesh(facet(tg, .028), cloth); torso.position.y = 1.55; body.add(torso);
  const hipG = new THREE.CylinderGeometry(fem ? .16 : .17, fem ? .17 : .16, .16, 8); hipG.scale(1, 1, .65); body.add(mesh(facet(hipG, .015), pants, [0, .96, 0]));
  for (const sx of [-1, 1]) { const j = new THREE.IcosahedronGeometry(.08, 1); j.scale(1.1, .85, .85); body.add(mesh(facet(j, .015), cloth, [sx * (sh - .03), 1.5, 0])); }
  const cg = new THREE.CylinderGeometry(.075, .12, .09, 8); cg.scale(1, 1, .8); body.add(mesh(facet(cg, .015), cloth, [0, 1.57, 0]));
  if (f.jacket !== false) body.add(box(.012, .55, .01, mat('#0b0c0e'), [0, 1.26, sh * .62 - .005]));
  // head
  const neck = seg(.045, .05, .1, skin); neck.position.y = 1.64; body.add(neck);
  const headG = new THREE.Group(); headG.position.y = 1.67; body.add(headG);
  const hg = new THREE.IcosahedronGeometry(.105, 1); hg.scale(.86, 1.2, .97); const head = mesh(facet(hg, .02), skin, [0, .12, .005]); headG.add(head);
  if (f.hair !== 'none' && !hood) {
    const hairM = mat(f.hair_color || '#121417');
    const cap = new THREE.IcosahedronGeometry(.11, 1); cap.scale(.92, 1.0, 1.0); const c = mesh(facet(cap, .025), hairM, [0, .19, -.03]); headG.add(c);
    if (f.hair === 'ponytail' || (fem && !f.hair)) { const p = mesh(facet(new THREE.ConeGeometry(.045, .28, 5), .015), hairM, [0, .08, -.13]); p.rotation.x = deg(160); headG.add(p); }
  }
  if (hood) { const hg2 = new THREE.IcosahedronGeometry(.14, 1); hg2.scale(1, 1.2, 1.1); headG.add(mesh(facet(hg2, .03), cloth, [0, .13, -.035])); }
  headG.rotation.y = deg(f.head || 0); headG.rotation.x = deg(f.head_tilt || 0);
  // arms
  const arms = [];
  for (const sx of [-1, 1]) {
    const sho = new THREE.Group(); sho.position.set(sx * (sh - .005), 1.49, 0); body.add(sho);
    sho.add(seg(.052, .043, .3, cloth, .015)); const elb = new THREE.Group(); elb.position.y = -.29; sho.add(elb);
    elb.add(seg(.043, .036, .27, cloth, .012)); const hand = mesh(facet(new THREE.IcosahedronGeometry(.04, 0), .008), skin, [0, -.3, 0]); hand.scale.set(.8, 1.3, .6); elb.add(hand);
    sho.rotation.z = sx * deg(5); arms.push({ sho, elb, sx });
  }
  const [L, R] = arms; const P = f.pose || 'stand';
  if (P === 'reach') { R.sho.rotation.x = deg(-75); R.elb.rotation.x = deg(-10); }
  if (P === 'stop') { R.sho.rotation.x = deg(-70); R.sho.rotation.z = deg(-10); R.elb.rotation.x = deg(-75); }
  if (P === 'hold' || P === 'phone') { for (const a of arms) { a.sho.rotation.x = deg(-20); a.elb.rotation.x = deg(-75); a.sho.rotation.z = a.sx * deg(-4); } }
  if (P === 'point') { R.sho.rotation.x = deg(-85); }
  if (P === 'knock') { R.sho.rotation.x = deg(-60); R.elb.rotation.x = deg(-80); }
  if (P === 'sit') { for (const [hip, knee] of legs) { hip.rotation.x = deg(-90); knee.rotation.x = deg(90); } body.position.y = -.45; for (const a of arms) { a.sho.rotation.x = deg(-25); a.elb.rotation.x = deg(-55); } }
  // props in right hand
  const hand = (a) => { const g = new THREE.Group(); g.position.y = -.33; a.elb.add(g); return g; };
  if (f.prop === 'keys') { const g = hand(R), m = mat('#c9a96a', { metalness: .9, roughness: .3 }); g.add(mesh(new THREE.TorusGeometry(.035, .007, 4, 8), m, [0, -.04, 0])); for (let i = 0; i < 3; i++) g.add(box(.012, .09, .005, m, [-.02 + i * .02, -.11, 0])); }
  if (f.prop === 'flashlight') { const g = hand(R); const t = mesh(new THREE.CylinderGeometry(.025, .03, .2, 6), mat('#202225', { metalness: .6 }), [0, -.05, .06]); t.rotation.x = deg(80); g.add(t); g.add(mesh(new THREE.CircleGeometry(.028, 8), emissive('#fff1cf', 8), [0, -.03, .17], false)); const sp = new THREE.SpotLight('#ffe7b8', 25, 8, deg(18), .5, 2); sp.position.set(0, -.03, .18); const tg = new THREE.Object3D(); tg.position.set(0, -.6, 3); g.add(tg); sp.target = tg; g.add(sp); }
  if (f.prop === 'clipboard') { const g = hand(L); g.add(box(.24, .32, .015, mat('#1b1c1f'), [0, -.05, .06])); g.add(box(.08, .025, .02, mat('#8d8d8d', { metalness: .8 }), [0, .1, .07])); }
  if (f.prop === 'phone') { const g = hand(R); g.add(box(.075, .15, .012, mat('#0d0e10'), [0, -.03, .05])); g.add(mesh(new THREE.PlaneGeometry(.068, .14), emissive('#cfe6ff', 2.5), [0, -.03, .057], false)); const l = new THREE.PointLight('#bcd8ff', 1.2, 1.2, 2); l.position.set(0, -.03, .25); g.add(l); }
  if (f.badge) body.add(box(.06, .09, .01, mat('#c8c8c8'), [.08, 1.32, .2]));
  if (f.wet) for (let i = 0; i < 14; i++) body.add(mesh(new THREE.SphereGeometry(.01, 5, 4), mat('#a8d0dc', { roughness: .05, metalness: .4 }), [(rnd() - .5) * .5, .9 + rnd() * .7, .2 + rnd() * .03], false));
  root.scale.setScalar(s); root.position.set(f.pos[0], f.y || 0, f.pos[1]); root.rotation.y = deg(f.rot || 0);
  root.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  scene.add(root);
}
// silhouette in a glowing doorway/panel (for A/B dilemma frames)
function silhouette(o) {
  const g = new THREE.Group();
  g.add(mesh(new THREE.PlaneGeometry(o.w || .9, o.h || 2.2), emissive(o.color || C.amber, o.power || 2), [0, (o.h || 2.2) / 2, -.02], false));
  scene.add(g); g.position.set(...o.pos); g.rotation.y = deg(o.rot || 0);
  figure(Object.assign({ color: '#050506', skin: '#050506', pants: '#050506', hair_color: '#050506' }, o.figure || {}, { pos: [o.pos[0], o.pos[2] + .05], rot: o.rot || 0 }));
  const l = new THREE.PointLight(o.color || C.amber, o.light || 4, 5, 2); l.position.set(o.pos[0], 1.2, o.pos[2] + .8); scene.add(l);
}

// ---------- build ----------
(ENVS[S.env || 'none'])(S.env_opts || {});
for (const p of S.props || []) (PROPS[p.type] || (() => { throw new Error('unknown prop ' + p.type); }))(p);
for (const f of S.figures || []) figure(f);
for (const s of S.silhouettes || []) silhouette(s);
for (const l of S.lights || []) addLight(l);
const cam = new THREE.PerspectiveCamera(S.camera?.fov || 40, W / H, .05, 120);
cam.position.set(...(S.camera?.pos || [0, 1.6, 3])); cam.lookAt(new THREE.Vector3(...(S.camera?.look || [0, 1.4, 0])));
if (S.camera?.roll) cam.rotation.z += deg(S.camera.roll);
renderer.render(scene, cam);
window.DONE = true;
