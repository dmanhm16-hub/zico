// Why Iraq invaded Kuwait: a 62 s dark cartoon explainer, cut to public/narration.mp3.
// Cut times come from the narration's sentence timings (public/narration.timings.json) and its clause pauses
// (ffmpeg silencedetect), never typed by eye. Built in four parts of about 15 s; the shots reuse the Gulf example's
// sets, re-timed: each shot runs on its own clock (u * k), so its internal camera cuts land on clause starts.
//
// Part 1  0.00-18.75
//   A  0.00- 4.62  "Summer, 1990. Saddam Hussein has a problem."                          the study: phone rings, close on a weary face
//   B  4.62- 8.10  "Eight years of war with Iran have left Iraq broke,"                     satellite map: the Iran border, 1980-1988
//   C  8.10-14.55  "deep in debt to its rich Gulf neighbours. Kuwait alone lent around..."  the study: bills pile up, the emir walks in
//   D 14.55-18.75  "Saddam wants the loans written off. Kuwait says no."                    the war room: he demands, the emir shakes his head
// Part 2  18.75-33.20
//   E 18.75-23.40  "Then there's the oil. Kuwait keeps pumping above its OPEC quota."      oil room: barrels multiply, Kuwait's bar passes the quota line
//   F 23.40-33.20  "Between January and June, the price falls... out of Iraq's pocket."    the wall chart falls $20 to $14; low on his anger
// Part 3  33.20-48.00
//   G 33.20-37.60  "Saddam adds more charges. He accuses Kuwait of slant-drilling"         the war room: the accusation
//   H 37.60-43.42  "into the Rumaila oil field, stealing two point four billion..."        satellite map: the border field, Iraq's claim
//   I 43.42-48.00  "And he revives an old claim: that Kuwait was always part of Iraq."     the war room: Kuwait turns Iraq's colour, CLAIMED
// Part 4  48.00-62.10
//   J 48.00-52.90  "Through July, Iraqi troops mass on the border. Talks go nowhere."      the war room: tanks roll up to the border, a shrug
//   K 52.90-57.78  "On the second of August, 1990, Iraqi tanks roll into Kuwait."           the study: the order, INVADE
//   L 57.78-62.10  "Within two days, the country is in Iraqi hands."                        satellite map: Kuwait falls
import React from "react";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame } from "remotion";
import { useFonts } from "../inkbeat/core/frame";
import { M, boxG, canvasTex, cylG } from "../inkbeat/core/kit";
import { View } from "../inkbeat/core/View";
import type { Cam } from "../inkbeat/core/View";
import type { V3 } from "../inkbeat/types";
import { Cutout, Redraw, useLiveSprites } from "../gulf/Cutout";
import { Bars, NOIR, Shafts } from "../gulf/Dark";
import {
  BoardText,
  HEAD2,
  LP2,
  LowerThird,
  PH,
  ShotAccuse,
  ShotDebt,
  ShotFeud,
  ShotMap,
  ShotOilPrice,
  ShotOrder,
  Slug,
  Study,
  camAt,
  ease,
  handheld,
  mixV,
  perform,
  pop,
  rings,
} from "../gulf/DarkFilm";
import type { Beat, Key, Reg } from "../gulf/DarkFilm";
import { Frame as MapFrame, GULF, WORLD, shotConquest, shotIran, shotOil, useSheets } from "../gulf/MapFilm";

export const FPS = 30;
export const TOTAL = 62.1;

/** beats written in real seconds, converted to a shot's own clock (u * k) */
const wb = (beats: Beat[], k: number): Beat[] => beats.map((b) => ({ ...b, t: b.t < 0 ? b.t : b.t * k, dur: (b.dur ?? 0.75) * k }));

type Sh = { cam: Cam; mood: typeof NOIR; focus: V3; blur: number; scene: React.ReactNode; overlay?: React.ReactNode };

