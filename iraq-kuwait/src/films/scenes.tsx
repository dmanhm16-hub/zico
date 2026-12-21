// Generic scenes for the explainer films. Each film is a JSON list of shots (src/films/<id>.json); a shot names a
// scene type, its cast and their acting beats, its camera set-ups (preset name + start time, in the shot's own
// seconds), its lower thirds, and any stamp. Times are real seconds from the shot's start, so cuts land on the
// clause starts measured in the narration.
import React from "react";
import * as THREE from "three";
import { M, boxG, canvasTex, coreMat, cylG, sphG } from "../inkbeat/core/kit";
import type { Cam } from "../inkbeat/core/View";
import type { V3 } from "../inkbeat/types";
import { Cutout } from "../gulf/Cutout";
import { DeskLamp, NOIR, Shafts, WAR, Window } from "../gulf/Dark";
import { LowerThird, Slug, camAt, cl, ease, handheld, mix, perform } from "../gulf/DarkFilm";
import type { Beat, Key, Reg } from "../gulf/DarkFilm";
import { Stamp, WallFlag } from "../gulf/Film";
import {
  BLOOD,
  Border,
  CHARCOAL,
  GULF,
  MapSlug,
  Pin,
  Ring,
  Route,
  Strip,
  Tag,
  WORLD,
  at,
  drift,
  mapCamAt,
  mx,
  my,
  pathOf,
} from "../gulf/MapFilm";
import type { Proj, Sheet, Shot as MapShot } from "../gulf/MapFilm";
import { Desk, Phone, Tank } from "../gulf/props";
import { flag } from "./flags";
import { COUNTRIES } from "./geo";
import "./cast";

export type LL = [number, number];
export type LT = [string, string, number, number]; // title, slug, in, out
export type CamCut = [string, number]; // preset, start (shot seconds)
export type StampSpec = { text: string; at: number };
type Base = { s: number; slug?: string; lts?: LT[]; cams?: CamCut[]; stamp?: StampSpec };
export type OfficeSpec = Base & { type: "office"; who: string; beats: Beat[]; flag?: string; wall?: string; guest?: string; guestBeats?: Beat[]; ring?: [number, number][] };
export type DuoSpec = Base & { type: "duo"; L: string; R: string; beatsL: Beat[]; beatsR: Beat[]; flagL?: string; flagR?: string; wallL?: string; wallR?: string };
export type HallSpec = Base & { type: "hall"; who: string[]; beats: Beat[][]; flag?: string; wall?: string };
export type PodiumSpec = Base & { type: "podium"; who: string; beats: Beat[]; screen?: string[]; screenAt?: number; flag?: string; wall?: string };
export type ConvoySpec = Base & { type: "convoy"; ground?: string; tank?: string; n?: number; fires?: boolean; town?: boolean; troops?: { who: string; beats: Beat[]; p?: V3 }[] };
export type MapSpec = Base & {
  type: "map";
  sheet: string;
  f: LL;
  h: number;
  keys?: { t: number; f?: LL; h?: number; dx?: number; back?: number; fov?: number; roll?: number }[];
  wash?: "blood" | "charcoal" | "night";
  fills?: { c: string; color: string; op?: number; at?: number; to?: string; turn?: number }[];
  borders?: { c: string; at?: number; dur?: number; color?: string; w?: number }[];
  lines?: { pts: LL[]; at?: number; dur?: number; color?: string; w?: number; close?: boolean }[];
  routes?: { a: LL; b: LL; at: number; dur?: number; lift?: number }[];
  rings?: { c: LL; r: number; at: number; dur?: number; color?: string; w?: number }[];
  blasts?: { p: LL; at: number }[];
  pins?: { p: LL; text: string; at: number; color?: string; fg?: string; up?: number; size?: number }[];
  strips?: { p?: LL; xy?: [number, number]; text: string; at: number; size?: number; rot?: number; red?: boolean }[];
  tags?: { xy: [number, number]; text: string; at: number; size?: number; inv?: boolean }[];
};
export type Spec = OfficeSpec | DuoSpec | HallSpec | PodiumSpec | ConvoySpec | MapSpec;
export type Sh = { cam: Cam; mood: typeof NOIR; focus: V3; blur: number; scene: React.ReactNode; overlay?: React.ReactNode };

// ------------------------------------------------------------------ camera presets
type PK = { f: number; pos: V3; look: V3; fov: number; roll?: number };
type Preset = { keys: PK[]; focus: V3; blur: number };
const rig = (P: Record<string, Preset>, cams: CamCut[], len: number) => {
  const setups: Key[][] = cams.map(([n, st], i) => {
    const en = i + 1 < cams.length ? cams[i + 1][1] : len;
    const pr = P[n] ?? Object.values(P)[0];
    return pr.keys.map((k) => ({ t: (i === 0 ? 0 : st) + k.f * (en - (i === 0 ? 0 : st)), pos: k.pos, look: k.look, fov: k.fov, roll: k.roll }));
  });
  return (u: number) => {
    let i = 0;
    while (i < cams.length - 1 && u >= cams[i + 1][1]) i++;
    const pr = P[cams[i][0]] ?? Object.values(P)[0];
    return { cam: camAt(setups, u), focus: pr.focus, blur: pr.blur, i };
  };
};
const lower = (sp: Base, u: number) => (
  <>
    {sp.slug ? <Slug text={sp.slug} /> : null}
    {(sp.lts ?? []).map(([a, b, i, o], j) => (
      <LowerThird key={j} title={a} slug={b} u={u} at={i} out={o} />
    ))}
  </>
);
const hits = (sp: Base): [number, number][] => (sp.stamp ? [[sp.stamp.at, 0.014]] : []);

