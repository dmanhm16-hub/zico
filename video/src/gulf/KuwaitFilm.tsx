// "Why did Iraq invade Kuwait?" -- a 60 s dark cartoon explainer, cut to public/kuwait_vo.wav (generated narration).
// Clause start times come from the narration generator (each clause is synthesised alone, so its start is exact).
//
//   #   time          line                                                                  on screen
//   0   0.00- 6.34    "On August 2nd, 1990, Iraq invaded its tiny neighbour, Kuwait,"       war room: tanks roll, INVADED stamp
//   1   6.34- 8.99    "and overran it in about two days."                                   satellite map: Kuwait falls
//   2   8.99-12.38    "So why did it do it? Start with money."                              bare stage, a shrug and a question mark
//   3  12.38-15.25    "Iraq had just spent eight years at war with Iran,"                   satellite map: the Iran border
//   4  15.25-19.58    "and came out of it buried in debt, billions of it owed to Kuwait."   the study: bills pile up, the emir walks in
//   5  19.58-24.13    "Saddam Hussein wanted that debt forgiven. Kuwait said no."           war room: leader against emir
//   6  24.13-30.12    "Then came oil. Kuwait was pumping more than its OPEC quota, ..."     the oil chart falls
//   7  30.12-35.12    "Baghdad said every dollar off a barrel cost Iraq a billion a year."  bare stage: a gold dollar sinks
//   8  35.12-39.72    "It also accused Kuwait of slant drilling into the Rumaila oil field," war room: the accusation
//   9  39.72-43.75    "which straddles their border, and demanded compensation."            satellite map: the border field
//  10  43.75-53.19    "Underneath it all was an old claim: ... leaving Iraq almost no coast." the study at night, alone
//  11  53.19-56.13    "Last-minute talks in Jeddah went nowhere."                           envoys press, he will not look
//  12  56.13-59.81    "Within two days, the tanks rolled south."                            the study: the order, INVADE stamp
//
// The scenes are the template's own (DarkFilm.tsx / MapFilm.tsx) re-timed: each shot sees u' = off + u * k, so a scene
// cut for a longer or shorter line plays a little slower or faster. The overlays (slug and lower thirds) are this film's.
import React from "react";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame } from "remotion";
import { useFonts } from "../inkbeat/core/frame";
import { M, boxG } from "../inkbeat/core/kit";
import { View } from "../inkbeat/core/View";
import type { Cam } from "../inkbeat/core/View";
import type { V3 } from "../inkbeat/types";
import { Cutout, Redraw, useLiveSprites } from "./Cutout";
import { Bars, NOIR, Shafts } from "./Dark";
import {
  Glyph,
  LowerThird,
  ShotAccuse,
  ShotDebt,
  ShotDefy,
  ShotFeud,
  ShotMap,
  ShotOilPrice,
  ShotOrder,
  ShotPress,
  ShotQuestion,
  Slug,
  camAt,
  handheld,
  perform,
  pop,
} from "./DarkFilm";
import type { Beat, Key, Reg } from "./DarkFilm";
import { Frame as MapFrame, GULF, WORLD, shotConquest, shotIran, shotOil, useSheets } from "./MapFilm";

export const FPS = 30;
export const KUWAIT_LEN = 59.81;
export const KUWAIT_FRAMES = Math.round(KUWAIT_LEN * FPS);

const cl = (x: number) => Math.max(0, Math.min(1, x));
const ease = (x: number) => {
  const t = cl(x);
  return t * t * (3 - 2 * t);
};
const mix = (a: number, b: number, k: number) => a + (b - a) * k;

type CharShot = { cam: Cam; mood: typeof NOIR; focus: V3; blur: number; scene: React.ReactNode; overlay?: React.ReactNode };
type LT = { title: string; slug: string; at: number; out: number };
type Entry =
  | { a: number; b: number; kind: "char"; fn: (u: number, t: number, reg: Reg) => CharShot; k?: number; off?: number; slug: string; lts: LT[] }
  | { a: number; b: number; kind: "map"; fn: (u: number, t: number) => ReturnType<typeof shotOil>; k?: number; off?: number };

