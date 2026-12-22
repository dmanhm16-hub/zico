// The 1973 oil embargo, the long cut (3-5 minutes from this episode on). c[i] is the start of clause i of
// series/scripts/oil_embargo.txt; r(i, s) is clause i measured from the start of a shot that opens on clause s.
import { B } from "../beats";
import { PEOPLE } from "../cast";
import type { Episode } from "../Episode";
import { PLACE, SHAPE } from "../maps";
import { TIMING } from "../timing.gen";

const T = TIMING.oil_embargo, c = T.c;
const r = (i: number, s: number, d = 0) => +(c[i] - c[s] + d).toFixed(2);
const RED = "#c1272d", BLUE = "#1c2a55", INK = "#0c0c10";
// a stamp beside the face in the office close-up
const BESIDE = { p: [0.41, 1.45, 0.05] as [number, number, number], w: 0.6, yaw: 0.15 };

export const OIL_EMBARGO: Episode = {
  id: "oil_embargo",
  title: "The 1973 Oil Embargo",
  len: T.len,
  cast: PEOPLE,
  shots: [
    // ---------------------------------------------------------------- cold open
    // "In October 1973, Arab oil producers turned off the taps, and the price of oil went through the roof."
    { a: 0, type: "hall", slug: "ARCHIVE 01 // OCTOBER 1973",
      lts: [{ title: "October 1973", slug: "ARAB OIL PRODUCERS", at: 0.6, out: 4.6 }],
      p: {
        acts: [
          { who: "sheikh", beats: B("idle smug yaw=0.4", [1.0, "point angry talk wag"], [5.2, "hips smug"]) },
          { who: "faisal", beats: B("hips neutral", [1.6, "hold smug nod"]) },
          { who: "sheikh2", beats: B("idle smug yaw=-0.4", [2.2, "cheer smug wag"]) },
        ],
        wall: "#2a2418", flag: "saudi", emblem: "#b8962e",
        stamp: { text: "EMBARGO", at: 3.8 },
        cams: [[0, "truck"], [3.0, "low"], [c[1], "close"]],
      } },
    // "It emptied gas stations, shook governments, and changed who holds power in the world."
    { a: c[2], type: "crowd", slug: "ARCHIVE 02 // THE WEST",
      p: {
        pump: { x: 2.2, sign: "NO GAS" }, wall: "#2a2a30",
        people: [
          { who: "driver", x: -2.6, beats: B("idle weary pitch=0.3", [1.2, "spread shocked dur=0.5"]) },
          { who: "driver2", x: -1.5, z: 0.1, beats: B("hips angry", [0.6, "spread angry talk"]) },
          { who: "driver3", x: -0.4, beats: B("idle shocked", [1.6, "facepalm weary"]) },
          { who: "worker", x: 0.9, z: 0.1, flip: true, beats: B("idle sad yaw=0.4", [1.0, "spread sad dur=0.6"]) },
        ],
        cams: [[0, "pump"], [r(3, 2, -0.7), "push"]],
      } },
    // "How did a handful of oil producers shake the richest countries on earth?"
    { a: c[4], type: "stage", slug: "ARCHIVE 03 // THE QUESTION",
      p: { a: { who: "diplomatUS", beats: B("idle suspicious yaw=0.3", [0.5, "spread shocked dur=0.5"], [2.6, "hold suspicious head=-6"]) }, wall: "#2a1c1c", light: "#f0d8b0", glyph: { ch: "?", at: 0.4 }, cams: [[0, "wide"], [2.5, "close"]] } },

    // ---------------------------------------------------------------- cheap oil
    // "For decades, oil was cheap, and Western companies set the price."
    { a: c[5], type: "hall", slug: "ARCHIVE 04 // THE OIL COMPANIES",
      lts: [{ title: "Cheap oil", slug: "WESTERN COMPANIES SET THE PRICE", at: 0.3, out: 3.3 }],
      p: {
        acts: [
          { who: "diplomatUK", beats: B("hold smug yaw=0.3", [0.5, "cheer happy wag"]) },
          { who: "driver", beats: B("hips smug", [1.4, "point smug talk"]) },
          { who: "diplomatUS", beats: B("idle smug yaw=-0.3", [1.0, "hold happy nod"]) },
        ],
        wall: "#1f2a44", emblem: "#d9b24a",
        cams: [[0, "low"]],
      } },
    // "In 1960, five producers met in Baghdad to push back."
    { a: c[7], type: "map", p: {
      center: [46.5, 29.5], from: { h: 5.0, back: 5.2, side: -0.6, fov: 36, roll: -4 }, to: { h: 4.3, back: 4.5, side: 0.2, fov: 34, roll: -1 },
      fills: [{ pts: "iraq", color: RED, op: 0.4, at: 0.3 }, { pts: "iran", color: RED, op: 0.3, at: 0.6 }, { pts: "saudi", color: RED, op: 0.3, at: 0.9 }, { pts: "kuwait", color: RED, op: 0.6, at: 1.2 }],
      borders: [{ pts: "iraq", at: 0.1 }, { pts: "iran", at: 0.4 }, { pts: "saudi", at: 0.7 }],
      rings: [{ p: PLACE.baghdad, r: 0.35, at: 2.4 }],
      pins: [{ p: PLACE.baghdad, text: "Baghdad", at: 2.2 }],
      strips: [{ text: "1960", xy: [1500, 330], at: 0.5, size: 60, bg: "#f2c23a", fg: "#14100c" }],
      slug: "ARCHIVE 05 // BAGHDAD, 1960" } },
    // "Iran, Iraq, Kuwait, Saudi Arabia and Venezuela founded OPEC."
    { a: c[8], type: "hall", slug: "ARCHIVE 05 // BAGHDAD, 1960",
      lts: [{ title: "OPEC is founded", slug: "FIVE PRODUCERS \u2013 SEPTEMBER 1960", at: 0.3, out: 4.2 }],
      p: {
        acts: [
          { who: "officer", beats: B("hips neutral yaw=0.3", [0.4, "hold smug nod"]) },
          { who: "sheikh2", beats: B("idle neutral", [1.2, "point neutral talk"], [3.6, "cheer happy"]) },
          { who: "envoy", beats: B("idle neutral yaw=-0.3", [2.4, "hold smug nod"]) },
        ],
        wall: "#23402e", emblem: "#5ab0d8",
        stamp: { text: "OPEC", at: 3.5 },
        cams: [[0, "wide"], [2.4, "low"]],
      } },
    // "At first, few people in the West paid attention."
    { a: c[9], type: "stage", slug: "ARCHIVE 06 // THE WEST SHRUGS",
      p: {
        a: { who: "diplomatUK", beats: B("idle bored yaw=0.4", [0.6, "hips sleepy"], [2.0, "idle bored head=6"]) },
        b: { who: "diplomatUS", beats: B("hips bored yaw=0.4", [1.1, "spread bored"], [2.3, "hips sleepy"]) },
        wall: "#23304a", light: "#c8d8ff", cams: [[0, "wide"]],
      } },

    // ---------------------------------------------------------------- America gets hooked
    // "But the balance was shifting. American oil production peaked in 1970, while American demand kept climbing."
    { a: c[10], type: "chart", slug: "ARCHIVE 07 // THE PEAK",
      lts: [{ title: "1970", slug: "AMERICAN OIL PRODUCTION PEAKS", at: r(11, 10, 0.4), out: r(12, 10, 0.2) }],
      p: {
        a: { who: "nixon", beats: B("hips smug yaw=0.5", [r(11, 10, 0.3), "point smug yaw=0.7 talk"], [r(12, 10, 0.1), "spread shocked dur=0.6"]) },
        title: "US CRUDE OIL PRODUCTION", points: [[0, 0.46], [0.22, 0.58], [0.44, 0.6], [0.65, 0.66], [0.87, 0.85], [1, 0.81]], draw: [0.5, r(12, 10, -0.5)], labels: ["1950", "1973"], color: "#b3141a", barrels: true, wall: "#2a241c",
        cams: [[0, "wide"], [r(12, 10, -0.05), "low"]],
      } },
    // "Every year, the United States bought more foreign oil."
    { a: c[13], type: "map", p: {
      sheet: "world", grade: "charcoal", center: [19, 40], look: [20, 39], from: { h: 15, back: 15.8, side: 1.0, fov: 36, roll: 3 }, to: { h: 13.6, back: 14.2, side: -0.2, fov: 34, roll: 1 },
      routes: [{ a: PLACE.hormuz, b: [-13, 37], at: 0.2, dur: 1.6, lift: 0.12 }],
      pins: [{ p: PLACE.hormuz, text: "Gulf oil", at: 0.2 }, { p: [-13, 37], text: "To the United States", at: 1.6, color: INK }],
      strips: [{ text: "IMPORTS RISING", xy: [960, 300], at: 0.7, size: 52 }],
      slug: "ARCHIVE 08 // IMPORTS" } },
    // "The Arab producers had tried an embargo once before, in 1967."
    { a: c[14], type: "hall", slug: "ARCHIVE 09 // JUNE 1967",
      lts: [{ title: "The first embargo", slug: "JUNE 1967", at: 0.4, out: 4.8 }],
      p: {
        acts: [
          { who: "sheikh", beats: B("hips angry yaw=0.3", [0.5, "point angry talk wag"], [4.0, "idle sad"]) },
          { who: "officer", beats: B("idle angry", [1.2, "cheer angry"], [4.3, "facepalm weary pitch=0.4"]) },
          { who: "sheikh2", beats: B("hips neutral yaw=-0.3", [1.9, "hold angry nod"], [4.5, "idle sad"]) },
        ],
        wall: "#3a2418", emblem: "#c87a2e",
        stamp: { text: "FAILED", at: r(15, 14, -1.3) },
        cams: [[0, "truck"], [2.6, "low"]],
      } },
    // "It failed, because America still had oil to spare. This time, it did not."
    { a: c[15], type: "duo", slug: "ARCHIVE 10 // OIL TO SPARE",
      p: {
        L: { who: "oilman", wall: "#3a2e18", flag: "saudi", light: "#f0d8a0", beats: B("idle sad yaw=0.45", [0.6, "spread sad"], [r(16, 15, 0.1), "hips smug yaw=0.45"]) },
        R: { who: "diplomatUS", wall: "#23407e", flag: "usa", beats: B("cheer smug yaw=0.45", [1.0, "hold smug talk"], [r(16, 15, 0.3), "spread shocked dur=0.5"]) },
        cams: [[0, "two"], [r(16, 15), "closeR"]],
      } },

    // ---------------------------------------------------------------- war
    // "On October 6th, 1973, Egypt and Syria attacked Israel on Yom Kippur,"
    { a: c[17], type: "map", p: {
      center: [34.3, 31.4], from: { h: 2.7, back: 2.9, side: -0.5, fov: 36, roll: -4 }, to: { h: 2.35, back: 2.5, side: 0.15, fov: 34, roll: -1 },
      fills: [{ pts: "egypt", color: RED, op: 0.22 }, { pts: "syria", color: RED, op: 0.22, at: 0.2 }, { pts: "israel", color: BLUE, op: 0.45, at: 0.3 }, { pts: SHAPE.sinai, color: BLUE, op: 0.3, at: 0.5 }, { pts: SHAPE.golanHeights, color: BLUE, op: 0.5, at: 0.5 }],
      borders: [{ pts: SHAPE.canal, close: false, at: 0.6, dur: 0.8, color: "#6ec1ff", w: 4 }, { pts: SHAPE.golanHeights, at: 0.8, dur: 0.8 }],
      routes: [{ a: [31.9, 30.4], b: [32.75, 30.25], at: 2.4, dur: 1.0 }, { a: [31.9, 29.9], b: [32.85, 29.85], at: 2.6, dur: 1.0 }, { a: [36.25, 33.2], b: [35.85, 33.0], at: 3.0, dur: 1.0 }],
      flashes: [{ p: [32.6, 30.3], at: 3.2 }, { p: [35.85, 33.0], at: 3.9 }],
      strips: [{ text: "EGYPT", p: [31.2, 29.6], at: 0.4, size: 32 }, { text: "SYRIA", p: [37.0, 33.6], at: 0.6, size: 32 }, { text: "YOM KIPPUR", xy: [1420, 700], at: 4.6, size: 52, bg: RED }],
      tags: [{ text: "6 October 1973", xy: [1420, 780], at: 4.9 }],
      slug: "ARCHIVE 11 // TWO FRONTS" } },
    // "to win back the land lost in 1967."
    { a: c[18], type: "duo", slug: "ARCHIVE 12 // CAIRO -- DAMASCUS",
      lts: [{ title: "Sadat and Assad", slug: "TO WIN BACK THE LAND LOST IN 1967", at: 0.3, out: 3.2 }],
      p: {
        L: { who: "sadat", wall: "#3a2a1c", flag: "far", beats: B("hips angry yaw=0.45", [0.3, "point angry talk wag"]) },
        R: { who: "assad", wall: "#2a2a3a", flag: "far", beats: B("idle neutral yaw=0.45", [0.8, "cheer angry wag stomp"]) },
        cams: [[0, "two"], [1.9, "closeR"]],
      } },
    // "Egyptian troops crossed the Suez Canal, while Syrian tanks rolled into the Golan Heights."
    { a: c[19], type: "table", slug: "ARCHIVE 13 // THE FRONT",
      lts: [{ title: "Surprise attack", slug: "SUEZ CANAL AND GOLAN HEIGHTS", at: 0.3, out: 4.6 }],
      p: {
        L: { who: "soldier", at: [34.6, 31.6], beats: B("idle neutral yaw=0.5", [0.9, "spread shocked dur=0.5"], [r(20, 19, 0.8), "point shocked talk"]) },
        R: { who: "officer", at: [37.4, 33.4], beats: B("hips angry yaw=0.5", [0.5, "point angry talk wag"]) },
        slabs: [{ k: "israel", color: "#6f86c8" }, { k: "syria", color: "#ea5f5b" }, { k: "jordan", color: "#e8a060", h: 0.03 }],
        tanks: { from: [36.9, 33.4], to: [35.9, 32.9], t0: 1.4, t1: 4.6, n: 3 },
        cams: [[0, "high"], [r(20, 19), "two"]],
      } },
    // "Israel was caught off guard, and it was burning through weapons fast."
    { a: c[21], type: "office", slug: "ARCHIVE 14 // JERUSALEM",
      lts: [{ title: "Golda Meir", slug: "PRIME MINISTER OF ISRAEL", at: 0.3, out: 3.7 }],
      p: {
        a: { who: "meir", beats: B("idle shocked yaw=0.3", [0.8, "facepalm weary pitch=0.4"], [2.1, "point angry talk"]) },
        flag: "israel", wall: "#3a4456", phone: [[0.1, 1.2], [2.0, 3.0]],
        cams: [[0, "wide"], [1.9, "side"]],
      } },
    // "The Soviet Union was flying arms to Egypt and Syria."
    { a: c[22], type: "duo", slug: "ARCHIVE 15 // MOSCOW -- DAMASCUS",
      lts: [{ title: "Soviet airlift", slug: "ARMS FOR EGYPT AND SYRIA", at: 0.3, out: 3.3 }],
      p: {
        L: { who: "soviet", wall: "#8a2420", flag: "ussr", beats: B("hips smug yaw=0.45", [0.4, "hold smug talk wag=6"]) },
        R: { who: "assad", wall: "#2a2a3a", flag: "far", beats: B("idle weary yaw=0.45", [1.1, "cheer happy wag"]) },
        cams: [[0, "arc"]],
      } },
    // "So President Nixon ordered a massive American airlift to Israel."
    { a: c[23], type: "map", p: {
      sheet: "world", center: [4, 38], look: [5, 37], from: { h: 15, back: 15.8, side: -1.2, fov: 36, roll: -4 }, to: { h: 13.4, back: 14.0, side: 0.2, fov: 34, roll: -1 },
      routes: [{ a: [-40, 39], b: PLACE.lajes, at: 0.2, dur: 0.9, lift: 0.08 }, { a: PLACE.lajes, b: PLACE.telAviv, at: 1.1, dur: 1.8, lift: 0.12 }],
      pins: [{ p: PLACE.lajes, text: "Azores (US refuelling stop)", at: 0.9 }, { p: PLACE.telAviv, text: "Israel", at: 2.8, color: INK }],
      strips: [{ text: "US AIRLIFT", xy: [960, 300], at: 0.6, size: 52 }],
      tags: [{ text: "Operation Nickel Grass", xy: [960, 380], at: 0.9 }],
      slug: "ARCHIVE 16 // THE AIRLIFT" } },

    // ---------------------------------------------------------------- the warning
    // "In Riyadh, King Faisal of Saudi Arabia had been warning Washington for months:"
    { a: c[24], type: "office", slug: "ARCHIVE 17 // RIYADH",
      lts: [{ title: "King Faisal", slug: "SAUDI ARABIA", at: 0.4, out: 4.6 }],
      p: {
        a: { who: "faisal", beats: B("idle suspicious yaw=0.3", [0.8, "point neutral talk"], [3.2, "hold suspicious nod"]) },
        flag: "saudi", wall: "#3a3424",
        cams: [[0, "wide"], [2.8, "ots"]],
      } },
    // "keep backing Israel, and the oil may stop. Few in Washington believed him."
    { a: c[25], type: "duo", slug: "ARCHIVE 18 // THE WARNING",
      p: {
        L: { who: "faisal", wall: "#3a2e18", flag: "saudi", light: "#f0d8a0", beats: B("hips angry yaw=0.45", [0.2, "point angry talk wag"], [r(26, 25, 0.4), "hips suspicious"]) },
        R: { who: "diplomatUS", wall: "#23407e", flag: "usa", beats: B("idle bored yaw=0.45", [1.2, "hips smug"], [r(26, 25, 0.2), "spread smug talk"]) },
        cams: [[0, "closeL"], [r(26, 25), "closeR"]],
      } },

    // ---------------------------------------------------------------- the oil weapon
    // "On October 16th, the Gulf producers raised the price of oil by seventy percent."
    { a: c[27], type: "chart", slug: "ARCHIVE 19 // 16 OCTOBER 1973",
      lts: [{ title: "Up 70 percent", slug: "POSTED PRICE, 16 OCTOBER 1973", at: 0.3, out: 2.5 }],
      p: {
        a: { who: "sheikh2", beats: B("hips smug yaw=0.5", [0.6, "point smug yaw=0.7 talk"], [3.6, "cheer happy wag"]) },
        title: "OIL // DOLLARS PER BARREL", points: [[0, 0.23], [0.3, 0.23], [0.6, 0.23], [0.72, 0.39], [1, 0.39]], draw: [0.8, 4.2], labels: ["$3", "$5"], color: "#b3141a", barrels: true, wall: "#2a241c",
        cams: [[0, "wide"], [2.8, "board"]],
      } },
    // "The next day, Arab ministers agreed to cut production by five percent, and to keep cutting, month after month,"
    { a: c[28], type: "hall", slug: "ARCHIVE 20 // KUWAIT CITY",
      lts: [{ title: "17 October 1973", slug: "ARAB OIL MINISTERS, KUWAIT", at: 0.4, out: 5.4 }],
      p: {
        acts: [
          { who: "sheikh", beats: B("hips neutral yaw=0.3", [0.6, "point angry talk wag"], [r(29, 28, 0.3), "hold smug nod"]) },
          { who: "envoy", beats: B("idle suspicious", [1.6, "hold neutral nod"], [r(29, 28, 0.5), "point angry talk wag"]) },
          { who: "sheikh2", beats: B("idle neutral yaw=-0.3", [2.6, "cheer angry wag"]) },
        ],
        wall: "#2a2418", emblem: "#b8962e",
        stamp: { text: "CUT 5%", at: 3.0 },
        cams: [[0, "wide"], [2.2, "low"], [r(29, 28), "close"]],
      } },
    // "until Israel left the lands it took in 1967."
    { a: c[30], type: "map", p: {
      center: [34.4, 30.9], from: { h: 3.9, back: 4.1, side: -0.4, fov: 36, roll: -3 }, to: { h: 3.4, back: 3.6, side: 0.2, fov: 34, roll: -1 },
      fills: [{ pts: "israel", color: "#3f6fd0", op: 0.5 }, { pts: SHAPE.sinai, color: RED, op: 0.6, at: 0.5 }, { pts: SHAPE.gazaStrip, color: RED, op: 0.8, at: 0.8 }, { pts: SHAPE.westBank, color: RED, op: 0.7, at: 1.0 }, { pts: SHAPE.golanHeights, color: RED, op: 0.8, at: 1.3 }],
      borders: [{ pts: SHAPE.sinai, at: 0.4 }, { pts: SHAPE.westBank, at: 0.9 }, { pts: SHAPE.golanHeights, at: 1.2 }],
      strips: [{ text: "SINAI", p: [33.7, 29.7], at: 0.8, size: 32 }, { text: "WEST BANK", p: [36.3, 31.9], at: 1.2, size: 30 }, { text: "GOLAN", p: [36.6, 33.3], at: 1.5, size: 30 }],
      tags: [{ text: "Captured in 1967", xy: [1420, 800], at: 1.9 }],
      slug: "ARCHIVE 21 // THE DEMAND" } },
    // "Then, on October 19th, Nixon asked Congress for more than two billion dollars in aid for Israel."
    { a: c[31], type: "office", slug: "ARCHIVE 22 // WASHINGTON",
      lts: [{ title: "Richard Nixon", slug: "19 OCTOBER 1973", at: 0.4, out: 5.4 }],
      p: {
        a: { who: "nixon", beats: B("idle neutral yaw=0.3", [0.8, "point neutral talk"], [3.2, "spread smug talk"], [5.2, "hips smug"]) },
        flag: "usa", wall: "#2a3040", cash: [1.6, 5.0],
        stamp: { text: "$2.2 BILLION", at: 4.4, ...BESIDE },
        cams: [[0, "desk"], [3.6, "low"]],
      } },
    // "That was the breaking point. Within a day, Saudi Arabia cut off all oil to the United States."
    { a: c[32], type: "office", slug: "ARCHIVE 23 // RIYADH",
      lts: [{ title: "20 October 1973", slug: "SAUDI ARABIA STOPS THE OIL", at: r(33, 32, 0.3), out: 5.9 }],
      p: {
        a: { who: "faisal", beats: B("hips angry yaw=0.3", [0.3, "point angry stomp"], [r(33, 32, 0.4), "point angry talk wag"], [4.6, "hips smug"]) },
        flag: "saudi", wall: "#3a3424", phone: [[0.0, 0.9]],
        stamp: { text: "CUT OFF", at: 4.0, ...BESIDE },
        cams: [[0, "push"], [r(33, 32), "side"], [3.5, "low"]],
      } },
    // "The Netherlands was punished too, for its support of Israel."
    { a: c[34], type: "map", p: {
      sheet: "world", center: [19, 40], look: [20, 39], from: { h: 15, back: 15.8, side: 1.0, fov: 36, roll: 3 }, to: { h: 13.6, back: 14.2, side: -0.2, fov: 34, roll: 1 },
      routes: [{ a: PLACE.hormuz, b: [-13, 37], at: 0, dur: 0.6, lift: 0.12 }, { a: PLACE.hormuz, b: PLACE.rotterdam, at: 0.3, dur: 1.0, lift: 0.1 }],
      rings: [{ p: [-13, 37], r: 1.6, at: 0.6, color: "#e0262e" }, { p: PLACE.rotterdam, r: 1.2, at: 1.3, color: "#e0262e" }],
      pins: [{ p: PLACE.hormuz, text: "Gulf oil", at: 0.1 }, { p: [-13, 37], text: "To the United States", at: 0.6, color: INK }, { p: PLACE.rotterdam, text: "Netherlands", at: 1.3, color: INK }],
      strips: [{ text: "BANNED", xy: [960, 300], at: 1.9, size: 56, bg: RED }],
      slug: "ARCHIVE 24 // EMBARGO" } },

    // ---------------------------------------------------------------- panic
    // "Then came the panic. Companies and countries scrambled for every barrel they could find, and prices exploded."
    { a: c[35], type: "crowd", slug: "ARCHIVE 25 // PANIC BUYING",
      lts: [{ title: "Panic", slug: "A SCRAMBLE FOR EVERY BARREL", at: r(36, 35, 0.2), out: 5.0 }],
      p: {
        wall: "#3a2a2e", banner: "OIL FOR SALE", light: "#ff9a60",
        people: [
          { who: "diplomatUK", x: -2.7, beats: B("idle shocked", [0.3, "cheer shocked hop"], [2.4, "point angry talk wag"]) },
          { who: "driver", x: -1.6, z: 0.15, beats: B("spread shocked", [1.0, "cheer angry talk hop"], [3.6, "facepalm weary"]) },
          { who: "diplomatFR", x: -0.5, beats: B("idle shocked", [0.7, "point angry talk wag"], [3.0, "cheer shocked hop"]) },
          { who: "envoy", x: 0.6, z: 0.15, flip: true, beats: B("hips angry", [1.3, "cheer angry talk hop"]) },
          { who: "dutch", x: 1.7, flip: true, beats: B("spread shocked", [0.9, "point shocked talk"], [3.3, "cheer shocked hop"]) },
          { who: "oilman", x: 2.8, z: 0.1, flip: true, beats: B("hips smug yaw=0.4", [1.8, "hold happy nod"]) },
        ],
        cams: [[0, "push"], [r(36, 35, 1.6), "low"], [r(37, 35), "high"]],
      } },
    // "In December, the Gulf producers met in Tehran."
    { a: c[38], type: "map", p: {
      center: [50.5, 30.5], from: { h: 5.0, back: 5.2, side: 0.6, fov: 36, roll: 3 }, to: { h: 4.3, back: 4.5, side: -0.1, fov: 34, roll: 1 },
      fills: [{ pts: "iran", color: "#2e7a4a", op: 0.45, at: 0.2 }],
      borders: [{ pts: "iran", at: 0.1 }],
      rings: [{ p: PLACE.tehran, r: 0.35, at: 1.6 }],
      routes: [{ a: PLACE.riyadh, b: PLACE.tehran, at: 0.6, dur: 0.9 }, { a: PLACE.baghdad, b: PLACE.tehran, at: 0.8, dur: 0.8 }],
      pins: [{ p: PLACE.tehran, text: "Tehran", at: 1.4 }],
      tags: [{ text: "22-23 December 1973", xy: [1420, 800], at: 1.0 }],
      slug: "ARCHIVE 26 // TEHRAN" } },
    // "The Shah of Iran, an American ally outside the Arab embargo, pushed the price even higher."
    { a: c[39], type: "office", slug: "ARCHIVE 26 // TEHRAN",
      lts: [{ title: "The Shah of Iran", slug: "AN AMERICAN ALLY", at: 0.3, out: 4.4 }],
      p: {
        a: { who: "shah", beats: B("hips smug yaw=0.3", [0.8, "hold smug talk"], [r(40, 39, 0.1), "point smug talk wag"]) },
        flag: "iranShah", wall: "#3a4a3a",
        cams: [[0, "crane"], [2.0, "low"], [r(40, 39), "side"]],
      } },
    // "On January 1st, 1974, a barrel hit eleven dollars and sixty-five cents: almost four times the price before the war."
    { a: c[41], type: "chart", slug: "ARCHIVE 27 // THE PRICE OF A BARREL",
      lts: [{ title: "1 January 1974", slug: "$11.65 A BARREL", at: 0.4, out: 2.5 }],
      p: {
        a: { who: "diplomatUS", beats: B("hips neutral yaw=0.5", [0.6, "point suspicious yaw=0.7 head=4"], [3.6, "spread shocked dur=0.6"], [r(42, 41, 0.4), "facepalm weary pitch=0.5 dur=0.9"]) },
        title: "OIL // DOLLARS PER BARREL", points: [[0, 0.23], [0.3, 0.23], [0.42, 0.39], [0.8, 0.39], [0.9, 0.89], [1, 0.89]], draw: [0.6, 4.6], labels: ["$3", "$11.65"], color: "#b3141a", barrels: true, wall: "#2a241c",
        cams: [[0, "wide"], [2.8, "board"], [r(42, 41), "low"]],
      } },

    // ---------------------------------------------------------------- daily life
    // "In America, drivers sat for hours in lines that stretched around the block. Stations hung out signs: no gas."
    { a: c[43], type: "crowd", slug: "ARCHIVE 28 // AMERICA",
      lts: [{ title: "Gas lines", slug: "WINTER 1973 \u2013 74", at: 0.4, out: 4.3 }],
      p: {
        pump: { x: 2.2, sign: "NO GAS" }, wall: "#2a2a30",
        people: [
          { who: "driver", x: -2.6, beats: B("idle weary pitch=0.3", [1.8, "facepalm weary"], [4.0, "idle sleepy"]) },
          { who: "driver2", x: -1.5, z: 0.1, beats: B("hips bored", [1.1, "spread angry talk"], [3.4, "hips angry"]) },
          { who: "driver3", x: -0.4, beats: B("idle sleepy pitch=0.4", [2.6, "point angry talk wag"]) },
          { who: "worker", x: 1.0, z: 0.1, flip: true, beats: B("idle sad yaw=0.4", [r(44, 43, 0.2), "spread sad dur=0.6"]) },
        ],
        cams: [[0, "wide"], [2.4, "low"], [r(44, 43), "pump"]],
      } },
    // "Washington cut the speed limit to fifty-five miles an hour."
    { a: c[45], type: "stage", slug: "ARCHIVE 29 // JANUARY 1974",
      lts: [{ title: "Slow down", slug: "NATIONAL SPEED LIMIT, 1974", at: 0.4, out: 3.4 }],
      p: { a: { who: "nixon", beats: B("hips neutral yaw=0.4", [0.4, "point neutral talk"], [2.4, "spread weary"]) }, wall: "#23304a", light: "#dfe6ff", stamp: { text: "55 MPH", at: 1.7, p: [1.0, 1.35, 0.3], w: 1.1 }, cams: [[0, "wide"]] } },
    // "The Dutch banned driving on Sundays, and left their highways empty."
    { a: c[46], type: "office", slug: "ARCHIVE 30 // THE HAGUE",
      lts: [{ title: "Car-free Sundays", slug: "THE NETHERLANDS, FROM 4 NOVEMBER 1973", at: 0.4, out: 4.0 }],
      p: {
        a: { who: "dutch", beats: B("idle weary yaw=0.3", [0.4, "point neutral talk"], [2.4, "spread sad"]) },
        flag: "netherlands", wall: "#3a4456",
        stamp: { text: "NO DRIVING", at: 2.0, ...BESIDE },
        cams: [[0, "push"], [1.6, "low"]],
      } },
    // "Across the West, prices climbed, factories slowed, and jobs disappeared."
    { a: c[47], type: "crowd", slug: "ARCHIVE 31 // RECESSION",
      p: {
        wall: "#2e3038", banner: "FACTORY CLOSED", light: "#a8b8e0",
        people: [
          { who: "worker", x: -2.0, beats: B("idle sad pitch=0.3", [1.0, "facepalm weary"]) },
          { who: "driver3", x: -0.8, z: 0.1, beats: B("hips weary", [1.8, "spread sad talk"]) },
          { who: "driver2", x: 0.5, beats: B("idle sad", [0.6, "hold sad"], [2.8, "facepalm weary"]) },
          { who: "protester3", x: 1.8, z: 0.1, flip: true, beats: B("idle angry", [2.2, "cheer angry talk"]) },
        ],
        cams: [[0, "wide"], [2.2, "low"]],
      } },

    // ---------------------------------------------------------------- the way out
    // "Meanwhile, Henry Kissinger flew from capital to capital, trying to pull the armies apart."
    { a: c[48], type: "map", p: {
      center: [34.6, 31.2], grade: "charcoal", from: { h: 3.4, back: 3.6, side: 0.4, fov: 36, roll: 3 }, to: { h: 2.9, back: 3.1, side: -0.1, fov: 34, roll: 1 },
      routes: [{ a: PLACE.cairo, b: PLACE.jerusalem, at: 0.6, dur: 0.9, lift: 0.14 }, { a: PLACE.jerusalem, b: PLACE.damascus, at: 1.7, dur: 0.7, lift: 0.14 }, { a: PLACE.damascus, b: PLACE.cairo, at: 2.6, dur: 1.1, lift: 0.2 }],
      pins: [{ p: PLACE.cairo, text: "Cairo", at: 0.3 }, { p: PLACE.jerusalem, text: "Jerusalem", at: 1.4 }, { p: PLACE.damascus, text: "Damascus", at: 2.3 }],
      strips: [{ text: "SHUTTLE DIPLOMACY", xy: [1400, 740], at: 0.9, size: 46 }],
      slug: "ARCHIVE 32 // KISSINGER" } },
    // "In January, Egypt and Israel agreed to separate their forces."
    { a: c[50], type: "stage", slug: "ARCHIVE 33 // JANUARY 1974",
      lts: [{ title: "Henry Kissinger", slug: "US SECRETARY OF STATE", at: 0.3, out: 3.7 }],
      p: {
        a: { who: "kissinger", beats: B("hold neutral yaw=0.4", [0.4, "spread neutral talk"], [2.4, "hold smug nod"]) },
        b: { who: "sadat", beats: B("hips suspicious yaw=0.4", [1.4, "hold neutral nod"], [2.8, "idle smug"]) },
        wall: "#3a3424", cams: [[0, "wide"]],
      } },
    // "And in March 1974, the embargo on the United States was lifted."
    { a: c[51], type: "hall", slug: "ARCHIVE 34 // MARCH 1974",
      lts: [{ title: "March 1974", slug: "THE EMBARGO ENDS", at: 0.4, out: 4.8 }],
      p: {
        acts: [
          { who: "sheikh2", beats: B("idle smug yaw=0.4", [0.8, "hold smug nod"]) },
          { who: "faisal", beats: B("hips smug", [1.4, "point neutral talk"]) },
          { who: "sheikh", beats: B("idle smug yaw=-0.4", [2.2, "cheer happy wag"]) },
        ],
        wall: "#2a2418", flag: "saudi", emblem: "#b8962e",
        stamp: { text: "LIFTED", at: 4.3 },
        cams: [[0, "truck"], [2.8, "low"]],
      } },

    // ---------------------------------------------------------------- did it work?
    // "So, did the oil weapon work? Not the way they had planned."
    { a: c[52], type: "stage", slug: "ARCHIVE 35 // THE VERDICT",
      p: { a: { who: "faisal", beats: B("idle suspicious yaw=0.3", [0.5, "hold suspicious head=-6"], [r(53, 52, 0.1), "spread weary"]) }, wall: "#2a2418", light: "#f0d8b0", glyph: { ch: "?", at: 0.3 }, cams: [[0, "wide"], [r(53, 52), "close"]] } },
    // "Israel still held most of the land it took in 1967."
    { a: c[54], type: "map", p: {
      center: [34.4, 30.9], from: { h: 3.4, back: 3.6, side: 0.2, fov: 34, roll: 1 }, to: { h: 3.9, back: 4.1, side: -0.4, fov: 36, roll: 3 },
      fills: [{ pts: "israel", color: "#3f6fd0", op: 0.5 }, { pts: SHAPE.sinai, color: "#3f6fd0", op: 0.4, at: 0.2 }, { pts: SHAPE.gazaStrip, color: "#3f6fd0", op: 0.6, at: 0.4 }, { pts: SHAPE.westBank, color: "#3f6fd0", op: 0.5, at: 0.5 }, { pts: SHAPE.golanHeights, color: "#3f6fd0", op: 0.6, at: 0.6 }],
      borders: [{ pts: SHAPE.sinai, at: 0.2 }, { pts: SHAPE.westBank, at: 0.5 }, { pts: SHAPE.golanHeights, at: 0.7 }],
      strips: [{ text: "STILL HELD", xy: [1420, 700], at: 1.4, size: 52 }],
      tags: [{ text: "Spring 1974", xy: [1420, 780], at: 1.7 }],
      slug: "ARCHIVE 36 // THE LAND" } },
    // "But oil never went back to three dollars a barrel."
    { a: c[55], type: "stage", slug: "ARCHIVE 37 // THE PRICE",
      p: { a: { who: "diplomatUS", beats: B("idle weary yaw=0.3", [0.5, "spread sad talk"], [1.8, "facepalm weary pitch=0.4"]) }, wall: "#2a1c1c", light: "#f0d8b0", glyph: { ch: "$", at: 0.2 }, cams: [[0, "wide"]] } },

    // ---------------------------------------------------------------- the legacy
    // "Money poured into the Gulf, building cities and armies."
    { a: c[56], type: "office", slug: "ARCHIVE 38 // THE GULF",
      lts: [{ title: "Oil money", slug: "BUILDING CITIES AND ARMIES", at: 0.4, out: 3.0 }],
      p: {
        a: { who: "sheikh2", beats: B("hips happy yaw=0.3", [0.5, "cheer happy wag"], [2.0, "hold smug nod"]) },
        flag: "saudi", wall: "#4a3e24", cash: [0.2, 2.6],
        cams: [[0, "side"]],
      } },
    // "The West created the International Energy Agency, and began stockpiling oil for the next emergency."
    { a: c[57], type: "hall", slug: "ARCHIVE 39 // PARIS, NOVEMBER 1974",
      lts: [{ title: "The IEA", slug: "INTERNATIONAL ENERGY AGENCY", at: 0.4, out: 5.0 }],
      p: {
        acts: [
          { who: "diplomatUK", beats: B("idle neutral yaw=0.3", [1.0, "hold neutral nod"]) },
          { who: "kissinger", beats: B("hips neutral", [0.5, "point neutral talk"], [3.4, "spread neutral talk"]) },
          { who: "dutch", beats: B("idle weary yaw=-0.3", [1.8, "hold neutral nod"]) },
        ],
        wall: "#1f2f55", emblem: "#4f7fd0",
        stamp: { text: "STOCKPILE", at: r(58, 57, 0.7) },
        cams: [[0, "wide"], [r(58, 57), "low"]],
      } },
    // "Five months had changed the balance of the world."
    { a: c[59], type: "map", p: {
      sheet: "world", center: [19, 38], look: [22, 36], from: { h: 13.4, back: 14.0, side: -0.4, fov: 34, roll: -2 }, to: { h: 16, back: 16.8, side: 0.4, fov: 36, roll: 0 },
      rings: [{ p: [50.5, 26.5], r: 1.6, at: 0.3 }, { p: [50.5, 26.5], r: 2.4, at: 0.7 }],
      strips: [{ text: "OCTOBER 1973 \u2013 MARCH 1974", xy: [960, 320], at: 0.4, size: 46 }],
      slug: "ARCHIVE 40 // FIVE MONTHS" } },
    // "Oil was no longer just a fuel. It was power."
    { a: c[60], type: "duo", slug: "ARCHIVE 41 // THE LESSON",
      lts: [{ title: "Oil is power", slug: "THE LESSON OF 1973", at: r(61, 60, -0.2), out: 5.0 }],
      p: {
        L: { who: "sheikh2", wall: "#3a2e18", flag: "saudi", light: "#f0d8a0", beats: B("hold smug yaw=0.45", [r(61, 60), "cheer happy wag"]) },
        R: { who: "diplomatUS", wall: "#23407e", flag: "usa", beats: B("idle weary yaw=0.45", [0.8, "spread sad"], [r(61, 60, 0.5), "facepalm weary pitch=0.4"]) },
        cams: [[0, "two"], [r(61, 60, -0.1), "crane"]],
      } },
  ],
};