// ------------------------------------------------------------------ office: the leader at his desk, a visitor may stand by it
const LP: V3 = [0, 0.12, -0.7], HEAD: V3 = [0, 1.75, -0.7], GP: V3 = [1.35, 0, 0.75], GH: V3 = [1.35, 1.45, 0.75];
const OFFICE: Record<string, Preset> = {
  push: { keys: [{ f: 0, pos: [-0.5, 1.25, 5.2], look: [0, 1.5, -0.6], fov: 31, roll: 2 }, { f: 1, pos: [-0.2, 1.3, 3.9], look: [0, 1.55, -0.6], fov: 30, roll: 0 }], focus: [0, 1.5, -0.6], blur: 1.3 },
  desk: { keys: [{ f: 0, pos: [2.75, 1.02, 2.1], look: [0.45, 1.42, -0.2], fov: 32, roll: 4 }, { f: 1, pos: [2.3, 1.06, 2.5], look: [0.25, 1.48, -0.35], fov: 31, roll: 2 }], focus: [0, 1.5, -0.6], blur: 2.0 },
  close: { keys: [{ f: 0, pos: [-0.55, 0.9, 2.3], look: HEAD, fov: 29, roll: -6 }, { f: 1, pos: [-0.35, 0.96, 1.95], look: [0, 1.78, -0.7], fov: 27, roll: -3 }], focus: HEAD, blur: 2.2 },
  side: { keys: [{ f: 0, pos: [1.9, 0.75, 3.3], look: [0.15, 1.55, -0.5], fov: 30, roll: -6 }, { f: 1, pos: [1.6, 0.8, 2.9], look: [0.15, 1.58, -0.5], fov: 29, roll: -3 }], focus: [0, 1.55, -0.6], blur: 2.0 },
  high: { keys: [{ f: 0, pos: [-2.5, 2.35, 3.7], look: [-0.1, 1.5, -0.3], fov: 32, roll: 5 }, { f: 1, pos: [-2.0, 2.15, 3.2], look: [-0.05, 1.5, -0.35], fov: 30, roll: 2 }], focus: [0, 1.4, -0.5], blur: 1.6 },
  wide: { keys: [{ f: 0, pos: [0.2, 0.95, 5.9], look: [0.65, 1.3, -0.2], fov: 31, roll: -3 }, { f: 1, pos: [0.6, 1.0, 5.2], look: [0.7, 1.32, -0.2], fov: 30, roll: -1 }], focus: [0.6, 1.3, 0], blur: 1.4 },
  guest: { keys: [{ f: 0, pos: [-1.1, 1.05, 3.4], look: [GH[0] - 0.1, 1.45, GH[2]], fov: 30, roll: 4 }, { f: 1, pos: [-0.8, 1.05, 3.0], look: [GH[0] - 0.05, 1.5, GH[2]], fov: 28, roll: 2 }], focus: GH, blur: 2.2 },
};
const Office: React.FC<{ u: number; ring: number; fl?: string; wall?: string }> = ({ u, ring, fl, wall = "#8a7a62" }) => (
  <>
    <M g={boxG(12, 0.1, 8)} c="#6a4a34" tex="planks" p={[0, -0.05, 0]} />
    <M g={boxG(12, 5, 0.2)} c={wall} tex="plaster" p={[0, 2.5, -1.6]} />
    <M g={boxG(0.2, 5, 8)} c="#7a6c58" tex="plaster" p={[3.3, 2.5, 0]} />
    <M g={boxG(0.2, 5, 8)} c="#6a5c4c" tex="plaster" p={[-3.9, 2.5, 0]} />
    <mesh position={[-0.2, 2.0, -1.48]} receiveShadow userData={{ outline: false }}>
      <planeGeometry args={[3.4, 2.25]} />
      <meshLambertMaterial map={flag(fl)} />
    </mesh>
    <group position={[3.18, 2.1, -0.35]} rotation={[0, -Math.PI / 2, 0]}>
      <Window p={[0, 0, 0]} />
    </group>
    <pointLight position={[2.6, 2.2, -0.35]} color="#6f8cff" intensity={5} distance={7} decay={2} />
    <Shafts from={[3.1, 2.4, -0.6]} to={[0.6, 0.0, -1.2]} w={1.5} op={0.16} n={3} />
    <Desk p={[0, 0, 0.1]} s={1.1} />
    {[[-0.2, 0.12, 0.2], [0.12, 0.3, -0.25], [-0.42, 0.34, 0.5]].map(([x, z, r], i) => (
      <M key={i} g={boxG(0.3, 0.012, 0.4)} c="#efe6cf" p={[x, 0.868 + i * 0.013, z]} r={[0, r, 0]} />
    ))}
    <group position={[0.75, 0.86, 0.2]} rotation={[0, -0.3, ring * 0.07 * Math.sin(u * 38)]}>
      <Phone p={[0, ring * 0.012 * Math.abs(Math.sin(u * 19)), 0]} s={1.2} />
    </group>
    <pointLight position={[0.75, 1.21, 0.3]} color="#ff3524" intensity={ring * (1.2 + 1.2 * Math.sin(u * Math.PI * 4))} distance={2.4} decay={2} />
    <DeskLamp p={[-0.72, 0.86, 0.05]} yaw={0.4} power={7} />
  </>
);
const officeShot = (sp: OfficeSpec, u: number, t: number, reg: Reg, len: number): Sh => {
  const r = rig(OFFICE, sp.cams ?? [["push", 0]], len)(u);
  const sa = sp.stamp?.at ?? 1e9;
  const cam = handheld(r.cam, t, 0.005, hits(sp), u);
  const A = perform(reg, sp.who, sp.beats, u, t, 1, sp.stamp ? [sa] : []);
  const B = sp.guest ? perform(reg, sp.guest, sp.guestBeats ?? [{ t: -1, pose: "idle", expr: "neutral", yaw: 0.4 }], u, t + 1, 7) : null;
  const ring = (sp.ring ?? []).reduce((a, [s, e]) => Math.max(a, cl((u - s) * 8) * cl((e - u) * 8)), 0);
  return {
    cam,
    mood: NOIR,
    focus: r.focus,
    blur: r.blur,
    scene: (
      <>
        <Office u={u} ring={ring} fl={sp.flag} wall={sp.wall} />
        <Cutout sprite={A.sprite} p={LP} h={2.3} cam={cam.pos} shadow={false} lit squash={A.squash} tilt={A.tilt} hop={A.hop} />
        {B ? (
          <>
            <pointLight position={[GP[0] - 0.4, 1.8, GP[2] + 1.4]} color="#ffc890" intensity={4} distance={4} decay={2} />
            <Cutout sprite={B.sprite} p={GP} h={2.0} cam={cam.pos} lit flip squash={B.squash} tilt={-B.tilt} hop={B.hop} />
          </>
        ) : null}
        {sp.stamp ? (
          <>
            <pointLight position={[1.4, 1.9, 1.2]} color="#ff5040" intensity={u > sa ? 6 : 0} distance={4} decay={2} />
            <Stamp text={sp.stamp.text} p={[-0.56, 1.9, -0.3]} w={0.7} k={(u - sa) / 0.22} yaw={0.3} roll={-0.1} />
          </>
        ) : null}
      </>
    ),
    overlay: lower(sp, u),
  };
};

