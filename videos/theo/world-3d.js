/**
 * Goopie Style — Reusable Deterministic Blocky Toy-Box 3D Kit (Three.js)
 * Classic R6 glossy-plastic characters, oversized-eye mascot pet, swappable
 * 2D comic faces, mood lighting switcher (day/sunset/night/noir/alarm),
 * volumetric god-rays, and deterministic particle/speed-line helpers.
 */

export function seededRand(seed) {
  let s = seed >>> 0;
  return () => {
    s = (s * 1664525 + 1013904223) >>> 0;
    return s / 4294967296;
  };
}

export function clamp01(v) { return Math.max(0, Math.min(1, v)); }
export function lerp(a, b, t) { return a + (b - a) * t; }
export function easeOutBack(x) {
  const c1 = 1.70158, c3 = c1 + 1;
  return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
}
export function easeInOutCubic(x) {
  return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
}

/** 10 cached 2D comic face textures for expressive line-by-line acting */
export function createBlockyFaces(THREE) {
  const names = ['happy', 'smile', 'shock', 'gasp', 'angry', 'sad', 'deadpan', 'smug', 'worried', 'blink'];
  const out = {};
  for (const name of names) {
    const c = document.createElement('canvas');
    c.width = 512; c.height = 512;
    const g = c.getContext('2d');
    g.clearRect(0, 0, 512, 512);
    g.lineCap = 'round'; g.lineJoin = 'round';

    const eye = (cx, cy, r = 34, pr = 15) => {
      g.fillStyle = '#ffffff'; g.strokeStyle = '#19191b'; g.lineWidth = 9;
      g.beginPath(); g.arc(cx, cy, r, 0, Math.PI * 2); g.fill(); g.stroke();
      g.fillStyle = '#19191b';
      g.beginPath(); g.arc(cx, cy + 2, pr, 0, Math.PI * 2); g.fill();
      g.fillStyle = '#ffffff';
      g.beginPath(); g.arc(cx - pr * 0.35, cy - pr * 0.3, pr * 0.32, 0, Math.PI * 2); g.fill();
    };

    if (name === 'happy') {
      g.strokeStyle = '#19191b'; g.lineWidth = 14;
      g.beginPath(); g.arc(172, 224, 30, Math.PI * 1.1, Math.PI * 1.9); g.stroke();
      g.beginPath(); g.arc(340, 224, 30, Math.PI * 1.1, Math.PI * 1.9); g.stroke();
      g.fillStyle = '#a4243b'; g.lineWidth = 10;
      g.beginPath(); g.arc(256, 310, 52, 0, Math.PI); g.closePath(); g.fill(); g.stroke();
    } else if (name === 'smile') {
      eye(172, 220, 32, 16); eye(340, 220, 32, 16);
      g.strokeStyle = '#19191b'; g.lineWidth = 12;
      g.beginPath(); g.arc(256, 286, 48, 0.15 * Math.PI, 0.85 * Math.PI); g.stroke();
    } else if (name === 'shock') {
      eye(172, 212, 42, 10); eye(340, 212, 42, 10);
      g.fillStyle = '#731e2c'; g.strokeStyle = '#19191b'; g.lineWidth = 11;
      g.beginPath(); g.ellipse(256, 336, 42, 52, 0, 0, Math.PI * 2); g.fill(); g.stroke();
    } else if (name === 'gasp') {
      eye(172, 216, 36, 13); eye(340, 216, 36, 13);
      g.fillStyle = '#731e2c'; g.strokeStyle = '#19191b'; g.lineWidth = 10;
      g.beginPath(); g.ellipse(256, 332, 28, 34, 0, 0, Math.PI * 2); g.fill(); g.stroke();
    } else if (name === 'angry') {
      eye(172, 228, 28, 13); eye(340, 228, 28, 13);
      g.strokeStyle = '#19191b'; g.lineWidth = 15;
      g.beginPath(); g.moveTo(126, 174); g.lineTo(208, 200); g.stroke();
      g.beginPath(); g.moveTo(386, 174); g.lineTo(304, 200); g.stroke();
      g.lineWidth = 12;
      g.beginPath(); g.moveTo(212, 326); g.lineTo(300, 326); g.stroke();
    } else if (name === 'sad') {
      eye(172, 226, 30, 14); eye(340, 226, 30, 14);
      g.strokeStyle = '#19191b'; g.lineWidth = 12;
      g.beginPath(); g.moveTo(138, 184); g.lineTo(200, 166); g.stroke();
      g.beginPath(); g.moveTo(374, 184); g.lineTo(312, 166); g.stroke();
      g.beginPath(); g.arc(256, 356, 40, Math.PI * 1.15, Math.PI * 1.85); g.stroke();
    } else if (name === 'deadpan') {
      g.strokeStyle = '#19191b'; g.lineWidth = 13;
      g.beginPath(); g.moveTo(138, 224); g.lineTo(208, 224); g.stroke();
      g.beginPath(); g.moveTo(304, 224); g.lineTo(374, 224); g.stroke();
      g.beginPath(); g.moveTo(216, 328); g.lineTo(296, 328); g.stroke();
    } else if (name === 'smug') {
      eye(172, 226, 26, 13); eye(340, 226, 26, 13);
      g.fillStyle = '#f5cfa8';
      g.fillRect(138, 194, 68, 26); g.fillRect(306, 194, 68, 26);
      g.strokeStyle = '#19191b'; g.lineWidth = 12;
      g.beginPath(); g.moveTo(140, 220); g.lineTo(204, 220); g.stroke();
      g.beginPath(); g.moveTo(308, 220); g.lineTo(372, 220); g.stroke();
      g.beginPath(); g.moveTo(216, 328); g.quadraticCurveTo(268, 344, 304, 304); g.stroke();
    } else if (name === 'worried') {
      eye(172, 222, 32, 14); eye(340, 222, 32, 14);
      g.strokeStyle = '#19191b'; g.lineWidth = 11;
      g.beginPath(); g.moveTo(142, 178); g.lineTo(204, 166); g.stroke();
      g.beginPath(); g.moveTo(370, 178); g.lineTo(308, 166); g.stroke();
      g.beginPath();
      g.moveTo(206, 330); g.quadraticCurveTo(232, 314, 256, 330); g.quadraticCurveTo(280, 346, 306, 330);
      g.stroke();
    } else if (name === 'blink') {
      g.strokeStyle = '#19191b'; g.lineWidth = 13;
      g.beginPath(); g.moveTo(140, 230); g.lineTo(206, 230); g.stroke();
      g.beginPath(); g.moveTo(306, 230); g.lineTo(372, 230); g.stroke();
      g.beginPath(); g.arc(256, 300, 36, 0.2 * Math.PI, 0.8 * Math.PI); g.stroke();
    }

    const tex = new THREE.CanvasTexture(c);
    tex.colorSpace = THREE.SRGBColorSpace;
    out[name] = tex;
  }
  return out;
}

