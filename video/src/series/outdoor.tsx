// An open-air set for the series: the deck of a warship at dusk, or an oil field in the desert. Optional props are a
// tent, sheep, a wheelchair (occupied or as a gift), an aeroplane flying over and a derrick with a gusher.
import React from "react";
import * as THREE from "three";
import { M, boxG, canvasTex, coreMat, cylG, sphG } from "../inkbeat/core/kit";
import type { V3 } from "../inkbeat/types";
import { Cutout } from "../gulf/Cutout";
import { NOIR, Shafts } from "../gulf/Dark";
import type { Reg } from "../gulf/DarkFilm";
import { Stamp, WallFlag } from "../gulf/Film";
import { LapBlanket, Wheelchair } from "./chair";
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
        {[-0.095, 0.095].map((z) => <mesh key={z} geometry={sphG(0.02, 8)} material={coreMat("#fff6e0", 0.9)} position={[0.05, 0.03, z]} userData={{ outline: false }} />)}
      </group>
    </group>
  );
};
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
const Pine: React.FC<{ p: V3; k: number; c: string }> = ({ p, k, c }) => (
  <group position={p} scale={k}>
    <M g={cylG(0.12, 0.18, 1.2, 10)} c="#3a2618" p={[0, 0.6, 0]} />
    {[[0.95, 1.5, 1.7], [0.75, 1.4, 2.6], [0.5, 1.3, 3.5]].map(([r, h, y], i) => <M key={i} g={cylG(0.02, r, h, 12)} c={c} p={[0, y, 0]} />)}
  </group>
);
/** a log cabin with a lit window either side of the door */
const Cabin: React.FC<{ p: V3 }> = ({ p }) => {
  const roof = Math.hypot(2.1, 1.25) + 0.12, ang = Math.atan2(1.25, 2.1);
  return (
    <group position={p}>
      {Array.from({ length: 8 }, (_, i) => <M key={i} g={cylG(0.15, 0.15, 3.7, 12)} c={i % 2 ? "#6a4428" : "#75502f"} p={[0, 0.15 + i * 0.27, 0]} r={[0, 0, Math.PI / 2]} />)}
      <M g={boxG(3.5, 2.2, 1.6)} c="#4a2f1c" p={[0, 1.1, -0.85]} />
      {Array.from({ length: 4 }, (_, i) => <M key={i} g={cylG(0.14, 0.14, 3.0 - i * 0.82, 12)} c={i % 2 ? "#6a4428" : "#75502f"} p={[0, 2.3 + i * 0.25, 0]} r={[0, 0, Math.PI / 2]} />)}
      <M g={boxG(1.4, 0.9, 1.2)} c="#4a2f1c" p={[0, 2.5, -0.75]} />
      {[-1, 1].map((d) => <M key={d} g={boxG(roof, 0.12, 2.5)} c="#33241c" tex="planks" p={[d * 1.05, 2.2 + 0.68, -0.5]} r={[0, 0, -d * ang]} />)}
      <M g={boxG(0.4, 1.3, 0.4)} c="#6a625c" p={[1.2, 3.1, -0.8]} />
      <M g={boxG(0.72, 1.55, 0.08)} c="#3a2416" p={[0, 0.78, 0.16]} />
      {[-1.12, 1.12].map((x) => (
        <group key={x} position={[x, 1.25, 0.17]}>
          <M g={boxG(0.86, 0.8, 0.05)} c="#2e1d12" />
          <mesh material={coreMat("#ffc870", 1.0)} position={[0, 0, 0.035]} userData={{ outline: false }}><planeGeometry args={[0.7, 0.64]} /></mesh>
          <M g={boxG(0.04, 0.66, 0.02)} c="#2e1d12" p={[0, 0, 0.045]} />
          <M g={boxG(0.72, 0.04, 0.02)} c="#2e1d12" p={[0, 0, 0.045]} />
        </group>
      ))}
      <pointLight position={[0, 1.6, 1.2]} color="#ffb060" intensity={9} distance={4.5} decay={2} />
    </group>
  );
};
const Heli: React.FC<{ p: V3; t: number }> = ({ p, t }) => (
  <group position={p} rotation={[0.12, 0.5, 0.05 * Math.sin(t * 1.6)]}>
    <M g={sphG(0.62, 24)} c="#2f5a46" s={[1.75, 1, 0.95]} />
    <M g={sphG(0.45, 20)} c="#a8c4dc" p={[0.68, 0.1, 0]} s={[1.0, 0.85, 1.05]} />
    <M g={cylG(0.08, 0.26, 1.9, 14)} c="#2f5a46" p={[-1.75, 0.18, 0]} r={[0, 0, Math.PI / 2]} />
    <M g={boxG(0.3, 0.8, 0.06)} c="#e8e4dc" p={[-2.65, 0.45, 0]} r={[0, 0, 0.3]} />
    <M g={boxG(1.5, 0.12, 0.02)} c="#e8e4dc" p={[-0.25, -0.02, 0.6]} />
    <M g={cylG(0.05, 0.05, 0.35, 8)} c="#1e1c22" p={[0, 0.72, 0]} />
    <group position={[0, 0.92, 0]} rotation={[0, t * 23, 0]}>
      <M g={boxG(4.4, 0.03, 0.14)} c="#1e1c22" />
      <M g={boxG(0.14, 0.03, 4.4)} c="#1e1c22" />
    </group>
    {[-0.42, 0.42].map((z) => <M key={z} g={cylG(0.03, 0.03, 1.8, 8)} c="#1e1c22" p={[0.1, -0.78, z]} r={[0, 0, Math.PI / 2]} />)}
    <mesh geometry={sphG(0.08, 10)} material={coreMat("#ff5040", 1.0)} position={[-0.2, -0.62, 0.2]} userData={{ outline: false }} />
  </group>
);
const Cases: React.FC<{ p: V3; k: number }> = ({ p, k }) => (
  <group position={p} scale={k}>
    {([[0, 0.24, 0, 0.62, 0.46, "#7a3a22"], [0.16, 0.6, -0.02, 0.44, 0.26, "#a8763a"]] as [number, number, number, number, number, string][]).map(([x, y, z, w, h, c], i) => (
      <group key={i} position={[x, y, z]}>
        <M g={boxG(w, h, 0.24)} c={c} />
        {[-0.3, 0.3].map((q) => <M key={q} g={boxG(0.05, h + 0.02, 0.26)} c="#d9b24a" p={[q * w, 0, 0]} />)}
      </group>
    ))}
    <M g={boxG(0.2, 0.05, 0.05)} c="#2a1c16" p={[0.16, 0.78, 0]} />
  </group>
);
const flat = (pts: [number, number][]) => {
  const g = new THREE.ExtrudeGeometry(new THREE.Shape(pts.map(([x, y]) => new THREE.Vector2(x, y))), { depth: 0.035, bevelEnabled: false });
  g.translate(0, 0, -0.0175);
  return g;
};
const WING = flat([[0.4, 0.1], [-0.22, 0.95], [-0.45, 0.95], [-0.5, 0.1], [-0.5, -0.1], [-0.45, -0.95], [-0.22, -0.95], [0.4, -0.1]]);
const TAIL = flat([[-0.55, 0.08], [-0.85, 0.5], [-1.0, 0.5], [-0.95, 0], [-1.0, -0.5], [-0.85, -0.5], [-0.55, -0.08]]);
const FIN = flat([[-0.35, 0.1], [-0.8, 0.62], [-1.0, 0.62], [-0.92, 0.1]]);
/** a small single-engined fighter, nose along +x */
const Jet: React.FC = () => (
  <group>
    <M g={cylG(0.13, 0.15, 1.35, 18)} c="#b7a27c" p={[-0.2, 0, 0]} r={[0, 0, -Math.PI / 2]} />
    <M g={cylG(0.012, 0.13, 0.62, 18)} c="#cdbb96" p={[0.78, 0, 0]} r={[0, 0, -Math.PI / 2]} />
    <M g={sphG(0.12, 16)} c="#6f9ac8" p={[0.4, 0.11, 0]} s={[1.9, 0.9, 0.8]} />
    <M g={boxG(0.5, 0.13, 0.18)} c="#8a7756" p={[0.12, -0.16, 0]} />
    <M g={WING} c="#a8936c" r={[Math.PI / 2, 0, 0]} side={THREE.DoubleSide} />
    <M g={TAIL} c="#a8936c" r={[Math.PI / 2, 0, 0]} side={THREE.DoubleSide} />
    <M g={FIN} c="#8a7756" side={THREE.DoubleSide} />
    {[-0.97, 0.97].map((z) => <M key={z} g={cylG(0.03, 0.03, 0.7, 8)} c="#e8e4dc" p={[-0.22, 0, z]} r={[0, 0, Math.PI / 2]} />)}
    {[-0.42, 0.42].map((z) => <M key={z} g={cylG(0.07, 0.07, 0.75, 12)} c="#4a5038" p={[-0.12, -0.13, z]} r={[0, 0, Math.PI / 2]} />)}
    <mesh geometry={sphG(0.12, 12)} material={coreMat("#ffb050", 1.1)} position={[-0.95, 0, 0]} scale={[1.8, 1, 1]} userData={{ outline: false }} />
  </group>
);
/** a flight in rows of four, flying from one point to another between two times */
export type JetsP = { n: number; t: [number, number]; from: V3; to: V3; k?: number; bank?: number; gap?: number };
const Jets: React.FC<{ j: JetsP; u: number }> = ({ j, u }) => {
  const x = (u - j.t[0]) / (j.t[1] - j.t[0]);
  if (x <= 0 || x >= 1) return null;
  const d = new THREE.Vector3(j.to[0] - j.from[0], j.to[1] - j.from[1], j.to[2] - j.from[2]).normalize();
  const e = new THREE.Euler().setFromQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(1, 0, 0), d));
  const k = j.k ?? 0.6, gap = j.gap ?? 1;
  return (
    <group position={[mix(j.from[0], j.to[0], x), mix(j.from[1], j.to[1], x), mix(j.from[2], j.to[2], x)]} rotation={[e.x, e.y, e.z]}>
      {Array.from({ length: j.n }, (_, i) => {
        const row = Math.floor(i / 4), q = i % 4;
        return (
          <group key={i} position={[(-q * 1.25 - row * 0.55) * gap * k, (-q * 0.72 + row * 1.75) * gap * k + 0.03 * Math.sin(u * 3 + i * 1.7), -row * 0.4]} rotation={[j.bank ?? 0.75, 0, 0]} scale={k}>
            <Jet />
          </group>
        );
      })}
    </group>
  );
};
const DOME = new THREE.SphereGeometry(1.45, 36, 14, 0, Math.PI * 2, 0, Math.PI / 2);
const RING = new THREE.SphereGeometry(1.45, 36, 8, 0, Math.PI * 2, Math.PI * 0.33, Math.PI * 0.17);
/** a domed reactor hall with a stack; at `boom` the dome goes */
const Reactor: React.FC<{ u: number; boom?: number; ruin?: boolean }> = ({ u, boom, ruin }) => {
  const a = ruin ? 9 : boom === undefined ? -1 : u - boom, gone = a > 0.12;
  const grow = ease(a / 0.35), fade = ruin ? 0 : cl(1 - (a - 0.35) / 0.8);
  return (
    <group position={[0, 0, -5.2]}>
      <M g={boxG(4.6, 1.15, 2.4)} c="#b9aa8e" tex="plaster" p={[0, 0.57, 0]} />
      {[-1.8, -1.1, 1.1, 1.8].map((x) => <mesh key={x} material={coreMat(gone ? "#ff7a30" : "#ffe0a0", gone ? 0.8 : 0.9)} position={[x, 0.68, 1.215]} userData={{ outline: false }}><planeGeometry args={[0.42, 0.34]} /></mesh>)}
      <M g={cylG(1.5, 1.5, 1.3, 36)} c="#cfc4ac" tex="plaster" p={[0, 1.7, 0.1]} />
      {gone ? <M g={RING} c="#6a5c50" p={[0, 2.35, 0.1]} side={THREE.DoubleSide} /> : <M g={DOME} c="#e2dac8" p={[0, 2.35, 0.1]} />}
      <M g={cylG(0.15, 0.21, gone ? 2.0 : 4.6, 16)} c="#cfc4ac" p={[1.95, gone ? 1.0 : 2.3, -0.4]} r={[0, 0, gone ? -0.12 : 0]} />
      {gone ? null : [3.6, 4.2].map((y) => <M key={y} g={cylG(0.18, 0.18, 0.22, 16)} c="#c8322c" p={[1.95, y, -0.4]} />)}
      {a > 0 && fade > 0 ? (
        <>
          {Array.from({ length: 16 }, (_, i) => {
            // a cauliflower of fire: a hot middle, darker lobes outside, thrown outward and up as it burns off
            const an = i * 2.399, q = i < 4 ? 0.35 : i < 10 ? 0.85 : 1.3, out = q * 1.2 * (0.35 + 0.65 * grow) * (1 + 0.6 * (1 - fade));
            const r = [0.72, 0.6, 0.66, 0.55, 0.5, 0.58, 0.46][i % 7] * (i < 10 ? 1.25 : 0.95);
            return <mesh key={i} geometry={sphG(1, 24)} material={coreMat(i < 4 ? "#ffc640" : i < 10 ? "#f07818" : "#b83a12", 0.85)} position={[Math.cos(an) * out, 3.0 + Math.abs(Math.sin(an)) * out * 0.95 + 1.0 * (1 - fade), 1.0 - q * 0.45]} scale={Math.max(0.01, r * grow * Math.sqrt(fade))} />;
          })}
        </>
      ) : null}
      {gone ? (
        <>
          <pointLight position={[0, 3.2, 1.0]} color="#ff7a30" intensity={14 + 4 * Math.sin(u * 13) + 22 * fade} distance={9} decay={2} />
          {Array.from({ length: 34 }, (_, i) => {
            const life = (u * 0.22 + i * 0.137) % 1, up = ruin ? 1 : cl(a / 1.4), side = Math.sin(i * 2.4);
            return <mesh key={i} geometry={sphG(0.42, 18)} material={coreMat(life < 0.16 ? "#a8481e" : life < 0.32 ? "#5a3028" : ["#2e262c", "#3a3036", "#241e26"][i % 3], 0.9)} userData={{ outline: false }} position={[side * (0.45 + life * 0.7) + life * 0.7, 2.7 + life * 3.6 * up, 0.1 + Math.cos(i * 1.9) * 0.4]} scale={(0.55 + life * 1.1) * Math.min(1, 6 * (1 - life)) * Math.max(0.01, up)} />;
          })}
          {[-0.75, -0.2, 0.35, 0.85].map((x, i) => <mesh key={x} geometry={sphG(0.24, 12)} material={coreMat(i % 2 ? "#ffb040" : "#ff6a20", 1.0)} position={[x, 2.95 + 0.08 * Math.sin(u * 11 + i * 2), 0.9]} scale={[0.8, 1.5 + 0.3 * Math.sin(u * 9 + i), 0.5]} userData={{ outline: false }} />)}
        </>
      ) : null}
    </group>
  );
};
const sky = (k: "deck" | "desert" | "night" | "forest") => {
  const cols = { deck: ["#070a1e", "#1c2450", "#7a4450", "#d98a52"], desert: ["#120a1c", "#3a1f3a", "#9a4a38", "#e09a50"], forest: ["#141a3a", "#3a3f6a", "#a0604a", "#e8a860"], night: ["#04050f", "#0b1230", "#1a2650", "#33406a"] }[k];
  return canvasTex("sky" + k, 64, 512, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h);
    cols.forEach((c, i) => gr.addColorStop([0, 0.4, 0.72, 0.9][i], c));
    g.fillStyle = gr;
    g.fillRect(0, 0, w, h);
  });
};
const Freighter: React.FC<{ p: V3; k: number; dir?: number; hull: string; sand: number }> = ({ p, k, dir = 1, hull, sand }) => {
  const c = (x: string) => dusty(x, sand);
  return (
    <group position={p} scale={[k * dir, k, k]}>
      <M g={boxG(5.0, 0.75, 1.0)} c={c(hull)} p={[0, 0.3, 0]} />
      <M g={boxG(0.9, 0.35, 0.9)} c={c(hull)} p={[2.2, 0.8, 0]} />
      <M g={boxG(5.02, 0.16, 1.02)} c={c("#8a2a22")} p={[0, 0, 0]} />
      <M g={boxG(1.3, 0.75, 0.9)} c={c("#f0ece2")} p={[-1.3, 1.05, 0]} />
      <M g={boxG(0.9, 0.4, 0.8)} c={c("#f0ece2")} p={[-1.3, 1.6, 0]} />
      <M g={cylG(0.2, 0.24, 0.7, 14)} c={c("#c8322c")} p={[-1.55, 2.1, 0]} />
      {[0.3, 1.4].map((x) => <M key={x} g={cylG(0.05, 0.06, 1.7, 8)} c={c("#8a7a5a")} p={[x, 1.45, 0]} />)}
      {[0.3, 1.4].map((x) => <M key={x} g={cylG(0.03, 0.03, 1.0, 6)} c={c("#8a7a5a")} p={[x + 0.36, 1.6, 0]} r={[0, 0, -0.9]} />)}
      {[-1.7, -1.4, -1.1].map((x) => <mesh key={x} material={coreMat("#ffd890", 0.95)} position={[x, 1.12, 0.46]} userData={{ outline: false }}><planeGeometry args={[0.16, 0.14]} /></mesh>)}
    </group>
  );
};
/** a colour with sand settled on it, 0..1 */
const dusty = (c: string, k: number) => (k <= 0 ? c : "#" + new THREE.Color(c).lerp(new THREE.Color("#d8a03c"), 0.78 * k).getHexString());
export type OutdoorP = {
  set: "deck" | "desert" | "forest";
  night?: boolean;
  /** walk: [to x, from time, to time] */
  people: (Act & { x: number; z?: number; chair?: boolean; walk?: [number, number, number] })[];
  /** suitcases that land beside someone */
  cases?: { x: number; z?: number; at: number };
  /** a helicopter comes down behind the trees */
  heli?: [number, number];
  tent?: boolean;
  sheep?: V3[];
  /** an empty wheelchair that arrives as a gift */
  gift?: { x: number; z?: number; at: number };
  plane?: [number, number];
  jets?: JetsP[];
  /** deck only: a white pleasure yacht instead of a warship */
  yacht?: boolean;
  /** deck only: a cargo ship; other ships lie at anchor behind it */
  cargo?: boolean;
  /** cargo only: sand settling on everything, over a time span, or 1 = already covered */
  sand?: [number, number] | 1;
  /** cargo only: strings of small flags overhead */
  bunting?: string[];
  /** desert only: a domed reactor instead of the derrick; boom = when the bombs hit, "ruin" = already hit */
  reactor?: { boom?: number; ruin?: boolean };
  /** desert only: bare sand, no derrick */
  bare?: boolean;
  gush?: number;
  flag?: string;
  stamp?: StampP;
  cams?: CamCuts;
};
/** 9:16 only: people within x = -1 .. 1 */
export const outdoor = (p: OutdoorP) => (u: number, t: number, reg: Reg, dur: number): SceneOut => {
  const hits = [...(p.stamp ? [p.stamp.at + 0.05] : []), ...(p.reactor?.boom !== undefined ? [p.reactor.boom + 0.05] : [])];
  const s = shoot(CAM9, p.cams ?? [[0, "wide"]], u, dur, t, p.set === "deck" ? 0.008 : 0.005, hits.map((h) => [h, 0.012] as [number, number]));
  const deck = p.set === "deck";
  const dust = p.sand === undefined ? 0 : p.sand === 1 ? 1 : ease((u - p.sand[0]) / (p.sand[1] - p.sand[0]));
  const pl = p.plane ? cl((u - p.plane[0]) / (p.plane[1] - p.plane[0])) : 0;
  const warm = p.night ? "#9fb4ff" : "#ffb878";
  return {
    ...s,
    mood: NOIR,
    hits,
    scene: (
      <>
        <mesh position={[0, p.set === "forest" ? 10 : 6.5, -22]} scale={[1, p.set === "forest" ? 1.6 : 1, 1]} userData={{ outline: false }}>
          <planeGeometry args={[44, 22]} />
          <meshBasicMaterial map={sky(p.night ? "night" : p.set)} toneMapped={false} fog={false} />
        </mesh>
        <mesh geometry={sphG(p.night ? 0.8 : 1.5, 28)} material={coreMat(p.night ? "#e6ecff" : "#ffb060", 0.95)} position={p.set === "forest" ? (p.night ? [-1.6, 11.2, -21] : [2.2, -4, -21]) : p.night ? [2.6, 8.2, -21] : [2.2, 0.9, -21]} scale={[1, 1, 0.05]} userData={{ outline: false }} />
        {deck ? (
          <>
            <M g={boxG(60, 0.1, 40)} c="#16305a" p={[0, -1.4, -14]} />
            {Array.from({ length: 12 }, (_, i) => (
              <mesh key={i} material={coreMat(p.night ? "#8aa4e0" : "#ffb878", 0.6, 0.35)} position={[Math.sin(i * 2.7) * 3.2 + 0.12 * Math.sin(t * 1.4 + i), -1.33, -6 - i * 1.2]} rotation={[-Math.PI / 2, 0, 0]} userData={{ outline: false }}>
                <planeGeometry args={[1.3, 0.05]} />
              </mesh>
            ))}
            <M g={boxG(5.6, 0.12, 11)} c={dusty("#7a5c40", dust)} tex="planks" p={[0, -0.06, 0]} />
            {p.cargo ? (
              <>
                <Freighter p={[-2.6, -0.9, -11]} k={1.25} hull="#2a3a5a" sand={dust} />
                <Freighter p={[3.0, -0.8, -13]} k={1.5} dir={-1} hull="#3a4a3a" sand={dust} />
                <Freighter p={[0.2, -0.7, -17]} k={1.45} hull="#4a2a2a" sand={dust} />
                <pointLight position={[-1, 4.5, -7.5]} color="#ffd08a" intensity={p.night ? 12 : 30 + 60 * dust} distance={17} decay={1.6} />
                <M g={cylG(0.09, 0.12, 5.4, 12)} c={dusty("#8a7a5a", dust)} p={[-1.75, 2.7, -3.4]} />
                <M g={cylG(0.09, 0.12, 5.4, 12)} c={dusty("#8a7a5a", dust)} p={[1.75, 2.7, -3.4]} />
                <M g={boxG(3.6, 0.09, 0.09)} c={dusty("#8a7a5a", dust)} p={[0, 5.0, -3.4]} />
                <M g={boxG(1.9, 0.5, 1.2)} c={dusty("#4a5563", dust)} p={[0, 0.25, -3.3]} />
                <M g={boxG(1.7, 0.08, 1.1)} c={dusty("#6a7583", dust)} p={[0, 0.54, -3.3]} />
                {[[-1.75, 0.3, -2.7, 0.6], [1.8, 0.35, -2.8, 0.7]].map(([x, y, z, k]) => <M key={x} g={boxG(k, k, k)} c={dusty("#8a6238", dust)} tex="planks" p={[x, y, z]} />)}
                {dust > 0.02 ? [[-1.5, -2.2, 0.9], [1.55, -2.3, 1.0], [0.1, -2.55, 1.3], [-0.95, -1.2, 0.5], [1.15, -1.0, 0.55]].map(([x, z, r]) => <M key={x} g={sphG(1, 24)} c="#d8a03c" p={[x, 0, z]} s={[r * dust, 0.26 * dust, r * 0.6 * dust]} />) : null}
                {p.sand !== undefined && p.sand !== 1 ? Array.from({ length: 70 }, (_, i) => {
                  const x = ((u * 0.55 + i * 0.137) % 1) * 7 - 3.5;
                  return <mesh key={i} geometry={sphG(0.02, 6)} material={coreMat("#d8a040", 0.85, 0.6)} position={[x, ((i * 0.618) % 1) * 4.2 + 0.15 * Math.sin(u * 3 + i), 1.6 - ((i * 0.371) % 1) * 4]} scale={[2.6, 0.55, 0.55]} userData={{ outline: false }} />;
                }) : null}
                {(p.bunting ?? []).map((k, i, all) => {
                  const row = Math.floor(i / 4), q = (i % 4) - 1.5, n = all.length;
                  return (
                    <group key={k + i} position={[q * 0.82, 3.95 - row * 0.62 - 0.1 * (2.25 - q * q), -2.9 + row * 0.1]} rotation={[0, 0.12 * Math.sin(t * 2.2 + i), 0.05 * Math.sin(t * 1.7 + i * 2 + n) + q * 0.07]}>
                      <M g={boxG(0.7, 0.44, 0.02)} c="#2a2630" />
                      <mesh position={[0, 0, 0.018]} userData={{ outline: false }}><planeGeometry args={[0.65, 0.39]} /><meshBasicMaterial map={flag(k)} color="#b4aca4" toneMapped={false} /></mesh>
                    </group>
                  );
                })}
              </>
            ) : null}
            {p.yacht ? (
              <>
                <M g={boxG(3.3, 1.5, 1.6)} c="#f0ece2" p={[0, 0.75, -4.4]} />
                <M g={boxG(2.4, 1.0, 1.3)} c="#e4dfd2" p={[0, 2.0, -4.5]} />
                <M g={boxG(2.9, 0.1, 1.9)} c="#2a4a7a" p={[0, 2.58, -4.3]} />
                <M g={boxG(2.9, 0.42, 0.04)} c="#1c2a44" p={[0, 0.95, -3.59]} />
                <M g={boxG(2.0, 0.42, 0.04)} c="#1c2a44" p={[0, 2.1, -3.84]} />
                <M g={cylG(0.04, 0.05, 1.6, 10)} c="#e4dfd2" p={[0, 3.4, -4.6]} />
              </>
            ) : null}
            {p.tent || p.yacht || p.cargo ? null : (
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
            {p.flag ? <WallFlag tex={flag(p.flag)} p={[0, p.cargo ? 3.75 : p.tent ? 4.0 : 2.85, p.cargo || p.tent ? -3.2 : -4.9]} /> : null}
            {[-2.4, -1.2, 0, 1.2, 2.4].map((x) => <M key={x} g={cylG(0.03, 0.03, 0.95, 8)} c="#8a94a2" p={[x, 0.47, -2.05]} />)}
            {[0.5, 0.92].map((y) => <M key={y} g={cylG(0.018, 0.018, 5.4, 8)} c="#8a94a2" p={[0, y, -2.05]} r={[0, 0, Math.PI / 2]} />)}
          </>
        ) : p.set === "forest" ? (
          <>
            <M g={boxG(60, 0.1, 44)} c="#3f4a2c" tex="plaster" p={[0, -0.05, -14]} />
            <M g={boxG(1.5, 0.02, 9)} c="#8a6a48" tex="plaster" p={[0, 0.01, 0]} />
            <Cabin p={[0, 0, -4.4]} />
            {([[-2.9, -4.2, 1.25], [2.95, -4.5, 1.35], [-2.0, -7.5, 1.5], [2.1, -7.8, 1.6], [0.2, -8.6, 1.7], [-4.3, -6.5, 1.6], [4.4, -6.8, 1.6], [-3.4, -10, 2], [3.5, -10, 2]] as V3[]).map(([x, z, k], i) => (
              <Pine key={i} p={[x, 0, z]} k={k} c={p.night ? ["#16302c", "#1b3a34"][i % 2] : ["#24452f", "#2c5238"][i % 2]} />
            ))}
            {p.heli && u > p.heli[0] ? <Heli p={[mix(3.4, 0.5, ease((u - p.heli[0]) / (p.heli[1] - p.heli[0]))), mix(6.0, 4.0, ease((u - p.heli[0]) / (p.heli[1] - p.heli[0]))) + 0.05 * Math.sin(t * 3), -4.0]} t={t} /> : null}
          </>
        ) : (
          <>
            <M g={boxG(60, 0.1, 44)} c="#b98a54" tex="plaster" p={[0, -0.05, -14]} />
            {([[-4.5, -9, 4.2], [4.2, -11, 5], [-0.5, -15, 7]] as V3[]).map(([x, z, r], i) => <M key={i} g={sphG(1, 32)} c="#9a6c40" p={[x, -0.3, z]} s={[r, 1.2, 2]} />)}
            {p.reactor ? <Reactor u={u} boom={p.reactor.boom} ruin={p.reactor.ruin} /> : p.bare ? null : <Derrick u={u} gush={p.gush} />}
          </>
        )}
        {p.tent ? <Tent z={-1.0} /> : null}
        <pointLight position={[-1.5, 3.4, 2.0]} color={warm} intensity={20} distance={9} decay={2} castShadow />
        <pointLight position={[1.8, 2.4, 2.2]} color="#ffd8a8" intensity={9} distance={6} decay={2} />
        <pointLight position={[0, 3.6, -2.4]} color="#8fa6ff" intensity={8} distance={7} decay={2} />
        {p.set === "forest" ? null : <Shafts from={[-1.2, 5.6, -1.6]} to={[-0.6, 0.1, -1.8]} w={2.6} color={warm} op={0.05} n={3} />}
        {p.plane && pl > 0 && pl < 1 ? <Plane p={[mix(-5.2, 5.2, pl), 4.1 + 0.25 * pl, -4.5]} t={t} /> : null}
        {(p.jets ?? []).map((j, i) => <Jets key={i} j={j} u={u} />)}
        {(p.sheep ?? []).map((q, i) => <Sheep key={i} p={q} yaw={i % 2 ? Math.PI + 0.35 : -0.35} t={t} seed={i} />)}
        {p.gift ? <Wheelchair p={[p.gift.x, 0, p.gift.z ?? 0.1]} yaw={-0.55} k={0.66 * ease((u - p.gift.at) / 0.35) * (1 + 0.12 * Math.sin(Math.PI * cl((u - p.gift.at) / 0.5)))} /> : null}
        {p.cases && u > p.cases.at ? <Cases p={[p.cases.x, 0.5 * (1 - ease((u - p.cases.at) / 0.18)), p.cases.z ?? 0.6]} k={1.15} /> : null}
        {p.people.map((m0, i) => {
          const A = act(reg, m0, u, t, 2 + i, hits);
          const wk = m0.walk ? cl((u - m0.walk[1]) / (m0.walk[2] - m0.walk[1])) : 0;
          const step = wk > 0 && wk < 1 ? Math.abs(Math.sin((u - m0.walk![1]) * 8)) * 0.05 * Math.min(1, 8 * wk, 8 * (1 - wk)) : 0;
          const m = m0.walk ? { ...m0, x: mix(m0.x, m0.walk[0], ease(wk)) } : m0;
          const z = m.z ?? 0;
          return (
            <React.Fragment key={i}>
              {m.chair ? (
                <>
                  <Wheelchair p={[m.x, 0, z - 0.12]} yaw={m.flip ? -0.4 : 0.4} k={0.9} />
                  <LapBlanket p={[m.x, 0, z]} yaw={m.flip ? -0.25 : 0.25} />
                </>
              ) : null}
              <Cutout sprite={A.sprite} p={[m.x, m.chair ? 0.14 : 0, z]} h={m.h ?? (m.chair ? 1.75 : 1.9)} cam={s.cam.pos} lit shadow={!m.chair} flip={m.flip} squash={A.squash} tilt={m.flip ? -A.tilt : A.tilt} hop={A.hop + step} />
            </React.Fragment>
          );
        })}
        {p.stamp ? <Stamp text={p.stamp.text} p={p.stamp.p ?? [0, 0.5, 0.95]} w={p.stamp.w ?? 1.3} k={(u - p.stamp.at) / 0.25} yaw={p.stamp.yaw ?? 0} roll={p.stamp.roll ?? -0.08} /> : null}
      </>
    ),
  };
};