// ------------------------------------------------------------------ duo: two rivals face off, each under his own flag
const L: V3 = [-1.3, 0, 0], R: V3 = [1.3, 0, 0];
const HL: V3 = [L[0], 1.5, 0], HR: V3 = [R[0], 1.5, 0];
const DUO: Record<string, Preset> = {
  arc: { keys: [{ f: 0, pos: [-3.7, 1.55, 3.4], look: [-0.3, 1.25, 0], fov: 32, roll: 5 }, { f: 0.5, pos: [-1.9, 1.2, 5.0], look: [0, 1.2, 0], fov: 31, roll: 2 }, { f: 1, pos: [0.5, 0.95, 5.5], look: [0.1, 1.2, 0], fov: 30, roll: 0 }], focus: [0, 1.3, 0], blur: 1.6 },
  closeL: { keys: [{ f: 0, pos: [-0.35, 0.7, 2.7], look: HL, fov: 29, roll: -6 }, { f: 1, pos: [-0.75, 0.82, 2.25], look: HL, fov: 27, roll: -3 }], focus: HL, blur: 2.0 },
  closeR: { keys: [{ f: 0, pos: [0.35, 0.7, 2.7], look: HR, fov: 29, roll: 6 }, { f: 1, pos: [0.75, 0.82, 2.25], look: HR, fov: 27, roll: 3 }], focus: HR, blur: 2.0 },
  wide: { keys: [{ f: 0, pos: [0.4, 1.0, 5.6], look: [0, 1.2, 0], fov: 30, roll: -2 }, { f: 1, pos: [0.1, 2.2, 6.3], look: [0, 1.1, 0], fov: 30, roll: 0 }], focus: [0, 1.3, 0], blur: 1.4 },
  overL: { keys: [{ f: 0, pos: [-2.6, 1.3, 2.3], look: [HR[0], 1.4, 0], fov: 30, roll: 4 }, { f: 1, pos: [-2.3, 1.3, 2.0], look: [HR[0], 1.45, 0], fov: 28, roll: 2 }], focus: HR, blur: 2.6 },
  overR: { keys: [{ f: 0, pos: [2.6, 1.3, 2.3], look: [HL[0], 1.4, 0], fov: 30, roll: -4 }, { f: 1, pos: [2.3, 1.3, 2.0], look: [HL[0], 1.45, 0], fov: 28, roll: -2 }], focus: HL, blur: 2.6 },
};
const duoShot = (sp: DuoSpec, u: number, t: number, reg: Reg, len: number): Sh => {
  const r = rig(DUO, sp.cams ?? [["arc", 0]], len)(u);
  const cam = handheld(r.cam, t, 0.005, hits(sp), u);
  const sh = sp.stamp ? [sp.stamp.at] : [];
  const A = perform(reg, sp.L, sp.beatsL, u, t, 5, sh), B = perform(reg, sp.R, sp.beatsR, u, t + 1, 6, sh);
  return {
    cam,
    mood: NOIR,
    focus: r.focus,
    blur: r.blur,
    scene: (
      <>
        <M g={boxG(14, 0.1, 9)} c="#4a3a30" tex="planks" p={[0, -0.05, 0]} />
        <M g={boxG(7, 6, 0.2)} c={sp.wallL ?? "#23407e"} tex="plaster" p={[-3.5, 3, -1.8]} />
        <M g={boxG(7, 6, 0.2)} c={sp.wallR ?? "#8a2420"} tex="plaster" p={[3.5, 3, -1.81]} />
        <M g={boxG(0.12, 6, 0.26)} c="#0c0a12" p={[0, 3, -1.75]} />
        <WallFlag tex={flag(sp.flagL)} p={[-2.2, 2.9, -1.66]} roll={0.05} />
        <WallFlag tex={flag(sp.flagR)} p={[2.2, 2.9, -1.66]} roll={-0.05} />
        <pointLight position={[-1.6, 3.4, 1.2]} color="#9fb8ff" intensity={16} distance={7} decay={2} />
        <pointLight position={[1.6, 3.4, 1.2]} color="#ff9a70" intensity={16} distance={7} decay={2} />
        <Shafts from={[-1.5, 5, -0.7]} to={[-1.3, 0.1, -0.9]} w={2.2} color="#8fb0ff" op={0.09} n={3} />
        <Shafts from={[1.5, 5, -0.7]} to={[1.3, 0.1, -0.9]} w={2.2} color="#ff9a70" op={0.09} n={3} />
        <Cutout sprite={A.sprite} p={L} h={1.9} cam={cam.pos} lit squash={A.squash} tilt={A.tilt} hop={A.hop} />
        <Cutout sprite={B.sprite} p={R} h={1.9} cam={cam.pos} lit flip squash={B.squash} tilt={-B.tilt} hop={B.hop} />
        {sp.stamp ? <Stamp text={sp.stamp.text} p={[0, 1.15, 0.9]} w={1.5} k={(u - sp.stamp.at) / 0.25} roll={-0.08} /> : null}
      </>
    ),
    overlay: lower(sp, u),
  };
};

