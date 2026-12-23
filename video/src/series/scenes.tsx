// Parameterised character scenes for the series. Each scene is built from the template's sets (DarkFilm.tsx) with the
// cast, flags, props and camera cuts given by the episode. A scene is a pure function of (u, t): u is the time in the
// shot, t the film clock for breathing and drift.
//
// Cameras: `cams` is a list of [start time in the shot, preset]. Each preset is a camera move (start and end keys) plus
// the point that stays sharp and the amount of blur. A new entry is a cut.
import React from "react";
import * as THREE from "three";
import { M, boxG, canvasTex, coreMat, cylG, sphG } from "../inkbeat/core/kit";
import type { Cam } from "../inkbeat/core/View";
import type { V3 } from "../inkbeat/types";
import { Cutout } from "../gulf/Cutout";
import { DeskLamp, NOIR, Shafts, WAR, Window } from "../gulf/Dark";
import { Glyph, handheld, perform, pop } from "../gulf/DarkFilm";
import type { Beat, Reg } from "../gulf/DarkFilm";
import { Stamp, WallFlag } from "../gulf/Film";
import { Flag as TableFlag, MW, mapTexture, slab, world } from "../gulf/Look";
import { Desk, GroundArrow, Phone, Tank } from "../gulf/props";
import { LapBlanket, Wheelchair } from "./chair";
import { flag } from "./flags";

export type Act = { who: string; beats: Beat[]; h?: number; flip?: boolean };
export type CamCuts = [number, string][];
/** out: the stamp is gone from this time on (before a cut that would crop it) */
export type StampP = { text: string; at: number; out?: number; p?: V3; w?: number; yaw?: number; roll?: number };
export type SceneOut = { cam: Cam; mood: typeof NOIR; focus: V3; blur: number; scene: React.ReactNode; hits: number[] };
export type Pose = { pos: V3; look: V3; fov: number; roll: number };
export type Preset = { k: Pose[]; focus: V3 | ((u: number) => V3); blur: number };

export const cl = (x: number) => Math.max(0, Math.min(1, x));
export const ease = (x: number) => {
  const t = cl(x);
  return t * t * (3 - 2 * t);
};
export const mix = (a: number, b: number, k: number) => a + (b - a) * k;
const mixV = (a: V3, b: V3, k: number): V3 => [mix(a[0], b[0], k), mix(a[1], b[1], k), mix(a[2], b[2], k)];
export const P = (pos: V3, look: V3, fov: number, roll: number): Pose => ({ pos, look, fov, roll });

/** the camera of the cut that is on at u: its keys are spread evenly over the cut's length */
export const shoot = (presets: Record<string, Preset>, cams: CamCuts, u: number, dur: number, t: number, amp: number, hits: [number, number][] = []) => {
  let i = 0;
  while (i < cams.length - 1 && u >= cams[i + 1][0]) i++;
  const t0 = cams[i][0], t1 = i + 1 < cams.length ? cams[i + 1][0] : dur;
  const pr = presets[cams[i][1]] ?? Object.values(presets)[0];
  const x = cl((u - t0) / Math.max(0.01, t1 - t0)) * (pr.k.length - 1);
  const j = Math.min(pr.k.length - 2, Math.floor(x));
  const a = pr.k[j], b = pr.k[j + 1] ?? a;
  const e = ease(x - j);
  const cam: Cam = { pos: mixV(a.pos, b.pos, e), look: mixV(a.look, b.look, e), fov: mix(a.fov, b.fov, e), roll: mix(a.roll, b.roll, e) };
  const focus = typeof pr.focus === "function" ? pr.focus(u - t0) : pr.focus;
  return { cam: handheld(cam, t, amp, hits, u), focus, blur: pr.blur };
};
export const act = (reg: Reg, a: Act, u: number, t: number, seed: number, hits: number[] = []) => perform(reg, a.who, a.beats, u, t + seed, seed, hits);

/** a sign or banner: text painted on a board */
const Board: React.FC<{ text: string; p: V3; w: number; h: number; bg?: string; fg?: string; yaw?: number; font?: string }> = ({ text, p, w, h, bg = "#efe6cf", fg = "#1a1416", yaw = 0, font = '800 120px "Poppins", sans-serif' }) => (
  <group position={p} rotation={[0, yaw, 0]}>
    <M g={boxG(w + 0.06, h + 0.06, 0.04)} c="#2a1c16" />
    <mesh position={[0, 0, 0.025]} userData={{ outline: false }}>
      <planeGeometry args={[w, h]} />
      <meshBasicMaterial
        map={canvasTex(`board${text}${bg}${fg}${w}${h}`, 1024, Math.round((1024 * h) / w), (g, cw, ch) => {
          g.fillStyle = bg;
          g.fillRect(0, 0, cw, ch);
          g.fillStyle = fg;
          g.textAlign = "center";
          g.textBaseline = "middle";
          let size = 120;
          g.font = font.replace("120px", `${size}px`);
          while (g.measureText(text).width > cw * 0.88 && size > 30) {
            size -= 6;
            g.font = font.replace("120px", `${size}px`);
          }
          g.fillText(text, cw / 2, ch / 2 + 6);
        })}
        toneMapped={false}
      />
    </mesh>
  </group>
);

// =========================================================================================== stage
// A bare stage, one hard top light. One character (and an optional second on the right), a big glowing glyph.
const HEAD_S: V3 = [-0.25, 1.5, 0];
const STAGE: Record<string, Preset> = {
  wide: { k: [P([-1.6, 0.7, 5.4], [0.3, 1.3, 0], 30, 5), P([-0.4, 0.75, 4.7], [0.35, 1.35, 0], 29, 2)], focus: [-0.3, 1.4, 0], blur: 1.6 },
  close: { k: [P([0.45, 1.0, 3.0], HEAD_S, 28, -7), P([0.3, 1.05, 2.6], [-0.25, 1.52, 0], 27, -4)], focus: [-0.3, 1.45, 0], blur: 2.6 },
  low: { k: [P([-0.9, 0.42, 3.7], [-0.25, 1.42, 0], 30, 8), P([-0.6, 0.46, 3.25], [-0.25, 1.45, 0], 29, 5)], focus: [-0.3, 1.4, 0], blur: 2.2 },
  two: { k: [P([0.3, 0.95, 5.8], [0.55, 1.3, -0.1], 31, 2), P([0.6, 1.0, 5.1], [0.55, 1.32, -0.1], 30, 0)], focus: [0.5, 1.35, -0.1], blur: 1.3 },
  closeR: { k: [P([0.55, 1.0, 3.0], [1.5, 1.5, -0.2], 28, 7), P([0.75, 1.05, 2.6], [1.5, 1.52, -0.2], 27, 4)], focus: [1.5, 1.45, -0.2], blur: 2.6 },
};
const STAGE9 = (ax: number, bx: number): Record<string, Preset> => ({
  wide: { k: [P([ax - 1.3, 0.9, 6.2], [ax, 1.45, 0], 42, 4), P([ax - 0.3, 0.95, 5.4], [ax, 1.5, 0], 41, 1)], focus: [ax, 1.4, 0], blur: 1.4 },
  close: { k: [P([ax + 0.7, 1.1, 3.8], [ax, 1.35, 0], 40, -5), P([ax + 0.45, 1.15, 3.3], [ax, 1.38, 0], 38, -3)], focus: [ax, 1.45, 0], blur: 2.0 },
  low: { k: [P([ax - 0.9, 0.4, 4.6], [ax, 1.5, 0], 42, 6), P([ax - 0.6, 0.45, 4.0], [ax, 1.5, 0], 40, 3)], focus: [ax, 1.4, 0], blur: 1.8 },
  two: { k: [P([0.3, 1.0, 6.7], [0, 1.4, -0.1], 42, 2), P([0.1, 1.05, 6.0], [0, 1.4, -0.1], 41, 0)], focus: [0, 1.35, -0.1], blur: 1.2 },
  closeR: { k: [P([bx - 0.7, 1.1, 3.6], [bx, 1.35, -0.2], 40, 5), P([bx - 0.45, 1.15, 3.1], [bx, 1.38, -0.2], 38, 3)], focus: [bx, 1.45, -0.2], blur: 2.0 },
});
export type StageP = { a: Act; b?: Act; wall?: string; floor?: string; light?: string; glyph?: { ch: string; at: number; sink?: [number, number]; color?: string }; stamp?: StampP; cams?: CamCuts;
  /** 9:16: framed paintings on the wall */ gallery?: boolean;
  /** 9:16: home-made postage stamps pinned to the wall, one after another */ postage?: number[];
  /** 9:16: a pie on a round table in front; the small slice lifts out at this time */ pie?: number };
