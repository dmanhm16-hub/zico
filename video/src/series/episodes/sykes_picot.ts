// Sykes-Picot: two men, one line (1916). The first 9:16 episode: map strips and tags are placed in a 1080x1920 frame.
import { B } from "../beats";
import { PEOPLE } from "../cast";
import type { Episode } from "../Episode";
import { SHAPE } from "../maps";
import { TIMING } from "../timing.gen";

const T = TIMING.sykes_picot, c = T.c;
const r = (i: number, s: number, d = 0) => +(c[i] - c[s] + d).toFixed(2);
type LL = [number, number];
const ACRE: LL = [35.08, 32.93], KIRKUK: LL = [44.39, 35.47];
const LINE: LL[] = [ACRE, KIRKUK];
// coarse: the land either side of the line, not the exact zones of the agreement
const NORTH: LL[] = [ACRE, [35.5, 33.9], [35.9, 34.7], [35.75, 35.6], [36.1, 36.6], [38.0, 36.9], [40.5, 37.1], [42.4, 37.2], [44.2, 36.9], KIRKUK];
const SOUTH: LL[] = [ACRE, KIRKUK, [45.6, 34.2], [46.2, 32.8], [47.7, 31.2], [48.3, 30.0], [46.6, 29.2], [44.6, 29.3], [41.4, 31.1], [39.2, 32.0], [37.4, 30.4], [35.0, 29.5], [34.3, 31.3]];
const BLUE = "#3f6fd0", RED = "#d0323a";