// ------------------------------------------------------------------ hall: three delegates at a long desk, an emblem behind
const HALL: Record<string, Preset> = {
  truck: { keys: [{ f: 0, pos: [-3.0, 0.98, 1.9], look: [-0.9, 1.3, -0.6], fov: 36, roll: 4 }, { f: 1, pos: [-1.0, 0.98, 2.5], look: [0.3, 1.3, -0.6], fov: 34, roll: 1 }], focus: [-0.6, 1.4, -0.6], blur: 2.0 },
  low: { keys: [{ f: 0, pos: [0.25, 0.38, 4.5], look: [0, 1.0, -0.4], fov: 32, roll: -6 }, { f: 1, pos: [0.1, 0.46, 3.5], look: [0, 1.05, -0.4], fov: 30, roll: -2 }], focus: [0, 1.3, -0.6], blur: 2.0 },
  close: { keys: [{ f: 0, pos: [0.45, 1.05, 2.5], look: [0, 1.55, -0.6], fov: 29, roll: -4 }, { f: 1, pos: [0.3, 1.1, 2.1], look: [0, 1.6, -0.6], fov: 27, roll: -2 }], focus: [0, 1.6, -0.6], blur: 2.4 },
  wide: { keys: [{ f: 0, pos: [0.6, 1.4, 6.0], look: [0, 1.5, -1], fov: 32, roll: 2 }, { f: 1, pos: [0.2, 1.3, 5.0], look: [0, 1.45, -1], fov: 31, roll: 0 }], focus: [0, 1.3, -0.6], blur: 1.4 },
};
const hallShot = (sp: HallSpec, u: number, t: number, reg: Reg, len: number): Sh => {
  const r = rig(HALL, sp.cams ?? [["truck", 0]], len)(u);
  const cam = handheld(r.cam, t, 0.006, hits(sp), u);
  const sh = sp.stamp ? [sp.stamp.at] : [];
  const xs = sp.who.length === 3 ? [-1.5, 0, 1.5] : sp.who.length === 2 ? [-0.8, 0.8] : [0];
  const acts = sp.who.map((w, i) => perform(reg, w, sp.beats[i], u, t + i, 2 + i, sh));
  return {
    cam,
    mood: NOIR,
    focus: r.focus,
    blur: r.blur,
    scene: (
      <>
        <M g={boxG(14, 0.1, 9)} c="#3a4458" tex="stone" p={[0, -0.05, 0]} />
        <M g={boxG(14, 6, 0.2)} c={sp.wall ?? "#2c3f6e"} tex="plaster" p={[0, 3, -2.4]} />
        {[-4.2, -2.1, 2.1, 4.2].map((x) => (
          <M key={x} g={cylG(0.22, 0.24, 6, 20)} c="#8f8a80" p={[x, 3, -2.0]} />
        ))}
        <WallFlag tex={flag(sp.flag)} p={[0, 3.1, -2.26]} />
        <pointLight position={[0, 3.2, -1.2]} color="#5f8fe0" intensity={9} distance={7} decay={2} />
        <Shafts from={[0, 5.2, -1.6]} to={[0, 0.4, -1.3]} w={4.6} color="#8fb0ff" op={0.07} n={3} />
        {sp.who.map((w, i) => (
          <Cutout key={w + i} sprite={acts[i].sprite} p={[xs[i], 0.05, -0.6]} h={2.0} cam={cam.pos} lit shadow={false} squash={acts[i].squash} tilt={acts[i].tilt} hop={acts[i].hop} />
        ))}
        <M g={boxG(5.2, 0.62, 0.7)} c="#3a2a22" tex="wood" p={[0, 0.31, 0.15]} />
        <M g={boxG(5.4, 0.08, 0.9)} c="#4a3426" tex="wood" p={[0, 0.66, 0.15]} />
        <DeskLamp p={[-2.2, 0.7, 0.2]} yaw={0.3} power={6} />
        <DeskLamp p={[2.2, 0.7, 0.2]} yaw={2.8} power={6} />
        {sp.stamp ? <Stamp text={sp.stamp.text} p={[1.05, 0.36, 0.55]} w={1.6} k={(u - sp.stamp.at) / 0.25} roll={-0.06} /> : null}
      </>
    ),
    overlay: lower(sp, u),
  };
};

