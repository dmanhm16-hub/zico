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
import { FR } from "../gulf/format";

export type LL = [number, number];
export type LT = [string, string, number, number]; // title, slug, in, out
export type CamCut = [string, number]; // preset, start (shot seconds)
export type StampSpec = { text: string; at: number };
type Base = { s: number; slug?: string; lts?: LT[]; cams?: CamCut[]; stamp?: StampSpec };
export type OfficeSpec = Base & { type: "office"; who: string; beats: Beat[]; flag?: string; wall?: string; guest?: string; guestBeats?: Beat[]; ring?: [number, number][] };
export type DuoSpec = Base & { type: "duo"; L: string; R: string; beatsL: Beat[]; beatsR: Beat[]; flagL?: string; flagR?: string; wallL?: string; wallR?: string };
export type HallSpec = Base & { type: "hall"; who: string[]; beats: Beat[][]; flag?: string; wall?: string; sign?: string[] };
export type PodiumSpec = Base & { type: "podium"; who: string; beats: Beat[]; screen?: string[]; screenAt?: number; flag?: string; wall?: string };
export type ConvoySpec = Base & { type: "convoy"; ground?: string; tank?: string; n?: number; fires?: boolean; town?: boolean; snow?: boolean; troops?: { who: string; beats: Beat[]; p?: V3 }[] };
export type FleetSpec = Base & { type: "fleet"; sea?: boolean; ships?: number; carrier?: boolean; planes?: number; style?: "prop" | "jet" | "cargo"; ship?: string; plane?: string; ground?: string; fires?: boolean; chutes?: number };
export type MapSpec = Base & {
  type: "map";
  sheet: string;
  f: LL;
  h: number;
  keys?: { t: number; f?: LL; h?: number; dx?: number; back?: number; fov?: number; roll?: number }[];
  wash?: "blood" | "charcoal" | "night" | "ocean";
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
export type Spec = OfficeSpec | DuoSpec | HallSpec | PodiumSpec | ConvoySpec | FleetSpec | MapSpec;
export type Sh = { cam: Cam; mood: typeof NOIR; focus: V3; blur: number; scene: React.ReactNode; overlay?: React.ReactNode };

// ------------------------------------------------------------------ camera presets
type PK = { f: number; pos: V3; look: V3; fov: number; roll?: number };
type Preset = { keys: PK[]; focus: V3; blur: number };
const rig = (P: Record<string, Preset>, cams: CamCut[], len: number) => {
  // a tall film names the same set-ups, framed for 9:16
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
/** tall films: the bottom third darkens a little so the titles read over a busy picture */
const Foot: React.FC = () => <div style={{ position: "absolute", inset: 0, background: "linear-gradient(to bottom, transparent 58%, rgba(4,2,8,.5) 74%, rgba(4,2,8,.72) 100%)" }} />;
/** ...and a soft shadow behind the archive line at the top */
const Head: React.FC = () => <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 420, background: "linear-gradient(to bottom, rgba(4,2,8,.72) 0%, rgba(4,2,8,.55) 50%, transparent 100%)" }} />;
/** tall films outdoors: the sky fills half the picture, so a painted backdrop gives it a moon, stars and lit clouds (ember: a glow of fire on the horizon) */
const skyTex = (ember: boolean) =>
  canvasTex(`tallsky${ember}`, 2048, 1024, (g, w, h) => {
    const rnd = (n: number) => ((Math.sin(n * 127.1) * 43758.5453) % 1 + 1) % 1;
    const gr = g.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, "#070a1c");
    gr.addColorStop(0.55, "#121a3e");
    gr.addColorStop(0.86, ember ? "#4a2636" : "#26366c");
    gr.addColorStop(1, ember ? "#a04a26" : "#3c5090");
    g.fillStyle = gr;
    g.fillRect(0, 0, w, h);
    for (let i = 0; i < 260; i++) {
      g.fillStyle = `rgba(226,234,255,${0.25 + 0.6 * rnd(i + 0.3)})`;
      g.beginPath();
      g.arc(rnd(i) * w, rnd(i + 0.7) * h * 0.8, 0.9 + 1.7 * rnd(i + 0.1), 0, 7);
      g.fill();
    }
    for (let i = 0; i < 26; i++) {
      const x = rnd(i + 5) * w, y = h * (0.42 + 0.46 * rnd(i + 9)), s = 60 + 90 * rnd(i + 2);
      for (let k = -2; k <= 2; k++) {
        const c = g.createRadialGradient(x + k * s * 0.8, y, 0, x + k * s * 0.8, y, s);
        c.addColorStop(0, ember ? "rgba(120,66,74,.30)" : "rgba(84,104,170,.30)");
        c.addColorStop(1, "rgba(0,0,0,0)");
        g.fillStyle = c;
        g.save();
        g.translate(0, y * 0.72);
        g.scale(1, 0.28);
        g.fillRect(x + (k * 0.8 - 1) * s, y - s, 2 * s, 2 * s);
        g.restore();
      }
    }
  });
const NightSky: React.FC<{ ember: boolean; moon: number; u: number }> = ({ ember, moon, u }) =>
  FR.tall ? (
    <group position={[0, 0, -30]}>
      <mesh position={[u * 0.06, 17, 0]} userData={{ outline: false }}>
        <planeGeometry args={[76, 38]} />
        <meshBasicMaterial map={skyTex(ember)} toneMapped={false} fog={false} />
      </mesh>
      <mesh position={[moon, 11.5, 0.5]} userData={{ outline: false }}>
        <circleGeometry args={[1.15, 40]} />
        <meshBasicMaterial color="#e8ecff" toneMapped={false} fog={false} />
      </mesh>
    </group>
  ) : null;