export const SYKES_PICOT: Episode = {
  id: "sykes_picot",
  title: "Sykes-Picot: two men, one line",
  tall: true,
  len: T.len,
  cast: PEOPLE,
  shots: [
    // "In 1916, two men drew a line across the Middle East."
    { a: 0, type: "map", p: {
      center: [40.0, 33.6], from: { h: 6.4, back: 4.2, side: -0.7, fov: 50, roll: -5 }, to: { h: 5.0, back: 3.3, side: 0.1, fov: 48, roll: -1 },
      borders: [{ pts: LINE, close: false, at: 1.5, dur: 2.0, w: 6, color: "#e0262e" }],
      strips: [{ text: "1916", xy: [540, 480], at: 0.7, size: 110, bg: "#f2c23a", fg: "#14100c" }, { text: "TWO MEN. ONE LINE.", xy: [540, 1330], at: 3.2, size: 62 }],
      slug: "ARCHIVE 01 // 1916" } },
    // "And they kept it secret."
    { a: c[1], type: "duo", slug: "ARCHIVE 02 // CLASSIFIED",
      p: {
        L: { who: "sykes", wall: "#1f3a6a", flag: "uk", beats: B("hold smug yaw=0.45", [0.5, "idle suspicious yaw=0.3 head=4"]) },
        R: { who: "picot", wall: "#4a2030", flag: "france", light: "#ffd0a0", beats: B("idle smug yaw=0.45", [0.8, "hold smug nod"]) },
        stamp: { text: "SECRET", at: 0.45 },
        cams: [[0, "two"]],
      } },
    // "The First World War was raging,"
    { a: c[2], type: "crowd", slug: "ARCHIVE 03 // WORLD WAR ONE",
      p: { people: [
        { who: "tommy2", x: -0.55, z: -1.1, h: 2.1, beats: B("hips angry yaw=0.3", [0.5, "point angry talk"]) },
        { who: "poilu", x: 0.6, z: -1.0, h: 2.1, flip: true, beats: B("idle angry yaw=0.3", [0.7, "cheer angry talk wag"]) },
        { who: "tommy", x: 0, z: 0.1, beats: B("hips angry", [0.3, "cheer angry talk wag stomp"]) },
      ], wall: "#3a2a26", light: "#ff8a50", fire: true, cams: [[0, "low"]] } },
    // "and the Ottoman Empire had joined the losing side."
    { a: c[3], type: "office", slug: "ARCHIVE 04 // CONSTANTINOPLE",
      lts: [{ title: "Ottoman Empire", slug: "ENTERED THE WAR IN 1914", at: 0.2, out: 3.1 }],
      p: { a: { who: "pasha", beats: B("hips smug yaw=0.2", [1.7, "spread shocked dur=0.5"], [2.6, "facepalm weary pitch=0.5"]) }, flag: "ottoman", wall: "#6a4a3a", cams: [[0, "wide"], [1.6, "low"]] } },
    // "Britain and France wanted to decide who would get its lands."
    { a: c[4], type: "duo", slug: "ARCHIVE 05 // LONDON AND PARIS",
      p: {
        L: { who: "diplomatUK", wall: "#1f3a6a", flag: "uk", beats: B("hips smug yaw=0.45", [0.5, "point smug talk wag"], [2.4, "hips smug nod"]) },
        R: { who: "diplomatFR", wall: "#4a2030", flag: "france", light: "#ffd0a0", beats: B("idle neutral yaw=0.45", [1.6, "hips angry talk"], [3.0, "hold smug"]) },
        cams: [[0, "arc"], [2.2, "closeR"]],
      } },
    // "So they sent two diplomats: Mark Sykes for Britain,"
    { a: c[5], type: "office", slug: "ARCHIVE 06 // LONDON",
      lts: [{ title: "Sir Mark Sykes", slug: "FOR BRITAIN", at: r(6, 5, -0.9), out: r(7, 5, -0.35) }],
      p: { a: { who: "sykes", beats: B("idle neutral yaw=-0.3", [0.7, "hold neutral talk yaw=0.2"], [r(6, 5, 0.2), "hips smug head=-5"]) }, flag: "uk", wall: "#5a5a62", cams: [[0, "push"], [r(6, 5, 0), "ots"]] } },
    // "and François Georges-Picot for France."
    { a: c[7], type: "office", slug: "ARCHIVE 07 // PARIS",
      lts: [{ title: "François Georges-Picot", slug: "FOR FRANCE", at: 0.2, out: 2.35 }],
      p: { a: { who: "picot", beats: B("hold neutral yaw=0.3", [0.8, "hips smug head=5"]) }, flag: "france", wall: "#5a4650", cams: [[0, "otsL"]] } },
    // "Sykes wanted a line from the E in Acre to the last K in Kirkuk. The north would go to France, the south to Britain."
    { a: c[8], type: "map", p: {
      center: [39.9, 33.7], from: { h: 5.6, back: 3.6, side: -0.5, fov: 48, roll: -3 }, to: { h: 4.9, back: 3.2, side: 0.3, fov: 47, roll: 1 },
      fills: [{ pts: NORTH, color: BLUE, op: 0.5, at: r(10, 8, 0.1) }, { pts: SOUTH, color: RED, op: 0.5, at: r(11, 8, 0.1) }],
      borders: [{ pts: LINE, close: false, at: r(9, 8, -0.1), dur: 1.4, w: 6, color: "#f2c23a" }],
      pins: [{ p: ACRE, text: "AcrE", at: 1.1, up: 70, size: 40, color: "#f2c23a", fg: "#14100c" }, { p: KIRKUK, text: "KirkuK", at: r(9, 8, 0.5), up: 70, size: 40, color: "#f2c23a", fg: "#14100c" }],
      strips: [{ text: "FRANCE", p: [39.6, 36.1], at: r(10, 8, 0.4), size: 56, bg: "#1c2a55" }, { text: "BRITAIN", p: [41.0, 32.3], at: r(11, 8, 0.4), size: 56, bg: "#6a1418" }],
      tags: [{ text: "Simplified zones", xy: [540, 1400], at: r(10, 8, 1.0), size: 28 }],
      slug: "ARCHIVE 08 // THE LINE" } },
    // "But there was a problem."
    { a: c[12], type: "stage", slug: "ARCHIVE 09 // THE PROBLEM",
      p: { a: { who: "sykes", beats: B("hips smug", [0.5, "spread shocked dur=0.45"]) }, wall: "#2a2a3a", light: "#cfe0ff", glyph: { ch: "!", at: 0.35 }, cams: [[0, "wide"]] } },
    // "Britain had also promised the Arabs independence, if they rose up against the Ottomans."
    { a: c[13], type: "duo", slug: "ARCHIVE 10 // LETTERS FROM CAIRO",
      lts: [{ title: "Another promise", slug: "BRITISH LETTERS, 1915-16", at: 0.2, out: 2.6 }, { title: "Sharif Hussein", slug: "EMIR OF MECCA", at: r(14, 13, 0.2), out: r(15, 13, -0.35) }],
      p: {
        L: { who: "mcmahon", wall: "#1f3a6a", flag: "uk", beats: B("hold smug yaw=0.45", [0.4, "hold smug talk wag=6"], [2.8, "hips smug nod"]) },
        R: { who: "sharif", wall: "#5a4a2a", light: "#ffd0a0", beats: B("idle suspicious yaw=0.45", [1.6, "hold neutral nod"], [3.4, "point angry talk wag"]) },
        cams: [[0, "arc"], [r(14, 13, 0), "closeR"]],
      } },
    // "And they did."
    { a: c[15], type: "crowd", slug: "ARCHIVE 11 // THE ARAB REVOLT, 1916",
      p: { people: [
        { who: "rebel2", x: -0.6, z: -1.0, h: 2.1, beats: B("hips angry yaw=0.3", [0.2, "cheer angry talk wag"]) },
        { who: "rebel3", x: 0.6, z: -1.1, h: 2.1, flip: true, beats: B("idle angry yaw=0.3", [0.35, "point angry talk wag"]) },
        { who: "rebel", x: 0, z: 0.1, beats: B("hold angry", [0.1, "cheer angry talk wag stomp"]) },
      ], wall: "#6a4a2e", light: "#ffb060", cams: [[0, "low"]] } },
    // "Then, in 1917, revolution hit Russia."
    { a: c[16], type: "crowd", slug: "ARCHIVE 12 // PETROGRAD",
      lts: [{ title: "Revolution", slug: "RUSSIA, 1917", at: 0.6, out: 3.7 }],
      p: { people: [
        { who: "bolshevik4", x: -0.62, z: -1.1, h: 2.1, beats: B("idle angry yaw=0.3", [0.6, "cheer angry talk wag"]) },
        { who: "bolshevik2", x: 0.62, z: -1.0, h: 2.1, flip: true, beats: B("hips angry yaw=0.3", [0.9, "point angry talk wag stomp"]) },
        { who: "bolshevik3", x: 0, z: 0.1, beats: B("hold angry", [0.3, "cheer angry talk wag"]) },
      ], banner: "1917", wall: "#4a1c20", light: "#ff7050", cams: [[0, "push"]] } },
    // "The Bolsheviks found the secret deal, and published it for the whole world to read."
    { a: c[17], type: "office", slug: "ARCHIVE 13 // NOVEMBER 1917",
      p: { a: { who: "bolshevik", beats: B("hold suspicious yaw=0.2", [0.9, "hold shocked dur=0.4"], [r(18, 17, 0), "cheer smug talk wag"], [r(18, 17, 1.6), "hips smug nod"]) }, flag: "red", wall: "#5a4a42", stamp: { text: "PUBLISHED", at: r(18, 17, 0.2) }, cams: [[0, "ots"], [r(18, 17, 0), "wide"]] } },
    // "The Arabs felt betrayed."
    { a: c[19], type: "stage", slug: "ARCHIVE 14 // BETRAYED",
      p: { a: { who: "sharif", beats: B("hold shocked", [0.7, "hips angry head=4"]) }, wall: "#4a3a24", cams: [[0, "close"]] } },
    // "But after the war, the victors carved up the region anyway."
    { a: c[20], type: "hall", slug: "ARCHIVE 15 // SAN REMO",
      lts: [{ title: "San Remo", slug: "THE VICTORS MEET, APRIL 1920", at: 0.2, out: 3.4 }],
      p: {
        acts: [
          { who: "diplomatUK", beats: B("idle neutral yaw=0.4", [0.7, "point smug talk wag"], [2.4, "hips smug"]) },
          { who: "italian", beats: B("hips neutral", [1.3, "idle neutral nod"]) },
          { who: "diplomatFR", beats: B("idle neutral yaw=0.4", [1.5, "point smug talk wag"]) },
        ],
        wall: "#3a2a22", emblem: "#d9b24a", cams: [[0, "wide"], [1.8, "low"]],
      } },
    // "France took Syria and Lebanon. Britain took Iraq and Palestine. The final borders did not follow that first line exactly."
    { a: c[21], type: "map", p: {
      center: [40.0, 33.4], from: { h: 5.4, back: 3.5, side: 0.4, fov: 48, roll: 3 }, to: { h: 5.0, back: 3.2, side: -0.3, fov: 47, roll: -1 },
      fills: [{ pts: "syria", color: BLUE, op: 0.55, at: 0.3 }, { pts: "lebanon", color: "#6f9cf0", op: 0.7, at: 0.9 }, { pts: "iraq", color: RED, op: 0.55, at: r(22, 21, 0.3) },
        { pts: "israel", color: RED, op: 0.6, at: r(22, 21, 0.9) }, { pts: SHAPE.westBank, color: RED, op: 0.6, at: r(22, 21, 0.9) }, { pts: SHAPE.gazaStrip, color: RED, op: 0.6, at: r(22, 21, 0.9) }, { pts: "jordan", color: RED, op: 0.3, at: r(22, 21, 0.9) }],
      borders: [{ pts: "syria", at: 0.2, dur: 0.7, w: 2.4, color: "#6f9cf0" }, { pts: "iraq", at: r(22, 21, 0.2), dur: 0.7, w: 2.4 }, { pts: LINE, close: false, at: r(23, 21, 1.4), dur: 1.4, w: 6, color: "#f2c23a" }],
      pins: [{ p: [35.9, 33.9], text: "Lebanon", at: 1.1, up: 90, size: 32 }],
      strips: [{ text: "PALESTINE", p: [36.3, 30.7], at: r(22, 21, 1.1), size: 38, bg: "#6a1418" }, { text: "SYRIA", p: [38.6, 35.2], at: 0.5, size: 50, bg: "#1c2a55" }, { text: "IRAQ", p: [43.6, 32.6], at: r(22, 21, 0.5), size: 50, bg: "#6a1418" }, { text: "THE 1916 LINE", xy: [540, 1390], at: r(23, 21, 1.9), size: 54, bg: "#f2c23a", fg: "#14100c" }],
      tags: [{ text: "French and British mandates", xy: [540, 440], at: 0.7, size: 36 }],
      slug: "ARCHIVE 16 // THE MANDATES" } },
    // "But to many people in the region, Sykes-Picot still means one thing:"
    { a: c[24], type: "crowd", slug: "ARCHIVE 17 // STILL REMEMBERED",
      p: { people: [
        { who: "protester3", x: -0.6, z: -1.0, h: 2.1, beats: B("idle weary yaw=0.3", [1.0, "hips angry"], [2.2, "hold angry talk"]) },
        { who: "sheikh2", x: 0.62, z: -1.1, h: 2.1, flip: true, beats: B("hips weary yaw=0.3", [1.4, "hips angry nod"]) },
        { who: "protester2", x: 0, z: 0.1, beats: B("hold weary", [0.5, "hold angry talk wag"], [2.5, "point angry talk wag"]) },
      ], wall: "#4a3a36", cams: [[0, "push"], [r(25, 24, 0), "low"]] } },
    // "a broken promise."
    { a: c[26], type: "stage", slug: "ARCHIVE 18 // 1916",
      p: { a: { who: "sharif", beats: B("idle weary", [1.0, "facepalm weary pitch=0.5"]) }, wall: "#3a2a2a", stamp: { text: "BROKEN", at: 0.35, w: 1.3 }, cams: [[0, "wide"]] } },
  ],
};