/** a pie with one eighteen-degree slice (five per cent) that lifts out */
const Pie: React.FC<{ u: number; at: number }> = ({ u, at }) => {
  const k = ease((u - at) / 0.6), five = Math.PI / 10, mid = five / 2;
  const slab = (r: number, h: number, y: number, c: string, a0: number, arc: number) => <M key={`${r}${y}${a0}`} g={cylG(r, r, h, 48, false, a0, arc)} c={c} p={[0, y, 0]} side={THREE.DoubleSide} />;
  const part = (a0: number, arc: number) => (
    <>
      {slab(0.64, 0.17, 0.085, "#8a3a1c", a0, arc)}
      {slab(0.67, 0.05, 0.19, "#d99a4a", a0, arc)}
    </>
  );
  return (
    <group position={[0, 0, 1.0]} scale={0.74}>
      <M g={cylG(0.86, 0.86, 0.07, 40)} c="#5a3a26" tex="wood" p={[0, 0.62, 0]} />
      <M g={cylG(0.1, 0.16, 0.6, 16)} c="#4a2f20" tex="wood" p={[0, 0.3, 0]} />
            {/* tipped toward the viewer, so the cut shows */}
      <group position={[0, 1.0, 0]} rotation={[0.62, 0, 0]}>
        <M g={cylG(0.74, 0.7, 0.03, 40)} c="#d8d2c8" p={[0, -0.02, 0]} />
        <M g={boxG(0.5, 0.36, 0.3)} c="#3a2618" tex="wood" p={[0, -0.22, -0.12]} />
        <group rotation={[0, -mid, 0]}>
        {part(five, Math.PI * 2 - five)}
        <group position={[Math.sin(mid) * 0.24 * k, 0.3 * k + 0.02 * k * Math.sin(u * 3), Math.cos(mid) * 0.24 * k]}>{part(0, five)}</group>
        {Array.from({ length: 9 }, (_, i) => { const a = five + 0.35 + (i * (Math.PI * 2 - five - 0.7)) / 8; return <M key={i} g={sphG(0.07, 12)} c="#b3141a" p={[Math.sin(a) * 0.44, 0.22, Math.cos(a) * 0.44]} />; })}
        </group>
      </group>
      <pointLight position={[0, 1.7, 0.9]} color="#ffd9a0" intensity={3.5} distance={2.6} decay={2} />
    </group>
  );
};
const ART: [number, number, number, number, string[]][] = [
  [-1.15, 2.75, 1.0, 1.25, ["#2c3f6e", "#c8763a", "#e8c070"]], [0.1, 3.35, 1.1, 0.8, ["#7a9ac0", "#4a6a3a", "#2e3a26"]], [1.3, 2.7, 0.95, 1.3, ["#5a2a2a", "#d9b24a", "#1c1a1e"]],
];
const Painting: React.FC<{ a: (typeof ART)[number] }> = ({ a: [x, y, w, h, c] }) => (
  <group position={[x, y, -2.26]}>
    <M g={boxG(w + 0.16, h + 0.16, 0.06)} c="#c89a3a" />
    <M g={boxG(w, h, 0.02)} c={c[0]} p={[0, 0, 0.04]} />
    <M g={boxG(w, h * 0.42, 0.02)} c={c[2]} p={[0, -h * 0.29, 0.045]} />
    <mesh geometry={sphG(Math.min(w, h) * 0.24, 24)} material={coreMat(c[1], 0.9)} position={[w * 0.12, h * 0.1, 0.05]} scale={[1, 1, 0.05]} userData={{ outline: false }} />
    <pointLight position={[0, h * 0.7, 0.7]} color="#ffe0b0" intensity={2.4} distance={2.2} decay={2} />
  </group>
);
const postage = (i: number) => canvasTex("postage" + i, 300, 380, (g, w, h) => {
  g.fillStyle = "#f4ecd8";
  g.fillRect(0, 0, w, h);
  g.fillStyle = "#2a2028";
  for (let q = 0; q < 15; q++) for (const y of [0, h]) { g.beginPath(); g.arc(10 + q * 20, y, 6.5, 0, 7); g.fill(); }
  for (let q = 0; q < 19; q++) for (const x of [0, w]) { g.beginPath(); g.arc(x, 10 + q * 20, 6.5, 0, 7); g.fill(); }
  const [sky, sea, ink] = [["#f0b040", "#1c5a8a", "#8a1f1a"], ["#7ab0d8", "#1f6a5a", "#1c2a55"], ["#e8845a", "#3a3a7a", "#1a1a1e"]][i % 3];
  g.fillStyle = sky;
  g.fillRect(26, 26, w - 52, h - 110);
  g.fillStyle = "#fff4d0";
  g.beginPath();
  g.arc(w * (0.3 + 0.2 * i), 95, 34, 0, 7);
  g.fill();
  g.fillStyle = sea;
  g.fillRect(26, 210, w - 52, h - 294);
  g.fillStyle = ink;
  g.beginPath();
  g.moveTo(52, 176); g.lineTo(250, 176); g.lineTo(226, 222); g.lineTo(76, 222);
  g.fill();
  g.fillRect(90, 138, 58, 40);
  g.fillRect(106, 108, 18, 32);
  g.fillRect(186, 104, 7, 74);
  g.fillStyle = ink;
  g.textAlign = "center";
  g.font = "bold 44px Arial";
  g.fillText("G.B.L.A.", w / 2, h - 38);
});
export const stage = (p: StageP, tall = false) => (u: number, t: number, reg: Reg, dur: number): SceneOut => {
  const hits = p.stamp ? [p.stamp.at + 0.05] : [];
  const ax = tall ? (p.b ? -0.55 : 0) : -0.3, bx = tall ? 0.62 : 1.5;
  const s = shoot(tall ? STAGE9(ax, bx) : STAGE, p.cams ?? [[0, "wide"]], u, dur, t, 0.005, hits.map((h) => [h, 0.012] as [number, number]));
  const A = act(reg, p.a, u, t, 1, hits);
  const Bc = p.b ? act(reg, p.b, u, t, 5, hits) : null;
  const g = p.glyph;
  const up = g ? pop((u - g.at) / 0.9) : 0;
  const sink = g?.sink ? ease((u - g.sink[0]) / (g.sink[1] - g.sink[0])) : 0;
  const gk = up * mix(1, 0.55, sink);
  const light = p.light ?? "#ffd9a8";
  return {
    ...s,
    mood: NOIR,
    hits,
    scene: (
      <>
        <M g={boxG(16, 0.1, 12)} c={p.floor ?? "#3a2a30"} tex="planks" p={[0, -0.05, 0]} />
        <M g={boxG(16, 7, 0.2)} c={p.wall ?? "#4a1c20"} tex="plaster" p={[0, 3.5, -2.4]} />
        <pointLight position={[-0.2, 3.6, 1.4]} color={light} intensity={22} distance={8} decay={2} castShadow />
        <Shafts from={[-0.3, 5.2, -0.8]} to={[-0.3, 0.1, -1.0]} w={2.6} color={light} op={0.1} n={3} />
        {p.gallery ? ART.map((a, i) => <Painting key={i} a={a} />) : null}
        {(p.postage ?? []).map((at, i) => {
          const k = pop((u - at) / 0.5);
          return k > 0 ? (
            <group key={i} position={[[-1.0, 0.95, -0.02][i], [2.85, 3.05, 3.95][i], -2.2]} rotation={[0, 0, [0.09, -0.08, 0.03][i]]} scale={k}>
              <M g={boxG(1.0, 1.26, 0.03)} c="#2a2028" />
              <mesh position={[0, 0, 0.025]} userData={{ outline: false }}><planeGeometry args={[0.96, 1.22]} /><meshBasicMaterial map={postage(i)} color="#e8dcc8" toneMapped={false} /></mesh>
            </group>
          ) : null;
        })}
        {p.pie !== undefined ? <Pie u={u} at={p.pie} /> : null}
        {g && !p.b ? (
          <>
            {/* 9:16: the glyph hangs above the head instead of beside it */}
            <pointLight position={tall ? [0, 2.9, -0.6] : [1.5, 1.6, -0.6]} color={g.color ?? "#f2c23a"} intensity={gk * 5} distance={4} decay={2} />
            <Glyph ch={g.ch} p={[tall ? 0 : 1.5, (tall ? mix(3.0, 2.7, sink) : mix(1.55, 0.95, sink)) + 0.05 * Math.sin(u * 2.2), -1.0]} h={tall ? (g.ch.length > 1 ? 1.2 : 1.6) : 2.3} k={gk} color={g.color} rot={mix(-0.1, 0.32, sink) + 0.05 * Math.sin(u * 1.6)} />
          </>
        ) : null}
        {Bc ? (
          <>
            <pointLight position={[1.9, 2.2, 1.4]} color="#9fb4ff" intensity={8} distance={5} decay={2} />
            <Cutout sprite={Bc.sprite} p={[bx, 0, -0.2]} h={p.b!.h ?? 2.0} cam={s.cam.pos} lit flip squash={Bc.squash} tilt={-Bc.tilt} hop={Bc.hop} />
          </>
        ) : null}
        <Cutout sprite={A.sprite} p={[ax, 0, 0]} h={p.a.h ?? 2.0} cam={s.cam.pos} lit flip={p.a.flip} squash={A.squash} tilt={A.tilt} hop={A.hop} />
        {p.stamp && !(p.stamp.out !== undefined && u >= p.stamp.out) ? <Stamp text={p.stamp.text} p={p.stamp.p ?? (tall ? [0, 0.5, 0.8] : [0.75, 1.15, 0.7])} w={p.stamp.w ?? 1.0} k={(u - p.stamp.at) / 0.25} yaw={p.stamp.yaw ?? -0.15} roll={p.stamp.roll ?? -0.1} /> : null}
      </>
    ),
  };
};

