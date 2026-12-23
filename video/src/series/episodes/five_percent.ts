// Mr Five Per Cent: Calouste Gulbenkian and the Red Line Agreement (31 July 1928). 9:16.
import { B } from "../beats";
import { PEOPLE } from "../cast";
import type { Episode } from "../Episode";
import { TIMING } from "../timing.gen";

const T = TIMING.five_percent, c = T.c;
const r = (i: number, s: number, d = 0) => +(c[i] - c[s] + d).toFixed(2);
type LL = [number, number];
const KIRKUK: LL = [44.39, 35.47];
// coarse: the old Ottoman lands in Asia as the partners understood them; Egypt and Kuwait are outside
const RED_LINE: LL[] = [[26, 40.5], [28.2, 41.5], [29.2, 41.2], [31.3, 41.1], [33.3, 42], [35.2, 41.7], [38.3, 40.95], [41.6, 41.55], [43.5, 41.1], [44.8, 39.7], [44.4, 38], [44.8, 37.15], [45.4, 36], [46.1, 35.1], [45.5, 34], [46, 33], [47.7, 31.8], [47.7, 31], [47.95, 30.2],
  [47.1, 30], [46.55, 29.1], [47.45, 29], [48.4, 28.55], [48.9, 27.7], [50, 26.7], [51.5, 26.3], [52, 24.7], [54, 24.8], [56, 26.2], [56.6, 24.7], [58.8, 23.6], [59.9, 22.4], [57.8, 19], [55, 17], [52.2, 15.4], [48.7, 13.8], [45, 12.6], [43.2, 12.6], [42.5, 16], [41, 18.6], [39, 21.4], [37, 24.5], [34.9, 28], [34.8, 29.4],
  [34.2, 31.3], [35, 33], [35.7, 35], [35.9, 36], [34.6, 36.6], [32.6, 35.9], [30.6, 36.6], [29, 36], [27.2, 36.8], [26.2, 39.2]];