// ------------------------------------------------------------------ A: the study, opening
const INTRO_CAM: Key[][] = [
  // along the desk at phone height: the phone rings in the foreground, focus pulls to him
  [
    { t: 0, pos: [2.75, 1.02, 2.1], look: [0.45, 1.42, -0.2], fov: 32, roll: 4 },
    { t: 2.1, pos: [2.3, 1.06, 2.5], look: [0.25, 1.48, -0.35], fov: 31, roll: 2 },
  ],
  // "Saddam Hussein has a problem": low and close, creeping in
  [
    { t: 2.1, pos: [-0.55, 0.9, 2.3], look: HEAD2, fov: 29, roll: -6 },
    { t: 4.62, pos: [-0.35, 0.96, 1.95], look: [0, 1.78, -0.7], fov: 27, roll: -3 },
  ],
];
const INTRO_L: Beat[] = [
  { t: -1, pose: "idle", expr: "bored", yaw: -0.3 },
  { t: 0.9, pose: "idle", expr: "suspicious", yaw: 0.75, head: 5, dur: 0.8 },
  { t: 2.35, pose: "hips", expr: "weary", yaw: 0.1, dur: 0.7 },
  { t: 3.35, pose: "facepalm", expr: "weary", yaw: -0.1, pitch: 0.5, head: -6, dur: 0.8 },
];
const ShotIntro = (u: number, t: number, reg: Reg): Sh => {
  const cam = handheld(camAt(INTRO_CAM, u), t, 0.005);
  const A = perform(reg, "leader", INTRO_L, u, t, 1);
  const focus: V3 = u < 2.1 ? mixV([PH[0], PH[1] + 0.1, PH[2]], HEAD2, ease((u - 0.9) / 0.6)) : HEAD2;
  return {
    cam,
    mood: NOIR,
    focus,
    blur: u < 2.1 ? 3.0 : 2.4,
    scene: (
      <>
        <Study u={u} ring={rings(u, [[0.1, 1.6]])} />
        <Cutout sprite={A.sprite} p={LP2} h={2.3} cam={cam.pos} shadow={false} lit squash={A.squash} tilt={A.tilt} />
      </>
    ),
  };
};

// ------------------------------------------------------------------ E: Kuwait pumps over its quota
const QB: V3 = [1.25, 1.95, -2.22]; // the output board on the wall
const QW = 2.4, QH = 2.3;
const QBASE = QB[1] - QH / 2 + 0.38; // bar baseline
const QUOTA_H = 0.85;
const BARRELS: [number, number][] = [
  [-1.7, -1.5], [-2.45, -1.55], [-3.2, -1.45], [-2.05, -0.85], [-2.8, -0.9], [-3.55, -0.8],
  [-1.55, -0.25], [-2.35, -0.2], [-3.1, -0.3], [-3.85, -0.15], [-2.7, 0.4], [-3.5, 0.45],
];
const PUMP_CAM: Key[][] = [
  // wide and low: barrels pop up across the floor
  [
    { t: 0, pos: [-2.6, 0.75, 6.0], look: [-0.9, 1.45, -1.0], fov: 32, roll: 4 },
    { t: 1.7, pos: [-1.9, 0.8, 5.5], look: [-0.6, 1.5, -1.0], fov: 31, roll: 2 },
  ],
  // "above its OPEC quota": onto the board as Kuwait's bar climbs past the line, the emir in front
  [
    { t: 1.7, pos: [0.2, 1.25, 4.3], look: [0.45, 1.98, -1.4], fov: 32, roll: -3 },
    { t: 4.65, pos: [0.3, 1.3, 3.7], look: [0.5, 2.02, -1.6], fov: 30, roll: -1 },
  ],
];
const PUMP_E: Beat[] = [
  { t: -1, pose: "hips", expr: "smug", yaw: 0.2 },
  { t: 0.45, pose: "cheer", expr: "happy", yaw: 0.1, hop: 0.12, wag: 10, dur: 0.6 },
  { t: 2.15, pose: "point", expr: "smug", yaw: 0.6, lean: -0.05, head: 4, dur: 0.6 },
  { t: 3.55, pose: "hold", expr: "smug", yaw: 0.3, nod: true, dur: 0.7 },
];
const VBar: React.FC<{ x: number; h: number; w?: number; color: string }> = ({ x, h, w = 0.55, color }) =>
  h <= 0.001 ? null : (
    <mesh position={[x, QBASE + h / 2, QB[2] + 0.06]} scale={[w, h, 0.03]} userData={{ outline: false }}>
      <boxGeometry args={[1, 1, 1]} />
      <meshBasicMaterial color={color} toneMapped={false} />
    </mesh>
  );