const lower = (sp: Base, u: number) => (
  <>
    {FR.tall ? <Foot /> : null}
    {FR.tall ? <Head /> : null}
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
const GPT: V3 = [0.98, 0, 0.8], GHT: V3 = [0.98, 1.45, 0.8];
const OFFICE_T: Record<string, Preset> = {
  push: { keys: [{ f: 0, pos: [-0.5, 1.3, 5.6], look: [0, 1.45, -0.6], fov: 43, roll: 2 }, { f: 1, pos: [-0.2, 1.35, 4.3], look: [0, 1.45, -0.6], fov: 42, roll: 0 }], focus: [0, 1.5, -0.6], blur: 1.0 },
  desk: { keys: [{ f: 0, pos: [2.5, 1.1, 3.0], look: [0.15, 1.3, -0.4], fov: 42, roll: 4 }, { f: 1, pos: [2.1, 1.14, 3.1], look: [0.05, 1.35, -0.45], fov: 40, roll: 2 }], focus: [0, 1.5, -0.6], blur: 1.4 },
  close: { keys: [{ f: 0, pos: [-0.55, 0.95, 2.7], look: [0, 1.6, -0.7], fov: 41, roll: -6 }, { f: 1, pos: [-0.35, 1.0, 2.3], look: [0, 1.62, -0.7], fov: 39, roll: -3 }], focus: HEAD, blur: 1.6 },
  side: { keys: [{ f: 0, pos: [1.9, 0.8, 3.7], look: [0.05, 1.4, -0.5], fov: 42, roll: -6 }, { f: 1, pos: [1.6, 0.85, 3.2], look: [0.05, 1.45, -0.5], fov: 41, roll: -3 }], focus: [0, 1.55, -0.6], blur: 1.5 },
  high: { keys: [{ f: 0, pos: [-2.2, 2.6, 4.2], look: [0.1, 1.3, -0.3], fov: 44, roll: 5 }, { f: 1, pos: [-1.7, 2.35, 3.7], look: [0.12, 1.32, -0.35], fov: 42, roll: 2 }], focus: [0, 1.4, -0.5], blur: 1.2 },
  wide: { keys: [{ f: 0, pos: [0.2, 1.05, 6.2], look: [0.46, 1.4, -0.2], fov: 44, roll: -3 }, { f: 1, pos: [0.5, 1.1, 5.5], look: [0.48, 1.4, -0.2], fov: 43, roll: -1 }], focus: [0.4, 1.3, 0], blur: 1.0 },
  guest: { keys: [{ f: 0, pos: [-0.7, 1.1, 3.9], look: [0.85, 1.35, 0.8], fov: 42, roll: 4 }, { f: 1, pos: [-0.4, 1.1, 3.5], look: [0.9, 1.38, 0.8], fov: 40, roll: 2 }], focus: GHT, blur: 1.6 },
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
  const r = rig(FR.tall ? OFFICE_T : OFFICE, sp.cams ?? [["push", 0]], len)(u);
  const sa = sp.stamp?.at ?? 1e9;
  const cam = handheld(r.cam, t, 0.005, hits(sp), u);
  const A = perform(reg, sp.who, sp.beats, u, t, 1, sp.stamp ? [sa] : []);
  const B = sp.guest ? perform(reg, sp.guest, sp.guestBeats ?? [{ t: -1, pose: "idle", expr: "neutral", yaw: 0.4 }], u, t + 1, 7) : null;
  const gp = FR.tall ? GPT : GP;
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
            <pointLight position={[gp[0] - 0.4, 1.8, gp[2] + 1.4]} color="#ffc890" intensity={4} distance={4} decay={2} />
            <Cutout sprite={B.sprite} p={gp} h={2.0} cam={cam.pos} lit flip squash={B.squash} tilt={-B.tilt} hop={B.hop} />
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
const LT3: V3 = [-0.74, 0, 0], RT3: V3 = [0.74, 0, 0.12];
const HLT: V3 = [LT3[0], 1.45, 0], HRT: V3 = [RT3[0], 1.45, 0];
const DUO_T: Record<string, Preset> = {
  arc: { keys: [{ f: 0, pos: [-2.8, 1.7, 5.0], look: [-0.1, 1.5, 0], fov: 44, roll: 5 }, { f: 0.5, pos: [-1.4, 1.35, 5.6], look: [0, 1.5, 0], fov: 43, roll: 2 }, { f: 1, pos: [0.4, 1.1, 5.6], look: [0, 1.5, 0], fov: 42, roll: 0 }], focus: [0, 1.3, 0], blur: 1.2 },
  closeL: { keys: [{ f: 0, pos: [-0.2, 0.85, 3.2], look: HLT, fov: 41, roll: -6 }, { f: 1, pos: [-0.5, 0.95, 2.75], look: HLT, fov: 39, roll: -3 }], focus: HLT, blur: 1.5 },
  closeR: { keys: [{ f: 0, pos: [0.2, 0.85, 3.3], look: HRT, fov: 41, roll: 6 }, { f: 1, pos: [0.5, 0.95, 2.85], look: HRT, fov: 39, roll: 3 }], focus: HRT, blur: 1.5 },
  wide: { keys: [{ f: 0, pos: [0.3, 1.1, 5.7], look: [0, 1.5, 0], fov: 43, roll: -2 }, { f: 1, pos: [0.1, 2.1, 6.2], look: [0, 1.45, 0], fov: 43, roll: 0 }], focus: [0, 1.3, 0], blur: 1.0 },
  overL: { keys: [{ f: 0, pos: [-1.9, 1.5, 3.0], look: [0.45, 1.4, 0], fov: 42, roll: 4 }, { f: 1, pos: [-1.6, 1.5, 2.7], look: [0.5, 1.42, 0], fov: 40, roll: 2 }], focus: HRT, blur: 1.8 },
  overR: { keys: [{ f: 0, pos: [1.9, 1.5, 3.1], look: [-0.45, 1.4, 0], fov: 42, roll: -4 }, { f: 1, pos: [1.6, 1.5, 2.8], look: [-0.5, 1.42, 0], fov: 40, roll: -2 }], focus: HLT, blur: 1.8 },
};
const duoShot = (sp: DuoSpec, u: number, t: number, reg: Reg, len: number): Sh => {
  const pl = FR.tall ? LT3 : L, pr = FR.tall ? RT3 : R, fx = FR.tall ? 0.8 : 2.2, fy = FR.tall ? 3.15 : 2.9;
  const r = rig(FR.tall ? DUO_T : DUO, sp.cams ?? [["arc", 0]], len)(u);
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
        <group position={[-fx, fy, -1.66]} scale={FR.tall ? 0.73 : 1}>
          {FR.tall && sp.flagL === "none" ? null : <WallFlag tex={flag(sp.flagL)} p={[0, 0, 0]} roll={FR.tall ? 0.02 : 0.05} />}
        </group>
        <group position={[fx, fy, -1.66]} scale={FR.tall ? 0.73 : 1}>
          {FR.tall && sp.flagR === "none" ? null : <WallFlag tex={flag(sp.flagR)} p={[0, 0, 0]} roll={FR.tall ? -0.02 : -0.05} />}
        </group>
        <pointLight position={[-1.6, 3.4, 1.2]} color="#9fb8ff" intensity={16} distance={7} decay={2} />
        <pointLight position={[1.6, 3.4, 1.2]} color="#ff9a70" intensity={16} distance={7} decay={2} />
        <Shafts from={[-1.5, 5, -0.7]} to={[-1.3, 0.1, -0.9]} w={2.2} color="#8fb0ff" op={0.09} n={3} />
        <Shafts from={[1.5, 5, -0.7]} to={[1.3, 0.1, -0.9]} w={2.2} color="#ff9a70" op={0.09} n={3} />
        <Cutout sprite={A.sprite} p={pl} h={1.9} cam={cam.pos} lit squash={A.squash} tilt={A.tilt} hop={A.hop} />
        <Cutout sprite={B.sprite} p={pr} h={1.9} cam={cam.pos} lit flip squash={B.squash} tilt={-B.tilt} hop={B.hop} />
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
const HALL_T: Record<string, Preset> = {
  truck: { keys: [{ f: 0, pos: [-2.4, 1.1, 3.6], look: [-0.5, 1.4, -0.6], fov: 46, roll: 4 }, { f: 1, pos: [-0.8, 1.1, 4.0], look: [0.2, 1.4, -0.6], fov: 45, roll: 1 }], focus: [-0.4, 1.4, -0.6], blur: 1.4 },
  low: { keys: [{ f: 0, pos: [0.25, 0.5, 5.0], look: [0, 1.4, -0.5], fov: 45, roll: -5 }, { f: 1, pos: [0.1, 0.58, 4.0], look: [0, 1.4, -0.5], fov: 43, roll: -2 }], focus: [0, 1.3, -0.6], blur: 1.4 },
  close: { keys: [{ f: 0, pos: [0.45, 1.15, 2.7], look: [0, 1.5, -0.8], fov: 41, roll: -4 }, { f: 1, pos: [0.3, 1.18, 2.3], look: [0, 1.52, -0.8], fov: 39, roll: -2 }], focus: [0, 1.6, -0.8], blur: 1.7 },
  wide: { keys: [{ f: 0, pos: [0.5, 1.5, 6.3], look: [0, 1.75, -1], fov: 45, roll: 2 }, { f: 1, pos: [0.2, 1.4, 5.4], look: [0, 1.7, -1], fov: 44, roll: 0 }], focus: [0, 1.3, -0.6], blur: 1.0 },
};
const hallShot = (sp: HallSpec, u: number, t: number, reg: Reg, len: number): Sh => {
  const r = rig(FR.tall ? HALL_T : HALL, sp.cams ?? [["truck", 0]], len)(u);
  const cam = handheld(r.cam, t, 0.006, hits(sp), u);
  const sh = sp.stamp ? [sp.stamp.at] : [];
  const T3 = FR.tall && sp.who.length === 3, four = sp.who.length === 4;
  // the middle ones stand a step back in a crowded row
  const back = (i: number) => (T3 && i === 1) || (four && (i === 1 || i === 2));
  const xs = four ? (FR.tall ? [-1.1, -0.38, 0.38, 1.1] : [-1.8, -0.6, 0.6, 1.8]) : sp.who.length === 3 ? (T3 ? [-0.98, 0, 0.98] : [-1.5, 0, 1.5]) : sp.who.length === 2 ? (FR.tall ? [-0.62, 0.62] : [-0.8, 0.8]) : [0];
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
        {sp.sign ? (
          <mesh position={[0, 3.4, -2.24]} userData={{ outline: false }}>
            <planeGeometry args={[2.56, 1.44]} />
            <meshBasicMaterial map={screenTex(sp.sign)} toneMapped={false} />
          </mesh>
        ) : (
          <WallFlag tex={flag(sp.flag)} p={[0, FR.tall ? 3.35 : 3.1, -2.26]} />
        )}
        <pointLight position={[0, 3.2, FR.tall ? 0.1 : -1.2]} color="#5f8fe0" intensity={FR.tall ? 11 : 9} distance={7} decay={2} />
        <Shafts from={[0, 5.2, -1.6]} to={[0, 0.4, -1.3]} w={4.6} color="#8fb0ff" op={0.07} n={3} />
        {sp.who.map((w, i) => (
          <Cutout key={w + i} sprite={acts[i].sprite} p={[xs[i], back(i) ? 0.22 : 0.05, back(i) ? -1.05 : -0.6]} h={2.0} cam={cam.pos} lit shadow={false} squash={acts[i].squash} tilt={acts[i].tilt} hop={acts[i].hop} />
        ))}
        <M g={boxG(5.2, 0.62, 0.7)} c="#3a2a22" tex="wood" p={[0, 0.31, 0.15]} />
        <M g={boxG(5.4, 0.08, 0.9)} c="#4a3426" tex="wood" p={[0, 0.66, 0.15]} />
        <DeskLamp p={[-2.2, 0.7, 0.2]} yaw={0.3} power={6} />
        <DeskLamp p={[2.2, 0.7, 0.2]} yaw={2.8} power={6} />
        {sp.stamp ? <Stamp text={sp.stamp.text} p={FR.tall ? [0, 2.62, 0.1] : [0.98, 0.66, 0.6]} w={FR.tall ? 1.9 : 1.4} k={(u - sp.stamp.at) / 0.25} roll={-0.06} /> : null}
      </>
    ),
    overlay: lower(sp, u),
  };
};

// ------------------------------------------------------------------ podium: a speaker at a lectern, a big screen behind
const SP: V3 = [0, 0.05, -0.1], SH: V3 = [0, 1.78, -0.1], SCR_W: V3 = [1.85, 2.35, -2.28];
const PODIUM: Record<string, Preset> = {
  wide: { keys: [{ f: 0, pos: [0.9, 1.15, 6.2], look: [0.7, 1.6, -0.8], fov: 32, roll: 2 }, { f: 1, pos: [0.5, 1.2, 5.3], look: [0.6, 1.62, -0.8], fov: 31, roll: 0 }], focus: [0, 1.6, -0.1], blur: 1.4 },
  low: { keys: [{ f: 0, pos: [-0.9, 0.75, 2.7], look: SH, fov: 29, roll: -6 }, { f: 1, pos: [-0.6, 0.8, 2.25], look: [0, 1.8, -0.1], fov: 27, roll: -3 }], focus: SH, blur: 2.2 },
  close: { keys: [{ f: 0, pos: [0.55, 1.5, 2.3], look: SH, fov: 28, roll: 2 }, { f: 1, pos: [0.4, 1.52, 1.95], look: SH, fov: 27, roll: 1 }], focus: SH, blur: 2.4 },
  screen: { keys: [{ f: 0, pos: [-1.0, 1.55, 3.0], look: [SCR_W[0] - 0.2, 2.2, SCR_W[2]], fov: 30, roll: 3 }, { f: 1, pos: [-0.6, 1.6, 2.4], look: [SCR_W[0] - 0.1, 2.25, SCR_W[2]], fov: 28, roll: 1 }], focus: [SCR_W[0], 2.2, SCR_W[2]], blur: 2.0 },
};
const SCRT: V3 = [0, 3.62, -2.28];
const PODIUM_T: Record<string, Preset> = {
  wide: { keys: [{ f: 0, pos: [0.7, 1.25, 6.5], look: [0, 2.0, -0.8], fov: 46, roll: 2 }, { f: 1, pos: [0.3, 1.3, 5.6], look: [0, 2.02, -0.8], fov: 46, roll: 0 }], focus: [0, 1.6, -0.1], blur: 1.0 },
  low: { keys: [{ f: 0, pos: [-0.45, 0.95, 3.6], look: [0, 1.95, -0.1], fov: 46, roll: -5 }, { f: 1, pos: [-0.25, 1.0, 3.15], look: [0, 1.95, -0.1], fov: 45, roll: -2.5 }], focus: SH, blur: 1.6 },
  close: { keys: [{ f: 0, pos: [0.55, 1.5, 2.8], look: [0, 1.62, -0.1], fov: 40, roll: 2 }, { f: 1, pos: [0.4, 1.52, 2.4], look: [0, 1.64, -0.1], fov: 39, roll: 1 }], focus: SH, blur: 1.7 },
  screen: { keys: [{ f: 0, pos: [-0.8, 1.5, 4.6], look: [0, 2.75, SCRT[2]], fov: 42, roll: 3 }, { f: 1, pos: [-0.4, 1.55, 3.9], look: [0, 2.85, SCRT[2]], fov: 41, roll: 1 }], focus: [0, 3.4, SCRT[2]], blur: 1.2 },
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
  const SCR = FR.tall ? SCRT : SCR_W;
  const r = rig(FR.tall ? PODIUM_T : PODIUM, sp.cams ?? [["wide", 0]], len)(u);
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
        <M g={boxG(14, FR.tall ? 9 : 6, 0.2)} c={sp.wall ?? "#2a3550"} tex="plaster" p={[0, FR.tall ? 4.5 : 3, -2.45]} />
        <M g={boxG(3.9, 2.25, 0.08)} c="#101014" p={[SCR[0], SCR[1], SCR[2] - 0.06]} />
        <mesh position={SCR} userData={{ outline: false }}>
          <planeGeometry args={[3.7, 2.08]} />
          <meshBasicMaterial map={screenTex(on ? sp.screen! : [""])} toneMapped={false} />
        </mesh>
        <pointLight position={[SCR[0], SCR[1], SCR[2] + 1.0]} color="#7fa8ff" intensity={on ? 7 : 3} distance={4} decay={2} />
        {FR.tall ? (
          <>
            <WallFlag tex={flag(sp.flag)} p={[-1.42, 1.75, -2.3]} roll={0.02} />
            <WallFlag tex={flag(sp.flag)} p={[1.42, 1.75, -2.3]} roll={-0.02} />
          </>
        ) : (
          <WallFlag tex={flag(sp.flag)} p={[-2.3, 2.7, -2.3]} roll={0.03} />
        )}
        <Cutout sprite={A.sprite} p={SP} h={2.1} cam={cam.pos} lit shadow={false} squash={A.squash} tilt={A.tilt} hop={A.hop} />
        <M g={boxG(0.95, 1.12, 0.5)} c="#4a3426" tex="wood" p={[0, 0.56, 0.3]} />
        <M g={boxG(1.05, 0.06, 0.62)} c="#5a4030" tex="wood" p={[0, 1.15, 0.3]} r={[0.18, 0, 0]} />
        <M g={cylG(0.012, 0.012, 0.42, 8)} c="#1a1a1e" p={[0.18, 1.36, 0.36]} r={[0.5, 0, -0.2]} />
        <M g={sphG(0.04, 12)} c="#2a2a30" p={[0.22, 1.56, 0.26]} />
        <pointLight position={[-0.8, 2.6, 1.8]} color="#ffd8a8" intensity={10} distance={6} decay={2} />
        <Shafts from={[-0.8, 5, -1.2]} to={[-0.1, 0.2, -1.0]} w={2.0} color="#ffe0b0" op={0.08} n={3} />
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
const CONVOY_T: Record<string, Preset> = {
  low: { keys: [{ f: 0, pos: [0.8, 0.3, 6.5], look: [0, 1.2, -2], fov: 48, roll: -5 }, { f: 1, pos: [1.0, 0.36, 5.6], look: [0, 1.2, -2], fov: 47, roll: -3 }], focus: [0, 0.5, 1], blur: 1.2 },
  high: { keys: [{ f: 0, pos: [4.0, 5.6, 9.0], look: [0.4, 0.2, -2.2], fov: 46, roll: 6 }, { f: 1, pos: [3.0, 4.6, 7.6], look: [0.4, 0.3, -2.4], fov: 45, roll: 3 }], focus: [0, 0, -2], blur: 0.7 },
  side: { keys: [{ f: 0, pos: [3.6, 1.1, 3.0], look: [0, 0.9, -0.8], fov: 46, roll: 3 }, { f: 1, pos: [3.3, 1.15, 1.2], look: [0, 0.9, -2.6], fov: 46, roll: 1 }], focus: [0, 0.6, -1], blur: 1.0 },
  troop: { keys: [{ f: 0, pos: [0.3, 1.05, 6.9], look: [1.5, 1.25, 1.9], fov: 42, roll: 3 }, { f: 1, pos: [0.5, 1.05, 6.3], look: [1.5, 1.28, 1.9], fov: 40.5, roll: 1.5 }], focus: [1.7, 1.3, 2.2], blur: 1.5 },
};
const convoyShot = (sp: ConvoySpec, u: number, t: number, reg: Reg, len: number): Sh => {
  const r = rig(FR.tall ? CONVOY_T : CONVOY, sp.cams ?? [["low", 0]], len)(u);
  const n = sp.n ?? 5;
  const shake = Array.from({ length: n }, (_, i) => [0.4 + i * 0.9, 0.004] as [number, number]);
  const cam = handheld(r.cam, t, 0.006, [...hits(sp), ...shake], u);
  const near: V3[] = [[1.95, 0, 2.1], [1.08, 0, 1.2]];
  const troops = (sp.troops ?? []).map((tr, i) => ({ ...tr, ...(FR.tall && (sp.troops ?? []).length > 1 && near[i] ? { p: near[i] } : {}), a: perform(reg, tr.who, tr.beats, u, t + i, 8 + i) }));
  const g = sp.ground ?? "#6a5a44";
  return {
    cam,
    mood: NOIR,
    focus: r.focus,
    blur: r.blur,
    scene: (
      <>
        <NightSky ember={(sp.fires ?? true) && !sp.snow} moon={3.2} u={u} />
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
        {sp.snow ? <Snow u={u} /> : null}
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

// ------------------------------------------------------------------ fleet: ships on a night sea (or dark ground) with aircraft overhead
const fr = (x: number) => x - Math.floor(x);
const flake = coreMat("#dfe8ff", 1.1);
const Snow: React.FC<{ u: number }> = ({ u }) => (
  <>
    {Array.from({ length: 90 }, (_, i) => {
      const a = fr(Math.sin(i * 12.9898) * 43758.5453), b = fr(Math.sin(i * 78.233) * 12543.123), c = fr(Math.sin(i * 39.425) * 9631.77);
      return <mesh key={i} geometry={sphG(0.022 + 0.018 * c, 6)} material={flake} position={[(a - 0.5) * 9 + 0.3 * Math.sin(u * 1.3 + i), 5 * fr(b - u * (0.13 + 0.08 * c)), 5 - c * 11]} userData={{ outline: false }} />;
    })}
  </>
);
const Ship: React.FC<{ p: V3; s?: number; yaw?: number; c: string; carrier?: boolean }> = ({ p, s = 1, yaw = 0, c, carrier }) => (
  <group position={p} rotation={[0, yaw, 0]} scale={s}>
    <M g={boxG(3.2, 0.42, 0.72)} c={c} p={[0, 0.2, 0]} />
    <M g={boxG(0.509, 0.42, 0.509)} c={c} p={[1.6, 0.2, 0]} r={[0, Math.PI / 4, 0]} />
    {carrier ? (
      <>
        <M g={boxG(4.0, 0.08, 1.05)} c="#6a6660" p={[0.1, 0.46, 0]} />
        <M g={boxG(0.7, 0.5, 0.22)} c={c} p={[0.2, 0.74, -0.38]} />
        <M g={cylG(0.02, 0.03, 0.7, 8)} c="#2a2a30" p={[0.2, 1.3, -0.38]} />
      </>
    ) : (
      <>
        <M g={boxG(0.95, 0.34, 0.46)} c={c} p={[0.1, 0.58, 0]} />
        <M g={boxG(0.45, 0.32, 0.36)} c={c} p={[0.32, 0.9, 0]} />
        <M g={cylG(0.11, 0.13, 0.46, 14)} c="#2c2c32" p={[-0.25, 0.95, 0]} r={[0, 0, 0.12]} />
        <M g={cylG(0.018, 0.028, 0.9, 8)} c="#2a2a30" p={[0.32, 1.45, 0]} />
        {[1.02, -0.95].map((x) => (
          <group key={x} position={[x, 0.5, 0]} rotation={[0, x < 0 ? Math.PI : 0, 0]}>
            <M g={boxG(0.34, 0.18, 0.36)} c={c} p={[0, 0, 0]} />
            <M g={cylG(0.024, 0.024, 0.5, 8)} c="#2a2a30" p={[0.36, 0.06, 0.08]} r={[0, 0, Math.PI / 2 - 0.12]} />
            <M g={cylG(0.024, 0.024, 0.5, 8)} c="#2a2a30" p={[0.36, 0.06, -0.08]} r={[0, 0, Math.PI / 2 - 0.12]} />
          </group>
        ))}
      </>
    )}
    {[-1.1, -0.7, 0.75, 1.2].map((x) => (
      <mesh key={x} geometry={sphG(0.035, 8)} material={coreMat("#ffcf7a", 1.6)} position={[x, 0.26, 0.37]} userData={{ outline: false }} />
    ))}
  </group>
);
// nose toward +z
const Plane: React.FC<{ p: V3; s?: number; yaw?: number; bank?: number; c: string; style: string; u: number }> = ({ p, s = 1, yaw = 0, bank = 0, c, style, u }) => (
  <group position={p} rotation={[0, yaw, bank]} scale={s}>
    {style === "jet" ? (
      <>
        <M g={cylG(0.1, 0.13, 1.3, 14)} c={c} r={[Math.PI / 2, 0, 0]} p={[0, 0, 0]} />
        <M g={cylG(0.01, 0.1, 0.45, 14)} c={c} r={[Math.PI / 2, 0, 0]} p={[0, 0, 0.87]} />
        {[-1, 1].map((k) => (
          <React.Fragment key={k}>
            <M g={boxG(0.8, 0.03, 0.34)} c={c} p={[k * 0.42, 0, -0.18]} r={[0, k * 0.55, 0]} />
            <M g={boxG(0.36, 0.025, 0.18)} c={c} p={[k * 0.2, 0.02, -0.66]} r={[0, k * 0.5, 0]} />
          </React.Fragment>
        ))}
        <M g={boxG(0.03, 0.36, 0.26)} c={c} p={[0, 0.22, -0.6]} r={[-0.4, 0, 0]} />
        <mesh geometry={sphG(0.09, 10)} material={coreMat("#ff9a40", 2.4)} position={[0, 0, -0.7]} scale={[1, 1, 2.2 + 0.4 * Math.sin(u * 40)]} userData={{ outline: false }} />
      </>
    ) : (
      <>
        <M g={cylG(style === "cargo" ? 0.17 : 0.13, 0.07, 1.4, 14)} c={c} r={[Math.PI / 2, 0, 0]} />
        <M g={sphG(style === "cargo" ? 0.17 : 0.13, 14)} c={c} p={[0, 0, 0.7]} />
        <M g={boxG(style === "cargo" ? 2.7 : 1.9, 0.04, 0.32)} c={c} p={[0, style === "cargo" ? 0.06 : -0.03, 0.22]} />
        <M g={boxG(0.75, 0.03, 0.2)} c={c} p={[0, 0.03, -0.62]} />
        <M g={boxG(0.035, 0.36, 0.24)} c={c} p={[0, 0.2, -0.62]} />
        {(style === "cargo" ? [-0.95, -0.5, 0.5, 0.95] : [0]).map((x) => (
          <React.Fragment key={x}>
            {style === "cargo" ? <M g={cylG(0.065, 0.065, 0.32, 10)} c="#3a3a40" p={[x, 0.04, 0.42]} r={[Math.PI / 2, 0, 0]} /> : null}
            <M g={boxG(style === "cargo" ? 0.42 : 0.62, 0.035, 0.015)} c="#1a1a1e" p={[x, style === "cargo" ? 0.04 : 0, style === "cargo" ? 0.6 : 0.86]} r={[0, 0, u * 31 + x]} />
          </React.Fragment>
        ))}
        {style === "cargo" ? null : <M g={sphG(0.1, 12)} c="#9fc4e8" p={[0, 0.12, 0.2]} />}
      </>
    )}
  </group>
);
const FLEET: Record<string, Preset> = {
  sea: { keys: [{ f: 0, pos: [1.6, 0.55, 6.6], look: [0, 0.95, -2], fov: 34, roll: -4 }, { f: 1, pos: [0.9, 0.7, 5.6], look: [0, 1.05, -2], fov: 33, roll: -1 }], focus: [0, 0.8, -1.5], blur: 1.0 },
  air: { keys: [{ f: 0, pos: [-2.9, 4.7, 5.6], look: [0.1, 2.55, -0.9], fov: 34, roll: 7 }, { f: 1, pos: [-2.0, 4.3, 5.0], look: [0.2, 2.6, -0.8], fov: 32, roll: 3 }], focus: [0, 2.8, 0], blur: 1.0 },
  above: { keys: [{ f: 0, pos: [3.6, 5.4, 6.6], look: [0, 1.2, -1.6], fov: 34, roll: 5 }, { f: 1, pos: [2.8, 4.7, 6.0], look: [0, 1.3, -1.4], fov: 33, roll: 2 }], focus: [0, 1.6, -1], blur: 0.8 },
};
const FLEET_T: Record<string, Preset> = {
  sea: { keys: [{ f: 0, pos: [1.6, 0.8, 7.6], look: [-0.2, 1.6, -2], fov: 47, roll: -3 }, { f: 1, pos: [0.9, 0.9, 6.6], look: [-0.2, 1.65, -2], fov: 46, roll: -1 }], focus: [0, 0.8, -1.5], blur: 0.8 },
  air: { keys: [{ f: 0, pos: [-2.9, 5.0, 6.4], look: [0.1, 2.3, -0.9], fov: 48, roll: 6 }, { f: 1, pos: [-2.0, 4.6, 5.8], look: [0.15, 2.35, -0.8], fov: 46, roll: 3 }], focus: [0, 2.8, 0], blur: 0.8 },
  above: { keys: [{ f: 0, pos: [3.4, 6.2, 7.6], look: [0, 1.3, -1.6], fov: 48, roll: 5 }, { f: 1, pos: [2.6, 5.4, 6.8], look: [0, 1.4, -1.4], fov: 47, roll: 2 }], focus: [0, 1.6, -1], blur: 0.7 },
};
const fleetShot = (sp: FleetSpec, u: number, t: number, _reg: Reg, len: number): Sh => {
  const r = rig(FR.tall ? FLEET_T : FLEET, sp.cams ?? [["sea", 0]], len)(u);
  const cam = handheld(r.cam, t, 0.007, hits(sp), u);
  const sea = sp.sea ?? true, ns = sp.ships ?? (sea ? 3 : 0), np = sp.planes ?? 0, fires = sp.fires ?? false;
  const SP3: [number, number, number, number][] = [[-0.5, -1.2, 1, 0.12], [2.4, -4.4, 0.9, 0.05], [-3.4, -5.2, 0.9, 0.2], [0.6, -8.6, 0.9, 0.1]];
  const PP: [number, number, number][] = [[0.2, 2.75, 0.4], [-1.7, 3.15, -1.1], [2.0, 3.05, -1.3], [-3.4, 3.5, -3.0], [3.9, 3.4, -3.2], [0.3, 3.7, -4.4]];
  return {
    cam,
    mood: NOIR,
    focus: r.focus,
    blur: r.blur,
    scene: (
      <>
        <NightSky ember={fires} moon={-4.5} u={u} />
        <M g={boxG(70, 0.1, 60)} c={sea ? "#1f3c5e" : (sp.ground ?? "#4a4a44")} tex={sea ? undefined : "stone"} p={[0, -0.05, -14]} />
        {sea
          ? Array.from({ length: 46 }, (_, i) => {
              const a = fr(Math.sin(i * 12.9898) * 43758.5453), b = fr(Math.sin(i * 78.233) * 12543.123);
              return <mesh key={i} geometry={boxG(0.5 + a * 0.9, 0.012, 0.035)} material={coreMat("#7fa6d8", 0.7)} position={[(b - 0.5) * 16 + 0.25 * Math.sin(u * 0.9 + i), 0.012, 4.5 - a * 15]} userData={{ outline: false }} />;
            })
          : null}
        {SP3.slice(0, ns).map(([x, z, s, y], i) => (
          <React.Fragment key={i}>
            <Ship p={[x + u * 0.12, -0.04 + 0.03 * Math.sin(u * 1.4 + i), z]} s={s * 1.15} yaw={y} c={sp.ship ?? "#6f7884"} carrier={sp.carrier && i === 0} />
            {fires && i !== 1 ? (
              <>
                <pointLight position={[x - 0.3, 1.2, z + 0.5]} color="#ff7a30" intensity={7 + 3 * Math.sin(u * 13 + i)} distance={6} decay={2} />
                <mesh geometry={sphG(0.26, 12)} material={coreMat("#ff9a40", 2.2)} position={[x - 0.5 + u * 0.12, 0.85, z]} scale={[1, 1.7 + 0.3 * Math.sin(u * 9 + i), 1]} userData={{ outline: false }} />
                {[0, 1, 2, 3].map((k) => (
                  <M key={k} g={sphG(0.24 + 0.13 * k, 12)} c="#2a2830" p={[x - 0.6 - 0.22 * k + 0.05 * Math.sin(u + k), 1.35 + 0.42 * k + 0.05 * Math.sin(u * 2 + k), z - 0.1]} />
                ))}
              </>
            ) : null}
          </React.Fragment>
        ))}
        {PP.slice(0, np).map(([x, y, z], i) => (
          <Plane key={i} p={[x, y + 0.05 * Math.sin(u * 1.7 + i), z + u * 0.22 - 0.4]} yaw={-0.35} bank={0.06 * Math.sin(u * 1.1 + i)} c={sp.plane ?? "#7c8590"} style={sp.style ?? "prop"} u={u} />
        ))}
        {np > 0 && !sea
          ? [[-3.2, 0.9, -2.5], [2.6, 0.7, -4.2], [-0.6, 0.6, -6.5], [4.6, 1.0, -8], [-5.4, 1.1, -8.5], [1.4, 0.8, 1.2]].map(([x, y, z], i) => (
              <group key={i} position={[x - u * 0.15, y, z]}>
                {[[0, 0, 0.8], [0.75, -0.08, 0.6], [-0.75, -0.1, 0.55]].map(([a, b, r], k) => (
                  <M key={k} g={sphG(r, 16)} c="#66708e" p={[a, b * 0.5, k * 0.1]} s={[1, 0.36, 0.7]} />
                ))}
              </group>
            ))
          : null}
        {Array.from({ length: sp.chutes ?? 0 }, (_, i) => {
          const x = ((i * 1.73) % 6) - 3, z = -0.4 - ((i * 2.3) % 5), y = FR.tall ? 2.3 + ((i * 0.77) % 1.8) - u * 0.13 : 2.2 + ((i * 0.77) % 1.5) - u * 0.22;
          return (
            <group key={i} position={[x + 0.08 * Math.sin(u + i), y, z]} rotation={[0, 0, 0.1 * Math.sin(u * 1.2 + i)]} scale={0.8}>
              <mesh geometry={sphG(0.42, 16)} scale={[1, 0.55, 1]} castShadow>
                <meshLambertMaterial color="#d8d4c4" />
              </mesh>
              <M g={boxG(0.012, 0.6, 0.012)} c="#1a1a1e" p={[-0.12, -0.35, 0]} r={[0, 0, 0.35]} />
              <M g={boxG(0.012, 0.6, 0.012)} c="#1a1a1e" p={[0.12, -0.35, 0]} r={[0, 0, -0.35]} />
              <M g={boxG(0.13, 0.28, 0.1)} c="#4a5238" p={[0, -0.74, 0]} />
            </group>
          );
        })}
        {FR.tall ? null : <mesh geometry={sphG(0.55, 20)} material={coreMat("#e8ecff", 1.0)} position={[-6.5, 6.4, -17]} userData={{ outline: false }} />}
        <pointLight position={[-2.5, 4.5, 4]} color="#a9bcff" intensity={34} distance={16} decay={2} />
        <pointLight position={[3, 1.5, 4]} color="#ffb070" intensity={9} distance={10} decay={2} />
        {sp.stamp ? <Stamp text={sp.stamp.text} p={[0.6, 1.5, 1.6]} w={1.7} k={(u - sp.stamp.at) / 0.25} roll={-0.08} /> : null}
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
    case "fleet":
      return fleetShot(sp, u, t, reg, len);
    default:
      return null;
  }
};
void WAR;
void mix;
void ease;

// ------------------------------------------------------------------ satellite map shots
const sheet = (file: string, x0: number, x1: number, y0: number, y1: number): Sheet => ({ file, x0: x0 / 128, x1: (x1 + 1) / 128, y0: y0 / 128, y1: (y1 + 1) / 128, cx: (x0 + x1 + 1) / 256, cy: (y0 + y1 + 1) / 256 });
// the same for sheets stitched from zoom-5 or zoom-6 tiles
const sheetZ = (file: string, z: number, x0: number, x1: number, y0: number, y1: number): Sheet => {
  const n = 1 << z;
  return { file, x0: x0 / n, x1: (x1 + 1) / n, y0: y0 / n, y1: (y1 + 1) / n, cx: (x0 + x1 + 1) / (2 * n), cy: (y0 + y1 + 1) / (2 * n) };
};
export const SHEETS: Record<string, Sheet> = {
  world: WORLD,
  gulf: GULF,
  falk: sheet("maps/falk_sat.jpg", 34, 49, 77, 92),
  crimea: sheet("maps/crimea_sat.jpg", 68, 83, 38, 53),
  cuba: sheet("maps/cuba_sat.jpg", 28, 43, 48, 63),
  afghan: sheet("maps/afghan_sat.jpg", 80, 95, 43, 58),
  eastasia: sheet("maps/eastasia_sat.jpg", 98, 113, 46, 61),
  europe: sheet("maps/europe_sat.jpg", 60, 75, 36, 51),
  nordic: sheet("maps/nordic_sat.jpg", 68, 83, 28, 43),
  india: sheet("maps/india_sat.jpg", 86, 101, 45, 60),
  eurasia: sheetZ("maps/eurasia_sat.jpg", 6, 32, 47, 13, 28),
  pacific: sheetZ("maps/pacific_sat.jpg", 5, 24, 39, 8, 23), // longitudes run on past 180 (Hawaii is about 202)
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
    // a tall frame is narrow: stand further back and look down more steeply, so the same ground width still fits
    const h = (k.h ?? sp.h) * (FR.tall ? 2.2 : 1);
    return { t: k.t, pos: [f[0] + (k.dx ?? 0) * h * (FR.tall ? 0.6 : 1), h, f[2] + h * (k.back ?? (FR.tall ? 0.85 : 1.25))] as V3, look: f, fov: k.fov ?? (FR.tall ? 46 : 36), roll: k.roll ?? 0 };
  });
  const cam = drift(mapCamAt(keys, u), t, 0.003);
  const p = (ll: LL) => at(s, ll[0], ll[1]);
  const wash = sp.wash ?? "blood";
  return {
    sheet: s,
    cam,
    wash: wash === "blood" ? "#8a2620" : wash === "ocean" ? "#4a74a8" : wash === "night" ? "#24304a" : "#3a3634",
    washK: wash === "charcoal" ? 0.7 : 0.82,
    filter: wash === "charcoal" ? CHARCOAL : wash === "ocean" ? `grayscale(0.4) contrast(1.05) brightness(${sp.sheet === "world" ? 1.35 : 2.6})` : BLOOD,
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
