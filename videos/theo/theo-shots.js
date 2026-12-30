// The character sheet of Theo: one picture per second.
export function story(A) {
  const { W, mood, look, focus, THREE } = A, { sin, cos, PI, abs } = Math, T = W.theos, L = [], X = 900, Z = 900;
  const H = (i, k) => { const v = sin(i * 127.1 + k * 311.7 + 3.3) * 43758.5453; return v - Math.floor(v); };
  const shot = f => { const i = L.length; L.push([i, () => f(i)]); };
  const put = (q, x, y, z, ry, f, s = 'ask') => { q.at(x, y, z, ry); q.root.visible = true; q.face(f); q.gaze = 0; q.sign(s); q.live = () => q.face(f); return q; };
  const frog = (x, y, z, s) => { const d = W.duck; for (const o of [W.S.winter.wool, W.S.food.crumbs, W.S.train.wool]) if (o) o.visible = false; d.root.visible = true; d.root.position.set(x, y, z); d.root.scale.setScalar(s); return d; };
  const studio = () => { mood('studio'); W.town.visible = W.clouds.visible = W.bell.visible = W.bunting.visible = false; W.hands.forEach(h => { h.root.visible = false; }); W.floor.visible = true; W.floor.position.set(X, 0, Z); focus(X, 1.5, Z, 8); };
  const arm = (q, l, r, ll = 0, rl = 0) => { q.armL.rotation.set(...l); q.armR.rotation.set(...r); q.armL.low.rotation.x = ll; q.armR.low.rotation.x = rl; };
  const think = q => { arm(q, [-.5, 0, -.1], [-1.5, 0, -.35], -1.2, -1.5); };
  // 0-3: from all sides
  for (const a of [.45, 0, PI / 2, PI]) shot(() => { studio(); const q = put(T[0], X, 0, Z, a, 'theory'); if (a === .45) { arm(q, [-.15, 0, -.5], [0, 0, 2.5], -.6, -.2); q.body.rotation.z = -.04; } look(X, 1.95, Z + 9.4, X, 1.72, Z, 32); });
  // 4-11: eight faces
  const F = [['theory', 'ask', 0], ['idea', 'ask', 1], ['math', 'dots', 2], ['proud', 'ask', 3], ['oops', 'bang', 4], ['panic', 'bang', 5], ['fried', 'zap', 6], ['regret', 'dots', 7]];
  for (const [f, s, k] of F) shot(() => { studio(); const q = put(T[0], X, 0, Z, 0, f, s); q.neck.rotation.set(0, .12, 0);
    if (k === 0) arm(q, [-.3, 0, -.15], [-2.0, 0, .25], -.6, -.9); if (k === 1) arm(q, [0, 0, -2.5], [0, 0, 2.5]); if (k === 2) arm(q, [-.3, 0, -.1], [-2.2, 0, .1], -.4, -1.1); if (k === 3) { arm(q, [.2, 0, -.7], [.2, 0, .7], -1.6, -1.6); q.neck.rotation.x = -.14; } if (k === 4) { arm(q, [-.2, 0, -.9], [-.2, 0, .9], -1.7, -1.7); q.neck.rotation.z = .1; } if (k === 5) arm(q, [-2.7, 0, -.3], [-2.7, 0, .3], -.9, -.9); if (k === 6) { q.neck.rotation.z = -.16; arm(q, [0, 0, -.3], [0, 0, .12]); } if (k === 7) q.neck.rotation.set(.06, .12, 0);
    look(X, 2.6, Z + 5.1, X, 2.62, Z, 34); });
  const RING = [W.fountain, W.kiosk, W.cart, ...W.tables, ...W.benches], town = (m, keep = []) => { mood(m); RING.forEach(q => { q.visible = keep.includes(q); }); W.bunting.visible = false; };
  const other = (q, x, z, ry, f, y = 0) => { q.at(x, y, z, ry); q.root.visible = true; q.face(f); return q; };
  // 12: too big for the town
  shot(() => { town('day', [W.fountain]); const q = put(T[0], 0, 0, -16, 0, 'oops', 'bang'); q.root.scale.setScalar(6.4); arm(q, [-.2, 0, -.9], [-.2, 0, .9], -1.7, -1.7); q.neck.rotation.x = .22; other(W.guy, -1.6, 9, PI + .3, 'shock'); arm(W.guy, [0, 0, -2.6], [0, 0, 2.6]); other(W.gran, 1.4, 9.6, PI - .2, 'shock'); focus(0, 8, 0, 34); look(0, 1.5, 19, 0, 11.4, -8, 58); });
  // 13: the moon comes closer
  shot(() => { town('mid', [W.fountain]); W.moonB.visible = true; W.moonB.position.set(2, 27, -34); W.moonB.scale.setScalar(17); W.moonB.rotation.set(.2, .6, .1); const q = put(T[0], -.2, 0, 9.4, .25, 'panic', 'bang'); arm(q, [-2.7, 0, -.3], [-2.7, 0, .3], -.9, -.9); focus(0, 2, 9, 26); A.light(0, -2, 4, 13, 2.2, 0xffe0b0, 14); look(.4, 1.5, 15.2, 0, 5.2, 2, 58); });
  // 14: frozen, only the lock looks out
  shot(() => { town('blizz'); const q = put(T[0], 0, 0, 9, .15, 'regret', 'ask'); W.iceB.visible = true; W.iceB.position.set(0, 1.18, 9.02); W.iceB.rotation.y = .1; for (let i = 0; i < 240; i++) W.S.winter.rSnow.put((H(i, 1) - .5) * 14, H(i, 2) * 8, 2 + H(i, 3) * 10.5, 0, 0, 0, .5 + H(i, 4)); focus(0, 2, 9, 16); A.light(0, -2, 3.4, 12.4, 2, 0xffe0b0, 12); look(.3, 2.0, 15.6, 0, 1.95, 9, 36); });
  // 15: as small as an ant
  shot(() => { town('day'); const d = frog(1.2, 0, 4.4, 5.2); d.root.rotation.set(0, -.25, 0); const q = put(T[0], -1.05, 0, 10.2, .35, 'oops', 'bang'); arm(q, [-.2, 0, -.9], [-.2, 0, .9], -1.7, -1.7); focus(0, 2, 8, 18); look(-.9, 1.1, 16.4, -.1, 2.9, 7, 46); });
  // 16: everybody is Theo
  shot(() => { town('day', [W.fountain]); const M = [['theory', 'ask'], ['panic', 'bang'], ['idea', 'ask'], ['math', 'dots'], ['proud', 'ask'], ['oops', 'bang'], ['fried', 'zap'], ['idea', 'bang'], ['regret', 'dots'], ['theory', 'ask']], P = [[0, 10], [-1.5, 7.9], [1.5, 7.9], [-3.3, 4.6], [-.95, 4.8], [1.25, 4.8], [3.4, 4.6], [-2.2, 1.6], [.2, 1.4], [2.6, 1.6]]; T.forEach((q, i) => { put(q, P[i][0], 0, P[i][1], -P[i][0] * .06, ...M[i]); if (i % 3 === 1) arm(q, [-2.7, 0, -.3], [-2.7, 0, .3], -.9, -.9); if (i % 3 === 2) arm(q, [0, 0, -2.5], [0, 0, 2.5]); }); arm(T[0], [-.3, 0, -.15], [-2.0, 0, .25], -.6, -.9); focus(0, 2, 7, 18); look(0, 4.4, 18.4, 0, 1.9, 6.6, 46); });
  // 17: no gravity
  shot(() => { town('gold', [W.fountain]); const q = put(T[0], .75, 6.1, 10.6, .2, 'idea', 'ask'); q.root.rotation.set(-.1, .2, 2.7); arm(q, [0, 0, -2.0], [0, 0, 1.9]); q.legL.rotation.x = -.6; q.legR.rotation.x = .5; const g = other(W.gran, 2.1, 4, -.3, 'happy', 4.6); g.root.rotation.z = -.5; arm(g, [0, 0, -1.6], [0, 0, 1.6]); const m = other(W.guy, -3, 3, .4, 'shock', 2.8); m.root.rotation.z = .7; arm(m, [0, 0, -2], [0, 0, 2]); const d = frog(1.3, 2.3, 9.8, .9); d.root.rotation.set(.2, -.3, .4); W.tables.slice(0, 2).forEach((o, i) => { o.visible = true; o.position.set(i ? 4 : -4.4, i ? 6.8 : 7.6, 0); o.rotation.set(.5, i, .6); }); focus(0, 4, 9, 20); look(0, 1.9, 17.6, 0, 4.5, 6, 50); });
  return L;
}