/** Star emblem chest texture for hero silhouette recognition */
export function createStarShirtTexture(THREE, { bg = '#1e90ff', circle = '#104e9e', star = '#ffd93b' } = {}) {
  const c = document.createElement('canvas');
  c.width = 512; c.height = 512;
  const g = c.getContext('2d');
  g.fillStyle = bg; g.fillRect(0, 0, 512, 512);
  g.fillStyle = circle;
  g.beginPath(); g.arc(256, 260, 138, 0, Math.PI * 2); g.fill();
  g.fillStyle = star;
  g.beginPath();
  for (let i = 0; i < 10; i++) {
    const r = i % 2 === 0 ? 110 : 48;
    const a = (i * Math.PI) / 5 - Math.PI / 2;
    const x = 256 + Math.cos(a) * r, y = 264 + Math.sin(a) * r;
    i === 0 ? g.moveTo(x, y) : g.lineTo(x, y);
  }
  g.closePath(); g.fill();
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

/** Glossy toy-plastic blocky R6 character rig */
export function createBlockyCharacter(THREE, { shirtColor = 0x1e90ff, pantsColor = 0x243b6b, shoeColor = 0xd92626, useStarBadge = true } = {}) {
  const root = new THREE.Group();
  const skinMat = new THREE.MeshStandardMaterial({ color: 0xf5cfa8, roughness: 0.34, metalness: 0.02 });
  const shirtMat = useStarBadge
    ? new THREE.MeshStandardMaterial({ map: createStarShirtTexture(THREE), roughness: 0.32, metalness: 0.02 })
    : new THREE.MeshStandardMaterial({ color: shirtColor, roughness: 0.32, metalness: 0.02 });
  const sleeveMat = new THREE.MeshStandardMaterial({ color: shirtColor, roughness: 0.32 });
  const pantsMat = new THREE.MeshStandardMaterial({ color: pantsColor, roughness: 0.36 });
  const shoeMat = new THREE.MeshStandardMaterial({ color: shoeColor, roughness: 0.28 });
  const hairMat = new THREE.MeshStandardMaterial({ color: 0x6b3f22, roughness: 0.38 });

  // Blocky R6 torso
  const torso = new THREE.Mesh(new THREE.BoxGeometry(1.5, 1.5, 0.78), shirtMat);
  torso.position.y = 2.25; torso.castShadow = true;
  root.add(torso);

  // Smooth rounded-cylinder head (~1:2.6 head-to-body ratio)
  const headGroup = new THREE.Group();
  headGroup.position.y = 3.55;
  const headMesh = new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.62, 1.05, 24), skinMat);
  headMesh.castShadow = true;
  headGroup.add(headMesh);
  const headTop = new THREE.Mesh(new THREE.SphereGeometry(0.62, 24, 10, 0, Math.PI * 2, 0, Math.PI * 0.35), skinMat);
  headTop.position.y = 0.22; headGroup.add(headTop);

  // Stylized spiky hair cap
  const hairBase = new THREE.Mesh(new THREE.SphereGeometry(0.68, 16, 10, 0, Math.PI * 2, 0, Math.PI * 0.48), hairMat);
  hairBase.position.y = 0.22; headGroup.add(hairBase);
  const spikeGeo = new THREE.ConeGeometry(0.20, 0.50, 6);
  for (const [x, y, z, rx, rz] of [
    [-0.36, 0.68, 0.14, 0.3, 0.5], [-0.08, 0.78, 0.2, 0.25, 0.1],
    [0.24, 0.72, 0.12, 0.2, -0.45], [0.46, 0.58, -0.05, -0.1, -0.75],
    [-0.48, 0.56, -0.08, -0.15, 0.75],
  ]) {
    const sp = new THREE.Mesh(spikeGeo, hairMat);
    sp.position.set(x, y, z); sp.rotation.set(rx, 0, rz);
    headGroup.add(sp);
  }

  // Swappable 2D comic face decal
  const faces = createBlockyFaces(THREE);
  const faceMat = new THREE.MeshBasicMaterial({ map: faces.smile, transparent: true, depthWrite: false });
  const facePlane = new THREE.Mesh(new THREE.PlaneGeometry(1.18, 1.18), faceMat);
  facePlane.position.set(0, -0.02, 0.63);
  headGroup.add(facePlane);
  root.add(headGroup);

  // Blocky arms (short sleeve + skin forearm)
  const mkArm = (side) => {
    const pivot = new THREE.Group();
    pivot.position.set(side * 1.12, 2.86, 0);
    const upper = new THREE.Mesh(new THREE.BoxGeometry(0.72, 0.72, 0.72), sleeveMat);
    upper.position.y = -0.22; upper.castShadow = true; pivot.add(upper);
    const hand = new THREE.Mesh(new THREE.BoxGeometry(0.68, 0.92, 0.68), skinMat);
    hand.position.y = -0.96; hand.castShadow = true; pivot.add(hand);
    return pivot;
  };
  const armL = mkArm(-1), armR = mkArm(1);
  root.add(armL, armR);

  // Blocky legs + sneakers
  const mkLeg = (side) => {
    const pivot = new THREE.Group();
    pivot.position.set(side * 0.38, 1.5, 0);
    const leg = new THREE.Mesh(new THREE.BoxGeometry(0.72, 1.32, 0.74), pantsMat);
    leg.position.y = -0.66; leg.castShadow = true; pivot.add(leg);
    const shoe = new THREE.Mesh(new THREE.BoxGeometry(0.74, 0.24, 0.88), shoeMat);
    shoe.position.set(0, -1.38, 0.06); pivot.add(shoe);
    return pivot;
  };
  const legL = mkLeg(-1), legR = mkLeg(1);
  root.add(legL, legR);

  return {
    root, headGroup, armL, armR, legL, legR,
    setFace(name) {
      if (faces[name] && faceMat.map !== faces[name]) {
        faceMat.map = faces[name];
        faceMat.needsUpdate = true;
      }
    },
  };
}

