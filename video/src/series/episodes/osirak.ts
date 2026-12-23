// Eight jets, one reactor: Israel's raid on Osirak (7 June 1981). 9:16.
import { B } from "../beats";
import { PEOPLE } from "../cast";
import type { Episode } from "../Episode";
import { TIMING } from "../timing.gen";

const T = TIMING.osirak, c = T.c;
const r = (i: number, s: number, d = 0) => +(c[i] - c[s] + d).toFixed(2);
type LL = [number, number];
const ETZION: LL = [34.78, 29.6], REACTOR: LL = [44.52, 33.2];

export const OSIRAK: Episode = {
  id: "osirak",
  title: "Eight jets, one reactor",
  tall: true,
  len: T.len,
  cast: PEOPLE,
  shots: [
    // "Eight jets. One nuclear reactor."
    { a: 0, type: "outdoor", slug: "ARCHIVE 01 // 1981",
      p: { set: "desert", reactor: {}, people: [], jets: [{ n: 8, t: [0.1, 4.2], from: [-2.6, 5.6, -5], to: [5.0, 6.0, -5], k: 0.55 }], cams: [[0, "up"]] } },
    // "And a king on holiday, who saw them coming."
    { a: c[1], type: "outdoor", slug: "ARCHIVE 02 // THE GULF OF AQABA",
      p: { set: "deck", yacht: true, people: [{ who: "husseinYacht", x: 0, z: 0.2, beats: B("hips smug", [0.9, "idle shocked head=-8"], [1.5, "point shocked talk"]) }],
        jets: [{ n: 8, t: [0.8, 4.4], from: [-3.2, 4.7, -5], to: [6.0, 5.2, -5], k: 0.5 }], cams: [[0, "up"]] } },
    // "In the 1970s, France agreed to build Iraq a reactor."
    { a: c[2], type: "duo", slug: "ARCHIVE 03 // PARIS AND BAGHDAD",
      p: {
        L: { who: "diplomatFR", wall: "#1f3a6a", flag: "france", beats: B("idle smug yaw=0.45", [0.6, "hold smug talk"], [2.6, "hold smug nod"]) },
        R: { who: "saddam", wall: "#4a2030", flag: "iraq", light: "#ffd0a0", beats: B("hips neutral yaw=0.45", [1.7, "hold smug nod"], [3.0, "hips smug head=-5"]) },
        stamp: { text: "DEAL", at: 2.3 }, cams: [[0, "arc"]],
      } },
    // "It rose near Baghdad, and the world called it Osirak."
    { a: c[3], type: "outdoor", slug: "ARCHIVE 04 // AL TUWAITHA",
      lts: [{ title: "Osirak", slug: "NEAR BAGHDAD, IRAQ", at: 0.5, out: 3.2 }],
      p: { set: "desert", reactor: {}, people: [
        { who: "scientist", x: -0.6, z: 0.2, beats: B("hips smug yaw=0.3", [1.2, "point smug talk"]) },
        { who: "scientist2", x: 0.6, z: 0.1, flip: true, beats: B("hold neutral yaw=0.3", [1.6, "hold smug nod"]) },
      ], cams: [[0, "wide"]] } },
    // "Iraq said it was for research."
    { a: c[4], type: "stage", slug: "ARCHIVE 05 // THE OFFICIAL LINE",
      p: { a: { who: "scientist", beats: B("idle neutral", [0.25, "spread smug talk dur=0.5"], [1.2, "hips suspicious"]) }, wall: "#2c4a40", stamp: { text: "RESEARCH", at: 0.95, w: 1.4 }, cams: [[0, "wide"]] } },
    // "Israel's leader, Menachem Begin, feared a bomb."
    { a: c[5], type: "office", slug: "ARCHIVE 06 // JERUSALEM",
      lts: [{ title: "Menachem Begin", slug: "PRIME MINISTER OF ISRAEL", at: 0.2, out: 2.9 }],
      p: { a: { who: "begin", beats: B("idle suspicious yaw=0.2", [1.1, "hips angry"], [2.0, "point angry talk"]) }, flag: "israel", wall: "#5a5a6a", papers: false, cams: [[0, "wide"]] } },
    // "On June 7th, 1981, eight F-16s took off."
    { a: c[6], type: "outdoor", slug: "ARCHIVE 07 // ETZION AIR BASE, SINAI",
      lts: [{ title: "7 June 1981", slug: "EIGHT F-16 FIGHTERS", at: 0.2, out: 4.3 }],
      p: { set: "desert", bare: true, people: [{ who: "pilot", x: 0, z: 0.1, beats: B("hips neutral", [0.8, "idle neutral head=-4"], [2.4, "point neutral talk"], [3.7, "hips angry nod"]) }],
        jets: [{ n: 8, t: [1.6, 5.4], from: [-3.6, 2.6, -5.5], to: [5.6, 6.4, -5.5], k: 0.55 }], cams: [[0, "up"]] } },
    // "They flew low, over Jordan, over the Saudi desert, for a thousand kilometres."
    { a: c[7], type: "map", p: {
      center: [39.3, 31.2], from: { h: 5.8, back: 3.8, side: -0.6, fov: 48, roll: -4 }, to: { h: 5.0, back: 3.2, side: 0.3, fov: 47, roll: 1 },
      fills: [{ pts: "jordan", color: "#d9a04a", op: 0.4, at: r(8, 7, 0) }, { pts: "saudi", color: "#3f8a5a", op: 0.35, at: r(8, 7, 0.9) }, { pts: "iraq", color: "#c1272d", op: 0.35, at: 0.2 }],
      routes: [{ a: ETZION, b: [38.6, 29.9], at: 0.5, dur: 1.6 }, { a: [38.6, 29.9], b: REACTOR, at: 2.1, dur: 2.2 }],
      pins: [{ p: ETZION, text: "Etzion", at: 0.2, up: 80, size: 38 }, { p: REACTOR, text: "Osirak", at: 0.4, up: 80, size: 42 }],
      strips: [{ text: "JORDAN", p: [37.6, 31.6], at: r(8, 7, 0.2), size: 40 }, { text: "SAUDI ARABIA", p: [40.4, 28.3], at: r(8, 7, 1.2), size: 40 }, { text: "ABOUT 1,000 KM", xy: [540, 1400], at: r(8, 7, 2.5), size: 60, bg: "#f2c23a", fg: "#14100c" }],
      tags: [{ text: "Approximate route", xy: [540, 1300], at: r(8, 7, 2.8), size: 28 }],
      slug: "ARCHIVE 08 // THE ROUTE" } },
    // "Below them, the story goes, was King Hussein of Jordan, on his yacht."
    { a: c[9], type: "outdoor", slug: "ARCHIVE 09 // OFF AQABA",
      lts: [{ title: "King Hussein", slug: "ON HOLIDAY", at: 1.5, out: 4.1 }],
      p: { set: "deck", yacht: true, people: [{ who: "husseinYacht", x: 0, z: 0.2, beats: B("hips smug", [1.0, "spread smug dur=0.7"], [2.6, "hips smug nod"], [3.6, "idle suspicious head=-8"]) }],
        jets: [{ n: 8, t: [3.0, 6.4], from: [-3.2, 4.7, -5], to: [6.0, 5.2, -5], k: 0.5 }], cams: [[0, "wide"]] } },
    // "He saw the jets, and sent a warning."
    { a: c[10], type: "outdoor", slug: "ARCHIVE 10 // THE WARNING",
      p: { set: "deck", yacht: true, people: [{ who: "husseinYacht", x: 0, z: 0.2, beats: B("idle shocked head=-6", [0.3, "point shocked talk"], [1.2, "point angry talk wag"]) }], cams: [[0, "close"]] } },
    // "It never got through."
    { a: c[11], type: "office", slug: "ARCHIVE 11 // BAGHDAD",
      p: { a: { who: "officer", beats: B("idle sleepy head=5", [0.9, "idle sleepy head=9"]) }, flag: "iraq", wall: "#4a4a3a", papers: false, stamp: { text: "NOT RECEIVED", at: 0.55, w: 1.5 }, cams: [[0, "wide"]] } },
    // "Near Baghdad, they climbed, and dived. In under two minutes, the reactor was a ruin."
    { a: c[12], type: "outdoor", slug: "ARCHIVE 12 // 7 JUNE 1981",
      p: { set: "desert", reactor: { boom: 2.45 }, people: [],
        jets: [{ n: 4, t: [0, 1.25], from: [-3.0, 3.2, -4.5], to: [2.0, 9.5, -4.5], k: 0.6 }, { n: 4, t: [1.1, 2.6], from: [-2.8, 9.6, -5], to: [0.9, 3.0, -5], k: 0.6, gap: 0.8 }, { n: 4, t: [3.0, 4.9], from: [-3.0, 5.2, -4], to: [5.5, 7.4, -4], k: 0.6 }],
        cams: [[0, "up"], [r(13, 12, 0), "wide"]] } },
    // "Ten Iraqi soldiers and a French civilian were killed."
    { a: c[14], type: "outdoor", slug: "ARCHIVE 13 // THE COST",
      lts: [{ title: "Eleven dead", slug: "TEN IRAQIS, ONE FRENCHMAN", at: 0.3, out: 3.5 }],
      p: { set: "desert", reactor: { ruin: true }, people: [
        { who: "soldier", x: -0.55, z: 0.1, beats: B("idle sad head=6", [1.4, "facepalm sad"]) },
        { who: "scientist", x: 0.55, z: 0, flip: true, beats: B("idle shocked", [0.9, "idle sad head=8"]) },
      ], cams: [[0, "wide"]] } },
    // "The UN Security Council condemned the raid."
    { a: c[15], type: "hall", slug: "ARCHIVE 14 // NEW YORK",
      lts: [{ title: "Resolution 487", slug: "19 JUNE 1981", at: 0.2, out: 2.6 }],
      p: { acts: [
        { who: "diplomatUK", beats: B("idle neutral yaw=0.3", [0.9, "hips angry nod"]) },
        { who: "soviet", beats: B("hips angry", [0.6, "point angry talk"]) },
        { who: "diplomatFR", beats: B("idle neutral yaw=0.3", [1.2, "hold angry talk"]) },
      ], wall: "#2c3a4a", emblem: "#4f7fd0", stamp: { text: "CONDEMNED", at: 1.5 }, cams: [[0, "wide"]] } },
    // "Every member voted yes, even America."
    { a: c[16], type: "stage", slug: "ARCHIVE 15 // THE VOTE",
      p: { a: { who: "diplomatUS", beats: B("idle suspicious", [1.5, "point neutral"], [2.2, "point weary nod"]) }, wall: "#1f2f4a", light: "#dfe6ff", glyph: { ch: "15-0", at: 0.4 }, cams: [[0, "wide"]] } },
    // "Israel's answer: it would never let an enemy build such weapons."
    { a: c[17], type: "office", slug: "ARCHIVE 16 // JERUSALEM",
      p: { a: { who: "begin", beats: B("hips angry", [1.0, "point angry talk"], [2.3, "point angry talk wag stomp"], [3.6, "hips smug nod"]) }, flag: "israel", wall: "#5a5a6a", papers: false, stamp: { text: "NEVER", at: 1.9 }, cams: [[0, "wide"]] } },
    // "But did it work? Some historians say it backfired."
    { a: c[18], type: "stage", slug: "ARCHIVE 17 // THE QUESTION",
      p: { a: { who: "historian", beats: B("hold neutral", [0.3, "hold suspicious talk"], [r(19, 18, 0.2), "hold smug talk wag=6"], [2.6, "hips weary nod"]) }, wall: "#4a3a24", glyph: { ch: "?", at: 0.3 }, cams: [[0, "wide"]] } },
    // "Saddam Hussein went underground,"
    { a: c[20], type: "stage", slug: "ARCHIVE 18 // BAGHDAD",
      p: { a: { who: "saddam", beats: B("hips angry", [0.7, "hips smug head=5"]) }, wall: "#2a1a1e", light: "#ffb070", cams: [[0, "low"]] } },
    // "and started a secret bomb programme, with more money, and more men."
    { a: c[21], type: "crowd", slug: "ARCHIVE 19 // THE HIDDEN PROGRAMME",
      p: { people: [
        { who: "saddam", x: -0.42, z: -1.5, h: 2.45, beats: B("hips smug yaw=0.2", [2.0, "cheer smug talk"]) },
        { who: "officer", x: 0.5, z: -1.55, h: 2.45, flip: true, beats: B("hips suspicious yaw=0.2", [2.5, "hips smug nod"]) },
        { who: "scientist", x: -0.52, z: 0.3, h: 1.45, beats: B("idle weary yaw=0.3", [1.0, "point neutral talk"]) },
        { who: "scientist2", x: 0.54, z: 0.25, h: 1.45, flip: true, beats: B("hold neutral yaw=0.3", [1.5, "hold neutral talk nod"]) },
      ], banner: "TOP SECRET", wall: "#2f3a36", cams: [[0, "wide"]] } },
    // "Inspectors only took it apart after the Gulf War, in 1991."
    { a: c[22], type: "hall", slug: "ARCHIVE 20 // UN INSPECTORS",
      lts: [{ title: "Iraq, 1991", slug: "AFTER THE GULF WAR", at: 0.3, out: 4.6 }],
      p: { acts: [
        { who: "scientist", beats: B("idle weary yaw=0.3", [2.2, "facepalm weary"]) },
        { who: "inspector", beats: B("hold neutral", [0.7, "hold suspicious talk"], [3.0, "point neutral talk"]) },
        { who: "officer", beats: B("hips angry yaw=0.3", [2.8, "idle weary head=5"]) },
      ], wall: "#3a4a4a", emblem: "#4f7fd0", stamp: { text: "DISMANTLED", at: 2.4 }, cams: [[0, "wide"]] } },
    // "The jets destroyed a building. The idea survived."
    { a: c[23], type: "outdoor", slug: "ARCHIVE 21 // AL TUWAITHA",
      p: { set: "desert", reactor: { ruin: true }, people: [{ who: "saddam", x: 0, z: 0, beats: B("hips neutral", [1.3, "hips suspicious head=4"], [2.4, "hips smug head=-4"]) }], cams: [[0, "wide"], [r(24, 23, 0), "close"]] } },
  ],
};