// ------------------------------------------------------------------ podium: a speaker at a lectern, a big screen behind
const SP: V3 = [0, 0.05, -0.1], SH: V3 = [0, 1.78, -0.1], SCR: V3 = [1.85, 2.35, -2.28];
const PODIUM: Record<string, Preset> = {
  wide: { keys: [{ f: 0, pos: [0.9, 1.15, 6.2], look: [0.7, 1.6, -0.8], fov: 32, roll: 2 }, { f: 1, pos: [0.5, 1.2, 5.3], look: [0.6, 1.62, -0.8], fov: 31, roll: 0 }], focus: [0, 1.6, -0.1], blur: 1.4 },
  low: { keys: [{ f: 0, pos: [-0.9, 0.75, 2.7], look: SH, fov: 29, roll: -6 }, { f: 1, pos: [-0.6, 0.8, 2.25], look: [0, 1.8, -0.1], fov: 27, roll: -3 }], focus: SH, blur: 2.2 },
  close: { keys: [{ f: 0, pos: [0.55, 1.5, 2.3], look: SH, fov: 28, roll: 2 }, { f: 1, pos: [0.4, 1.52, 1.95], look: SH, fov: 27, roll: 1 }], focus: SH, blur: 2.4 },
  screen: { keys: [{ f: 0, pos: [-1.0, 1.55, 3.0], look: [SCR[0] - 0.2, 2.2, SCR[2]], fov: 30, roll: 3 }, { f: 1, pos: [-0.6, 1.6, 2.4], look: [SCR[0] - 0.1, 2.25, SCR[2]], fov: 28, roll: 1 }], focus: [SCR[0], 2.2, SCR[2]], blur: 2.0 },
};
const screenTex = (lines: string[]) =>
  canvasTex(`scr${lines.join("|")}`, 1024, 576, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, "#14284a");
    gr.addColorStop(1, "#08111f");
    g.fillStyle = gr;
    g.fillRect(0, 0, w, h);
    g.textAlign = "center";
    g.textBaseline = "middle";
    lines.forEach((ln, i) => {
      const big = i === 0;
      let fs = big ? 96 : 60;
      g.font = `700 ${fs}px "Courier New", Courier, monospace`;
      while (g.measureText(ln).width > w - 80 && fs > 24) g.font = `700 ${(fs -= 4)}px "Courier New", Courier, monospace`;
      g.fillStyle = big ? "#f2d27a" : "#e8eef8";
      g.fillText(ln, w / 2, h / 2 + (i - (lines.length - 1) / 2) * 120);
    });
  });
