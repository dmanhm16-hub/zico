// The 1973 oil embargo.
import { B } from "../beats";
import { PEOPLE } from "../cast";
import type { Episode } from "../Episode";
import { PLACE, SHAPE } from "../maps";
import { TIMING } from "../timing.gen";

const T = TIMING.oil_embargo, c = T.c;
const r = (i: number, s: number, d = 0) => +(c[i] - c[s] + d).toFixed(2);

export const OIL_EMBARGO: Episode = {
  id: "oil_embargo",
  title: "The 1973 Oil Embargo",
  len: T.len,
  cast: PEOPLE,
  shots: [
    // 0  "In October 1973, Arab oil producers turned off the taps,"
    { a: 0, type: "hall", slug: "ARCHIVE 01 // OCTOBER 1973",
      lts: [{ title: "October 1973", slug: "ARAB OIL PRODUCERS", at: 0.6, out: 4.6 }],
      p: {
        acts: [
          { who: "sheikh", beats: B("idle smug yaw=0.4", [1.0, "point angry talk wag"]) },
          { who: "faisal", beats: B("hips neutral", [1.6, "hold smug nod"]) },
          { who: "sheikh2", beats: B("idle smug yaw=-0.4", [2.2, "cheer smug wag"]) },
        ],
        wall: "#2a2418", flag: "saudi", emblem: "#b8962e",
        stamp: { text: "EMBARGO", at: 3.6, p: [0.45, 0.55, 0.9], w: 1.1 },
        cams: [[0, "truck"], [2.8, "low"]],
      } },
    // 1  "and the price of oil quadrupled. Why?"
    { a: c[1], type: "stage", slug: "ARCHIVE 02 // THE PRICE",
      p: { a: { who: "diplomatUS", beats: B("idle neutral yaw=0.3", [0.4, "spread shocked dur=0.5"], [r(2, 1, 0.1), "facepalm weary pitch=0.4"], [r(3, 1, -0.9), "spread suspicious head=-6"]) }, wall: "#2a1c1c", light: "#f0d8b0", glyph: { ch: "4", at: 0.3 }, cams: [[0, "wide"], [r(2, 1), "close"]] } },
    // 2  "On October 6th, Egypt and Syria launched a surprise attack on Israel, on Yom Kippur,"
    { a: c[3], type: "map", p: {
      center: [34.3, 31.4], from: { h: 2.7, back: 2.9, side: -0.5, fov: 36, roll: -4 }, to: { h: 2.35, back: 2.5, side: 0.15, fov: 34, roll: -1 },
      fills: [{ pts: "egypt", color: "#c1272d", op: 0.22 }, { pts: "syria", color: "#c1272d", op: 0.22, at: 0.2 }, { pts: "israel", color: "#1c2a55", op: 0.45, at: 0.3 }, { pts: SHAPE.sinai, color: "#1c2a55", op: 0.3, at: 0.5 }, { pts: SHAPE.golanHeights, color: "#1c2a55", op: 0.5, at: 0.5 }],
      borders: [{ pts: SHAPE.canal, close: false, at: 0.6, dur: 0.8, color: "#6ec1ff", w: 4 }, { pts: SHAPE.golanHeights, at: 0.8, dur: 0.8 }],
      routes: [{ a: [31.9, 30.4], b: [32.75, 30.25], at: 1.4, dur: 1.0 }, { a: [31.9, 29.9], b: [32.85, 29.85], at: 1.6, dur: 1.0 }, { a: [36.25, 33.2], b: [35.85, 33.0], at: 2.0, dur: 1.0 }],
      flashes: [{ p: [32.6, 30.3], at: 2.1 }, { p: [35.85, 33.0], at: 2.8 }],
      strips: [{ text: "EGYPT", p: [31.2, 29.6], at: 0.4, size: 32 }, { text: "SYRIA", p: [37.0, 33.6], at: 0.6, size: 32 }, { text: "YOM KIPPUR", xy: [1420, 700], at: 3.0, size: 52, bg: "#c1272d" }],
      tags: [{ text: "6 October 1973", xy: [1420, 780], at: 3.3 }],
      slug: "ARCHIVE 03 // TWO FRONTS" } },
    // 3  "to win back the land lost in 1967."
    { a: c[4], type: "duo", slug: "ARCHIVE 04 // CAIRO -- DAMASCUS",
      lts: [{ title: "Sadat and Assad", slug: "TO WIN BACK THE LAND LOST IN 1967", at: 0.3, out: 3.3 }],
      p: {
        L: { who: "sadat", wall: "#3a2a1c", flag: "far", beats: B("hips angry yaw=0.45", [0.3, "point angry talk wag"]) },
        R: { who: "assad", wall: "#2a2a3a", flag: "far", beats: B("idle neutral yaw=0.45", [0.8, "cheer angry wag stomp"]) },
        cams: [[0, "two"], [1.9, "closeR"]],
      } },
    // 4  "When the United States began airlifting weapons to Israel,"
    { a: c[5], type: "map", p: {
      sheet: "world", center: [4, 38], look: [5, 37], from: { h: 15, back: 15.8, side: -1.2, fov: 36, roll: -4 }, to: { h: 13.4, back: 14.0, side: 0.2, fov: 34, roll: -1 },
      routes: [{ a: [-40, 39], b: PLACE.lajes, at: 0.2, dur: 0.9, lift: 0.08 }, { a: PLACE.lajes, b: PLACE.telAviv, at: 1.1, dur: 1.8, lift: 0.12 }],
      pins: [{ p: PLACE.lajes, text: "Azores (US refuelling stop)", at: 0.9 }, { p: PLACE.telAviv, text: "Israel", at: 2.8, color: "#0c0c10" }],
      strips: [{ text: "US AIRLIFT", xy: [960, 300], at: 0.6, size: 52 }],
      tags: [{ text: "Operation Nickel Grass", xy: [960, 380], at: 0.9 }],
      slug: "ARCHIVE 05 // THE AIRLIFT" } },
    // 5  "the Arab oil producers struck back with their most powerful weapon: oil."
    { a: c[6], type: "office", slug: "ARCHIVE 06 // RIYADH",
      lts: [{ title: "King Faisal", slug: "SAUDI ARABIA", at: 0.3, out: 3.4 }],
      p: {
        a: { who: "faisal", beats: B("idle suspicious yaw=0.3", [0.6, "point angry talk wag"], [3.2, "hips smug"]) },
        flag: "saudi", wall: "#3a3424",
        stamp: { text: "OIL", at: 3.4, p: [0.45, 1.45, 0.05], w: 0.7, yaw: 0.15 },
        cams: [[0, "push"], [2.9, "low"]],
      } },
    // 6  "They cut production month after month, and banned exports to the United States and the Netherlands."
    { a: c[7], type: "map", p: {
      sheet: "world", center: [19, 40], look: [20, 39], from: { h: 15, back: 15.8, side: 1.0, fov: 36, roll: 3 }, to: { h: 13.6, back: 14.2, side: -0.2, fov: 34, roll: 1 },
      routes: [{ a: PLACE.hormuz, b: PLACE.rotterdam, at: 0.4, dur: 1.6, lift: 0.1 }, { a: PLACE.hormuz, b: [-13, 37], at: 0.8, dur: 2.0, lift: 0.12 }],
      rings: [{ p: PLACE.rotterdam, r: 1.2, at: r(8, 7, 0.4), color: "#e0262e" }, { p: [-13, 37], r: 1.6, at: r(8, 7, 0.9), color: "#e0262e" }],
      pins: [{ p: PLACE.hormuz, text: "Gulf oil", at: 0.3 }, { p: PLACE.rotterdam, text: "Netherlands", at: r(8, 7, 0.5), color: "#0c0c10" }, { p: [-13, 37], text: "To the United States", at: r(8, 7, 1.0), color: "#0c0c10" }],
      strips: [{ text: "BANNED", xy: [960, 300], at: r(8, 7, 1.4), size: 56, bg: "#c1272d" }],
      slug: "ARCHIVE 07 // EMBARGO" } },
    // 7  "The effect was immediate. The price of a barrel went from about three dollars to nearly twelve."
    { a: c[9], type: "chart", slug: "ARCHIVE 08 // THE PRICE OF A BARREL",
      p: {
        a: { who: "diplomatUS", beats: B("hips neutral yaw=0.5", [0.6, "point suspicious yaw=0.7 head=4"], [r(10, 9, 0.6), "spread shocked dur=0.6"], [r(11, 9, -0.5), "facepalm weary pitch=0.5 dur=0.9"]) },
        title: "OIL // DOLLARS PER BARREL", points: [[0, 0.22], [0.3, 0.23], [0.45, 0.3], [0.6, 0.5], [0.75, 0.72], [1, 0.88]], draw: [r(10, 9, 0.2), r(11, 9, -0.4)], labels: ["$3", "$12"], color: "#b3141a", barrels: true, wall: "#2a241c",
        cams: [[0, "wide"], [r(11, 9, -0.6), "low"]],
      } },
    // 8  "In the West, gas stations ran dry, lines stretched around the block,"
    { a: c[11], type: "crowd", slug: "ARCHIVE 09 // THE WEST",
      lts: [{ title: "Gas lines", slug: "WINTER 1973 -- 74", at: 0.3, out: 3.6 }],
      p: {
        pump: { x: 2.2, sign: "NO GAS" }, wall: "#2a2a30",
        people: [
          { who: "driver", x: -2.6, beats: B("idle weary pitch=0.3", [1.4, "facepalm weary"]) },
          { who: "driver2", x: -1.5, z: 0.1, beats: B("hips bored", [0.9, "spread angry talk"]) },
          { who: "driver3", x: -0.4, beats: B("idle sleepy pitch=0.4", [2.2, "point angry talk wag"]) },
          { who: "oilman", x: 1.2, z: 0.1, flip: true, beats: B("idle sad yaw=0.4", [1.8, "spread sad dur=0.6"]) },
        ],
        cams: [[0, "wide"], [r(12, 11), "pump"]],
      } },
    // 9  "and governments rationed fuel."
    { a: c[13], type: "office", slug: "ARCHIVE 10 // WASHINGTON",
      lts: [{ title: "Rationing", slug: "FUEL LIMITS", at: 0.3, out: 2.2 }],
      p: {
        a: { who: "nixon", beats: B("idle weary yaw=0.3", [0.3, "point neutral talk"], [1.6, "hips weary"]) },
        flag: "usa", wall: "#2a3040",
        stamp: { text: "RATIONED", at: 1.2 },
        cams: [[0, "desk"]],
      } },
    // 10 "The embargo ended in March 1974. But the lesson stayed:"
    { a: c[14], type: "hall", slug: "ARCHIVE 11 // MARCH 1974",
      lts: [{ title: "March 1974", slug: "THE EMBARGO ENDS", at: 0.3, out: 3.4 }],
      p: {
        acts: [
          { who: "sheikh2", beats: B("idle smug yaw=0.4", [0.6, "hold smug nod"]) },
          { who: "faisal", beats: B("hips smug", [1.0, "point neutral talk"]) },
          { who: "sheikh", beats: B("idle smug yaw=-0.4", [1.4, "cheer happy wag"]) },
        ],
        wall: "#2a2418", flag: "saudi", emblem: "#b8962e",
        stamp: { text: "LIFTED", at: 1.6 },
        cams: [[0, "wide"], [r(15, 14), "close"]],
      } },
    // 11 "oil was power, and the countries that pumped it now had a seat at the top table."
    { a: c[16], type: "duo", slug: "ARCHIVE 12 // THE LESSON",
      lts: [{ title: "Oil is power", slug: "A SEAT AT THE TOP TABLE", at: 0.4, out: 4.6 }],
      p: {
        L: { who: "sheikh2", wall: "#3a2e18", flag: "saudi", light: "#f0d8a0", beats: B("hips smug yaw=0.45", [0.3, "cheer happy wag"], [r(17, 16, 0.2), "hips smug nod"]) },
        R: { who: "diplomatUS", wall: "#23407e", flag: "usa", beats: B("idle weary yaw=0.45", [0.8, "spread sad"], [r(17, 16, 0.7), "facepalm weary pitch=0.4"]) },
        cams: [[0, "two"], [r(17, 16), "crane"]],
      } },
  ],
};