/** Cute oversized-eye green frog sidekick mascot */
export function createFrogMascot(THREE, { crown = false } = {}) {
  const g = new THREE.Group();
  const mat = new THREE.MeshStandardMaterial({ color: 0x39c94a, roughness: 0.28 });
  const belly = new THREE.Mesh(new THREE.SphereGeometry(0.32, 14, 12), new THREE.MeshStandardMaterial({ color: 0xd9f99d, roughness: 0.35 }));
  belly.position.set(0, 0.26, 0.08); belly.scale.set(0.95, 0.75, 0.75); g.add(belly);
  const body = new THREE.Mesh(new THREE.SphereGeometry(0.36, 16, 12), mat);
  body.position.y = 0.28; body.scale.set(1.05, 0.85, 0.95); g.add(body);
  for (const sx of [-0.19, 0.19]) {
    const bump = new THREE.Mesh(new THREE.SphereGeometry(0.16, 12, 10), mat);
    bump.position.set(sx, 0.56, 0.14); g.add(bump);
    const white = new THREE.Mesh(new THREE.SphereGeometry(0.12, 12, 10), new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.15 }));
    white.position.set(sx, 0.57, 0.23); g.add(white);
    const pupil = new THREE.Mesh(new THREE.SphereGeometry(0.065, 10, 8), new THREE.MeshStandardMaterial({ color: 0x111111, roughness: 0.1 }));
    pupil.position.set(sx, 0.57, 0.31); g.add(pupil);
  }
  if (crown) {
    const c = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.10, 0.14, 6), new THREE.MeshStandardMaterial({ color: 0xffd93b, emissive: 0xa16207, emissiveIntensity: 0.35, metalness: 0.8, roughness: 0.25 }));
    c.position.set(0, 0.70, 0.08); g.add(c);
  }
  return g;
}