// =========================================================================================== office
// The leader's study: wall flag, desk with lamp and phone, a window. Visitors may stand either side or walk in.
const LP: V3 = [0, 0.12, -0.7], HEAD_O: V3 = [0, 1.75, -0.7], PH: V3 = [0.75, 0.86, 0.2];
const OFFICE: Record<string, Preset> = {
  wide: { k: [P([-0.9, 1.05, 5.6], [0, 1.3, -0.5], 30, 3), P([-0.3, 1.0, 4.9], [0, 1.32, -0.5], 29, 1)], focus: [0, 1.4, -0.4], blur: 1.4 },
  ots: { k: [P([1.5, 0.95, 2.6], [-0.1, 1.6, -0.7], 30, -6), P([1.15, 1.0, 2.2], [-0.05, 1.65, -0.7], 28, -3)], focus: HEAD_O, blur: 2.6 },
  otsL: { k: [P([-1.5, 0.95, 2.6], [0.1, 1.6, -0.7], 30, 6), P([-1.15, 1.0, 2.2], [0.05, 1.65, -0.7], 28, 3)], focus: HEAD_O, blur: 2.6 },
  desk: { k: [P([2.75, 1.02, 2.1], [0.45, 1.42, -0.2], 32, 4), P([2.1, 1.08, 2.7], [0.2, 1.5, -0.4], 31, 2)], focus: (x) => mixV([PH[0], PH[1] + 0.1, PH[2]], HEAD_O, ease((x - 1.0) / 0.6)), blur: 2.8 },
  low: { k: [P([-0.55, 0.9, 2.3], HEAD_O, 29, -6), P([-0.3, 0.98, 1.85], [0, 1.8, -0.7], 27, -3)], focus: HEAD_O, blur: 2.4 },
  crane: { k: [P([0.3, 1.5, 3.4], [0, 1.35, -0.5], 30, 2), P([0.9, 3.5, 6.2], [0, 1.0, -0.4], 30, 0)], focus: [0, 1.4, -0.6], blur: 1.2 },
  push: { k: [P([-0.5, 1.25, 5.2], [0, 1.5, -0.6], 31, 2), P([-0.2, 1.3, 3.9], [0, 1.55, -0.6], 30, 0)], focus: [0, 1.5, -0.6], blur: 1.3 },
  side: { k: [P([1.9, 0.75, 3.3], [0.15, 1.55, -0.5], 30, -6), P([1.6, 0.8, 2.9], [0.15, 1.58, -0.5], 29, -3)], focus: [0, 1.5, -0.6], blur: 2.0 },
  down: { k: [P([-2.5, 2.35, 3.7], [-0.1, 1.5, -0.3], 32, 5), P([-2.0, 2.15, 3.2], [-0.05, 1.5, -0.35], 30, 2)], focus: [-0.4, 1.0, 0.3], blur: 2.2 },
  room: { k: [P([0.2, 0.95, 5.9], [0.75, 1.3, -0.3], 30, -3), P([0.7, 1.0, 5.3], [0.8, 1.32, -0.3], 29, -1)], focus: [0.6, 1.4, -0.2], blur: 1.3 },
};
const OFFICE9: Record<string, Preset> = {
  wide: { k: [P([-0.8, 1.2, 6.2], [0, 1.6, -0.5], 42, 3), P([-0.3, 1.15, 5.4], [0, 1.6, -0.5], 41, 1)], focus: [0, 1.5, -0.5], blur: 1.2 },
  ots: { k: [P([1.4, 1.1, 3.4], [0, 1.6, -0.7], 40, -5), P([1.1, 1.15, 2.9], [0, 1.62, -0.7], 38, -3)], focus: HEAD_O, blur: 2.0 },
  otsL: { k: [P([-1.4, 1.1, 3.4], [0, 1.6, -0.7], 40, 5), P([-1.1, 1.15, 2.9], [0, 1.62, -0.7], 38, 3)], focus: HEAD_O, blur: 2.0 },
  low: { k: [P([-0.6, 0.95, 3.2], HEAD_O, 40, -5), P([-0.3, 1.0, 2.7], HEAD_O, 38, -2)], focus: HEAD_O, blur: 1.8 },
  push: { k: [P([-0.4, 1.3, 6.0], [0, 1.6, -0.6], 42, 2), P([-0.15, 1.35, 4.3], [0, 1.6, -0.6], 40, 0)], focus: [0, 1.5, -0.6], blur: 1.2 },
  crane: { k: [P([0.3, 1.5, 4.4], [0, 1.6, -0.5], 41, 2), P([0.7, 3.4, 6.6], [0, 1.3, -0.4], 40, 0)], focus: [0, 1.4, -0.6], blur: 1.2 },
};
export type Visitor = Act & { side: "L" | "R"; enter?: number };
export type OfficeP = { a: Act; flag: string; wall?: string; visitors?: Visitor[]; bills?: [number, number]; cash?: [number, number]; phone?: [number, number][]; stamp?: StampP; papers?: boolean; tv?: string; cams?: CamCuts };
export const office = (p: OfficeP, tall = false) => (u: number, t: number, reg: Reg, dur: number): SceneOut => {
  const hits = [...(p.stamp ? [p.stamp.at + 0.05] : [])];
  const s = shoot(tall ? OFFICE9 : OFFICE, p.cams ?? [[0, "wide"]], u, dur, t, 0.005, hits.map((h) => [h, 0.014] as [number, number]));
  const A = act(reg, p.a, u, t, 1, hits);
  const ring = (p.phone ?? []).reduce((a, [s0, e0]) => Math.max(a, cl((u - s0) * 8) * cl((e0 - u) * 8)), 0);
  const nb = p.bills ? Math.floor(ease((u - p.bills[0]) / (p.bills[1] - p.bills[0])) * 14) : 0;
  return {
    ...s,
    mood: NOIR,
    hits,
    scene: (
      <>
        <M g={boxG(12, 0.1, 8)} c="#6a4a34" tex="planks" p={[0, -0.05, 0]} />
        <M g={boxG(12, 5, 0.2)} c={p.wall ?? "#8a7a62"} tex="plaster" p={[0, 2.5, -1.6]} />
        <M g={boxG(0.2, 5, 8)} c="#7a6c58" tex="plaster" p={[3.3, 2.5, 0]} />
        <M g={boxG(0.2, 5, 8)} c="#6a5c4c" tex="plaster" p={[-3.9, 2.5, 0]} />
        <mesh position={tall ? [0, 3.1, -1.48] : [-0.2, 2.0, -1.48]} receiveShadow userData={{ outline: false }}>
          <planeGeometry args={tall ? [2.5, 1.45] : [3.4, 2.0]} />
          <meshLambertMaterial map={flag(p.flag)} />
        </mesh>
        <group position={[3.18, 2.1, -0.35]} rotation={[0, -Math.PI / 2, 0]}>
          <Window p={[0, 0, 0]} />
        </group>
        <pointLight position={[2.6, 2.2, -0.35]} color="#6f8cff" intensity={5} distance={7} decay={2} />
        <Shafts from={[3.1, 2.4, -0.6]} to={[0.6, 0.0, -1.2]} w={1.5} op={0.16} n={3} />
        <Desk p={[0, 0, 0.1]} s={1.1} />
        {p.papers !== false
          ? [[-0.2, 0.12, 0.2], [0.12, 0.3, -0.25], [-0.42, 0.34, 0.5]].map(([x, z, r], i) => <M key={i} g={boxG(0.3, 0.012, 0.4)} c="#efe6cf" p={[x, 0.868 + i * 0.013, z]} r={[0, r, 0]} />)
          : null}
        <group position={PH} rotation={[0, -0.3, ring * 0.07 * Math.sin(u * 38)]}>
          <Phone p={[0, ring * 0.012 * Math.abs(Math.sin(u * 19)), 0]} s={1.2} />
        </group>
        <pointLight position={[PH[0], PH[1] + 0.35, PH[2] + 0.1]} color="#ff3524" intensity={ring * (1.2 + 1.2 * Math.sin(u * Math.PI * 4))} distance={2.4} decay={2} />
        <DeskLamp p={[-0.72, 0.86, 0.05]} yaw={0.4} power={7} />
        {Array.from({ length: nb }, (_, i) => {
          const born = p.bills![0] + (i / 14) * (p.bills![1] - p.bills![0]) * 0.9;
          const drop = Math.max(0, 1 - (u - born) / 0.18);
          return <M key={i} g={boxG(0.34, 0.026, 0.2)} c={i % 4 === 3 ? "#d8473c" : "#efe6cf"} p={[-0.38 + 0.02 * Math.sin(i * 2.4), 0.9 + i * 0.027 + drop * drop * 0.5, 0.42 + 0.02 * Math.cos(i * 1.7)]} r={[0, 0.25 * Math.sin(i * 1.3), 0]} />;
        })}
        {p.cash
          ? Array.from({ length: Math.floor(ease((u - p.cash[0]) / (p.cash[1] - p.cash[0])) * 10) }, (_, i) => (
              <M key={"c" + i} g={boxG(0.3, 0.05, 0.14)} c="#4f8a4a" p={[0.3 + (i % 2) * 0.32, 0.9 + Math.floor(i / 2) * 0.055, 0.45]} r={[0, 0.1 * Math.sin(i), 0]} />
            ))
          : null}
        <Cutout sprite={A.sprite} p={LP} h={p.a.h ?? 2.3} cam={s.cam.pos} shadow={false} lit squash={A.squash} tilt={A.tilt} hop={A.hop} />
        {(p.visitors ?? []).map((v, i) => {
          const V = act(reg, v, u, t, 3 + i, hits);
          const near = tall ? 0.95 : 1.85;
          let x = v.side === "L" ? -near : tall ? near : 1.9;
          let step = 0;
          if (v.enter !== undefined) {
            if (u < v.enter - 0.05) return null;
            const w = ease((u - v.enter) / 0.7);
            x = v.side === "L" ? mix(-4.0, -near, w) : mix(3.9, near, w);
            step = w > 0 && w < 1 ? 0.05 * Math.abs(Math.sin((u - v.enter) * Math.PI * 4.2)) : 0;
          }
          const z = v.side === "L" ? 0.55 : 0.75;
          return (
            <React.Fragment key={i}>
              <pointLight position={[x - (v.side === "L" ? -0.5 : 0.5), 1.9, z + 1.6]} color="#ffd2a0" intensity={7} distance={4.5} decay={2} />
              <Cutout sprite={V.sprite} p={[x, 0, z]} h={v.h ?? 1.9} cam={s.cam.pos} lit flip={v.side === "R"} squash={V.squash} tilt={v.side === "R" ? -V.tilt : V.tilt} hop={V.hop + step} />
            </React.Fragment>
          );
        })}
        {p.stamp ? <Stamp text={p.stamp.text} p={p.stamp.p ?? (tall ? [0, 0.55, 0.95] : [-0.55, 1.62, 0.55])} w={p.stamp.w ?? (tall ? 1.3 : 0.9)} k={(u - p.stamp.at) / 0.22} yaw={p.stamp.yaw ?? (tall ? 0 : 0.35)} roll={p.stamp.roll ?? -0.1} /> : null}
        {p.stamp ? <pointLight position={[1.0, 1.9, 1.3]} color="#ff5040" intensity={u > p.stamp.at ? 5 : 0} distance={4} decay={2} /> : null}
      </>
    ),
  };
};

