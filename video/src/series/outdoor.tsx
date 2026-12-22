// An open-air set for the series: the deck of a warship at dusk, or an oil field in the desert. Optional props are a
// tent, sheep, a wheelchair (occupied or as a gift), an aeroplane flying over and a derrick with a gusher.
import React from "react";
import * as THREE from "three";
import { M, boxG, canvasTex, coreMat, cylG, sphG, torG } from "../inkbeat/core/kit";
import type { V3 } from "../inkbeat/types";
import { Cutout } from "../gulf/Cutout";
import { NOIR, Shafts } from "../gulf/Dark";
import type { Reg } from "../gulf/DarkFilm";
import { Stamp, WallFlag } from "../gulf/Film";
import { flag } from "./flags";
import { P, act, cl, ease, mix, shoot } from "./scenes";
import type { Act, CamCuts, Preset, SceneOut, StampP } from "./scenes";

const near = (x: number, s: number): Preset => ({ k: [P([x + 0.6 * s, 1.1, 3.9], [x, 1.35, 0], 40, -4 * s), P([x + 0.35 * s, 1.15, 3.4], [x, 1.38, 0], 38, -2 * s)], focus: [x, 1.4, 0], blur: 1.8 });
const CAM9: Record<string, Preset> = {
  wide: { k: [P([-0.7, 1.2, 7.0], [0, 1.6, -0.5], 42, 3), P([0.1, 1.15, 6.1], [0, 1.6, -0.5], 41, 0)], focus: [0, 1.4, -0.2], blur: 1.1 },
  low: { k: [P([-0.9, 0.45, 5.6], [0, 1.65, -0.5], 43, 5), P([-0.5, 0.5, 4.9], [0, 1.65, -0.5], 42, 2)], focus: [0, 1.4, -0.2], blur: 1.3 },
  push: { k: [P([0.4, 1.5, 6.8], [0, 1.6, -0.5], 42, -2), P([0.1, 1.4, 4.9], [0, 1.55, -0.4], 40, 0)], focus: [0, 1.4, -0.2], blur: 1.2 },
  crane: { k: [P([0.2, 1.2, 5.6], [0, 1.5, -0.4], 41, 1), P([0.4, 3.0, 7.6], [0, 1.3, -0.6], 41, 0)], focus: [0, 1.4, -0.2], blur: 1.1 },
  up: { k: [P([-0.5, 0.7, 6.0], [0, 1.6, -0.5], 42, 3), P([-0.2, 0.6, 6.2], [0, 2.2, -1.2], 43, 0)], focus: [0, 1.6, -0.3], blur: 0.9 },
  close: near(0, 1),
  closeL: near(-0.62, -1),
  closeR: near(0.62, 1),
};

