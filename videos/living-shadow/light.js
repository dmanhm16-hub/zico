// Light computed once by Blender Cycles (tools/bake.py) and laid over the town:
// SKY = open-sky light with colour bounce, SUN = low sun bouncing between walls and road, LAMP = the lantern pools at night.
import * as THREE from './assets/vendor/three.module.js';
// every still, solid mesh of the town, always in the same order
export function still(W) {
  const L = [], skip = new Set([W.bunting, W.flowers, W.doorGlow, ...W.doors || []]); W.town.updateMatrixWorld(true);
  (function go(o, moving) { if (skip.has(o)) { if (!W.doors?.includes(o)) return; moving = true; } if (o.isMesh && !o.isInstancedMesh && !o.userData.far && !Array.isArray(o.material) && !o.material.transparent && o.geometry.attributes.uv) L.push({ o, moving }); o.children.forEach(c => go(c, moving)); })(W.town, false); return L;
}
export function worldGeo(o, local = false) { const g = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry.clone(); for (const k of Object.keys(g.attributes)) if (!['position', 'normal', 'uv'].includes(k)) g.deleteAttribute(k); if (!local) g.applyMatrix4(o.matrixWorld); return g; }
export const LM = { kS: { value: 1 }, kB: { value: 0 }, kL: { value: 0 }, cB: { value: new THREE.Color(1, .8, .55) }, cut: { value: -99 } };
export async function bakedLight(W, renderer) {
  const tl = new THREE.TextureLoader(), tex = async n => { const t = await tl.loadAsync('./assets/bake/' + n); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; };
  const [S, B, P, uv, ...env] = await Promise.all([tex('sky.jpg'), tex('sun.jpg'), tex('lamp.jpg'), ...['uv.bin', 'env-day.bin', 'env-night.bin'].map(n => fetch('./assets/bake/' + n).then(r => r.arrayBuffer()))]);
  const U = new Uint16Array(uv), list = still(W), mats = new Map(), bins = new Map(); let k = 0;
  const lit = m => { if (mats.has(m)) return mats.get(m); const n = m.clone(); n.userData.src = m; n.onBeforeCompile = s => { Object.assign(s.uniforms, { tS: { value: S }, tB: { value: B }, tP: { value: P }, ...LM });
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec2 uv1; varying vec2 vLm; varying float vZ;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvLm = uv1; vZ = (modelMatrix * vec4(position, 1.)).z;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D tS, tB, tP; uniform float kS, kB, kL, cut; uniform vec3 cB; varying vec2 vLm; varying float vZ;').replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance *= smoothstep(cut - 2., cut + 2., vZ);').replace('#include <lights_fragment_maps>', `#include <lights_fragment_maps>
      { vec3 sk = texture2D(tS, vLm).rgb * 1.25, bn = texture2D(tB, vLm).rgb, lp = texture2D(tP, vLm).rgb; float o = clamp(dot(sk, vec3(.333)), 0., 1.); irradiance = irradiance * mix(vec3(1.), sk, .92) * kS + 3.1416 * (bn * cB * kB + lp * lp * kL * smoothstep(cut - 2., cut + 2., vZ)); iblIrradiance *= mix(vec3(1.), sk, .9); radiance *= mix(.35, 1., o); }`); }; n.customProgramCacheKey = () => 'baked'; mats.set(m, n); return n; };
  for (const { o, moving } of list) { const g = worldGeo(o, moving), n = g.attributes.position.count; const a = new Uint16Array(U.buffer, k * 4, n * 2); k += n; g.setAttribute('uv1', new THREE.BufferAttribute(a.slice(), 2, true)); if (moving) { o.geometry = g; o.material = lit(o.material); continue; }
    const c = g.boundingBox || (g.computeBoundingBox(), g.boundingBox), z = Math.floor((c.min.z + c.max.z) / 2 / 14), x = Math.sign(Math.round((c.min.x + c.max.x) / 24)), key = o.material.uuid + z + ',' + x + o.castShadow; if (!bins.has(key)) bins.set(key, { m: o.material, cast: o.castShadow, l: [] }); bins.get(key).l.push(g); o.removeFromParent(); }
  if (k * 4 !== uv.byteLength) throw new Error(`bake does not match the town: ${k} corners, ${uv.byteLength / 4} baked`);
  for (const { m, cast, l } of bins.values()) { const g = new THREE.BufferGeometry(), n = l.reduce((a, q) => a + q.attributes.position.count, 0); for (const [name, s, T] of [['position', 3, Float32Array], ['normal', 3, Float32Array], ['uv', 2, Float32Array], ['uv1', 2, Uint16Array]]) { const a = new T(n * s); let i = 0; for (const q of l) { a.set(q.attributes[name].array, i); i += q.attributes[name].array.length; } g.setAttribute(name, new THREE.BufferAttribute(a, s, name === 'uv1')); } const o = new THREE.Mesh(g, lit(m)); o.castShadow = cast; o.receiveShadow = true; W.town.add(o); }
  // colours and lamps are changed on the original materials; keep the copies in step
  W.syncLit = () => { for (const [m, n] of mats) { n.color.copy(m.color); n.emissive.copy(m.emissive); n.emissiveIntensity = m.emissiveIntensity; } };
  const pm = new THREE.PMREMGenerator(renderer); return env.map(b => { const t = new THREE.DataTexture(new Uint16Array(b), 512, 256, THREE.RGBAFormat, THREE.HalfFloatType); t.mapping = THREE.EquirectangularReflectionMapping; t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; return pm.fromEquirectangular(t).texture; });
}