export const FIVE_PERCENT: Episode = {
  id: "five_percent",
  title: "Mr Five Percent and the red line",
  tall: true,
  len: T.len,
  cast: PEOPLE,
  shots: [
    // "This man owned five percent."
    { a: 0, type: "stage", slug: "ARCHIVE 01 // MR FIVE PERCENT",
      p: { a: { who: "gulbenkian", beats: B("idle neutral", [0.5, "hips smug head=-5"], [1.5, "hips smug nod"]) }, wall: "#4a1c20", glyph: { ch: "5%", at: 0.9 }, cams: [[0, "wide"]] } },
    // "And it made him one of the richest men on Earth."
    { a: c[1], type: "office", slug: "ARCHIVE 02 // THE FORTUNE",
      p: { a: { who: "gulbenkian", beats: B("idle smug", [0.7, "spread smug talk dur=0.6"], [1.9, "hips smug nod"]) }, flag: "uk", wall: "#6a4a3a", papers: false, cash: [0.1, 1.8], cams: [[0, "push"]] } },
    // "Calouste Gulbenkian was an Armenian dealmaker, born in the Ottoman Empire."
    { a: c[2], type: "office", slug: "ARCHIVE 03 // CONSTANTINOPLE",
      lts: [{ title: "Calouste Gulbenkian", slug: "OIL DEALMAKER, BORN 1869", at: 0.2, out: r(4, 2, -0.4) }],
      p: { a: { who: "gulbenkian", beats: B("idle neutral yaw=0.2", [0.8, "hold smug talk"], [r(3, 2, 0.1), "point smug talk"]) }, flag: "ottoman", wall: "#5a4a42", cams: [[0, "wide"]] } },
    // "He brought rival companies together, to hunt for oil in Iraq."
    { a: c[4], type: "hall", slug: "ARCHIVE 04 // THE TURKISH PETROLEUM COMPANY",
      p: {
        acts: [
          { who: "diplomatUK", beats: B("hips suspicious yaw=0.3", [1.4, "hold smug nod"]) },
          { who: "gulbenkian", beats: B("idle smug", [0.3, "spread smug talk dur=0.6"], [2.0, "cheer smug talk"]) },
          { who: "german", beats: B("idle suspicious yaw=0.3", [1.7, "hold smug nod"]) },
        ],
        emblem: "#d9b24a", wall: "#4a3a2e", cams: [[0, "wide"]],
      } },
    // "In 1927, near Kirkuk, they found it. The well ran wild for days."
    { a: c[6], type: "outdoor", slug: "ARCHIVE 05 // BABA GURGUR, IRAQ",
      lts: [{ title: "October 1927", slug: "NEAR KIRKUK", at: 0.2, out: r(7, 6, -0.5) }],
      p: { set: "desert", gush: 2.5,
        people: [
          { who: "driller", x: -0.62, z: 0.1, beats: B("hips weary yaw=0.3", [2.7, "spread shocked dur=0.4 hop"], [r(7, 6, 0.4), "facepalm shocked"]) },
          { who: "driller2", x: 0.62, z: 0, flip: true, beats: B("point neutral yaw=0.3", [2.95, "cheer shocked talk"], [r(7, 6, 0.7), "cheer shocked talk wag hop"]) },
        ],
        cams: [[0, "wide"], [2.35, "up"]] } },
    // "Now the giants wanted it all: Britain, France, Holland and America."
    { a: c[8], type: "crowd", slug: "ARCHIVE 06 // THE GIANTS",
      p: { people: [
        { who: "diplomatFR", x: -0.42, z: -1.5, h: 2.45, beats: B("hips smug yaw=0.2", [r(9, 8, 0.5), "hips angry talk stomp"]) },
        { who: "dutch", x: 0.5, z: -1.55, h: 2.45, flip: true, beats: B("idle smug yaw=0.2", [r(9, 8, 1.0), "hips angry talk"]) },
        { who: "diplomatUK", x: -0.52, z: 0.3, h: 1.45, beats: B("idle suspicious yaw=0.3", [r(9, 8, 0), "hips angry talk stomp"]) },
        { who: "usOil2", x: 0.54, z: 0.25, h: 1.45, flip: true, beats: B("hips suspicious yaw=0.3", [r(9, 8, 1.4), "idle angry talk stomp"]) },
      ], banner: "IRAQ'S OIL", wall: "#3a3a4a", cams: [[0, "wide"]] } },
    // "But Gulbenkian would not give up his five percent."
    { a: c[10], type: "stage", slug: "ARCHIVE 07 // HIS SHARE",
      p: { a: { who: "gulbenkian", beats: B("hips neutral", [0.6, "hips angry head=4"], [1.7, "hips angry nod"]) }, wall: "#4a1c20", stamp: { text: "MINE: 5%", at: 1.5, w: 1.3 }, cams: [[0, "wide"]] } },
    // "He fought them for years."
    { a: c[11], type: "duo", slug: "ARCHIVE 08 // THE LONG FIGHT",
      p: {
        L: { who: "gulbenkian", wall: "#4a2030", beats: B("hips angry yaw=0.45", [0.3, "point angry talk wag stomp"]) },
        R: { who: "usOil", wall: "#1f3a6a", flag: "usa", light: "#ffd0a0", beats: B("point angry yaw=0.45 talk", [0.9, "spread angry talk dur=0.5"]) },
        cams: [[0, "two"]],
      } },
    // "In July 1928, they signed."
    { a: c[12], type: "hall", slug: "ARCHIVE 09 // OSTEND, BELGIUM",
      lts: [{ title: "31 July 1928", slug: "THE RED LINE AGREEMENT", at: 0.2, out: 2.75 }],
      p: {
        acts: [
          { who: "diplomatUK", beats: B("idle neutral yaw=0.3", [1.0, "hold smug nod"]) },
          { who: "usOil", beats: B("hips neutral", [1.3, "idle smug nod"]) },
          { who: "diplomatFR", beats: B("idle neutral yaw=0.3", [1.6, "hold smug nod"]) },
        ],
        wall: "#2c3a4a", emblem: "#d9b24a", stamp: { text: "SIGNED", at: 1.75 }, cams: [[0, "wide"]],
      } },
    // "No partner could drill alone, inside the old Ottoman Empire. On the map, a red line marked the border."
    { a: c[13], type: "map", p: {
      center: [42.6, 28.2], from: { h: 10.2, back: 6.0, side: -0.6, fov: 54, roll: -4 }, to: { h: 11.4, back: 6.4, side: 0.2, fov: 54, roll: 0 }, grade: "charcoal",
      fills: [{ pts: RED_LINE, color: "#c89a4a", op: 0.28, at: 1.6 }],
      borders: [{ pts: RED_LINE, at: r(14, 13, 0), dur: 2.0, w: 9, color: "#f0202a" }],
      pins: [{ p: KIRKUK, text: "Kirkuk", at: 0.5, up: 60, size: 34 }],
      strips: [{ text: "NO DRILLING ALONE", xy: [560, 960], at: 0.9, size: 50 }, { text: "THE RED LINE", xy: [540, 1400], at: r(14, 13, 1.0), size: 66, bg: "#c8141e" }],
      tags: [{ text: "Approximate outline", xy: [540, 1290], at: r(14, 13, 1.4), size: 28 }],
      slug: "ARCHIVE 10 // THE LINE" } },
    // "Legend says he drew it himself. Historians doubt it."
    { a: c[15], type: "stage", slug: "ARCHIVE 11 // THE LEGEND",
      p: { a: { who: "gulbPencil", beats: B("hold neutral", [0.4, "hold smug talk wag=8"], [r(16, 15, 0.4), "hold suspicious head=5"]) }, wall: "#4a3a24", stamp: { text: "DOUBTFUL", at: r(16, 15, 0.45), w: 1.4 }, cams: [[0, "wide"]] } },
    // "But one company had never signed: Standard Oil of California."
    { a: c[17], type: "office", slug: "ARCHIVE 12 // CALIFORNIA",
      lts: [{ title: "The outsider", slug: "STANDARD OIL OF CALIFORNIA", at: r(18, 17, -0.3), out: r(19, 17, -0.4) }],
      p: { a: { who: "socal", beats: B("idle suspicious yaw=0.2", [1.0, "hips smug head=-5"], [r(18, 17, 0.2), "point smug talk wag"]) }, flag: "usa", wall: "#4a5570", papers: false, cams: [[0, "wide"]] } },
    // "In 1933, it won the rights to Saudi Arabia."
    { a: c[19], type: "duo", slug: "ARCHIVE 13 // JEDDAH, 1933",
      p: {
        L: { who: "socal", wall: "#1f3a6a", flag: "usa", beats: B("hold smug yaw=0.45", [0.6, "hold smug talk nod"], [2.6, "cheer smug talk"]) },
        R: { who: "ibnSaud", wall: "#24503a", flag: "saudi", light: "#ffd0a0", beats: B("hips neutral yaw=0.45", [1.6, "hold smug nod"]) },
        stamp: { text: "1933", at: 1.0 }, cams: [[0, "arc"]],
      } },
    // "The red line partners bid too, and lost."
    { a: c[20], type: "duo", slug: "ARCHIVE 14 // THE PARTNERS",
      p: {
        L: { who: "diplomatUK", wall: "#1f3a6a", flag: "uk", beats: B("idle neutral yaw=0.4", [1.35, "facepalm weary pitch=0.4"]) },
        R: { who: "diplomatFR", wall: "#4a2030", flag: "france", light: "#ffd0a0", beats: B("hold neutral yaw=0.4", [1.65, "spread shocked dur=0.45"]) },
        cams: [[0, "two"]],
      } },
    // "Five years later, the outsider struck oil."
    { a: c[21], type: "outdoor", slug: "ARCHIVE 15 // SAUDI ARABIA",
      lts: [{ title: "March 1938", slug: "DAMMAM WELL NO. 7", at: 0.2, out: 2.55 }],
      p: { set: "desert", gush: 1.5,
        people: [
          { who: "driller", x: -0.62, z: 0.1, beats: B("idle weary yaw=0.3", [1.6, "cheer shocked talk hop"], [2.4, "cheer smug talk wag"]) },
          { who: "socal", x: 0.62, z: 0, flip: true, beats: B("hips weary yaw=0.3", [1.85, "cheer smug talk hop"]) },
        ],
        cams: [[0, "wide"]] } },
    // "Gulbenkian kept his five percent until he died."
    { a: c[22], type: "office", slug: "ARCHIVE 16 // LISBON",
      lts: [{ title: "Lisbon, 1955", slug: "AGED 86", at: 0.3, out: 2.8 }],
      p: { a: { who: "gulbOld", beats: B("idle smug yaw=0.2", [1.1, "hips smug head=-4"], [2.2, "idle sleepy head=4"]) }, flag: "portugal", wall: "#5a4a42", cams: [[0, "wide"]] } },
    // "His art now fills a museum in Lisbon."
    { a: c[23], type: "stage", slug: "ARCHIVE 17 // THE GULBENKIAN MUSEUM",
      p: { a: { who: "driver2", beats: B("idle neutral yaw=-0.4", [0.7, "point shocked talk dur=0.5"], [1.9, "hips smug"]) }, wall: "#3a4a4a", light: "#ffe8c8", gallery: true, cams: [[0, "wide"]] } },
    // "They say his rule was simple: better a small slice of a big pie, than a big slice of a small one."
    { a: c[24], type: "stage", slug: "ARCHIVE 18 // HIS RULE",
      p: { a: { who: "gulbenkian", h: 2.15, beats: B("idle neutral", [0.5, "hold smug talk"], [r(25, 24, 0.5), "point smug talk"], [r(26, 24, 0.1), "spread smug talk dur=0.6"], [r(26, 24, 1.4), "hips smug nod"]) }, wall: "#4a1c20", pie: r(25, 24, 0.5), cams: [[0, "wide"]] } },
  ],
};