const podiumShot = (sp: PodiumSpec, u: number, t: number, reg: Reg, len: number): Sh => {
  const r = rig(PODIUM, sp.cams ?? [["wide", 0]], len)(u);
  const cam = handheld(r.cam, t, 0.005, hits(sp), u);
  const A = perform(reg, sp.who, sp.beats, u, t, 3, sp.stamp ? [sp.stamp.at] : []);
  const on = sp.screen && u >= (sp.screenAt ?? 0);
  return {
    cam,
    mood: NOIR,
    focus: r.focus,
    blur: r.blur,
    scene: (
      <>
        <M g={boxG(14, 0.1, 9)} c="#3a3440" tex="stone" p={[0, -0.05, 0]} />
        <M g={boxG(14, 6, 0.2)} c={sp.wall ?? "#2a3550"} tex="plaster" p={[0, 3, -2.45]} />
        <M g={boxG(3.9, 2.25, 0.08)} c="#101014" p={[SCR[0], SCR[1], SCR[2] - 0.06]} />
        <mesh position={SCR} userData={{ outline: false }}>
          <planeGeometry args={[3.7, 2.08]} />
          <meshBasicMaterial map={screenTex(on ? sp.screen! : [""])} toneMapped={false} />
        </mesh>
        <pointLight position={[SCR[0], SCR[1], SCR[2] + 1.0]} color="#7fa8ff" intensity={on ? 7 : 3} distance={4} decay={2} />
        <WallFlag tex={flag(sp.flag)} p={[-2.3, 2.7, -2.3]} roll={0.03} />
        <Cutout sprite={A.sprite} p={SP} h={2.1} cam={cam.pos} lit shadow={false} squash={A.squash} tilt={A.tilt} hop={A.hop} />
        <M g={boxG(0.95, 1.12, 0.5)} c="#4a3426" tex="wood" p={[0, 0.56, 0.3]} />
        <M g={boxG(1.05, 0.06, 0.62)} c="#5a4030" tex="wood" p={[0, 1.15, 0.3]} r={[0.18, 0, 0]} />
        <M g={cylG(0.012, 0.012, 0.42, 8)} c="#1a1a1e" p={[0.18, 1.36, 0.36]} r={[0.5, 0, -0.2]} />
        <M g={sphG(0.04, 12)} c="#2a2a30" p={[0.22, 1.56, 0.26]} />
        <pointLight position={[-0.8, 2.6, 1.8]} color="#ffd8a8" intensity={10} distance={6} decay={2} />
        <Shafts from={[-0.6, 5, 0.6]} to={[0, 0.2, -0.2]} w={2.0} color="#ffe0b0" op={0.08} n={3} />
        {sp.stamp ? <Stamp text={sp.stamp.text} p={[SCR[0], SCR[1], SCR[2] + 0.12]} w={2.4} k={(u - sp.stamp.at) / 0.25} roll={-0.08} /> : null}
      </>
    ),
    overlay: lower(sp, u),
  };
};