// =========================================================================================== duo
// Two sides face each other in front of their own walls and flags, each in its own colour of light.
const HL: V3 = [-1.3, 1.5, 0], HR: V3 = [1.3, 1.5, 0];
const DUO: Record<string, Preset> = {
  arc: { k: [P([-3.7, 1.55, 3.4], [-0.3, 1.25, 0], 32, 5), P([-1.9, 1.2, 5.0], [0, 1.2, 0], 31, 2), P([0.5, 0.95, 5.5], [0.1, 1.2, 0], 30, 0)], focus: [0, 1.35, 0], blur: 1.6 },
  two: { k: [P([0, 0.6, 5.3], [0, 1.25, 0], 31, -3), P([0.3, 0.65, 4.8], [0, 1.27, 0], 30, -1)], focus: [0, 1.35, 0], blur: 1.4 },
  closeL: { k: [P([-0.35, 0.7, 2.7], HL, 29, -6), P([-0.75, 0.82, 2.25], HL, 27, -3)], focus: HL, blur: 2.0 },
  closeR: { k: [P([0.35, 0.7, 2.7], HR, 29, 6), P([0.75, 0.82, 2.25], HR, 27, 3)], focus: HR, blur: 2.0 },
  crane: { k: [P([0.3, 1.2, 4.2], [0, 1.25, 0], 30, 1), P([0.2, 2.5, 6.4], [0, 1.1, 0], 30, 0)], focus: [0, 1.3, 0], blur: 1.4 },
};
const DX9 = 0.68, HL9: V3 = [-DX9, 1.4, 0], HR9: V3 = [DX9, 1.4, 0];
const DUO9: Record<string, Preset> = {
  arc: { k: [P([-2.6, 1.4, 5.2], [0, 1.45, 0], 43, 4), P([-1.2, 1.15, 6.0], [0, 1.45, 0], 42, 2), P([0.4, 1.0, 6.1], [0, 1.45, 0], 41, 0)], focus: [0, 1.35, 0], blur: 1.3 },
  two: { k: [P([0, 0.8, 6.3], [0, 1.45, 0], 42, -2), P([0.3, 0.85, 5.7], [0, 1.45, 0], 41, 0)], focus: [0, 1.35, 0], blur: 1.2 },
  closeL: { k: [P([-0.05, 0.85, 3.5], HL9, 40, -5), P([-0.35, 0.95, 3.0], HL9, 38, -2)], focus: HL9, blur: 1.8 },
  closeR: { k: [P([0.05, 0.85, 3.5], HR9, 40, 5), P([0.35, 0.95, 3.0], HR9, 38, 2)], focus: HR9, blur: 1.8 },
  crane: { k: [P([0.3, 1.2, 5.2], [0, 1.45, 0], 41, 1), P([0.2, 2.6, 7.2], [0, 1.3, 0], 40, 0)], focus: [0, 1.3, 0], blur: 1.2 },
};
/** chair (left side only): this side sits in a wheelchair */
export type Side = Act & { wall: string; flag?: string; light?: string; chair?: boolean };
export type DuoP = { L: Side; R: Side; stamp?: StampP; cams?: CamCuts };
export const duo = (p: DuoP, tall = false) => (u: number, t: number, reg: Reg, dur: number): SceneOut => {
  const hits = p.stamp ? [p.stamp.at + 0.05] : [];
  const s = shoot(tall ? DUO9 : DUO, p.cams ?? [[0, "arc"]], u, dur, t, 0.005, hits.map((h) => [h, 0.012] as [number, number]));
  const dx = tall ? DX9 : 1.3, fx = tall ? 1.04 : 2.2, fy = tall ? 3.1 : 2.9;
  const A = act(reg, p.L, u, t, 5, hits), Bc = act(reg, p.R, u, t, 6, hits);
  return {
    ...s,
    mood: NOIR,
    hits,
    scene: (
      <>
        <M g={boxG(14, 0.1, 9)} c="#4a3a30" tex="planks" p={[0, -0.05, 0]} />
        <M g={boxG(7, 6, 0.2)} c={p.L.wall} tex="plaster" p={[-3.5, 3, -1.8]} />
        <M g={boxG(7, 6, 0.2)} c={p.R.wall} tex="plaster" p={[3.5, 3, -1.81]} />
        <M g={boxG(0.12, 6, 0.26)} c="#0c0a12" p={[0, 3, -1.75]} />
        {p.L.flag ? <WallFlag tex={flag(p.L.flag)} p={[-fx, fy, -1.66]} roll={tall ? 0 : 0.05} /> : null}
        {p.R.flag ? <WallFlag tex={flag(p.R.flag)} p={[fx, fy, -1.66]} roll={tall ? 0 : -0.05} /> : null}
        <pointLight position={[-1.6, 3.4, 1.2]} color={p.L.light ?? "#9fb8ff"} intensity={16} distance={7} decay={2} />
        <pointLight position={[1.6, 3.4, 1.2]} color={p.R.light ?? "#ff9a70"} intensity={16} distance={7} decay={2} />
        <Shafts from={[-1.5, 5, -0.7]} to={[-1.3, 0.1, -0.9]} w={2.2} color={p.L.light ?? "#8fb0ff"} op={0.09} n={3} />
        <Shafts from={[1.5, 5, -0.7]} to={[1.3, 0.1, -0.9]} w={2.2} color={p.R.light ?? "#ff9a70"} op={0.09} n={3} />
        {p.L.chair ? (
          <>
            <Wheelchair p={[-dx, 0, -0.12]} yaw={0.4} k={0.9} />
            <LapBlanket p={[-dx, 0, 0]} />
          </>
        ) : null}
        <Cutout sprite={A.sprite} p={[-dx, p.L.chair ? 0.14 : 0, 0]} shadow={!p.L.chair} h={p.L.h ?? (p.L.chair ? 1.75 : 1.9)} cam={s.cam.pos} lit squash={A.squash} tilt={A.tilt} hop={A.hop} />
        <Cutout sprite={Bc.sprite} p={[dx, 0, 0]} h={p.R.h ?? 1.9} cam={s.cam.pos} lit flip squash={Bc.squash} tilt={-Bc.tilt} hop={Bc.hop} />
        {p.stamp ? <Stamp text={p.stamp.text} p={p.stamp.p ?? (tall ? [0, 0.5, 0.9] : [0, 0.9, 0.9])} w={p.stamp.w ?? 1.3} k={(u - p.stamp.at) / 0.25} yaw={p.stamp.yaw ?? 0} roll={p.stamp.roll ?? -0.08} /> : null}
      </>
    ),
  };
};