// ------------------------------------------------------------------ 7: the dollar (new scene)
// Bare stage, one hard light. A gold dollar sign pops up beside him and sinks, losing size; he points at it,
// throws his hands up, argues, and ends with his face in his hand.
const D_CAM: Key[][] = [
  [
    { t: 0, pos: [-1.7, 0.72, 5.5], look: [0.35, 1.3, -0.2], fov: 30, roll: 5 },
    { t: 2.55, pos: [-0.6, 0.78, 4.8], look: [0.4, 1.3, -0.2], fov: 29, roll: 2 },
  ],
  // in on his face as he argues; the dollar a soft gold shape behind him
  [
    { t: 2.55, pos: [0.5, 1.0, 3.0], look: [-0.25, 1.5, 0], fov: 28, roll: -7 },
    { t: 5.0, pos: [0.32, 1.05, 2.6], look: [-0.25, 1.52, 0], fov: 27, roll: -4 },
  ],
];
const D_LEADER: Beat[] = [
  { t: -1, pose: "hips", expr: "neutral", yaw: 0.3 },
  { t: 0.45, pose: "point", expr: "suspicious", yaw: 0.7, head: 4, dur: 0.6 },
  { t: 1.5, pose: "spread", expr: "shocked", yaw: 0.6, hop: 0.06, dur: 0.55 },
  { t: 2.75, pose: "hold", expr: "angry", yaw: 0.2, talk: true, wag: 9, lean: -0.05, dur: 0.6 },
  { t: 4.05, pose: "facepalm", expr: "weary", yaw: 0.1, pitch: 0.5, head: -6, dur: 0.8 },
];
const ShotDollar = (u: number, t: number, reg: Reg): CharShot => {
  const cam = handheld(camAt(D_CAM, u), t, 0.005, [[1.35, 0.01]], u);
  const A = perform(reg, "leader", D_LEADER, u, t, 1, [1.35]);
  const up = pop((u - 0.3) / 0.9);
  const sink = ease((u - 1.2) / 1.6); // the dollar loses height and size
  const gk = up * mix(1, 0.55, sink);
  return {
    cam,
    mood: NOIR,
    focus: [-0.3, 1.4, 0],
    blur: u < 2.55 ? 1.6 : 2.6,
    scene: (
      <>
        <M g={boxG(16, 0.1, 12)} c="#2e2a26" tex="planks" p={[0, -0.05, 0]} />
        <M g={boxG(16, 7, 0.2)} c="#24382c" tex="plaster" p={[0, 3.5, -2.4]} />
        <pointLight position={[-0.2, 3.6, 1.4]} color="#ffd9a8" intensity={22} distance={8} decay={2} castShadow />
        <Shafts from={[-0.3, 5.2, -0.8]} to={[-0.3, 0.1, -1.0]} w={2.6} color="#ffcf96" op={0.1} n={3} />
        <pointLight position={[1.5, 1.6, -0.6]} color="#f2c23a" intensity={gk * 5} distance={4} decay={2} />
        <Glyph ch="$" p={[1.5, mix(1.55, 0.95, sink) + 0.05 * Math.sin(u * 2.2), -1.0]} h={2.3} k={gk} rot={mix(-0.08, 0.32, sink) + 0.04 * Math.sin(u * 1.6)} />
        <Cutout sprite={A.sprite} p={[-0.3, 0, 0]} h={2.0} cam={cam.pos} lit squash={A.squash} tilt={A.tilt} hop={A.hop} />
      </>
    ),
  };
};