// ------------------------------------------------------------------ convoy: armour rolls down a road at night
const CONVOY: Record<string, Preset> = {
  low: { keys: [{ f: 0, pos: [0.9, 0.22, 6.5], look: [0, 0.6, -2], fov: 32, roll: -6 }, { f: 1, pos: [1.2, 0.3, 5.6], look: [0, 0.6, -2], fov: 31, roll: -3 }], focus: [0, 0.5, 1], blur: 1.8 },
  high: { keys: [{ f: 0, pos: [4.5, 5.5, 8.5], look: [0, 0, -3], fov: 34, roll: 6 }, { f: 1, pos: [3.4, 4.4, 7.0], look: [0, 0, -3.5], fov: 33, roll: 3 }], focus: [0, 0, -2], blur: 0.8 },
  side: { keys: [{ f: 0, pos: [3.4, 0.9, 2.5], look: [0, 0.6, -0.5], fov: 30, roll: 3 }, { f: 1, pos: [3.2, 0.95, 0.6], look: [0, 0.6, -2.5], fov: 30, roll: 1 }], focus: [0, 0.6, -1], blur: 1.4 },
  troop: { keys: [{ f: 0, pos: [-0.9, 1.0, 5.0], look: [1.7, 1.35, 2.2], fov: 30, roll: 4 }, { f: 1, pos: [-0.6, 1.0, 4.5], look: [1.7, 1.4, 2.2], fov: 28, roll: 2 }], focus: [1.7, 1.3, 2.2], blur: 2.2 },
};
const convoyShot = (sp: ConvoySpec, u: number, t: number, reg: Reg, len: number): Sh => {
  const r = rig(CONVOY, sp.cams ?? [["low", 0]], len)(u);
  const n = sp.n ?? 5;
  const shake = Array.from({ length: n }, (_, i) => [0.4 + i * 0.9, 0.004] as [number, number]);
  const cam = handheld(r.cam, t, 0.006, [...hits(sp), ...shake], u);
  const troops = (sp.troops ?? []).map((tr, i) => ({ ...tr, a: perform(reg, tr.who, tr.beats, u, t + i, 8 + i) }));
  const g = sp.ground ?? "#6a5a44";
  return {
    cam,
    mood: NOIR,
    focus: r.focus,
    blur: r.blur,
    scene: (
      <>
        <M g={boxG(60, 0.1, 60)} c={g} tex="stone" p={[0, -0.05, -10]} />
        <M g={boxG(2.6, 0.02, 60)} c="#26262a" p={[0, 0.005, -10]} />
        {Array.from({ length: 14 }, (_, i) => (
          <M key={i} g={boxG(0.08, 0.025, 0.6)} c="#d8c890" p={[0, 0.02, 4 - i * 2]} />
        ))}
        {(sp.town ?? true)
          ? [[-3.6, -2, 1.6, 2.2], [-4.2, -6, 2.4, 1.8], [3.8, -3.5, 1.9, 2.6], [4.4, -8, 2.8, 2.0], [-3.9, -11, 2.0, 2.4], [3.6, -13, 1.7, 1.8]].map(([x, z, h, w], i) => (
              <group key={i}>
                <M g={boxG(w, h, 1.8)} c={i % 2 ? "#4a4038" : "#5a4c40"} tex="plaster" p={[x, h / 2, z]} />
                <mesh geometry={boxG(0.25, 0.3, 0.02)} material={coreMat(i % 3 ? "#ffcf7a" : "#2a2420", 1.4)} position={[x + (x < 0 ? 0.3 : -0.3), h * 0.6, z + 0.91]} userData={{ outline: false }} />
              </group>
            ))
          : null}
        {Array.from({ length: n }, (_, i) => {
          const z = 3.2 - i * 3.0 - 6 + 1.6 * u;
          const x = i % 2 ? 0.55 : -0.55;
          return <Tank key={i} p={[x, 0.02 + Math.abs(Math.sin(u * 9 + i)) * 0.012, z]} yaw={-Math.PI / 2} s={0.62} color={sp.tank ?? "#5e6a48"} />;
        })}
        {(sp.fires ?? true) ? (
          <>
            <pointLight position={[-3.0, 0.8, -4]} color="#ff7a30" intensity={6 + 3 * Math.sin(u * 13) * Math.sin(u * 7.3)} distance={6} decay={2} />
            <pointLight position={[3.2, 0.8, -9]} color="#ff6020" intensity={6 + 3 * Math.sin(u * 11 + 1)} distance={6} decay={2} />
            <mesh geometry={sphG(0.35, 12)} material={coreMat("#ff9a40", 2.2)} position={[-3.0, 0.3 + 0.05 * Math.sin(u * 15), -4]} scale={[1, 1.6 + 0.3 * Math.sin(u * 9), 1]} userData={{ outline: false }} />
            <mesh geometry={sphG(0.3, 12)} material={coreMat("#ff8030", 2.2)} position={[3.2, 0.3 + 0.05 * Math.sin(u * 12), -9]} scale={[1, 1.7 + 0.3 * Math.sin(u * 8), 1]} userData={{ outline: false }} />
          </>
        ) : null}
        <pointLight position={[0, 3.5, 2]} color="#9fb4ff" intensity={8} distance={12} decay={2} />
        <Shafts from={[-5, 6, -6]} to={[0, 0, -2 + Math.sin(u * 0.8) * 2]} w={1.2} color="#cfe0ff" op={0.08} n={2} />
        {troops.length ? <pointLight position={[0.6, 2.6, 4.6]} color="#ffd0a0" intensity={14} distance={8} decay={2} /> : null}
        {troops.map((tr, i) => (
          <Cutout key={i} sprite={tr.a.sprite} p={tr.p ?? [1.7, 0, 2.2 - i * 1.2]} h={1.8} cam={cam.pos} lit flip={(tr.p ?? [1.7])[0] > 0} squash={tr.a.squash} tilt={tr.a.tilt} hop={tr.a.hop} />
        ))}
        {sp.stamp ? <Stamp text={sp.stamp.text} p={[0, 1.3, 2.4]} w={1.6} k={(u - sp.stamp.at) / 0.25} roll={-0.08} /> : null}
      </>
    ),
    overlay: lower(sp, u),
  };
};

export const sceneShot = (sp: Spec, u: number, t: number, reg: Reg, len: number): Sh | null => {
  switch (sp.type) {
    case "office":
      return officeShot(sp, u, t, reg, len);
    case "duo":
      return duoShot(sp, u, t, reg, len);
    case "hall":
      return hallShot(sp, u, t, reg, len);
    case "podium":
      return podiumShot(sp, u, t, reg, len);
    case "convoy":
      return convoyShot(sp, u, t, reg, len);
    default:
      return null;
  }
};
void WAR;
void mix;
void ease;