// =========================================================================================== hall
// Three delegates behind a long desk under a coloured wall and an emblem: a council, a summit, a cartel.
const HALL: Record<string, Preset> = {
  truck: { k: [P([-3.0, 0.98, 1.9], [-0.9, 1.3, -0.6], 36, 4), P([-1.0, 0.98, 2.5], [0.3, 1.3, -0.6], 34, 1)], focus: (x) => [mix(-1.5, 0, ease(x / 1.4)), 1.4, -0.6], blur: 2.0 },
  low: { k: [P([0.25, 0.38, 4.5], [0, 1.0, -0.4], 32, -6), P([0.1, 0.46, 3.5], [0, 1.05, -0.4], 30, -2)], focus: [0, 1.3, -0.6], blur: 2.0 },
  wide: { k: [P([-0.6, 1.5, 6.6], [0, 1.3, -0.6], 31, 2), P([0.2, 1.4, 5.8], [0, 1.3, -0.6], 30, 0)], focus: [0, 1.3, -0.6], blur: 1.2 },
  close: { k: [P([0.35, 1.25, 2.2], [0, 1.62, -0.6], 29, -5), P([0.2, 1.3, 1.9], [0, 1.65, -0.6], 27, -3)], focus: [0, 1.6, -0.6], blur: 2.4 },
};
// 9:16: the middle delegate stands behind and above the other two
const HALL9: Record<string, Preset> = {
  wide: { k: [P([-0.5, 1.5, 6.9], [0, 1.6, -0.6], 41, 2), P([0.2, 1.45, 6.0], [0, 1.6, -0.6], 40, 0)], focus: [0, 1.5, -0.6], blur: 1.2 },
  low: { k: [P([0.35, 0.6, 5.4], [0, 1.5, -0.5], 42, -4), P([0.1, 0.65, 4.6], [0, 1.5, -0.5], 41, -1)], focus: [0, 1.4, -0.6], blur: 1.4 },
  close: { k: [P([0.35, 1.6, 3.1], [0, 1.9, -1.2], 38, -4), P([0.2, 1.65, 2.7], [0, 1.92, -1.2], 36, -2)], focus: [0, 1.9, -1.2], blur: 1.8 },
};
const SEATS9: V3[] = [[-0.74, 0.05, -0.6], [0, 0.55, -1.3], [0.74, 0.05, -0.6]];
export type HallP = { acts: [Act, Act, Act]; wall?: string; flag?: string; emblem?: string; desk?: string; stamp?: StampP; cams?: CamCuts };
export const hall = (p: HallP, tall = false) => (u: number, t: number, reg: Reg, dur: number): SceneOut => {
  const hits = p.stamp ? [p.stamp.at + 0.03] : [];
  const s = shoot(tall ? HALL9 : HALL, p.cams ?? [[0, "wide"]], u, dur, t, 0.006, hits.map((h) => [h, 0.014] as [number, number]));
  const acts = p.acts.map((a, i) => act(reg, a, u, t + i, 2 + i, hits));
  const em = p.emblem ?? "#4f7fd0";
  return {
    ...s,
    mood: NOIR,
    hits,
    scene: (
      <>
        <M g={boxG(14, 0.1, 9)} c="#3a4458" tex="stone" p={[0, -0.05, 0]} />
        <M g={boxG(14, 6, 0.2)} c={p.wall ?? "#2c3f6e"} tex="plaster" p={[0, 3, -2.4]} />
        {[-4.2, -2.1, 2.1, 4.2].map((x) => (
          <M key={x} g={cylG(0.22, 0.24, 6, 20)} c="#8f8a80" p={[x, 3, -2.0]} />
        ))}
        {p.flag ? (
          <mesh position={[0, tall ? 3.75 : 3.25, -2.28]} userData={{ outline: false }}>
            <planeGeometry args={[2.4, 1.4]} />
            <meshLambertMaterial map={flag(p.flag)} />
          </mesh>
        ) : (
          <mesh geometry={sphG(0.8, 28)} material={coreMat(em, 0.9)} position={[0, tall ? 3.75 : 3.2, -2.3]} scale={[1, 1, 0.1]} userData={{ outline: false }} />
        )}
        <pointLight position={[0, 3.2, -1.4]} color={em} intensity={9} distance={7} decay={2} />
        <Shafts from={[0, 5.2, -1.6]} to={[0, 0.4, -1.3]} w={4.6} color="#8fb0ff" op={0.07} n={3} />
        {p.acts.map((a, i) => (
          <Cutout key={i} sprite={acts[i].sprite} p={tall ? SEATS9[i] : [(i - 1) * 1.5, 0.05, -0.6]} h={a.h ?? 2.0} cam={s.cam.pos} lit shadow={false} flip={a.flip ?? i === 2} squash={acts[i].squash} tilt={i === 2 ? -acts[i].tilt : acts[i].tilt} hop={acts[i].hop} />
        ))}
        <M g={boxG(5.2, 0.62, 0.7)} c={p.desk ?? "#3a2a22"} tex="wood" p={[0, 0.31, 0.15]} />
        <M g={boxG(5.4, 0.08, 0.9)} c="#4a3426" tex="wood" p={[0, 0.66, 0.15]} />
        <DeskLamp p={[tall ? -1.3 : -2.2, 0.7, 0.2]} yaw={0.3} power={6} />
        <DeskLamp p={[tall ? 1.3 : 2.2, 0.7, 0.2]} yaw={2.8} power={6} />
        <pointLight position={[0, 2.2, 2.6]} color="#ffd2a0" intensity={8} distance={6} decay={2} />
        {p.stamp ? <Stamp text={p.stamp.text} p={p.stamp.p ?? (tall ? [0, 0.36, 0.9] : [0.45, 0.55, 0.9])} w={p.stamp.w ?? 1.1} k={(u - p.stamp.at) / 0.25} roll={p.stamp.roll ?? -0.06} /> : null}
      </>
    ),
  };
};

