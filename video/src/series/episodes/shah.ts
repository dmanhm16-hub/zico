// Why did the Shah of Iran fall? (1979)
import { B } from "../beats";
import { PEOPLE } from "../cast";
import type { Episode } from "../Episode";
import { PLACE } from "../maps";
import { TIMING } from "../timing.gen";

const T = TIMING.shah, c = T.c;
const r = (i: number, s: number, d = 0) => +(c[i] - c[s] + d).toFixed(2);

export const SHAH: Episode = {
  id: "shah",
  title: "Why did the Shah of Iran fall?",
  len: T.len,
  cast: PEOPLE,
  shots: [
    // 0  "In January 1979, the Shah of Iran boarded a plane, and left his country for the last time."
    { a: 0, type: "map", p: {
      center: [42.0, 30.0], look: [42.5, 29.8], from: { h: 6.0, back: 6.3, side: -0.8, fov: 36, roll: -4 }, to: { h: 5.2, back: 5.5, side: 0.2, fov: 34, roll: -1 },
      fills: [{ pts: "iran", color: "#c1272d", op: 0.3, at: 0.2 }, { pts: "egypt", color: "#1c2a55", op: 0.25, at: 1.4 }],
      routes: [{ a: PLACE.tehran, b: PLACE.aswan, at: 1.0, dur: 2.4, lift: 0.06 }],
      pins: [{ p: PLACE.tehran, text: "Tehran", at: 0.5 }, { p: PLACE.aswan, text: "Aswan, Egypt", at: 3.2, color: "#0c0c10" }],
      strips: [{ text: "THE SHAH LEAVES", xy: [600, 300], at: 0.3, size: 48 }],
      tags: [{ text: "16 January 1979", xy: [600, 380], at: 0.8 }],
      slug: "ARCHIVE 01 // TEHRAN" } },
    // 1  "Two weeks later, Ayatollah Khomeini returned from exile to cheering crowds."
    { a: c[2], type: "crowd", slug: "ARCHIVE 02 // TEHRAN",
      lts: [{ title: "Ayatollah Khomeini", slug: "RETURNS -- 1 FEBRUARY 1979", at: 0.4, out: 4.6 }],
      p: {
        people: [
          { who: "protester", x: -2.4, beats: B("hold happy yaw=0.4", [0.5, "cheer happy hop wag"]) },
          { who: "protester3", x: -1.3, z: 0.1, beats: B("hold happy", [0.9, "cheer happy wag stomp"]) },
          { who: "khomeini", x: 0, z: -0.2, h: 2.05, beats: B("idle neutral", [1.2, "hold neutral nod yaw=0.3"]) },
          { who: "protester2", x: 1.3, z: 0.1, flip: true, beats: B("hold happy", [0.7, "cheer happy hop wag"]) },
          { who: "protester", x: 2.4, flip: true, beats: B("hold happy", [1.0, "cheer happy wag"]) },
        ],
        cams: [[0, "wide"], [2.4, "push"]],
      } },
    // 2  "How did one of the best-armed rulers in the world fall?"
    { a: c[3], type: "stage", slug: "ARCHIVE 03 // THE QUESTION",
      lts: [{ title: "Mohammad Reza Shah", slug: "SHAH OF IRAN, 1941 -- 1979", at: 0.3, out: 3.3 }],
      p: { a: { who: "shah", beats: B("hips smug yaw=0.2", [0.5, "spread neutral head=-6"], [2.0, "idle sad pitch=0.3"]) }, wall: "#1f3a2a", light: "#e8dcc0", glyph: { ch: "?", at: 0.4 }, cams: [[0, "wide"], [2.0, "close"]] } },
    // 3  "The Shah had modernised Iran fast, with oil money and American backing."
    { a: c[4], type: "duo", slug: "ARCHIVE 04 // THE WHITE REVOLUTION",
      lts: [{ title: "Modernised, fast", slug: "OIL MONEY AND US BACKING", at: 0.3, out: 4.2 }],
      p: {
        L: { who: "shah", wall: "#1f4a2a", flag: "iranShah", light: "#d8f0c8", beats: B("hips smug yaw=0.45", [0.4, "cheer happy wag"], [2.4, "hold smug"]) },
        R: { who: "diplomatUS", wall: "#23407e", flag: "usa", beats: B("hold smug yaw=0.45", [r(5, 4, 0.2), "idle happy nod"]) },
        cams: [[0, "two"], [r(5, 4), "closeR"]],
      } },
    // 4  "But the wealth reached few, and his reforms angered the clergy."
    { a: c[6], type: "stage", slug: "ARCHIVE 05 // QOM",
      lts: [{ title: "The clergy", slug: "ANGERED BY THE REFORMS", at: r(7, 6, 0.1), out: r(8, 6, -0.2) }],
      p: {
        a: { who: "cleric", beats: B("idle suspicious yaw=0.6", [r(7, 6, 0.2), "point angry talk wag stomp yaw=0.8"]) },
        b: { who: "shah", beats: B("hips smug yaw=0.5", [r(7, 6, 0.8), "spread shocked dur=0.5"]) },
        wall: "#2a2a1c", cams: [[0, "two"], [r(7, 6), "close"]],
      } },
    // 5  "His secret police, SAVAK, jailed and tortured critics."
    { a: c[8], type: "office", slug: "ARCHIVE 06 // SAVAK",
      lts: [{ title: "SAVAK", slug: "THE SHAH'S SECRET POLICE", at: 0.3, out: 3.4 }],
      p: {
        a: { who: "officer", beats: B("idle suspicious yaw=0.3", [0.6, "point angry talk wag"]) },
        flag: "iranShah", wall: "#4a4a52",
        visitors: [{ who: "protester", side: "R", enter: 0.2, beats: B("idle shocked yaw=0.5", [1.6, "spread shocked dur=0.5"], [2.6, "idle sad pitch=0.4"]) }],
        stamp: { text: "ARRESTED", at: 2.0, p: [0.4, 1.38, 0.05], w: 0.75, yaw: 0.25 },
        cams: [[0, "room"], [1.8, "low"]],
      } },
    // 6  "When oil money flooded in during the 1970s, inflation followed, and many Iranians felt left behind."
    { a: c[9], type: "chart", slug: "ARCHIVE 07 // THE 1970s",
      lts: [{ title: "Inflation", slug: "PRICES RISE, MANY LEFT BEHIND", at: 1.0, out: 6.6 }],
      p: {
        a: { who: "worker", beats: B("hips neutral yaw=0.5", [0.8, "point suspicious yaw=0.7 head=4"], [2.6, "spread shocked dur=0.6"], [r(10, 9, 0.2), "facepalm weary pitch=0.5 dur=0.9"]) },
        title: "PRICES IN IRAN // 1970s", points: [[0, 0.1], [0.15, 0.14], [0.3, 0.22], [0.45, 0.3], [0.6, 0.45], [0.75, 0.62], [0.88, 0.78], [1, 0.9]], draw: [1.0, 4.4], color: "#b3141a", barrels: false, wall: "#2e2a24",
        cams: [[0, "wide"], [r(10, 9), "low"]],
      } },
    // 7  "In 1978, protests spread. Each time demonstrators were killed,"
    { a: c[11], type: "crowd", slug: "ARCHIVE 08 // 1978",
      lts: [{ title: "1978", slug: "PROTESTS SPREAD", at: 0.3, out: 2.6 }],
      p: {
        banner: "1978", wall: "#3a3036",
        people: [
          { who: "protester", x: -2.2, beats: B("hold angry yaw=0.4", [0.3, "cheer angry talk wag stomp"], [r(12, 11, 0.2), "spread shocked dur=0.5"]) },
          { who: "protester2", x: -1.0, z: 0.2, beats: B("hold angry", [0.6, "cheer angry wag"], [r(12, 11, 0.5), "idle crying pitch=0.4"]) },
          { who: "protester3", x: 0.3, beats: B("hold angry", [0.2, "cheer angry talk wag"], [r(12, 11, 0.3), "spread shocked dur=0.5"]) },
          { who: "worker", x: 1.6, z: 0.1, flip: true, beats: B("idle angry", [0.8, "point angry talk wag"], [r(12, 11, 0.6), "facepalm sad"]) },
        ],
        cams: [[0, "wide"], [r(12, 11), "low"]],
      } },
    // 8  "mourning ceremonies forty days later brought new crowds onto the streets."
    { a: c[13], type: "crowd", slug: "ARCHIVE 09 // FORTY DAYS",
      lts: [{ title: "Forty days", slug: "MOURNING BECOMES PROTEST", at: 0.3, out: 4.0 }],
      p: {
        banner: "40", wall: "#2a2226", light: "#e8c890",
        people: [
          { who: "protester2", x: -2.4, beats: B("idle sad pitch=0.4", [1.6, "cheer angry wag"]) },
          { who: "cleric", x: -1.2, z: 0.1, beats: B("idle sad pitch=0.3", [1.2, "point angry talk wag"]) },
          { who: "protester", x: 0, beats: B("idle crying pitch=0.4", [2.0, "cheer angry talk wag stomp"]) },
          { who: "protester3", x: 1.2, z: 0.1, flip: true, beats: B("idle sad", [1.8, "cheer angry wag hop"]) },
          { who: "worker", x: 2.4, flip: true, beats: B("idle sad", [2.2, "cheer angry wag"]) },
        ],
        cams: [[0, "high"], [1.5, "wide"]],
      } },
    // 9  "Strikes shut down the oil fields, and the army began to waver."
    { a: c[14], type: "map", p: {
      center: [49.0, 31.0], from: { h: 2.2, back: 2.4, side: -0.4, fov: 36, roll: -4 }, to: { h: 1.9, back: 2.1, side: 0.1, fov: 34, roll: -1 },
      fills: [{ pts: "iran", color: "#1c2a55", op: 0.3 }, { pts: "iraq", color: "#3a3a3a", op: 0.2 }],
      rings: [{ p: PLACE.abadan, r: 0.1, at: 0.4, color: "#e0262e" }, { p: PLACE.ahvaz, r: 0.1, at: 0.8, color: "#e0262e" }, { p: [49.6, 31.1], r: 0.1, at: 1.2, color: "#e0262e" }],
      pins: [{ p: PLACE.abadan, text: "Abadan refinery", at: 0.6, up: 60 }, { p: PLACE.ahvaz, text: "Ahvaz", at: 1.0, color: "#0c0c10", up: 70 }],
      strips: [{ text: "OIL STRIKES", xy: [1330, 300], at: 1.4, size: 56, bg: "#c1272d" }],
      tags: [{ text: "Autumn 1978", xy: [1330, 380], at: 1.7 }],
      slug: "ARCHIVE 10 // THE OIL FIELDS" } },
    // 10 "From exile near Paris, Khomeini became the face of the movement."
    { a: c[16], type: "stage", slug: "ARCHIVE 11 // NEAR PARIS",
      lts: [{ title: "Neauphle-le-Ch\u00E2teau", slug: "KHOMEINI IN EXILE NEAR PARIS", at: 0.3, out: 4.0 }],
      p: { a: { who: "khomeiniMic", beats: B("hold neutral yaw=0.2", [0.6, "hold angry talk yaw=0.4"], [2.6, "point angry talk wag"]) }, wall: "#1f2a3a", light: "#d8e0f0", cams: [[0, "low"], [2.2, "close"]] } },
    // 11 "By February 1979, the monarchy had collapsed,"
    { a: c[17], type: "hall", slug: "ARCHIVE 12 // 11 FEB 1979",
      lts: [{ title: "The monarchy falls", slug: "THE ARMY DECLARES ITSELF NEUTRAL", at: 0.3, out: 3.8 }],
      p: {
        acts: [
          { who: "officer", beats: B("idle weary yaw=0.4", [0.8, "spread sad"]) },
          { who: "officer2", beats: B("hips neutral", [1.2, "facepalm weary pitch=0.5"]) },
          { who: "officer", beats: B("idle weary yaw=-0.4", [1.6, "spread sad"]) },
        ],
        wall: "#2a2a2a", flag: "iranShah", emblem: "#8a8a8a",
        stamp: { text: "NEUTRAL", at: 1.9, p: [0.45, 0.55, 0.9], w: 1.1 },
        cams: [[0, "wide"], [1.8, "low"]],
      } },
    // 12 "and Iran soon became an Islamic Republic."
    { a: c[18], type: "stage", slug: "ARCHIVE 13 // APRIL 1979",
      lts: [{ title: "The Islamic Republic", slug: "PROCLAIMED -- 1 APRIL 1979", at: 0.3, out: 3.4 }],
      p: { a: { who: "khomeini", beats: B("idle neutral yaw=0.3", [0.4, "hold smug nod"]) }, b: { who: "cleric", beats: B("idle happy yaw=0.4", [0.7, "cheer happy wag"]) }, wall: "#1c3a2a", light: "#d8f0c8", cams: [[0, "two"]] } },
  ],
};