// ------------------------------------------------------------------ satellite map shots
const sheet = (file: string, x0: number, x1: number, y0: number, y1: number): Sheet => ({ file, x0: x0 / 128, x1: (x1 + 1) / 128, y0: y0 / 128, y1: (y1 + 1) / 128, cx: (x0 + x1 + 1) / 256, cy: (y0 + y1 + 1) / 256 });
export const SHEETS: Record<string, Sheet> = {
  world: WORLD,
  gulf: GULF,
  falk: sheet("maps/falk_sat.jpg", 34, 49, 77, 92),
  crimea: sheet("maps/crimea_sat.jpg", 68, 83, 38, 53),
  cuba: sheet("maps/cuba_sat.jpg", 28, 43, 48, 63),
  afghan: sheet("maps/afghan_sat.jpg", 80, 95, 43, 58),
  eastasia: sheet("maps/eastasia_sat.jpg", 98, 113, 46, 61),
  europe: sheet("maps/europe_sat.jpg", 60, 75, 36, 51),
};
const KD = 80 / 360; // world units per degree of longitude
const country = (P: Proj, s: Sheet, c: string) => (COUNTRIES[c] ?? []).map((ring) => pathOf(P, ring.map(([lo, la]) => at(s, lo, la)), true)).join("");
const biggest = (s: Sheet, c: string) => {
  const rs = COUNTRIES[c] ?? [[]];
  const r = rs.reduce((a, b) => (b.length > a.length ? b : a), rs[0]);
  return r.map(([lo, la]) => at(s, lo, la));
};
export const mapShot = (sp: MapSpec, u: number, t: number, len: number): MapShot => {
  const s = SHEETS[sp.sheet] ?? WORLD;
  const keys = (sp.keys ?? [
    { t: 0, dx: -0.18, roll: -5 },
    { t: len, h: sp.h * 0.84, dx: 0.04, roll: -2 },
  ]).map((k) => {
    const f = at(s, ...(k.f ?? sp.f));
    const h = k.h ?? sp.h;
    return { t: k.t, pos: [f[0] + (k.dx ?? 0) * h, h, f[2] + h * (k.back ?? 1.25)] as V3, look: f, fov: k.fov ?? 36, roll: k.roll ?? 0 };
  });
  const cam = drift(mapCamAt(keys, u), t, 0.003);
  const p = (ll: LL) => at(s, ll[0], ll[1]);
  const wash = sp.wash ?? "blood";
  return {
    sheet: s,
    cam,
    wash: wash === "blood" ? "#8a2620" : wash === "night" ? "#24304a" : "#3a3634",
    washK: wash === "charcoal" ? 0.7 : 0.82,
    filter: wash === "charcoal" ? CHARCOAL : BLOOD,
    svg: (P) => (
      <>
        {(sp.fills ?? []).map((fl, i) => {
          const k = ease((u - (fl.at ?? 0)) / 0.5);
          const turn = fl.to ? ease((u - (fl.turn ?? 0)) / 0.8) : 0;
          const d = country(P, s, fl.c);
          return (
            <g key={i} fillRule="evenodd">
              <path d={d} fill={fl.color} opacity={(fl.op ?? 0.3) * k * (1 - turn)} />
              {fl.to ? <path d={d} fill={fl.to} opacity={0.62 * turn} filter="url(#glow)" /> : null}
              {fl.to ? <path d={d} fill={fl.to} opacity={0.4 * turn} /> : null}
            </g>
          );
        })}
        {(sp.borders ?? []).map((b, i) => (
          <Border key={i} P={P} pts={biggest(s, b.c)} grow={(u - (b.at ?? 0)) / (b.dur ?? 0.9)} w={b.w ?? 3} color={b.color ?? "#f97316"} />
        ))}
        {(sp.lines ?? []).map((b, i) => (
          <Border key={i} P={P} pts={b.pts.map(p)} close={b.close ?? false} grow={(u - (b.at ?? 0)) / (b.dur ?? 0.9)} w={b.w ?? 3} color={b.color ?? "#f97316"} />
        ))}
        {(sp.rings ?? []).map((r, i) => (
          <Ring key={i} P={P} c={p(r.c)} r={r.r * KD} grow={(u - r.at) / (r.dur ?? 0.6)} spin={u * 0.4} n={48} w={(r.w ?? 0.012) * sp.h} color={r.color ?? "#e0364a"} />
        ))}
        {(sp.routes ?? []).map((r, i) => (
          <Route key={i} P={P} a={p(r.a)} b={p(r.b)} grow={(u - r.at) / (r.dur ?? 0.9)} lift={r.lift ?? 0.08} />
        ))}
        {(sp.blasts ?? []).map((b, i) => {
          const k = (u - b.at) / 0.55;
          if (k <= 0 || k >= 1) return null;
          const q = P(p(b.p));
          return (
            <g key={i} opacity={1 - k}>
              <circle cx={q.x} cy={q.y} r={10 + 70 * ease(k)} fill="none" stroke="#fff" strokeWidth={5 * (1 - k)} />
              <circle cx={q.x} cy={q.y} r={18 * (1 - k)} fill="#fff" filter="url(#glow)" />
            </g>
          );
        })}
      </>
    ),
    html: (P) => (
      <>
        {(sp.pins ?? []).map((q, i) => (
          <Pin key={i} P={P} p={p(q.p)} text={q.text} k={(u - q.at) / 0.3} color={q.color} fg={q.fg} up={q.up ?? 60} size={q.size ?? 28} />
        ))}
        {(sp.strips ?? []).map((q, i) => {
          const xy = q.xy ?? (() => {
            const v = P(p(q.p!));
            return [v.x, v.y] as [number, number];
          })();
          return <Strip key={i} x={xy[0]} y={xy[1]} text={q.text} k={(u - q.at) / 0.25} rot={q.rot ?? -3} size={q.size ?? 38} bg={q.red ? "#c1272d" : undefined} />;
        })}
        {(sp.tags ?? []).map((q, i) => (
          <Tag key={i} x={q.xy[0]} y={q.xy[1]} text={q.text} k={(u - q.at) / 0.3} size={q.size ?? 32} inv={q.inv} />
        ))}
        {sp.slug ? <MapSlug text={sp.slug} /> : null}
      </>
    ),
  };
};
export const mapLower = (sp: MapSpec, u: number) => (
  <>
    {(sp.lts ?? []).map(([a, b, i, o], j) => (
      <LowerThird key={j} title={a} slug={b} u={u} at={i} out={o} />
    ))}
  </>
);
void mx;
void my;
void THREE;
