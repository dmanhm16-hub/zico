// Reads lights, sky, fog, focus and exposure from the film and hands them to the engine.
(async () => {
  const { LM, WET } = await import('/light.js'), f = window.film, R = f.renderer, S = f.scene; let hemi, sun, fill, pts = [], focus = 10, soft = 0, inner = null;
  S.traverse(o => { if (o.isHemisphereLight) hemi = o; else if (o.isDirectionalLight) { if (o.castShadow) sun = o; else fill = o; } else if (o.isPointLight) pts.push(o); });
  // the browser no longer has to draw anything itself
  R.render = () => {}; R.copyFramebufferToTexture = t => { if (rtx.inner) rtx.inner(t); }; f.lens.finish = (c, a, k) => { focus = a; soft = k; };
  const v = (o, k = 1) => [o.r * k, o.g * k, o.b * k], dir = l => { const d = l.position.clone().sub(l.target.position).normalize(); return [d.x, d.y, d.z]; };
  rtx.opt.unlit = m => m.blending === 2 || !m.map || m.isSpriteMaterial || m === f.W.screenM || !!m.userData.rt?.board; rtx.opt.street = f.W.roadM; rtx.opt.skip = o => o === f.W.sky || (o.material.color && o.material.isMeshBasicMaterial && o.material.color.getHex() === 0x0a0820);
  window.TUNE = { sky: .78, gnd: .6, flat: .1, warm: .6, sun: 1.12, sunR: .03, fill: 1.25, pts: 1, em: 1 };
  // a film that takes colours away sets W.drain = { in: [12 hues], out: [12 hues], p: [x, y, z], r, s }
  const ALL = Array(12).fill(1), drain = () => { const d = f.W.drain; return d ? [...d.in, ...d.out, ...d.p, d.r, d.s, 1] : [...ALL, ...ALL, 0, 0, 0, 1, 1, 0]; };
  window.look = () => {
    const T = f.W.clean ? { ...TUNE, warm: .1, gnd: .8 } : TUNE, warm = (c, k) => [c.r + (fill.color.r - c.r) * T.warm, c.g + (fill.color.g - c.g) * T.warm, c.b + (fill.color.b - c.b) * T.warm].map(x => x * k), u = f.W.sky.material.uniforms, hi = hemi.intensity / .56, fog = S.fog;
    const env = [...v(u.a.value), ...v(u.b.value), ...warm(hemi.color, 1), ...v(hemi.groundColor, T.gnd), T.sky * hi, ...dir(sun), ...v(sun.color, sun.intensity * T.sun), T.sunR, ...v(fog.color), fog.near, fog.far,
      ...[0, 1].flatMap(i => pts[i].position.toArray()), ...[0, 1].flatMap(i => v(pts[i].color, pts[i].intensity * T.pts)), ...[0, 1].map(i => pts[i].intensity > 0 ? pts[i].distance || 60 : 0), 0, 8,
      ...dir(fill), ...v(fill.color, fill.intensity * T.fill), .35, ...warm(hemi.color, T.flat * hi), LM.cut.value, f.W.town.visible ? WET.kR.value : 0, ...drain()];
    return { env, look: f.W.clean ? [R.toneMappingExposure, .08, .05, 1.12, focus, 0, .06, 0] : [R.toneMappingExposure, .34, .26, 1.1, focus, soft, .3, 0] };
  };
  window.rtReady = true;
})();
