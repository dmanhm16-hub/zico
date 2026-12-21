// Why did Iraq invade Iran? (1980). Cuts sit on clause starts from timing.gen.ts (c[i]); times inside a shot are
// relative to its start, written as c[i] - c[shot] so they follow the narration.
import { B } from "../beats";
import { PEOPLE } from "../cast";
import type { Episode } from "../Episode";
import { PLACE, SHAPE } from "../maps";
import { TIMING } from "../timing.gen";

const T = TIMING.iran_iraq, c = T.c;
const r = (i: number, s: number, d = 0) => +(c[i] - c[s] + d).toFixed(2);

export const IRAN_IRAQ: Episode = {
  id: "iran_iraq",
  title: "Why did Iraq invade Iran?",
  len: T.len,
  cast: PEOPLE,
  shots: [
    // 0  "In September 1980, Iraq invaded Iran, starting a war that would last eight years."
    { a: 0, type: "table", slug: "ARCHIVE 01 // SEPT 1980",
      lts: [{ title: "Iraq invades Iran", slug: "22 SEPTEMBER 1980", at: 0.4, out: 3.5 }, { title: "The Iran-Iraq War", slug: "1980 -- 1988", at: r(1, 0, 0.2), out: r(2, 0, -0.2) }],
      p: {
        L: { who: "saddamUni", at: [42.6, 32.2], beats: B("hips angry yaw=0.3", [0.7, "point angry wag stomp yaw=0.75 lean=-0.07 head=4"], [3.6, "cheer happy hop=0.14 wag=12 dur=0.6"]) },
        R: { who: "khomeini", at: [51.6, 34.6], beats: B("idle suspicious yaw=0.4", [2.0, "spread shocked dur=0.5"], [4.4, "point angry talk wag yaw=0.6"]) },
        slabs: [{ k: "iraq", color: "#ea5f5b" }, { k: "iran", color: "#6f86c8", h: 0.04 }],
        tanks: { from: [46.0, 32.4], to: [48.0, 31.3], t0: 0.6, t1: 3.2 },
        arrow: { from: [46.6, 32.0], to: [49.0, 31.0], t0: 0.4, t1: 2.6 },
        stamp: { text: "WAR", at: 3.0, lonlat: [48.6, 31.6], w: 0.8 },
        flagAt: [43.6, 33.4],
        cams: [[0, "crane"], [1.7, "tanks"], [3.4, "two"]],
      } },
    // 1  "Why? First, opportunity."
    { a: c[2], type: "stage", slug: "ARCHIVE 02 // THE QUESTION",
      lts: [{ title: "Reason one", slug: "OPPORTUNITY", at: r(3, 2, 0.1), out: r(4, 2, -0.2) }],
      p: { a: { who: "saddam", beats: B("hips smug yaw=0.2", [0.3, "spread smug head=-7 dur=0.8"], [r(3, 2), "point suspicious yaw=0.6 head=5"]) }, glyph: { ch: "?", at: 0.2 }, cams: [[0, "wide"], [r(3, 2), "close"]] } },
    // 2  "A year earlier, a revolution had toppled the Shah."
    { a: c[4], type: "crowd", slug: "ARCHIVE 03 // TEHRAN 1979",
      lts: [{ title: "Revolution in Iran", slug: "THE SHAH FALLS -- FEB 1979", at: 0.3, out: 3.0 }],
      p: {
        banner: "REVOLUTION",
        people: [
          { who: "protester", x: -2.2, beats: B("hold angry yaw=0.3", [0.4, "cheer angry talk wag"]) },
          { who: "protester2", x: -1.0, z: 0.2, beats: B("hold neutral", [0.9, "cheer happy hop wag"]) },
          { who: "protester3", x: 0.3, beats: B("hold angry yaw=-0.2", [0.2, "cheer angry talk wag stomp"]) },
          { who: "cleric", x: 1.5, z: 0.1, beats: B("idle neutral", [1.2, "point angry talk wag"]) },
          { who: "protester", x: 2.6, flip: true, beats: B("hold angry", [0.6, "cheer angry wag hop"]) },
        ],
        cams: [[0, "low"], [1.8, "wide"]],
      } },
    // 3  "Iran's army had been purged, its officers jailed or driven into exile,"
    { a: c[5], type: "hall", slug: "ARCHIVE 04 // THE ARMY",
      lts: [{ title: "A purged army", slug: "OFFICERS JAILED OR EXILED", at: 0.3, out: r(7, 5, -0.3) }],
      p: {
        acts: [
          { who: "officer", beats: B("idle neutral yaw=0.3", [r(6, 5, 0.2), "spread shocked dur=0.5"]) },
          { who: "officer2", beats: B("hips neutral", [r(6, 5, 0.5), "facepalm weary pitch=0.5"]) },
          { who: "officer", beats: B("idle suspicious yaw=-0.3", [r(6, 5, 0.8), "spread shocked dur=0.5"]) },
        ],
        wall: "#3a2a2a", flag: "iranShah", emblem: "#c8a050",
        stamp: { text: "PURGED", at: r(6, 5, 0.1), p: [1.1, 1.05, 0.7], w: 1.2 },
        cams: [[0, "truck"], [r(6, 5, -0.4), "low"]],
      } },
    // 4  "and its American allies were gone."
    { a: c[7], type: "duo", slug: "ARCHIVE 05 // WASHINGTON",
      lts: [{ title: "Allies gone", slug: "US TIES CUT -- APRIL 1980", at: 0.2, out: 2.2 }],
      p: {
        L: { who: "diplomatUS", wall: "#23407e", flag: "usa", beats: B("hold neutral yaw=0.45", [0.4, "spread shocked dur=0.5"], [1.4, "facepalm weary pitch=0.5"]) },
        R: { who: "khomeini", wall: "#2a5a3a", flag: "iranIR", light: "#9fe0b0", beats: B("idle angry yaw=0.45", [0.2, "point angry talk wag stomp"]) },
        cams: [[0, "two"], [1.2, "closeL"]],
      } },
    // 5  "Second, fear. Iran's new leader, Ayatollah Khomeini,"
    { a: c[8], type: "stage", slug: "ARCHIVE 06 // QOM",
      lts: [{ title: "Reason two", slug: "FEAR", at: 0.15, out: r(9, 8, -0.2) }, { title: "Ayatollah Khomeini", slug: "SUPREME LEADER OF IRAN", at: r(9, 8, 0.1), out: r(10, 8, -0.1) }],
      p: { a: { who: "khomeini", beats: B("idle neutral yaw=0.2", [0.5, "hold suspicious yaw=0.4"], [r(9, 8, 0.4), "point angry talk wag yaw=0.6 head=4"]) }, wall: "#1c3a2a", light: "#d8f0c8", glyph: { ch: "!", at: 0.4, color: "#e05040" }, cams: [[0, "wide"], [r(9, 8), "low"]] } },
    // 6  "called on Iraq's Shia majority to rise up against Saddam Hussein."
    { a: c[10], type: "office", slug: "ARCHIVE 07 // BAGHDAD",
      lts: [{ title: "A call to revolt", slug: "AIMED AT IRAQ'S SHIA MAJORITY", at: 0.3, out: 3.6 }],
      p: { a: { who: "saddam", beats: B("idle bored yaw=-0.3", [0.6, "idle suspicious yaw=0.75 head=5 dur=0.8"], [1.8, "spread shocked dur=0.5"], [3.0, "hips angry yaw=0.2"]) }, flag: "iraq", phone: [[0.1, 1.2], [1.7, 2.9]], cams: [[0, "desk"], [2.0, "low"]] } },
    // 7  "Third, a river. The Shatt al-Arab, Iraq's main outlet to the Gulf,"
    { a: c[11], type: "map", p: {
      center: [48.0, 30.45], from: { h: 1.35, back: 1.35, side: -0.3, fov: 36, roll: -5 }, to: { h: 1.1, back: 1.15, side: 0.05, fov: 34, roll: -2 },
      fills: [{ pts: "iraq", color: "#c1272d", op: 0.26 }, { pts: "iran", color: "#1c2a55", op: 0.3, at: 0.3 }],
      borders: [{ pts: SHAPE.shatt, close: false, at: 0.2, dur: 1.2, color: "#6ec1ff", w: 4 }],
      pins: [{ p: PLACE.basra, text: "Basra", at: 1.6, up: 110 }, { p: PLACE.abadan, text: "Abadan", at: 2.0, color: "#0c0c10", up: 46 }],
      strips: [{ text: "THIRD: A RIVER", xy: [560, 300], at: 0.1, size: 46, bg: "#f2c23a", fg: "#14100c" }, { text: "SHATT AL-ARAB", p: [48.55, 29.85], at: 1.3, rot: 3, size: 40 }, { text: "IRAQ", p: [47.3, 30.4], at: 0.3, size: 34 }, { text: "IRAN", p: [48.9, 30.75], at: 0.6, size: 34, rot: 3 }],
      tags: [{ text: "Iraq's main way to the sea", xy: [1380, 820], at: 2.4 }],
      slug: "ARCHIVE 08 // THE RIVER" } },
    // 8  "had been split down the middle in a 1975 deal that Saddam resented."
    { a: c[13], type: "duo", slug: "ARCHIVE 09 // ALGIERS 1975",
      lts: [{ title: "The Algiers deal", slug: "1975 -- BORDER SET MID-RIVER", at: 0.3, out: 3.4 }],
      p: {
        L: { who: "saddam", wall: "#7a2420", flag: "iraq", light: "#ffb08a", beats: B("hold neutral yaw=0.45", [0.6, "hold suspicious yaw=0.6"], [r(13, 13, 3.0), "hips angry yaw=0.5 head=5 dur=0.5"]) },
        R: { who: "shah", wall: "#2a5a3a", flag: "iranShah", light: "#b0e0c0", beats: B("hold smug yaw=0.45", [1.1, "idle smug nod head=-6"], [3.6, "hips smug yaw=0.5"]) },
        cams: [[0, "arc"], [2.6, "closeL"]],
      } },
    // 9  "Days before the invasion, he tore it up on television."
    { a: c[14], type: "office", slug: "ARCHIVE 10 // BAGHDAD",
      lts: [{ title: "Torn up", slug: "17 SEPTEMBER 1980", at: 0.3, out: 3.6 }],
      p: { a: { who: "saddam", beats: B("hold neutral yaw=0", [0.7, "hold smug head=-4"], [1.8, "point angry talk wag stomp lean=-0.06"]) }, flag: "iraq", stamp: { text: "VOID", at: 2.0 }, cams: [[0, "push"], [1.5, "side"]] } },
    // 10 "And finally, ambition. With Iran weakened, Saddam hoped to seize the oil-rich province of Khuzestan,"
    { a: c[15], type: "map", p: {
      center: [48.5, 31.2], from: { h: 2.0, back: 2.2, side: -0.4, fov: 36, roll: -4 }, to: { h: 1.7, back: 1.9, side: 0.1, fov: 34, roll: -1 },
      fills: [{ pts: "iraq", color: "#c1272d", op: 0.28 }, { pts: "iran", color: "#1c2a55", op: 0.28 }, { pts: SHAPE.khuzestan, color: "#f2b23a", op: 0.5, at: r(16, 15, 0.8), dur: 0.8 }],
      borders: [{ pts: SHAPE.khuzestan, at: r(16, 15, 0.6), dur: 1.0, color: "#f2b23a" }],
      routes: [{ a: [46.9, 31.9], b: [48.6, 31.6], at: r(16, 15, 1.4) }, { a: PLACE.basra, b: [48.4, 30.6], at: r(16, 15, 1.7) }, { a: [46.6, 32.6], b: [48.2, 32.3], at: r(16, 15, 2.0) }],
      pins: [{ p: PLACE.ahvaz, text: "Ahvaz", at: r(16, 15, 2.4) }],
      strips: [{ text: "FINALLY: AMBITION", xy: [560, 300], at: 0.1, size: 46, bg: "#f2c23a", fg: "#14100c" }, { text: "KHUZESTAN", p: [49.4, 31.4], at: r(16, 15, 1.2), rot: 3, size: 42, bg: "#c1272d" }],
      tags: [{ text: "Iran's oil province", xy: [1380, 820], at: r(16, 15, 2.0) }],
      slug: "ARCHIVE 11 // KHUZESTAN" } },
    // 11 "and make Iraq the leading power in the Gulf."
    { a: c[17], type: "stage", slug: "ARCHIVE 12 // AMBITION",
      lts: [{ title: "Master of the Gulf", slug: "SADDAM'S AMBITION", at: 0.3, out: 2.6 }],
      p: { a: { who: "saddamUni", beats: B("hips smug yaw=0.2", [0.4, "cheer happy hop=0.12 wag=12"], [2.0, "hips smug head=-6 yaw=0.4"]) }, wall: "#5a3a14", light: "#ffd890", glyph: { ch: "1", at: 0.6, color: "#f2c23a" }, cams: [[0, "low"]] } },
    // 12 "He expected a short war."
    { a: c[18], type: "office", slug: "ARCHIVE 13 // BAGHDAD",
      lts: [],
      p: { a: { who: "saddamUni", beats: B("hips smug yaw=0.2", [0.3, "idle smug nod head=-6"]) }, flag: "iraq", cams: [[0, "push"]] } },
    // 13 "Instead, it dragged on until 1988, and cost hundreds of thousands of lives."
    { a: c[19], type: "stage", slug: "ARCHIVE 14 // 1980 - 1988",
      lts: [{ title: "Eight years of war", slug: "HUNDREDS OF THOUSANDS DEAD", at: 0.4, out: 5.6 }],
      p: { a: { who: "saddamUni", beats: B("hips neutral yaw=0.2", [0.3, "spread shocked dur=0.5"], [r(20, 19, 0.2), "facepalm weary pitch=0.5 head=-6 dur=0.9"]) }, wall: "#2a1a1c", light: "#c8b0a0", glyph: { ch: "8", at: 0.35, sink: [r(20, 19), r(20, 19, 2.0)], color: "#d8473c" }, cams: [[0, "wide"], [r(20, 19), "close"]] } },
  ],
};