const ShotPump = (u: number, t: number, reg: Reg): Sh => {
  const cam = handheld(camAt(PUMP_CAM, u), t, 0.005);
  const E = perform(reg, "emir", PUMP_E, u, t + 1, 7);
  const n = Math.floor(ease(u / 3.6) * BARRELS.length + 0.001);
  const kh = QUOTA_H * 1.75 * ease((u - 2.0) / 1.9); // Kuwait's output climbs past the quota
  const over = kh > QUOTA_H;
  return {
    cam,
    mood: NOIR,
    focus: u < 1.7 ? ([-1.2, 1.1, -0.4] as V3) : ([0.6, 1.7, -1.6] as V3),
    blur: u < 1.7 ? 1.4 : 1.8,
    scene: (
      <>
        <M g={boxG(16, 0.1, 12)} c="#3a2a30" tex="planks" p={[0, -0.05, 0]} />
        <M g={boxG(16, 7, 0.2)} c="#2e3a34" tex="plaster" p={[0, 3.5, -2.4]} />
        <pointLight position={[0.4, 3.6, 1.8]} color="#ffd9a8" intensity={20} distance={9} decay={2} castShadow />
        <pointLight position={[1.2, 2.8, 0.4]} color="#ffe6c0" intensity={8} distance={6} decay={2} />
        <Shafts from={[-2.6, 5.2, -1.2]} to={[-2.6, 0.1, -1.4]} w={3.0} color="#ffcf96" op={0.07} n={3} />
        {/* the output board */}
        <M g={boxG(QW + 0.16, QH + 0.16, 0.06)} c="#2a1c16" p={[QB[0], QB[1], QB[2] - 0.02]} />
        <M g={boxG(QW, QH, 0.06)} c="#eadfc4" p={[QB[0], QB[1], QB[2] + 0.01]} />
        <mesh position={[QB[0], QB[1] + QH / 2 - 0.2, QB[2] + 0.05]} userData={{ outline: false }}>
          <planeGeometry args={[QW - 0.3, 0.3]} />
          <meshBasicMaterial
            map={canvasTex("opechead", 1024, 128, (c, w, h) => {
              c.fillStyle = "#eadfc4";
              c.fillRect(0, 0, w, h);
              c.fillStyle = "#2a1c16";
              c.font = `700 66px "Courier New", Courier, monospace`;
              c.textAlign = "center";
              c.textBaseline = "middle";
              c.fillText("OIL OUTPUT  //  1990", w / 2, h / 2 + 4);
            })}
            toneMapped={false}
          />
        </mesh>
        <VBar x={QB[0] - 0.5} h={QUOTA_H} color="#8a8070" />
        <VBar x={QB[0] + 0.5} h={kh} color={over ? "#2f8f4e" : "#3f7f5a"} />
        {/* the quota line, dashed across the board */}
        {Array.from({ length: 8 }, (_, i) => (
          <mesh key={i} position={[QB[0] - QW / 2 + 0.22 + i * 0.28, QBASE + QUOTA_H, QB[2] + 0.075]} scale={[0.17, 0.035, 0.02]} userData={{ outline: false }}>
            <boxGeometry args={[1, 1, 1]} />
            <meshBasicMaterial color="#c1272d" toneMapped={false} />
          </mesh>
        ))}
        <BoardText text="QUOTA" p={[QB[0] - 0.5, QBASE - 0.17, QB[2] + 0.07]} w={0.62} k={1} />
        <BoardText text="KUWAIT" p={[QB[0] + 0.5, QBASE - 0.17, QB[2] + 0.07]} w={0.62} k={1} />
        <BoardText text="OPEC LIMIT" p={[QB[0] - 0.55, QBASE + QUOTA_H + 0.13, QB[2] + 0.07]} w={0.75} k={1} color="#c1272d" />
        {/* barrels, each popping up in turn */}
        {BARRELS.slice(0, n).map(([x, z], i) => {
          const born = (i / BARRELS.length) * 3.6;
          const sc = Math.max(0.001, pop((u - born) / 0.35));
          return (
            <group key={i} position={[x, 0, z]} rotation={[0, i * 0.7, 0]} scale={[1, sc, 1]}>
              <M g={cylG(0.33, 0.33, 0.95, 20)} c="#24364a" p={[0, 0.475, 0]} />
              <M g={cylG(0.345, 0.345, 0.05, 20)} c="#3c5672" p={[0, 0.3, 0]} />
              <M g={cylG(0.345, 0.345, 0.05, 20)} c="#3c5672" p={[0, 0.66, 0]} />
              <M g={cylG(0.3, 0.3, 0.02, 20)} c="#16222e" p={[0, 0.955, 0]} />
            </group>
          );
        })}
        <pointLight position={[-0.9, 1.6, 1.4]} color="#ffc890" intensity={5} distance={4} decay={2} />
        <Cutout sprite={E.sprite} p={[-0.75, 0, -0.5]} h={2.0} cam={cam.pos} lit squash={E.squash} tilt={E.tilt} hop={E.hop} />
      </>
    ),
  };
};