// =========================================================================================== chart
// A wall chart draws itself while a character reacts in front of it.
const BC: V3 = [1.45, 1.95, -2.22];
const BW = 3.0, BH = 1.9;
const CHART: Record<string, Preset> = {
  wide: { k: [P([-1.4, 1.0, 5.9], [0.35, 1.5, -1], 32, 4), P([-0.2, 1.1, 5.0], [0.5, 1.5, -1], 31, 1)], focus: [0.4, 1.5, -1.2], blur: 1.2 },
  board: { k: [P([0.6, 1.7, 2.6], [BC[0], BC[1] - 0.05, BC[2]], 30, 2), P([0.9, 1.75, 2.2], [BC[0], BC[1], BC[2]], 29, 0)], focus: BC, blur: 1.6 },
  low: { k: [P([-0.1, 0.85, 2.7], [-1.0, 1.45, -0.4], 30, -7), P([-0.3, 0.9, 2.35], [-1.0, 1.48, -0.4], 29, -4)], focus: [-1.0, 1.45, -0.4], blur: 2.6 },
};
const Bar3: React.FC<{ a: [number, number]; b: [number, number]; k: number; z: number; th?: number; color?: string }> = ({ a, b, k, z, th = 0.075, color = "#b3141a" }) => {
  if (k <= 0) return null;
  const q = Math.min(1, k);
  const ex = a[0] + (b[0] - a[0]) * q, ey = a[1] + (b[1] - a[1]) * q;
  const len = Math.hypot(ex - a[0], ey - a[1]);
  return (
    <mesh position={[(a[0] + ex) / 2, (a[1] + ey) / 2, z]} rotation={[0, 0, Math.atan2(ey - a[1], ex - a[0])]} scale={[Math.max(0.001, len), th, 0.02]} userData={{ outline: false }}>
      <boxGeometry args={[1, 1, 1]} />
      <meshBasicMaterial color={color} toneMapped={false} />
    </mesh>
  );
};
export type ChartP = { a: Act; title: string; points: [number, number][]; draw: [number, number]; color?: string; labels?: [string, string]; barrels?: boolean; wall?: string; cams?: CamCuts };
export const chart = (p: ChartP) => (u: number, t: number, reg: Reg, dur: number): SceneOut => {
  const s = shoot(CHART, p.cams ?? [[0, "wide"]], u, dur, t, 0.005);
  const A = act(reg, p.a, u, t, 1);
  const pts = p.points;
  const cpt = (i: number): [number, number] => [BC[0] + (pts[i][0] - 0.5) * (BW - 0.5), BC[1] + (pts[i][1] - 0.5) * (BH - 0.55) - 0.1];
  const g = ease((u - p.draw[0]) / (p.draw[1] - p.draw[0])) * (pts.length - 1);
  const gi = Math.min(pts.length - 2, Math.floor(g));
  const a = cpt(gi), b = cpt(gi + 1), q = Math.min(1, g - gi);
  const tip: V3 = [a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q, BC[2] + 0.09];
  const col = p.color ?? "#b3141a";
  return {
    ...s,
    mood: NOIR,
    hits: [],
    scene: (
      <>
        <M g={boxG(16, 0.1, 12)} c="#3a2a30" tex="planks" p={[0, -0.05, 0]} />
        <M g={boxG(16, 7, 0.2)} c={p.wall ?? "#3d2a2e"} tex="plaster" p={[0, 3.5, -2.4]} />
        <pointLight position={[-0.8, 3.6, 1.6]} color="#ffd9a8" intensity={20} distance={8} decay={2} castShadow />
        <pointLight position={[1.5, 2.9, 0.2]} color="#ffe6c0" intensity={9} distance={6} decay={2} />
        <Shafts from={[1.5, 5.2, -1.2]} to={[1.5, 0.1, -1.4]} w={3.4} color="#ffcf96" op={0.07} n={3} />
        <M g={boxG(BW + 0.16, BH + 0.16, 0.06)} c="#2a1c16" p={[BC[0], BC[1], BC[2] - 0.02]} />
        <M g={boxG(BW, BH, 0.06)} c="#eadfc4" p={[BC[0], BC[1], BC[2] + 0.01]} />
        <mesh position={[BC[0], BC[1] + BH / 2 - 0.2, BC[2] + 0.05]} userData={{ outline: false }}>
          <planeGeometry args={[BW - 0.3, 0.26]} />
          <meshBasicMaterial
            map={canvasTex("charthead" + p.title, 1024, 96, (c, w, h) => {
              c.fillStyle = "#eadfc4";
              c.fillRect(0, 0, w, h);
              c.fillStyle = "#2a1c16";
              c.font = `700 52px "Courier New", Courier, monospace`;
              c.textBaseline = "middle";
              c.fillText(p.title, 8, h / 2 + 4);
            })}
            toneMapped={false}
          />
        </mesh>
        {p.labels
          ? p.labels.map((l, i) => {
              const at = cpt(i === 0 ? 0 : pts.length - 1);
              const show = i === 0 ? cl(u - p.draw[0] + 0.3) : cl((g - (pts.length - 1.2)) * 4);
              return show > 0 ? (
                <mesh key={l + i} position={[at[0] + (i === 0 ? 0.15 : -0.15), at[1] + 0.2, BC[2] + 0.08]} scale={0.001 + show} userData={{ outline: false }}>
                  <planeGeometry args={[0.6, 0.2]} />
                  <meshBasicMaterial
                    map={canvasTex("chartlab" + l, 384, 128, (c, w, h) => {
                      c.fillStyle = col;
                      c.fillRect(0, 0, w, h);
                      c.fillStyle = "#fff";
                      c.font = `800 76px "Poppins", sans-serif`;
                      c.textAlign = "center";
                      c.textBaseline = "middle";
                      c.fillText(l, w / 2, h / 2 + 4);
                    })}
                    toneMapped={false}
                  />
                </mesh>
              ) : null;
            })
          : null}
        {[0.2, 0.4, 0.6, 0.8].map((y, i) => (
          <Bar3 key={i} a={[BC[0] - BW / 2 + 0.2, BC[1] - BH / 2 + 0.12 + y * (BH - 0.55)]} b={[BC[0] + BW / 2 - 0.2, BC[1] - BH / 2 + 0.12 + y * (BH - 0.55)]} k={1} z={BC[2] + 0.045} th={0.008} color="#b9ab8c" />
        ))}
        {pts.slice(0, -1).map((_, i) => (
          <Bar3 key={i} a={cpt(i)} b={cpt(i + 1)} k={g - i} z={BC[2] + 0.06} color={col} />
        ))}
        {g > 0 ? (
          <mesh position={tip} userData={{ outline: false }}>
            <circleGeometry args={[0.07, 20]} />
            <meshBasicMaterial color={col} toneMapped={false} />
          </mesh>
        ) : null}
        {p.barrels !== false
          ? ([[3.5, -1.3, 0], [4.25, -1.0, 0.4]] as [number, number, number][]).map(([x, z, ry], i) => (
              <group key={i} position={[x, 0, z]} rotation={[0, ry, 0]}>
                <M g={cylG(0.33, 0.33, 0.95, 20)} c="#24364a" p={[0, 0.475, 0]} />
                <M g={cylG(0.345, 0.345, 0.05, 20)} c="#3c5672" p={[0, 0.3, 0]} />
                <M g={cylG(0.345, 0.345, 0.05, 20)} c="#3c5672" p={[0, 0.66, 0]} />
                <M g={cylG(0.3, 0.3, 0.02, 20)} c="#16222e" p={[0, 0.955, 0]} />
              </group>
            ))
          : null}
        <Cutout sprite={A.sprite} p={[-1.0, 0, -0.4]} h={p.a.h ?? 2.0} cam={s.cam.pos} lit squash={A.squash} tilt={A.tilt} hop={A.hop} />
      </>
    ),
  };
};

