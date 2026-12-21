// How did the Six-Day War start? (1967)
import { B } from "../beats";
import { PEOPLE } from "../cast";
import type { Episode } from "../Episode";
import { PLACE, SHAPE } from "../maps";
import { TIMING } from "../timing.gen";

const T = TIMING.six_day, c = T.c;
const r = (i: number, s: number, d = 0) => +(c[i] - c[s] + d).toFixed(2);

export const SIX_DAY: Episode = {
  id: "six_day",
  title: "How did the Six-Day War start?",
  len: T.len,
  cast: PEOPLE,
  shots: [
    // 0  "In June 1967, Israel fought Egypt, Jordan and Syria,"
    { a: 0, type: "map", p: {
      center: [34.6, 31.0], from: { h: 4.2, back: 4.4, side: -0.6, fov: 36, roll: -4 }, to: { h: 3.6, back: 3.8, side: 0.2, fov: 34, roll: -1 },
      fills: [{ pts: "israel", color: "#3f6fd0", op: 0.5, at: 0.2 }, { pts: "egypt", color: "#c1272d", op: 0.3, at: 1.4 }, { pts: "jordan", color: "#c1272d", op: 0.3, at: 1.9 }, { pts: "syria", color: "#c1272d", op: 0.3, at: 2.4 }],
      borders: [{ pts: "israel", at: 0.2, dur: 0.8, w: 2.6 }],
      strips: [{ text: "ISRAEL", p: [34.4, 31.6], at: 0.4, size: 34, bg: "#1c2a55" }, { text: "EGYPT", p: [31.4, 29.4], at: 1.5, size: 34 }, { text: "JORDAN", p: [36.9, 31.0], at: 2.0, size: 34, rot: 3 }, { text: "SYRIA", p: [37.6, 34.4], at: 2.5, size: 34 }],
      tags: [{ text: "5-10 June 1967", xy: [1380, 830], at: 3.0 }],
      slug: "ARCHIVE 01 // JUNE 1967" } },
    // 1  "and in six days, the map of the Middle East changed."
    { a: c[1], type: "stage", slug: "ARCHIVE 02 // SIX DAYS",
      lts: [{ title: "The Six-Day War", slug: "5 -- 10 JUNE 1967", at: 0.3, out: 2.9 }],
      p: { a: { who: "officer2", beats: B("hips neutral yaw=0.3", [0.4, "point suspicious yaw=0.7 head=4"], [1.6, "spread shocked dur=0.5"]) }, wall: "#2a2a3a", glyph: { ch: "6", at: 0.3 }, cams: [[0, "wide"], [1.6, "close"]] } },
    // 2  "How did it start? Tension had been building for months:"
    { a: c[2], type: "office", slug: "ARCHIVE 03 // JERUSALEM",
      lts: [{ title: "Levi Eshkol", slug: "PRIME MINISTER OF ISRAEL", at: r(3, 2, 0.1), out: r(4, 2, -0.2) }],
      p: { a: { who: "eshkol", beats: B("idle neutral yaw=-0.2", [0.5, "idle suspicious yaw=0.7 head=5"], [r(3, 2, 0.4), "facepalm weary pitch=0.5"]) }, flag: "israel", wall: "#7a7a72", phone: [[0.2, 1.4], [2.0, 3.4]], cams: [[0, "desk"], [r(3, 2, 0.3), "low"]] } },
    // 3  "clashes on the Syrian border, raids,"
    { a: c[4], type: "table", slug: "ARCHIVE 04 // THE GOLAN",
      lts: [{ title: "Border clashes", slug: "SYRIA AND ISRAEL, 1966-67", at: 0.2, out: 2.0 }],
      p: {
        L: { who: "soldier", at: [35.0, 31.9], beats: B("hips angry yaw=0.6", [0.3, "point angry talk wag"]) },
        R: { who: "officer", at: [37.0, 33.6], beats: B("hips angry yaw=0.6", [0.6, "point angry talk wag stomp"]) },
        slabs: [{ k: "israel", color: "#6f86c8" }, { k: "syria", color: "#ea5f5b" }, { k: "jordan", color: "#e8a060", h: 0.03 }],
        stamp: { text: "CLASH", at: 0.9, lonlat: [38.2, 30.0], w: 0.8 },
        cams: [[0, "two"]],
      } },
    // 4  "and a false Soviet report that Israel was massing troops to attack Syria."
    { a: c[5], type: "duo", slug: "ARCHIVE 05 // CAIRO",
      lts: [{ title: "A false report", slug: "SOVIET WARNING TO EGYPT -- MAY 1967", at: 0.3, out: 4.6 }],
      p: {
        L: { who: "sovietPaper", wall: "#8a2420", flag: "ussr", beats: B("hold neutral yaw=0.45", [0.4, "hold smug talk wag=6"]) },
        R: { who: "nasser", wall: "#5a1a20", flag: "uar", light: "#ffd0a0", beats: B("idle neutral yaw=0.45", [1.2, "spread shocked dur=0.5"], [3.0, "hips angry"]) },
        stamp: { text: "FALSE", at: 3.2, p: [1.15, 1.08, 0.75], w: 0.7, yaw: -0.15 },
        cams: [[0, "arc"], [2.2, "closeR"]],
      } },
    // 5  "In May, Egypt's president, Nasser, sent troops into the Sinai, had UN peacekeepers withdrawn,"
    { a: c[6], type: "map", p: {
      center: [33.4, 30.0], from: { h: 3.2, back: 3.4, side: -0.5, fov: 36, roll: -4 }, to: { h: 2.8, back: 3.0, side: 0.1, fov: 34, roll: -1 },
      fills: [{ pts: "egypt", color: "#c1272d", op: 0.22 }, { pts: "israel", color: "#1c2a55", op: 0.4 }, { pts: SHAPE.sinai, color: "#e0262e", op: 0.35, at: 1.2 }],
      routes: [{ a: PLACE.cairo, b: [33.8, 30.8], at: 0.6 }, { a: [31.6, 29.8], b: [33.9, 29.9], at: 0.9 }, { a: PLACE.suez, b: [34.2, 28.4], at: 1.2 }],
      pins: [{ p: PLACE.cairo, text: "Cairo", at: 0.4 }, { p: [34.25, 31.25], text: "UN force leaves", at: r(7, 6, 0.3), color: "#5b92e5", up: 80 }],
      strips: [{ text: "TROOPS INTO SINAI", xy: [1330, 300], at: 1.6, size: 48 }],
      tags: [{ text: "May 1967", xy: [1330, 380], at: 1.9 }],
      slug: "ARCHIVE 06 // SINAI" } },
    // 6  "and closed the Straits of Tiran to Israeli shipping."
    { a: c[8], type: "office", slug: "ARCHIVE 07 // CAIRO",
      lts: [{ title: "Gamal Abdel Nasser", slug: "CLOSES THE STRAITS -- 22 MAY", at: 0.2, out: 2.7 }],
      p: { a: { who: "nasser", beats: B("hold neutral", [0.4, "point angry talk wag stomp lean=-0.06"], [2.0, "hips smug head=-5"]) }, flag: "uar", stamp: { text: "CLOSED", at: 1.3 }, cams: [[0, "push"], [1.2, "side"]] } },
    // 7  "Israel had long warned that closing the straits would be a cause for war."
    { a: c[9], type: "duo", slug: "ARCHIVE 08 // A RED LINE",
      lts: [{ title: "A red line", slug: "ISRAEL: A CAUSE FOR WAR", at: 0.3, out: 3.8 }],
      p: {
        L: { who: "eshkol", wall: "#1f3a6a", flag: "israel", beats: B("hips angry yaw=0.45", [0.3, "point angry talk wag stomp lean=-0.06"]) },
        R: { who: "nasser", wall: "#5a1a20", flag: "uar", light: "#ffd0a0", beats: B("hips smug yaw=0.45", [1.0, "idle smug nod head=-6"]) },
        cams: [[0, "closeL"], [2.2, "two"]],
      } },
    // 8  "Days later, Egypt and Jordan signed a defence pact."
    { a: c[10], type: "hall", slug: "ARCHIVE 09 // CAIRO, 30 MAY",
      lts: [{ title: "King Hussein of Jordan", slug: "DEFENCE PACT WITH EGYPT -- 30 MAY", at: 0.3, out: 3.4 }],
      p: {
        acts: [
          { who: "hussein", beats: B("idle neutral yaw=0.4", [0.6, "hold smug"]) },
          { who: "envoy", beats: B("hips neutral", [1.2, "idle neutral nod"]) },
          { who: "nasser", beats: B("idle neutral yaw=-0.4", [0.9, "cheer happy wag"]) },
        ],
        wall: "#3a2a22", emblem: "#d9b24a",
        stamp: { text: "PACT", at: 1.5, p: [0.45, 0.55, 0.9], w: 1.1 },
        cams: [[0, "wide"], [1.4, "low"]],
      } },
    // 9  "On June 5th, Israel struck first, destroying most of Egypt's air force on the ground within hours."
    { a: c[11], type: "map", p: {
      center: [32.2, 30.5], from: { h: 2.8, back: 3.0, side: -0.4, fov: 36, roll: -4 }, to: { h: 2.4, back: 2.6, side: 0.2, fov: 34, roll: -1 },
      fills: [{ pts: "egypt", color: "#c1272d", op: 0.22 }, { pts: "israel", color: "#1c2a55", op: 0.4 }],
      routes: [{ a: [34.8, 32.0], b: [31.0, 31.3], at: 0.3, dur: 1.0, lift: 0.04 }, { a: [31.0, 31.3], b: [31.4, 30.3], at: 1.3, dur: 0.6, lift: 0.04 }],
      flashes: [{ p: [33.8, 31.08], at: 1.4 }, { p: [33.1, 30.4], at: 1.8 }, { p: [32.1, 30.55], at: 2.2 }, { p: [31.45, 30.35], at: 2.6 }, { p: [30.9, 30.1], at: 3.0 }, { p: [32.3, 30.3], at: 3.4 }, { p: [33.5, 30.0], at: 3.8 }],
      strips: [{ text: "5 JUNE 1967", xy: [560, 300], at: 0.2, size: 46, bg: "#f2c23a", fg: "#14100c" }, { text: "AIRFIELDS HIT", xy: [1330, 760], at: r(12, 11, 0.4), size: 50 }],
      tags: [{ text: "Egypt's planes destroyed on the ground", xy: [1330, 840], at: r(12, 11, 0.8) }],
      slug: "ARCHIVE 10 // OPERATION FOCUS" } },
    // 10 "Without air cover, the Arab armies were pushed back on every front."
    { a: c[13], type: "table", slug: "ARCHIVE 11 // EVERY FRONT",
      lts: [{ title: "Pushed back", slug: "ON EVERY FRONT", at: 0.3, out: 3.8 }],
      p: {
        L: { who: "soldier", at: [34.6, 32.4], beats: B("hips neutral yaw=0.5", [0.5, "point angry talk wag"]) },
        R: { who: "officer", at: [37.2, 32.6], beats: B("hips angry yaw=0.5", [1.4, "spread shocked dur=0.5"], [2.6, "facepalm weary pitch=0.5"]) },
        slabs: [{ k: "israel", color: "#6f86c8" }, { k: "syria", color: "#ea5f5b" }, { k: "jordan", color: "#e8a060" }],
        tanks: { from: [34.9, 32.0], to: [35.8, 32.8], t0: 0.4, t1: 3.2, n: 2 },
        arrow: { from: [35.2, 31.6], to: [35.9, 31.6], t0: 0.6, t1: 2.4, color: "#2a4fb0" },
        cams: [[0, "crane"], [1.6, "two"]],
      } },
    // 11 "When the guns fell silent, Israel held the Sinai, Gaza, the West Bank, East Jerusalem and the Golan Heights."
    { a: c[14], type: "map", p: {
      center: [34.4, 30.9], from: { h: 3.9, back: 4.1, side: -0.4, fov: 36, roll: -3 }, to: { h: 3.4, back: 3.6, side: 0.2, fov: 34, roll: -1 },
      fills: [
        { pts: "israel", color: "#3f6fd0", op: 0.5 },
        { pts: SHAPE.sinai, color: "#6f8fe0", op: 0.5, at: r(15, 14, 1.0) },
        { pts: SHAPE.gazaStrip, color: "#6f8fe0", op: 0.7, at: r(15, 14, 1.6) },
        { pts: SHAPE.westBank, color: "#6f8fe0", op: 0.7, at: r(15, 14, 2.2) },
        { pts: SHAPE.golanHeights, color: "#6f8fe0", op: 0.8, at: r(15, 14, 4.2) },
      ],
      borders: [{ pts: SHAPE.sinai, at: r(15, 14, 0.9), dur: 0.7, w: 2.4 }],
      pins: [{ p: PLACE.jerusalem, text: "East Jerusalem", at: r(15, 14, 3.2), color: "#f2b23a", fg: "#14080c", up: 70 }, { p: PLACE.golan, text: "Golan Heights", at: r(15, 14, 4.3), up: 60 }],
      strips: [{ text: "SINAI", p: [33.6, 29.3], at: r(15, 14, 1.1), size: 34 }, { text: "WEST BANK", p: [35.7, 31.2], at: r(15, 14, 2.3), size: 30, rot: 3 }],
      tags: [{ text: "Ceasefire · 10 June 1967", xy: [1380, 840], at: 0.4 }],
      slug: "ARCHIVE 12 // THE NEW MAP" } },
    // 12 "The consequences of those six days are still felt today."
    { a: c[16], type: "duo", slug: "ARCHIVE 13 // 1967",
      lts: [{ title: "Six days", slug: "STILL FELT TODAY", at: 0.4, out: 3.0 }],
      p: {
        L: { who: "eshkol", wall: "#1f3a6a", flag: "israel", beats: B("idle neutral yaw=0.45", [1.0, "idle weary nod"]) },
        R: { who: "nasser", wall: "#5a1a20", flag: "uar", light: "#ffd0a0", beats: B("idle weary yaw=0.45", [0.6, "facepalm weary pitch=0.5"]) },
        cams: [[0, "crane"]],
      } },
  ],
};