// ------------------------------------------------------------------ the shot list
type Entry = {
  s: number; // start, seconds into the narration
  k?: number; // the shot's own clock runs at u * k
  scene?: (u: number, t: number, reg: Reg) => Sh;
  map?: (u: number, s: number) => ReturnType<typeof shotIran>;
  ov?: (u: number) => React.ReactNode; // overlays, in real seconds from the cut
};
const kDebt = 2.24 / 2.62, kFeud = 3.2 / 2.55, kOil = 4.39 / 5.55, kAcc = 1.11 / 2.1, kClaim = 3.55 / 2.48, kMass = 4.6 / 3.2, kOrder = 1.35;
export const SHOTS: Entry[] = [
  // A
  {
    s: 0,
    scene: ShotIntro,
    ov: (u) => (
      <>
        <Slug text="ARCHIVE 01 // BAGHDAD" />
        <LowerThird title="Summer 1990" slug="BAGHDAD, IRAQ" u={u} at={0.25} out={1.9} />
        <LowerThird title="Saddam Hussein" slug="PRESIDENT OF IRAQ" u={u} at={2.3} out={4.3} />
      </>
    ),
  },
  // B
  { s: 4.62, k: 0.75, map: (u, s) => shotIran(u, s, { slug: "ARCHIVE 02 // THE LAST WAR" }) },
  // C
  {
    s: 8.1,
    k: kDebt,
    scene: (u, t, reg) =>
      ShotDebt(u, t, reg, {
        L: wb([
          { t: -1, pose: "idle", expr: "weary", yaw: -0.4, pitch: 0.4 },
          { t: 0.6, pose: "facepalm", expr: "weary", yaw: -0.3, pitch: 0.6, head: -5, dur: 0.8 },
          { t: 3.0, pose: "spread", expr: "shocked", yaw: 0.7, dur: 0.6 },
          { t: 4.6, pose: "hips", expr: "angry", yaw: 0.6, head: 4, dur: 0.6 },
        ], kDebt),
        E: wb([
          { t: -1, pose: "hold", expr: "smug", yaw: 0.5 },
          { t: 3.5, pose: "hold", expr: "smug", yaw: 0.6, wag: 8, head: -5, dur: 0.5 },
          { t: 5.2, pose: "point", expr: "smug", yaw: 0.6, lean: -0.05, dur: 0.6 },
        ], kDebt),
      }),
    ov: (u) => (
      <>
        <Slug text="ARCHIVE 03 // THE DEBT" />
        <LowerThird title="Deep in debt" slug="OWED TO GULF NEIGHBOURS" u={u} at={0.25} out={2.4} />
        <LowerThird title="Kuwait's loans" slug="AROUND $14 BILLION" u={u} at={2.85} out={6.1} />
      </>
    ),
  },
  // D
  {
    s: 14.55,
    k: kFeud,
    scene: (u, t, reg) =>
      ShotFeud(u, t, reg, {
        L: wb([
          { t: -1, pose: "hips", expr: "angry", yaw: 0.6 },
          { t: 0.25, pose: "point", expr: "angry", yaw: 0.7, talk: true, wag: 10, lean: -0.08, head: 5, stomp: 0.03, dur: 0.6 },
          { t: 1.9, pose: "hold", expr: "angry", yaw: 0.6, talk: true, wag: 9, dur: 0.6 },
          { t: 3.1, pose: "spread", expr: "shocked", yaw: 0.6, dur: 0.5 },
        ], kFeud),
        E: wb([
          { t: -1, pose: "hips", expr: "neutral", yaw: 0.6 },
          { t: 0.75, pose: "hips", expr: "suspicious", yaw: 0.6, head: 4, dur: 0.6 },
          { t: 2.7, pose: "hips", expr: "smug", yaw: 0.1, head: -5, dur: 0.4 },
          { t: 3.1, pose: "hips", expr: "smug", yaw: 0.9, head: 5, dur: 0.4 },
          { t: 3.5, pose: "hips", expr: "smug", yaw: 0.2, head: -4, dur: 0.4 },
          { t: 3.9, pose: "idle", expr: "smug", yaw: 0.6, head: -6, dur: 0.5 },
        ], kFeud),
      }),
    ov: (u) => (
      <>
        <Slug text="ARCHIVE 04 // MID-1990" />
        <LowerThird title="The demand" slug="WRITE OFF THE LOANS" u={u} at={0.3} out={2.3} />
        <LowerThird title="Kuwait's answer" slug="NO" u={u} at={2.6} out={4.15} />
      </>
    ),
  },
  // E
  {
    s: 18.75,
    scene: ShotPump,
    ov: (u) => (
      <>
        <Slug text="ARCHIVE 05 // KUWAIT" />
        <LowerThird title="Over quota" slug="KUWAIT PUMPS PAST ITS OPEC LIMIT" u={u} at={2.0} out={4.4} />
      </>
    ),
  },
  // F
  {
    s: 23.4,
    k: kOil,
    scene: (u, t, reg) =>
      ShotOilPrice(u, t, reg, {
        labels: ["$20", "$14", "JAN", "JUN"],
        L: wb([
          { t: -1, pose: "hips", expr: "neutral", yaw: 0.5 },
          { t: 0.35, pose: "point", expr: "suspicious", yaw: 0.7, head: 4, dur: 0.6 },
          { t: 3.3, pose: "spread", expr: "shocked", yaw: 0.7, dur: 0.6 },
          { t: 5.75, pose: "hips", expr: "angry", yaw: 0.3, talk: true, head: 4, dur: 0.6 },
          { t: 7.4, pose: "point", expr: "angry", yaw: 0.5, talk: true, wag: 10, lean: -0.06, stomp: 0.03, dur: 0.6 },
        ], kOil),
      }),
    ov: (u) => (
      <>
        <Slug text="ARCHIVE 06 // OIL MARKET, 1990" />
        <LowerThird title="Oil prices slump" slug="$20 TO $14 A BARREL  --  JAN TO JUNE 1990" u={u} at={1.4} out={5.3} />
        <LowerThird title="Baghdad's view" slug="MONEY OUT OF IRAQ'S POCKET" u={u} at={6.0} out={9.5} />
      </>
    ),
  },
  // G
  {
    s: 33.2,
    k: kAcc,
    scene: (u, t, reg) =>
      ShotAccuse(u, t, reg, {
        L: wb([
          { t: -1, pose: "hips", expr: "angry", yaw: 0.6 },
          { t: 0.25, pose: "point", expr: "angry", yaw: 0.7, talk: true, wag: 11, lean: -0.1, head: 5, stomp: 0.03, dur: 0.5 },
          { t: 2.3, pose: "hold", expr: "angry", yaw: 0.6, talk: true, wag: 8, dur: 0.6 },
        ], kAcc),
        E: wb([
          { t: -1, pose: "idle", expr: "neutral", yaw: 0.5 },
          { t: 2.75, pose: "spread", expr: "shocked", yaw: 0.6, hop: 0.05, dur: 0.5 },
          { t: 3.9, pose: "hips", expr: "angry", yaw: 0.5, head: -4, dur: 0.6 },
        ], kAcc),
      }),
    ov: (u) => (
      <>
        <Slug text="ARCHIVE 07 // THE ACCUSATION" />
        <LowerThird title="More charges" slug="BAGHDAD BLAMES KUWAIT" u={u} at={0.3} out={2.0} />
        <LowerThird title="The accusation" slug="SLANT-DRILLING" u={u} at={2.35} out={4.3} />
      </>
    ),
  },
  // H
  { s: 37.6, k: 0.44, map: (u, s) => shotOil(u, s, { slug: "ARCHIVE 08 // THE BORDER FIELD", strip: "\u201C$2.4 BILLION STOLEN\u201D", tag: "Iraq\u2019s claim \u00B7 1990", at: [1480, 470] }) },
  // I
  {
    s: 43.42,
    k: kClaim,
    scene: (u, t, reg) =>
      ShotMap(u, t, reg, {
        tanks: false,
        arrow: false,
        stamp: "CLAIMED",
        beats: wb([
          { t: -1, pose: "hips", expr: "smug", yaw: 0.2 },
          { t: 0.45, pose: "point", expr: "smug", yaw: 0.75, lean: -0.07, wag: 7, head: 4, dur: 0.6 },
          { t: 2.75, pose: "cheer", expr: "happy", yaw: 0.15, hop: 0.14, wag: 12, dur: 0.6 },
        ], kClaim),
      }),
    ov: (u) => (
      <>
        <Slug text="ARCHIVE 09 // AN OLD CLAIM" />
        <LowerThird title="An old claim" slug={"\u201CKUWAIT WAS ALWAYS IRAQ\u201D"} u={u} at={0.3} out={2.3} />
      </>
    ),
  },
  // J
  {
    s: 48.0,
    k: kMass,
    scene: (u, t, reg) =>
      ShotMap(u, t, reg, {
        annex: false,
        arrow: false,
        stamp: "",
        beats: wb([
          { t: -1, pose: "hips", expr: "angry", yaw: 0.2 },
          { t: 0.4, pose: "point", expr: "angry", yaw: 0.75, lean: -0.07, wag: 9, stomp: 0.03, head: 4, dur: 0.6 },
          { t: 3.4, pose: "spread", expr: "smug", yaw: 0.2, head: -6, dur: 0.7 },
        ], kMass),
      }),
    ov: (u) => (
      <>
        <Slug text="ARCHIVE 10 // JULY 1990" />
        <LowerThird title="July 1990" slug="TROOPS MASS ON THE BORDER" u={u} at={0.3} out={3.0} />
        <LowerThird title="Talks" slug="GO NOWHERE" u={u} at={3.35} out={4.75} />
      </>
    ),
  },
  // K
  {
    s: 52.9,
    k: kOrder,
    scene: (u, t, reg) =>
      ShotOrder(u, t, reg, {
        stampAt: 2.75 * kOrder,
        L: wb([
          { t: -1, pose: "hold", expr: "suspicious", yaw: 0, pitch: 0.3 },
          { t: 0.4, pose: "hips", expr: "smug", yaw: 0.1, head: -4, dur: 0.7 },
          { t: 2.0, pose: "hips", expr: "angry", yaw: 0.5, dur: 0.5 },
          { t: 2.5, pose: "point", expr: "angry", yaw: 0.6, talk: true, wag: 10, lean: -0.08, stomp: 0.04, dur: 0.5 },
          { t: 4.1, pose: "hips", expr: "smug", yaw: 0.4, head: -5, dur: 0.6 },
        ], kOrder),
      }),
    ov: (u) => (
      <>
        <Slug text="ARCHIVE 11 // BAGHDAD" />
        <LowerThird title="The order" slug="2 AUGUST 1990  --  INVADE KUWAIT" u={u} at={0.3} out={2.5} />
      </>
    ),
  },
  // L
  { s: 57.78, k: 0.9, map: (u, s) => shotConquest(u, s, { slug: "ARCHIVE 12 // KUWAIT" }) },
];