// =========================================================================================== table
// The war-room table: a painted map of the region (34-54 E, 23-39 N) with raised countries, tanks, arrows, a stamp.
export type TableP = {
  L: Act & { at: [number, number] };
  R?: Act & { at: [number, number] };
  slabs: { k: string; color: string; to?: string; at?: number; h?: number }[];
  tanks?: { from: [number, number]; to: [number, number]; t0: number; t1: number; n?: number };
  arrow?: { from: [number, number]; to: [number, number]; t0: number; t1: number; color?: string };
  stamp?: StampP & { lonlat?: [number, number] };
  flagAt?: [number, number];
  cams?: CamCuts;
};
const tablePresets = (p: TableP): Record<string, Preset> => {
  const L = world(p.L.at[0], p.L.at[1], 0.05), R = p.R ? world(p.R.at[0], p.R.at[1], 0.05) : L;
  const mid: V3 = [(L[0] + R[0]) / 2, 0.8, (L[2] + R[2]) / 2 + 0.3];
  const tgt = p.tanks ? world(p.tanks.to[0], p.tanks.to[1]) : mid;
  return {
    crane: { k: [P([mid[0], 7.2, mid[2] + 1.1], [mid[0], 0, mid[2]], 32, 16), P([mid[0] - 0.2, 3.9, mid[2] + 2.8], [mid[0], 0, mid[2] - 0.1], 32, 0)], focus: [mid[0], 0, mid[2]], blur: 0.6 },
    two: { k: [P([mid[0] - 1.0, 0.42, mid[2] + 4.9], [mid[0], 0.85, mid[2]], 32, -4), P([mid[0] + 0.3, 0.46, mid[2] + 4.7], [mid[0], 0.85, mid[2]], 31, -1)], focus: [mid[0], 0.8, mid[2]], blur: 1.4 },
    closeL: { k: [P([L[0] + 1.6, 0.95, L[2] + 2.7], [L[0], 1.05, L[2]], 30, 6), P([L[0] + 1.3, 1.0, L[2] + 2.3], [L[0], 1.08, L[2]], 28, 3)], focus: [L[0], 1.0, L[2]], blur: 2.4 },
    closeR: { k: [P([R[0] - 1.6, 0.95, R[2] + 2.7], [R[0], 1.05, R[2]], 30, -6), P([R[0] - 1.3, 1.0, R[2] + 2.3], [R[0], 1.08, R[2]], 28, -3)], focus: [R[0], 1.0, R[2]], blur: 2.4 },
    heroL: { k: [P([L[0] + 0.45, 0.22, L[2] + 1.7], [L[0], 1.0, L[2]], 30, -8), P([L[0] - 0.45, 0.28, L[2] + 1.95], [L[0], 1.05, L[2]], 28, -3)], focus: [L[0], 1.0, L[2]], blur: 1.8 },
    high: { k: [P([mid[0] - 0.6, 2.3, mid[2] + 4.8], [mid[0], 0.75, mid[2]], 31, -3), P([mid[0], 2.0, mid[2] + 4.3], [mid[0], 0.8, mid[2]], 30, -1)], focus: [mid[0], 0.8, mid[2]], blur: 1.3 },
    tanks: { k: [P([tgt[0] + 1.2, 0.25, tgt[2] + 1.3], [tgt[0] - 0.2, 0.2, tgt[2] - 0.3], 40, -3), P([tgt[0] + 1.5, 0.32, tgt[2] + 1.6], [tgt[0], 0.22, tgt[2]], 36, 2)], focus: [tgt[0], 0.15, tgt[2]], blur: 2.4 },
  };
};
export const table = (p: TableP) => {
  const presets = tablePresets(p);
  return (u: number, t: number, reg: Reg, dur: number): SceneOut => {
    const hits = p.stamp ? [p.stamp.at + 0.03] : [];
    const s = shoot(presets, p.cams ?? [[0, "two"]], u, dur, t, 0.006, hits.map((h) => [h, 0.012] as [number, number]));
    const L = world(p.L.at[0], p.L.at[1], 0.05);
    const A = act(reg, p.L, u, t, 1, hits);
    const R = p.R ? world(p.R.at[0], p.R.at[1], 0.05) : null;
    const Bc = p.R ? act(reg, p.R, u, t, 7, hits) : null;
    const tk = p.tanks;
    const roll = tk ? ease((u - tk.t0) / (tk.t1 - tk.t0)) : 0;
    const sp = p.stamp?.lonlat ? world(p.stamp.lonlat[0], p.stamp.lonlat[1]) : null;
    const lamp: V3 = [(L[0] + (R ?? L)[0]) / 2, 0, (L[2] + (R ?? L)[2]) / 2];
    return {
      ...s,
      mood: WAR,
      hits,
      scene: (
        <>
          <M g={boxG(MW + 2.4, 0.3, 10)} c="#3a2a22" tex="wood" p={[0, -0.17, 0]} />
          <M g={boxG(40, 0.1, 40)} c="#14101a" p={[0, -1.2, 0]} />
          <M g={boxG(40, 9, 0.3)} c="#4a3a2e" tex="plaster" p={[0, 3.3, -6.5]} />
          <M g={boxG(0.3, 9, 40)} c="#3a2e26" tex="plaster" p={[-7.5, 3.3, 0]} />
          <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow userData={{ outline: false }}>
            <planeGeometry args={[MW, 7.68]} />
            <meshLambertMaterial map={mapTexture()} />
          </mesh>
          {p.slabs.map((sl) => (
            <M key={sl.k} g={slab(sl.k, sl.h ?? 0.05)} c={sl.to && sl.at !== undefined && u > sl.at ? sl.to : sl.color} />
          ))}
          {p.flagAt ? <TableFlag p={world(p.flagAt[0], p.flagAt[1], 0.05)} t={t} /> : null}
          {tk
            ? Array.from({ length: tk.n ?? 3 }, (_, i) => {
                const a = world(tk.from[0] + i * 0.85, tk.from[1] - i * 0.7), b = world(tk.to[0] + i * 0.85, tk.to[1] - i * 0.7);
                const q = mixV(a, b, roll);
                const rumble = roll > 0 && roll < 1 ? Math.abs(Math.sin(u * 9 + i)) * 0.006 : 0;
                return <Tank key={i} p={[q[0], 0.05 + rumble, q[2]]} yaw={Math.atan2(-(b[2] - a[2]), b[0] - a[0])} s={0.3} />;
              })
            : null}
          {p.arrow ? (
            <GroundArrow a={[world(p.arrow.from[0], p.arrow.from[1])[0], world(p.arrow.from[0], p.arrow.from[1])[2]]} b={[world(p.arrow.to[0], p.arrow.to[1])[0], world(p.arrow.to[0], p.arrow.to[1])[2]]} y={0.06} w={0.12} color={p.arrow.color ?? "#a8141a"} grow={ease((u - p.arrow.t0) / (p.arrow.t1 - p.arrow.t0))} />
          ) : null}
          {p.stamp && sp ? <Stamp text={p.stamp.text} p={[sp[0] + 0.1, 0.62, sp[2] - 0.25]} w={p.stamp.w ?? 1.0} k={(u - p.stamp.at) / 0.3} yaw={p.stamp.yaw ?? 0.55} /> : null}
          <M g={cylG(0.012, 0.012, 6, 8)} c="#1a1620" p={[lamp[0], 5.7, lamp[2] + 0.4]} />
          <M g={cylG(0.1, 0.42, 0.28, 24, true)} c="#2a2a30" p={[lamp[0], 2.65, lamp[2] + 0.4]} side={THREE.DoubleSide} />
          <mesh geometry={sphG(0.09, 14)} material={coreMat("#ffd89a", 2.0)} position={[lamp[0], 2.55, lamp[2] + 0.4]} userData={{ outline: false }} />
          <pointLight position={[lamp[0], 2.3, lamp[2] + 0.4]} color="#ffb060" intensity={8} distance={7} decay={2} castShadow />
          <Shafts from={[lamp[0], 2.55, lamp[2] + 0.4]} to={[lamp[0], 0.05, lamp[2] + 0.4]} w={3.2} color="#ffb060" op={0.1} n={3} />
          <pointLight position={[L[0] + 0.9, 1.5, L[2] + 1.6]} color="#ffc890" intensity={4.5} distance={4} decay={2} />
          <Cutout sprite={A.sprite} p={L} h={p.L.h ?? 1.5} cam={s.cam.pos} lit flip={p.L.flip} squash={A.squash} tilt={A.tilt} hop={A.hop} />
          {R && Bc ? (
            <>
              <pointLight position={[R[0] - 0.6, 1.5, R[2] + 1.6]} color="#9fb4ff" intensity={4.5} distance={4} decay={2} />
              <Cutout sprite={Bc.sprite} p={R} h={p.R!.h ?? 1.5} cam={s.cam.pos} lit flip={p.R!.flip ?? true} squash={Bc.squash} tilt={-Bc.tilt} hop={Bc.hop} />
            </>
          ) : null}
        </>
      ),
    };
  };
};

