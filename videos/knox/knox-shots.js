// The character sheet of Knox: one picture per second.
import { WX, ZP } from './woods.js';
export function story(A) {
  const { W, mood, look, focus, THREE } = A, { sin, cos, PI, abs } = Math, T = W.knoxes, L = [], X = 900, Z = 900;
  const H = (i, k) => { const v = sin(i * 127.1 + k * 311.7 + 3.3) * 43758.5453; return v - Math.floor(v); };
  const shot = f => { const i = L.length; L.push([i, () => f(i)]); };
  const arm = (q, l, r, ll = 0, rl = 0) => { q.armL.rotation.set(...l); q.armR.rotation.set(...r); q.armL.low.rotation.x = ll; q.armR.low.rotation.x = rl; };
  const put = (q, x, y, z, ry, f, lamp = 'fine') => { q.at(x, y, z, ry); q.root.visible = true; q.face(f); q.gaze = 0; q.lamp(lamp); q.live = () => q.face(f); return q; };
  // the cup stands upright whatever he does. Call it last, after the pose
  const cup = (q, side = 'armR', o = {}) => { const { up = -.1, out = .52, tilt = 0, flip = 0 } = o, c = W.cups[T.indexOf(q)], s = q.root.scale.x; q.root.updateMatrixWorld(true); const p = q[side].low.localToWorld(new THREE.Vector3(0, -.62, out)); c.visible = true; c.scale.setScalar(s * 1.5); c.position.copy(p); c.position.y += up * s; c.rotation.set(0, q.root.rotation.y, tilt + flip); return c; };
  const hold = q => { arm(q, [.12, 0, -.1], [-.75, 0, .16], -.3, -1.15); return cup(q); }, sip = q => { arm(q, [.12, 0, -.1], [-1.25, 0, -.42], -.3, -1.0); };
  const studio = () => { mood('studio'); W.town.visible = W.clouds.visible = W.bell.visible = W.bunting.visible = false; W.hands.forEach(h => { h.root.visible = false; }); W.floor.visible = true; W.floor.position.set(X, 0, Z); focus(X, 1.5, Z, 8); };
  for (const a of [.42, 0, PI / 2, PI]) shot(() => { studio(); const q = put(T[0], X, 0, Z, a, 'cool'); if (a === .42) { q.neck.rotation.set(.05, -.12, .06); hold(q); } const dx = a === .42 ? .55 : 0; look(X + dx, 1.75, Z + 8.6, X + dx, 1.5, Z, 30); });
  // eight faces
  const F = [['cool', 'fine'], ['side', 'fine'], ['brow', 'hmm'], ['smirk', 'fine'], ['sip', 'fine'], ['huh', 'hmm'], ['twitch', 'bad'], ['shook', 'bad']];
  F.forEach(([f, l], k) => shot(() => { studio(); const q = put(T[0], X, 0, Z, 0, f, l); q.neck.rotation.set(0, .1, 0);
    if (k === 1) q.neck.rotation.set(0, -.3, 0); if (k === 2) q.neck.rotation.z = .08; if (k === 3) { q.neck.rotation.set(-.08, .2, .06); arm(q, [.2, 0, -.6], [-.3, 0, .2], -1.3, -.4); }
    if (k === 4) { q.neck.rotation.set(.04, .05, 0); arm(q, [.1, 0, -.1], [-.95, 0, -.62], -.2, -.35); const c = W.cups[0]; c.visible = true; c.scale.setScalar(.9); c.position.set(X + .1, .66, Z + .82); c.rotation.set(-.24, 0, .04); } if (k === 7) arm(q, [-2.7, 0, -.35], [-2.7, 0, .35], -.9, -.9);
    look(X, 2.12, Z + 4.7, X, 2.06, Z, 28); }));
  const RING = [W.fountain, W.kiosk, W.cart, ...W.tables, ...W.benches], town = (m, keep = []) => { mood(m); RING.forEach(q => { q.visible = keep.includes(q); }); W.bunting.visible = false; };
  const other = (q, x, z, ry, f, y = 0) => { q.at(x, y, z, ry); q.root.visible = true; q.face(f); q.live = () => q.face(f); return q; }, run = (q, ph) => { q.run(ph); arm(q, [-2.7, 0, -.3], [-2.7, 0, .3], -.6, -.6); };
  const frog = (x, y, z, s) => { const d = W.duck; for (const o of [W.S.winter.wool, W.S.food.crumbs, W.S.train.wool]) if (o) o.visible = false; d.root.visible = true; d.root.position.set(x, y, z); d.root.scale.setScalar(s); return d; };
  // 12: the moon comes closer
  shot(() => { town('mid', [W.fountain]); W.moonB.visible = true; W.moonB.position.set(2, 27, -34); W.moonB.scale.setScalar(17); W.moonB.rotation.set(.2, .6, .1); const q = put(T[0], -.35, 0, 10.6, .12, 'cool'); hold(q); run(other(W.guy, 1.9, 7.4, .6, 'shock'), 1); run(other(W.gran, -1.9, 6.2, -.3, 'shock'), 2.4); run(other(W.mayor, .9, 4.4, .3, 'shock'), 3.4); focus(0, 2, 9, 26); A.light(0, -2, 4, 14, 2.4, 0xffe8c8, 14); look(.2, 1.7, 16, 0, 4.5, 2, 56); });
  // 13: something stands behind him
  shot(() => { mood('chase'); W.town.visible = W.clouds.visible = W.bell.visible = W.bunting.visible = false; W.hands.forEach(h => { h.root.visible = false; }); W.place('path'); W.beast.on(WX + .1, 0, ZP - .6, 0, 4.4, { t: 1, lookx: 0, looky: -.9 }); const q = put(T[0], WX - .55, 0, ZP + 3.6, .12, 'side'); q.neck.rotation.y = -.2; hold(q); focus(WX, 2, ZP + 2, 16); look(WX, 1.5, ZP + 9.4, WX, 2.9, ZP, 50); });
  // 14: no gravity
  shot(() => { town('gold', [W.fountain]); const q = put(T[0], .4, 5.0, 11.2, .1, 'cool'); q.root.rotation.set(0, .1, PI - .22); q.legL.rotation.x = -.4; q.legR.rotation.x = .3; arm(q, [0, 0, -.5], [-.75, 0, .3], -.4, -1.1); cup(q, 'armR', { up: .1, flip: PI - .22 }); const g = other(W.gran, 2.5, 4.4, -.3, 'shock', 6); g.root.rotation.z = -.5; arm(g, [0, 0, -2.2], [0, 0, 2.2]); const m = other(W.guy, -2.7, 4.6, .4, 'shock', 1.6); m.root.rotation.z = .7; arm(m, [0, 0, -2], [0, 0, 2]); const d = frog(1.75, 1.6, 9.8, .8); d.root.rotation.set(.2, -.3, .4); W.tables.slice(0, 2).forEach((o, i) => { o.visible = true; o.position.set(i ? 4 : -4.4, i ? 3.8 : 7.6, 0); o.rotation.set(.5, i, .6); }); A.light(0, -.8, 3.2, 14, 2.4, 0xfff0d8, 9); focus(0, 4, 9, 20); look(0, 1.9, 17.6, 0, 3.9, 6, 48); });
  // 15: everybody is Knox, nobody cares
  shot(() => { town('day', [W.fountain]); const P = [[0, 10], [-1.5, 7.9], [1.5, 7.9], [-3.3, 4.6], [-.95, 4.8], [1.25, 4.8], [3.4, 4.6], [-2.2, 1.6], [.2, 1.4], [2.6, 1.6]]; T.forEach((q, i) => { put(q, P[i][0], 0, P[i][1], -P[i][0] * .06, i === 0 ? 'side' : i === 2 ? 'smirk' : 'cool'); hold(q); }); focus(0, 2, 7, 18); look(0, 4.2, 18, 0, 1.6, 6.8, 44); });
  // 16: as small as an ant
  shot(() => { town('day'); const d = frog(1.3, 0, 4.4, 5.2); d.root.rotation.set(0, -.25, 0); const q = put(T[0], -1.0, 0, 10.2, .25, 'brow', 'hmm'); q.neck.rotation.y = .25; hold(q); focus(0, 2, 8, 18); look(-.9, 1.1, 16.4, -.1, 2.9, 7, 46); });
  // 17: frozen, the cup is not
  shot(() => { town('blizz'); const q = put(T[0], 0, 0, 9, 0, 'cool', 'hmm'); W.iceB.visible = true; W.iceB.position.set(0, 1.38, 9.02); W.iceB.rotation.y = .06; arm(q, [0, 0, -.1], [0, 0, .1]); const c = W.cups[0]; c.visible = true; c.scale.setScalar(.95); c.position.set(.45, 2.88, 9.1); c.rotation.set(0, 0, 0); for (let i = 0; i < 240; i++) W.S.winter.rSnow.put((H(i, 1) - .5) * 14, H(i, 2) * 8, 2 + H(i, 3) * 10.5, 0, 0, 0, .5 + H(i, 4)); focus(0, 2, 9, 16); A.light(0, -2, 3.4, 12.8, 3, 0xffecd0, 12); look(.3, 2.2, 16.4, 0, 2.15, 9, 36); });
  // ---------- the clean look: white light, sharp blocks, wide lens, one new place a picture ----------
  const roam = (q, l, r) => arm(q, l, r, 0, 0);
  // 18: the hook. The moon is right there, he is late for fries
  shot(() => { town('clear', [W.fountain]); W.moonB.visible = true; W.moonB.position.set(9, 50, -78); W.moonB.scale.setScalar(33); W.moonB.rotation.set(.2, .6, .1); const q = put(T[0], -.55, 0, 11.2, .16, 'side'); q.legL.rotation.x = -.7; q.legR.rotation.x = .6; q.body.rotation.x = .1; q.gaze = 1; hold(q); q.armL.rotation.set(.8, 0, -.2); run(other(W.guy, 1.9, 8.2, .5, 'shock'), 1); run(other(W.gran, -2.4, 7.0, -.3, 'shock'), 2.4); run(other(W.mayor, .7, 5.2, .2, 'shock'), 3.4); focus(0, 2, 9, 26); look(.15, 1.0, 16.2, .1, 3.4, 5, 60, .04); });
  // 19: close, wide lens, a hand at the camera
  shot(() => { town('clear', [W.fountain]); const q = put(T[0], .1, 0, 11, -.12, 'brow', 'hmm'); q.neck.rotation.set(0, .16, .06); arm(q, [-1.42, .1, .06], [.1, 0, .1]); hold(q); q.armL.rotation.set(-1.4, 0, -.12); q.armL.low.rotation.x = 0; run(other(W.gran, 2.4, 6.4, -.5, 'shock'), 1.4); focus(0, 2, 9, 20); look(-.35, 1.9, 14.3, .05, 1.75, 11, 58, -.06); });
  // 20: classroom
  shot(() => { mood('indoor'); W.town.visible = W.clouds.visible = false; W.classroom.visible = true; const q = put(T[0], 200, .1, 1.75, PI, 'cool'); q.sit(1.4); q.root.position.y = -.12; arm(q, [-1.1, 0, .1], [-1.1, 0, -.1]); const c = W.cups[0]; c.visible = true; c.scale.setScalar(.9); c.position.set(200.55, 1.12, .3); c.position.z = .35; c.rotation.set(0, 0, 0); c.position.x = 200.6; run(other(W.guy, 202.6, 5.6, PI + .3, 'shock'), 1); run(other(W.gran, 197.6, 6.2, PI - .3, 'shock'), 2.6); focus(200, 2, 1, 14); look(199.2, 2.3, -3.0, 200.1, 1.55, 2.2, 58, .04); });
  return L;
}