/** a thin beam between two points */
const Beam: React.FC<{ a: V3; b: V3; w: number; c: string }> = ({ a, b, w, c }) => {
  const d = new THREE.Vector3(b[0] - a[0], b[1] - a[1], b[2] - a[2]);
  const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.clone().normalize());
  const e = new THREE.Euler().setFromQuaternion(q);
  return <M g={boxG(w, 1, w)} c={c} p={[(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2]} r={[e.x, e.y, e.z]} s={[1, d.length(), 1]} />;
};
const Sheep: React.FC<{ p: V3; yaw: number; t: number; seed: number }> = ({ p, yaw, t, seed }) => {
  const nod = 0.05 * Math.sin(t * 1.7 + seed * 2.1);
  return (
    <group position={p} rotation={[0, yaw, 0]} scale={1.15}>
      {[[-0.16, 0.1], [-0.16, -0.1], [0.16, 0.1], [0.16, -0.1]].map(([x, z], i) => <M key={i} g={cylG(0.03, 0.03, 0.24, 8)} c="#2a2422" p={[x, 0.12, z]} />)}
      <M g={sphG(0.24, 18)} c="#e9e0cd" p={[0, 0.38, 0]} s={[1.3, 0.95, 0.95]} />
      {[[-0.2, 0.5, 0.06], [0, 0.55, -0.02], [0.18, 0.52, 0.05], [-0.1, 0.42, 0.18], [0.12, 0.42, 0.18]].map((q, i) => <M key={i} g={sphG(0.12, 14)} c="#f4ecdc" p={q as V3} />)}
      <group position={[0.36, 0.5 + nod, 0]}>
        <M g={sphG(0.12, 16)} c="#2f2826" s={[1.15, 1, 0.85]} />
        <M g={sphG(0.09, 12)} c="#f4ecdc" p={[-0.05, 0.1, 0]} />
        <M g={sphG(0.045, 10)} c="#2f2826" p={[-0.05, 0.03, 0.13]} s={[0.7, 0.6, 1.4]} />
        <mesh geometry={sphG(0.02, 8)} material={coreMat("#fff6e0", 0.9)} position={[0.05, 0.03, 0.095]} userData={{ outline: false }} />
      </group>
    </group>
  );
};
/** p is the point on the floor under the seat */
const Wheelchair: React.FC<{ p: V3; yaw?: number; k?: number }> = ({ p, yaw = 0.5, k = 1 }) => (
  <group position={p} rotation={[0, yaw, 0]} scale={Math.max(0.001, k)}>
    <M g={boxG(0.84, 0.95, 0.06)} c="#7a5230" tex="wood" p={[0, 1.0, -0.32]} r={[-0.1, 0, 0]} />
    <M g={boxG(0.84, 0.08, 0.64)} c="#5a3a22" tex="wood" p={[0, 0.52, 0]} />
    <M g={boxG(0.6, 0.05, 0.3)} c="#5a3a22" tex="wood" p={[0, 0.14, 0.5]} />
    {[-0.5, 0.5].map((x) => (
      <group key={x}>
        <M g={torG(0.44, 0.035)} c="#1c1a20" p={[x, 0.46, -0.08]} r={[0, Math.PI / 2, 0]} />
        {[0, 1, 2].map((i) => <M key={i} g={boxG(0.015, 0.84, 0.015)} c="#a8a8b0" p={[x, 0.46, -0.08]} r={[(i * Math.PI) / 3, 0, 0]} />)}
        <M g={torG(0.12, 0.025)} c="#1c1a20" p={[x * 0.8, 0.14, 0.48]} r={[0, Math.PI / 2, 0]} />
        <M g={boxG(0.06, 0.05, 0.6)} c="#7a5230" tex="wood" p={[x * 0.88, 0.82, 0]} />
        <M g={boxG(0.04, 0.32, 0.04)} c="#a8a8b0" p={[x * 0.88, 0.66, 0.26]} />
      </group>
    ))}
  </group>
);
const Plane: React.FC<{ p: V3; t: number }> = ({ p, t }) => (
  <group position={p} rotation={[0.62, -0.35, 0.06 + 0.02 * Math.sin(t * 2)]}>
    <M g={cylG(0.26, 0.3, 2.3, 20)} c="#c4c8d0" r={[0, 0, Math.PI / 2]} />
    <M g={sphG(0.3, 20)} c="#c4c8d0" p={[1.15, 0, 0]} s={[1.3, 1, 1]} />
    <M g={cylG(0.06, 0.26, 0.9, 20)} c="#c4c8d0" p={[-1.58, 0.04, 0]} r={[0, 0, Math.PI / 2]} />
    <M g={boxG(0.62, 0.07, 4.0)} c="#aeb3bd" p={[0.25, -0.16, 0]} />
    <M g={boxG(0.36, 0.05, 1.5)} c="#aeb3bd" p={[-1.75, 0.08, 0]} />
    <M g={boxG(0.42, 0.75, 0.06)} c="#2f7a4a" p={[-1.8, 0.4, 0]} r={[0, 0, 0.25]} />
    {[-0.85, 0.85].map((z) => (
      <group key={z} position={[0.55, -0.1, z]}>
        <M g={cylG(0.16, 0.16, 0.6, 16)} c="#8a8f9a" r={[0, 0, Math.PI / 2]} />
        <mesh position={[0.34, 0, 0]} rotation={[0, Math.PI / 2, 0]} material={coreMat("#dfe6ff", 0.7, 0.25)} userData={{ outline: false }}>
          <circleGeometry args={[0.42, 24]} />
        </mesh>
      </group>
    ))}
    {Array.from({ length: 6 }, (_, i) => <mesh key={i} geometry={sphG(0.05, 8)} material={coreMat("#ffd890", 1.0)} position={[-0.75 + i * 0.3, 0.08, 0.27]} userData={{ outline: false }} />)}
  </group>
);
const TRI = new THREE.ShapeGeometry(new THREE.Shape([new THREE.Vector2(-1.42, 0), new THREE.Vector2(1.42, 0), new THREE.Vector2(0, 2.75)]));
const Tent: React.FC<{ z: number }> = ({ z }) => {
  const w = 1.5, h = 2.85, len = Math.hypot(w, h) + 0.1, ang = Math.atan2(h, w);
  return (
    <group position={[0, 0, z]}>
      <mesh geometry={TRI} material={coreMat("#8a5a2c", 0.55)} position={[0, 0, -0.85]} userData={{ outline: false }} />
      {[-1, 1].map((s) => <M key={s} g={boxG(len, 0.05, 1.9)} c="#d8c8a4" tex="plaster" p={[(s * w) / 2, h / 2, 0]} r={[0, 0, -s * ang]} />)}
      {/* only the top of the pole: a full one would stand in front of the face */}
      <M g={cylG(0.035, 0.035, 0.45, 10)} c="#4a3020" p={[0, 2.85, 0.96]} />
      <M g={sphG(0.07, 12)} c="#d9b24a" p={[0, 3.06, 0.96]} />
      <M g={boxG(2.3, 0.03, 1.8)} c="#8a2226" p={[0, 0.02, 0.4]} />
      <pointLight position={[0, 1.7, -0.1]} color="#ffb060" intensity={9} distance={4} decay={2} />
    </group>
  );
};
const Derrick: React.FC<{ u: number; gush?: number }> = ({ u, gush }) => {
  const H = 4.3, a = 0.95, b = 0.22, C = "#5a3c26";
  const at = (i: number, y: number): V3 => {
    const r = mix(a, b, y / H), sx = i === 0 || i === 3 ? -1 : 1, sz = i < 2 ? 1 : -1;
    return [sx * r, y, sz * r];
  };
  const g = gush === undefined ? 0 : ease((u - gush) / 0.7);
  return (
    <group position={[0, 0, -2.6]}>
      {[0, 1, 2, 3].map((i) => <Beam key={i} a={at(i, 0)} b={at(i, H)} w={0.1} c={C} />)}
      {[0, 1.1, 2.2, 3.3, 4.3].map((y, j) =>
        [0, 1, 2, 3].map((i) => (
          <React.Fragment key={`${j}${i}`}>
            <Beam a={at(i, y)} b={at((i + 1) % 4, y)} w={0.06} c={C} />
            {y < 4 ? <Beam a={at(i, y)} b={at((i + 1) % 4, Math.min(H, y + 1.1))} w={0.045} c={C} /> : null}
          </React.Fragment>
        )),
      )}
      {g > 0 ? (
        <>
          <M g={cylG(0.13, 0.17, 1, 14)} c="#0d0b10" p={[0, (g * 5.0) / 2, 0]} s={[1, g * 5.0, 1]} />
          {Array.from({ length: 44 }, (_, i) => {
            const life = ((u * 0.9 + i * 0.137) % 1 + 1) % 1, dir = i * 2.399, r = 0.15 + life * (0.7 + 0.5 * ((i * 0.37) % 1));
            return <M key={i} g={sphG(0.14, 10)} c="#0d0b10" p={[Math.cos(dir) * r, 5.0 * g + 0.5 * Math.sin(life * Math.PI) - 1.6 * life * life, Math.sin(dir) * r * 0.6]} s={(1.15 - life * 0.6) * g} />;
          })}
        </>
      ) : null}
    </group>
  );
};
const sky = (k: "deck" | "desert" | "night") => {
  const cols = { deck: ["#070a1e", "#1c2450", "#7a4450", "#d98a52"], desert: ["#120a1c", "#3a1f3a", "#9a4a38", "#e09a50"], night: ["#04050f", "#0b1230", "#1a2650", "#33406a"] }[k];
  return canvasTex("sky" + k, 64, 512, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h);
    cols.forEach((c, i) => gr.addColorStop([0, 0.4, 0.72, 0.9][i], c));
    g.fillStyle = gr;
    g.fillRect(0, 0, w, h);
  });
};
export type OutdoorP = {
  set: "deck" | "desert";
  night?: boolean;
  people: (Act & { x: number; z?: number; chair?: boolean })[];
  tent?: boolean;
  sheep?: V3[];
  /** an empty wheelchair that arrives as a gift */
  gift?: { x: number; z?: number; at: number };
  plane?: [number, number];
  gush?: number;
  flag?: string;
  stamp?: StampP;
  cams?: CamCuts;
};
/** 9:16 only: people within x = -1 .. 1 */
export const outdoor = (p: OutdoorP) => (u: number, t: number, reg: Reg, dur: number): SceneOut => {
  const hits = p.stamp ? [p.stamp.at + 0.05] : [];
  const s = shoot(CAM9, p.cams ?? [[0, "wide"]], u, dur, t, p.set === "deck" ? 0.008 : 0.005, hits.map((h) => [h, 0.012] as [number, number]));
  const deck = p.set === "deck";
  const pl = p.plane ? cl((u - p.plane[0]) / (p.plane[1] - p.plane[0])) : 0;
  const warm = p.night ? "#9fb4ff" : "#ffb878";
  return {
    ...s,
    mood: NOIR,
    hits,
    scene: (
      <>
        <mesh position={[0, 6.5, -22]} userData={{ outline: false }}>
          <planeGeometry args={[44, 22]} />
          <meshBasicMaterial map={sky(p.night ? "night" : p.set)} toneMapped={false} fog={false} />
        </mesh>
        <mesh geometry={sphG(p.night ? 0.8 : 1.5, 28)} material={coreMat(p.night ? "#e6ecff" : "#ffb060", 0.95)} position={p.night ? [2.6, 8.2, -21] : [2.2, 0.9, -21]} scale={[1, 1, 0.05]} userData={{ outline: false }} />
        {deck ? (
          <>
            <M g={boxG(60, 0.1, 40)} c="#16305a" p={[0, -1.4, -14]} />
            {Array.from({ length: 12 }, (_, i) => (
              <mesh key={i} material={coreMat(p.night ? "#8aa4e0" : "#ffb878", 0.6, 0.35)} position={[Math.sin(i * 2.7) * 3.2 + 0.12 * Math.sin(t * 1.4 + i), -1.33, -6 - i * 1.2]} rotation={[-Math.PI / 2, 0, 0]} userData={{ outline: false }}>
                <planeGeometry args={[1.3, 0.05]} />
              </mesh>
            ))}
            <M g={boxG(5.6, 0.12, 11)} c="#7a5c40" tex="planks" p={[0, -0.06, 0]} />
            {p.tent ? null : (
              <>
                {/* a gun turret, and the bridge tower with its flag */}
                <M g={cylG(0.95, 1.05, 0.5, 28)} c="#5c6674" p={[0, 0.25, -3.6]} />
                <M g={boxG(1.9, 0.85, 1.5)} c="#6d7886" p={[0, 0.9, -3.7]} />
                {[-0.45, 0.45].map((x) => <M key={x} g={cylG(0.08, 0.11, 1.9, 16)} c="#4c5563" p={[x, 1.45, -2.5]} r={[1.15, 0, 0]} />)}
                <M g={boxG(2.6, 3.2, 1.2)} c="#55606e" p={[0, 1.6, -5.6]} />
                <M g={boxG(2.0, 1.1, 1.0)} c="#64707f" p={[0, 3.7, -5.5]} />
                {[-0.66, -0.22, 0.22, 0.66].map((x) => <mesh key={x} material={coreMat("#ffd890", 0.95)} position={[x, 3.95, -4.98]} userData={{ outline: false }}><planeGeometry args={[0.3, 0.26]} /></mesh>)}
                <M g={cylG(0.05, 0.07, 2.4, 10)} c="#4c5563" p={[0, 5.4, -5.5]} />
                <M g={boxG(1.5, 0.05, 0.05)} c="#4c5563" p={[0, 5.7, -5.5]} />
              </>
            )}
            {p.flag ? <WallFlag tex={flag(p.flag)} p={[0, p.tent ? 4.0 : 2.85, p.tent ? -3.2 : -4.9]} /> : null}
            {[-2.4, -1.2, 0, 1.2, 2.4].map((x) => <M key={x} g={cylG(0.03, 0.03, 0.95, 8)} c="#8a94a2" p={[x, 0.47, -2.05]} />)}
            {[0.5, 0.92].map((y) => <M key={y} g={cylG(0.018, 0.018, 5.4, 8)} c="#8a94a2" p={[0, y, -2.05]} r={[0, 0, Math.PI / 2]} />)}
          </>
        ) : (
          <>
            <M g={boxG(60, 0.1, 44)} c="#b98a54" tex="plaster" p={[0, -0.05, -14]} />
            {([[-4.5, -9, 4.2], [4.2, -11, 5], [-0.5, -15, 7]] as V3[]).map(([x, z, r], i) => <M key={i} g={sphG(1, 32)} c="#9a6c40" p={[x, -0.3, z]} s={[r, 1.2, 2]} />)}
            <Derrick u={u} gush={p.gush} />
          </>
        )}
        {p.tent ? <Tent z={-1.0} /> : null}
        <pointLight position={[-1.5, 3.4, 2.0]} color={warm} intensity={20} distance={9} decay={2} castShadow />
        <pointLight position={[1.8, 2.4, 2.2]} color="#ffd8a8" intensity={9} distance={6} decay={2} />
        <pointLight position={[0, 3.6, -2.4]} color="#8fa6ff" intensity={8} distance={7} decay={2} />
        <Shafts from={[-1.2, 5.6, -1.6]} to={[-0.6, 0.1, -1.8]} w={2.6} color={warm} op={0.05} n={3} />
        {p.plane && pl > 0 && pl < 1 ? <Plane p={[mix(-5.2, 5.2, pl), 4.1 + 0.25 * pl, -4.5]} t={t} /> : null}
        {(p.sheep ?? []).map((q, i) => <Sheep key={i} p={q} yaw={i % 2 ? Math.PI + 0.35 : -0.35} t={t} seed={i} />)}
        {p.gift ? <Wheelchair p={[p.gift.x, 0, p.gift.z ?? 0.1]} yaw={-0.55} k={0.66 * ease((u - p.gift.at) / 0.35) * (1 + 0.12 * Math.sin(Math.PI * cl((u - p.gift.at) / 0.5)))} /> : null}
        {p.people.map((m, i) => {
          const A = act(reg, m, u, t, 2 + i, hits);
          const z = m.z ?? 0;
          return (
            <React.Fragment key={i}>
              {m.chair ? (
                <>
                  <Wheelchair p={[m.x, 0, z - 0.12]} yaw={m.flip ? -0.4 : 0.4} k={0.9} />
                  {/* a dark blanket over the knees */}
                  <M g={boxG(0.74, 0.46, 0.34)} c="#27304e" tex="plaster" p={[m.x, 0.4, z + 0.24]} r={[-0.18, m.flip ? -0.25 : 0.25, 0]} />
                </>
              ) : null}
              <Cutout sprite={A.sprite} p={[m.x, m.chair ? 0.14 : 0, z]} h={m.h ?? (m.chair ? 1.75 : 1.9)} cam={s.cam.pos} lit shadow={!m.chair} flip={m.flip} squash={A.squash} tilt={m.flip ? -A.tilt : A.tilt} hop={A.hop} />
            </React.Fragment>
          );
        })}
        {p.stamp ? <Stamp text={p.stamp.text} p={p.stamp.p ?? [0, 0.5, 0.95]} w={p.stamp.w ?? 1.3} k={(u - p.stamp.at) / 0.25} yaw={p.stamp.yaw ?? 0} roll={p.stamp.roll ?? -0.08} /> : null}
      </>
    ),
  };
};