// =========================================================================================== crowd
// A street at night: a wall of windows, a banner, a row of people, an optional fuel pump with a sign.
const CROWD: Record<string, Preset> = {
  wide: { k: [P([-0.6, 1.3, 7.2], [0, 1.3, -0.6], 32, 2), P([0.4, 1.2, 6.3], [0, 1.3, -0.6], 31, 0)], focus: [0, 1.3, -0.4], blur: 1.2 },
  low: { k: [P([-1.4, 0.42, 4.2], [0, 1.45, -0.4], 31, 8), P([-0.9, 0.46, 3.6], [0, 1.45, -0.4], 30, 5)], focus: [-0.4, 1.4, -0.2], blur: 2.0 },
  push: { k: [P([0.6, 1.5, 6.2], [0, 1.5, -0.5], 31, -2), P([0.2, 1.45, 4.5], [0, 1.5, -0.5], 30, 0)], focus: [0, 1.4, -0.4], blur: 1.4 },
  high: { k: [P([0.2, 3.6, 6.8], [0, 0.9, -0.5], 32, 0), P([-0.2, 3.1, 5.8], [0, 0.9, -0.5], 31, 1)], focus: [0, 0.9, -0.4], blur: 1.2 },
  pump: { k: [P([2.4, 1.0, 3.2], [1.7, 1.3, -0.8], 30, -5), P([2.1, 1.05, 2.8], [1.7, 1.35, -0.8], 29, -3)], focus: [1.7, 1.3, -0.8], blur: 2.2 },
};
// 9:16: keep the people within x = -1 .. 1 and use z for a second row
const CROWD9: Record<string, Preset> = {
  wide: { k: [P([-0.5, 1.3, 7.2], [0, 1.6, -0.5], 41, 2), P([0.3, 1.25, 6.2], [0, 1.6, -0.5], 40, 0)], focus: [0, 1.3, -0.3], blur: 1.2 },
  low: { k: [P([-1.0, 0.45, 5.2], [0, 1.6, -0.4], 42, 6), P([-0.6, 0.5, 4.5], [0, 1.6, -0.4], 41, 3)], focus: [0, 1.4, -0.2], blur: 1.5 },
  push: { k: [P([0.4, 1.5, 6.6], [0, 1.6, -0.5], 41, -2), P([0.15, 1.45, 4.6], [0, 1.55, -0.4], 40, 0)], focus: [0, 1.4, -0.3], blur: 1.3 },
};
export type CrowdP = { people: (Act & { x: number; z?: number })[]; banner?: string; wall?: string; light?: string; pump?: { x: number; sign: string }; fire?: boolean; cams?: CamCuts };
export const crowd = (p: CrowdP, tall = false) => (u: number, t: number, reg: Reg, dur: number): SceneOut => {
  const s = shoot(tall ? CROWD9 : CROWD, p.cams ?? [[0, "wide"]], u, dur, t, 0.006);
  const light = p.light ?? "#ffb070";
  return {
    ...s,
    mood: NOIR,
    hits: [],
    scene: (
      <>
        <M g={boxG(18, 0.1, 12)} c="#3a3438" tex="stone" p={[0, -0.05, 0]} />
        <M g={boxG(18, 7, 0.2)} c={p.wall ?? "#4a3a36"} tex="plaster" p={[0, 3.5, -2.6]} />
        {(tall ? [-1.15, 1.15] : [-4.5, -2.2, 2.2, 4.5]).map((x) => (
          <group key={x} position={[x, tall ? 4.3 : 2.9, -2.45]}>
            <Window p={[0, 0, 0]} w={1.0} h={1.4} />
          </group>
        ))}
        {p.banner ? <Board text={p.banner} p={[0, tall ? 3.05 : 2.74, -2.35]} w={tall ? 2.7 : 3.2} h={0.62} bg="#efe6cf" fg="#b3141a" /> : null}
        <pointLight position={[-1.5, 3.6, 1.8]} color={light} intensity={20} distance={9} decay={2} castShadow />
        <pointLight position={[2.5, 2.6, 1.0]} color="#7f9cff" intensity={8} distance={7} decay={2} />
        <Shafts from={[-1.2, 5.4, -1.2]} to={[-0.8, 0.1, -1.4]} w={3.4} color={light} op={0.08} n={3} />
        {p.pump ? (
          <group position={[p.pump.x, 0, -0.9]}>
            <M g={boxG(0.5, 1.3, 0.4)} c="#b3141a" p={[0, 0.65, 0]} />
            <M g={boxG(0.4, 0.3, 0.05)} c="#efe6cf" p={[0, 1.05, 0.21]} />
            <M g={cylG(0.03, 0.03, 0.6, 8)} c="#1a1620" p={[0.3, 0.7, 0.1]} />
            <Board text={p.pump.sign} p={[0, 1.75, 0]} w={1.2} h={0.45} bg="#f2c23a" fg="#14100c" />
          </group>
        ) : null}
        {p.fire ? <pointLight position={[2.8, 0.6, 0.4]} color="#ff6a20" intensity={6 + 2 * Math.sin(u * 13)} distance={5} decay={2} /> : null}
        {p.people.map((m, i) => {
          const A = act(reg, m, u, t, 2 + i);
          return <Cutout key={i} sprite={A.sprite} p={[m.x, 0, m.z ?? -0.5 + (i % 2) * 0.5]} h={m.h ?? 1.9} cam={s.cam.pos} lit flip={m.flip} squash={A.squash} tilt={m.flip ? -A.tilt : A.tilt} hop={A.hop} />;
        })}
      </>
    ),
  };
};