// ------------------------------------------------------------------ the cut
const TIMELINE: Entry[] = [
  { a: 0, b: 6.34, kind: "char", fn: (u, t, r) => ShotMap(u, t, r, "INVADED"), k: 5.45 / 6.34, slug: "ARCHIVE 01 // 2 AUG 1990",
    lts: [{ title: "Iraq invades Kuwait", slug: "2 AUGUST 1990", at: 0.3, out: 3.7 }] },
  { a: 6.34, b: 8.99, kind: "map", fn: shotConquest, k: 3.29 / 2.65 },
  { a: 8.99, b: 12.38, kind: "char", fn: ShotQuestion, k: 3.72 / 3.39, slug: "ARCHIVE 02 // THE QUESTION",
    lts: [{ title: "The question", slug: "WHY KUWAIT?", at: 0.3, out: 3.0 }] },
  { a: 12.38, b: 15.25, kind: "map", fn: shotIran, k: 2.1 / 2.87 },
  { a: 15.25, b: 19.58, kind: "char", fn: ShotDebt, k: 4.6 / 4.33, slug: "ARCHIVE 03 // THE DEBT",
    lts: [{ title: "Buried in debt", slug: "BILLIONS OWED TO KUWAIT", at: 0.25, out: 4.0 }] },
  { a: 19.58, b: 24.13, kind: "char", fn: ShotFeud, k: 4.8 / 4.55, slug: "ARCHIVE 04 // THE DEBT TALKS",
    lts: [
      { title: "Saddam Hussein", slug: "PRESIDENT OF IRAQ", at: 0.2, out: 2.4 },
      { title: "Kuwait says no", slug: "NO DEBT RELIEF", at: 2.95, out: 4.35 },
    ] },
  { a: 24.13, b: 30.12, kind: "char", fn: ShotOilPrice, k: 6.94 / 5.99, slug: "ARCHIVE 05 // OIL MARKET, 1990",
    lts: [{ title: "Oil floods the market", slug: "KUWAIT PUMPS OVER ITS OPEC QUOTA", at: 1.4, out: 5.6 }] },
  { a: 30.12, b: 35.12, kind: "char", fn: ShotDollar, slug: "ARCHIVE 06 // BAGHDAD",
    lts: [{ title: "A dollar less a barrel", slug: "= $1 BILLION A YEAR, SAID BAGHDAD", at: 0.5, out: 4.6 }] },
  { a: 35.12, b: 39.72, kind: "char", fn: ShotAccuse, k: 3.71 / 4.6, slug: "ARCHIVE 07 // THE ACCUSATION",
    lts: [{ title: "The accusation", slug: "SLANT DRILLING AT RUMAILA", at: 0.9, out: 4.3 }] },
  { a: 39.72, b: 43.75, kind: "map", fn: shotOil, k: 3.1 / 4.03 },
  { a: 43.75, b: 53.19, kind: "char", fn: ShotDefy, k: 9.5 / 9.44, slug: "ARCHIVE 08 // AN OLD CLAIM",
    lts: [
      { title: "An old claim", slug: "KUWAIT WAS ONCE PART OF BASRA, SAID IRAQ", at: 0.4, out: 5.0 },
      { title: "Almost no coastline", slug: "BORDERS DRAWN BY THE BRITISH", at: 5.6, out: 9.0 },
    ] },
  { a: 53.19, b: 56.13, kind: "char", fn: ShotPress, k: 1.2, slug: "ARCHIVE 09 // 31 JUL 1990",
    lts: [{ title: "Talks in Jeddah", slug: "31 JULY 1990  --  NO DEAL", at: 0.2, out: 2.6 }] },
  { a: 56.13, b: KUWAIT_LEN, kind: "char", fn: ShotOrder, k: 0.9, off: 3.3, slug: "ARCHIVE 10 // 2 AUG 1990",
    lts: [{ title: "The invasion", slug: "THE TANKS ROLL SOUTH", at: 0.3, out: 3.1 }] },
];
export const KUWAIT_CUTS = TIMELINE.map((e) => e.a);

/** the Esri credit, small, above the bottom bar, on every satellite shot */
const Credit: React.FC = () => (
  <div style={{ position: "absolute", right: 120, bottom: 140, font: '700 18px "Courier New", Courier, monospace', letterSpacing: "0.08em", color: "rgba(243,236,220,.55)", textShadow: "0 2px 8px rgba(0,0,0,.9)" }}>
    {"Map imagery \u00A9 Esri, Maxar, Earthstar Geographics"}
  </div>
);

export const KuwaitFilm: React.FC<{ audio?: boolean }> = ({ audio = false }) => {
  const fonts = useFonts();
  const sheets = useSheets([GULF, WORLD]);
  const f = useCurrentFrame();
  const s = f / FPS;
  let i = 0;
  while (i < TIMELINE.length - 1 && s >= TIMELINE[i + 1].a) i++;
  const e = TIMELINE[i];
  const u = s - e.a;
  const uu = (e.off ?? 0) + u * (e.k ?? 1);
  const t = 1.2 + s;
  const { sh, reg } = React.useMemo(() => {
    const reg: Reg = {};
    const sh = e.kind === "char" ? e.fn(uu, t, reg) : null;
    return { sh, reg };
  }, [f]);
  const live = useLiveSprites(reg);
  if (!fonts || !sheets) return <AbsoluteFill style={{ background: "#000" }} />;
  const fadeIn = ease(s / 0.5), fadeOut = 1 - ease((s - (KUWAIT_LEN - 0.7)) / 0.6);
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <AbsoluteFill style={{ opacity: Math.min(fadeIn, fadeOut) }}>
        {e.kind === "char" && sh ? (
          <>
            <View key={i} mood={sh.mood} cam={sh.cam} t={t} focus={sh.focus} blur={sh.blur} sky={false} width={1920} height={1080}>
              {sh.scene}
              <Redraw ver={live.ver} done={live.done} />
            </View>
            <Slug text={e.slug} />
            {e.lts.map((l, j) => (
              <LowerThird key={j} title={l.title} slug={l.slug} u={u} at={l.at} out={l.out} />
            ))}
          </>
        ) : e.kind === "map" ? (
          <>
            <MapFrame sh={e.fn(uu, s)} id={i} />
            <Credit />
          </>
        ) : null}
      </AbsoluteFill>
      <Bars />
      {audio ? <Audio src={staticFile("kuwait_mix.wav")} /> : null}
    </AbsoluteFill>
  );
};