export const PARTS: [number, number][] = [
  [0, 18.75],
  [18.75, 33.2],
  [33.2, 48.0],
  [48.0, TOTAL],
  [0, TOTAL], // the whole film, for rendering in parallel frame ranges
];
export const partFrames = (i: number) => Math.round(PARTS[i][1] * FPS) - Math.round(PARTS[i][0] * FPS);

export const KuwaitFilm: React.FC<{ part: number; audio?: boolean }> = ({ part, audio = true }) => {
  const fonts = useFonts();
  const sheets = useSheets([GULF, WORLD]);
  const f0 = Math.round(PARTS[part][0] * FPS);
  const f = useCurrentFrame() + f0;
  const s = f / FPS;
  let i = 0;
  while (i < SHOTS.length - 1 && s >= SHOTS[i + 1].s) i++;
  const e = SHOTS[i];
  const u = s - e.s;
  const uw = u * (e.k ?? 1);
  const t = 1.2 + s;
  const { sh, reg } = React.useMemo(() => {
    const reg: Reg = {};
    const sh = e.scene ? e.scene(uw, t, reg) : null;
    return { sh, reg };
  }, [f]);
  const live = useLiveSprites(reg);
  if (!fonts || !sheets) return <AbsoluteFill style={{ background: "#000" }} />;
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {sh ? (
        <>
          <View key={i} mood={sh.mood} cam={sh.cam} t={t} focus={sh.focus} blur={sh.blur} sky={false} width={1920} height={1080}>
            {sh.scene}
            <Redraw ver={live.ver} done={live.done} />
          </View>
          {e.ov ? e.ov(u) : sh.overlay}
        </>
      ) : e.map ? (
        <MapFrame sh={e.map(uw, s)} id={i} />
      ) : null}
      <Bars />
      {audio ? <Audio src={staticFile("narration.mp3")} startFrom={f0} /> : null}
    </AbsoluteFill>
  );
};