/** Lighting mood preset switcher (day | sunset | night | noir | alarm) */
export function applyMood(THREE, scene, hemi, keyLight, mood) {
  const presets = {
    day:    { bg: 0x3673bb, fog: 0x6ea3de, hemiSky: 0xd9ecff, hemiGnd: 0x66aa44, hemiI: 1.0, keyCol: 0xfff8e6, keyI: 1.45 },
    sunset: { bg: 0x9b5a7c, fog: 0xd88855, hemiSky: 0xffb37a, hemiGnd: 0x4f3057, hemiI: 0.9, keyCol: 0xffae52, keyI: 1.55 },
    night:  { bg: 0x0f1749, fog: 0x1a2666, hemiSky: 0x4f67aa, hemiGnd: 0x181c36, hemiI: 0.55, keyCol: 0xcfe0ff, keyI: 0.95 },
    noir:   { bg: 0x1b1a29, fog: 0x262f48, hemiSky: 0x3b4b6b, hemiGnd: 0x14141c, hemiI: 0.45, keyCol: 0xffd98a, keyI: 0.9 },
    alarm:  { bg: 0x3c0f15, fog: 0x70161e, hemiSky: 0xff5a5a, hemiGnd: 0x22080a, hemiI: 0.7, keyCol: 0xff3b30, keyI: 1.6 },
  };
  const p = presets[mood] || presets.day;
  scene.background.setHex(p.bg);
  scene.fog.color.setHex(p.fog);
  hemi.color.setHex(p.hemiSky);
  hemi.groundColor.setHex(p.hemiGnd);
  hemi.intensity = p.hemiI;
  keyLight.color.setHex(p.keyCol);
  keyLight.intensity = p.keyI;
}

/** Draw radial white anime speed-lines deterministically onto 2D overlay canvas */
export function drawSpeedLines(ctx, intensity = 0, t = 0) {
  ctx.clearRect(0, 0, 1080, 1920);
  if (intensity <= 0.01) return;
  const rng = seededRand(Math.floor(t * 24) + 13);
  ctx.save();
  ctx.translate(540, 960);
  ctx.strokeStyle = `rgba(255,255,255,${intensity * 0.85})`;
  for (let i = 0; i < 42; i++) {
    const a = rng() * Math.PI * 2;
    const r0 = 260 + rng() * 240;
    const r1 = 1100;
    ctx.lineWidth = 2 + rng() * 7;
    ctx.beginPath();
    ctx.moveTo(Math.cos(a) * r0, Math.sin(a) * r0);
    ctx.lineTo(Math.cos(a) * r1, Math.sin(a) * r1);
    ctx.stroke();
  }
  ctx.restore();
}
