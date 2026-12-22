// The 1953 coup in Iran. c[i] is the start of clause i of series/scripts/iran_coup.txt; r(i, s) is clause i measured
// from the start of a shot that opens on clause s.
import { B } from "../beats";
import { PEOPLE } from "../cast";
import type { Episode } from "../Episode";
import { PLACE, SHAPE } from "../maps";
import { TIMING } from "../timing.gen";

const T = TIMING.iran_coup, c = T.c;
const r = (i: number, s: number, d = 0) => +(c[i] - c[s] + d).toFixed(2);
const RED = "#c1272d", GREEN = "#2e7a4a", INK = "#0c0c10";
const IRAN = "#2f4a36", UK = "#23305a", US = "#23407e";
// a stamp beside the face in the office close-up
const BESIDE = { p: [0.41, 1.45, 0.05] as [number, number, number], w: 0.6, yaw: 0.15 };
const OILFIELD: [number, number] = [49.3, 31.95], ROME: [number, number] = [12.5, 41.9];

export const IRAN_COUP: Episode = {
  id: "iran_coup",
  title: "The 1953 Iran Coup",
  len: T.len,
  cast: PEOPLE,
  shots: [
    // ---------------------------------------------------------------- cold open
    // "In August 1953, the prime minister of Iran was overthrown, with help from the CIA and British intelligence."
    { a: 0, type: "office", slug: "ARCHIVE 01 // TEHRAN, AUGUST 1953",
      lts: [{ title: "August 1953", slug: "THE PRIME MINISTER OF IRAN", at: 0.6, out: 4.6 }],
      p: {
        a: { who: "mosaddegh", beats: B("idle suspicious yaw=0.3", [1.4, "point angry talk"], [3.6, "spread shocked dur=0.5"]) },
        flag: "iranShah", wall: "#3a4a3a", phone: [[0.6, 2.0]],
        stamp: { text: "OVERTHROWN", at: 4.2, ...BESIDE },
        cams: [[0, "push"], [3.4, "low"]],
      } },
    { a: c[1], type: "duo", slug: "ARCHIVE 02 // LANGLEY \u2013 LONDON",
      p: {
        L: { who: "kermit", wall: US, flag: "usa", beats: B("hold smug yaw=0.45", [0.6, "hold smug talk nod"]) },
        R: { who: "diplomatUK", wall: UK, flag: "uk", beats: B("hips smug yaw=0.45", [1.2, "hold smug nod"]) },
        cams: [[0, "arc"]],
      } },
    // "Washington kept its role quiet for decades. But many Iranians never forgot."
    { a: c[2], type: "stage", slug: "ARCHIVE 03 // CLASSIFIED",
      p: { a: { who: "diplomatUS", beats: B("hold smug yaw=0.3", [0.5, "hold suspicious"], [1.6, "hips smug"]) }, wall: "#1c2436", light: "#c8d8ff", stamp: { text: "SECRET", at: 1.0, p: [1.0, 1.35, 0.3], w: 1.1 }, cams: [[0, "wide"]] } },
    { a: c[3], type: "crowd", slug: "ARCHIVE 04 // TEHRAN",
      p: {
        wall: "#3a2e2a",
        people: [
          { who: "protester", x: -2.0, beats: B("hips angry", [0.5, "point angry talk"]) },
          { who: "protester2", x: -0.8, z: 0.1, beats: B("idle angry", [0.9, "cheer angry wag"]) },
          { who: "worker", x: 0.5, beats: B("hips suspicious", [1.2, "point angry talk wag"]) },
          { who: "protester3", x: 1.8, z: 0.1, flip: true, beats: B("idle angry", [0.7, "cheer angry"]) },
        ],
        cams: [[0, "low"]],
      } },
    // "What had he done to make such powerful enemies?"
    { a: c[4], type: "stage", slug: "ARCHIVE 05 // THE QUESTION",
      p: { a: { who: "mosaddegh", beats: B("idle weary yaw=0.3", [0.5, "spread sad"], [1.7, "hold suspicious"]) }, wall: "#24302a", light: "#f0d8b0", glyph: { ch: "?", at: 0.3 }, cams: [[0, "wide"]] } },

    // ---------------------------------------------------------------- oil
    // "It began with oil. In 1908, oil was struck in southwestern Iran, and a British company took control of it."
    { a: c[5], type: "map", p: {
      center: [50.5, 31.6], from: { h: 4.6, back: 4.8, side: 0.6, fov: 36, roll: 3 }, to: { h: 3.6, back: 3.8, side: -0.1, fov: 34, roll: 1 },
      fills: [{ pts: "iran", color: GREEN, op: 0.4, at: 0.2 }, { pts: SHAPE.khuzestan, color: "#f2b23a", op: 0.45, at: r(6, 5, 0.6) }],
      borders: [{ pts: "iran", at: 0.1 }],
      rings: [{ p: OILFIELD, r: 0.3, at: r(6, 5, 1.0) }],
      pins: [{ p: OILFIELD, text: "Oil struck", at: r(6, 5, 0.8) }],
      strips: [{ text: "1908", xy: [1500, 330], at: r(6, 5, 0.3), size: 60, bg: "#f2c23a", fg: "#14100c" }],
      slug: "ARCHIVE 06 // PERSIA, 1908" } },
    { a: c[7], type: "stage", slug: "ARCHIVE 06 // PERSIA, 1908",
      p: {
        a: { who: "diplomatUK", beats: B("hold smug yaw=0.4", [0.4, "cheer happy wag"]) },
        b: { who: "worker", beats: B("idle weary yaw=0.4", [0.9, "spread sad"]) },
        wall: "#3a2c1c", cams: [[0, "wide"]],
      } },
    // "At Abadan, it built one of the largest refineries in the world."
    { a: c[8], type: "map", p: {
      center: [48.6, 30.2], from: { h: 2.6, back: 2.8, side: -0.5, fov: 36, roll: -4 }, to: { h: 2.1, back: 2.3, side: 0.1, fov: 34, roll: -1 },
      borders: [{ pts: SHAPE.shatt, close: false, at: 0.2, color: "#6ec1ff", w: 4 }],
      routes: [{ a: OILFIELD, b: PLACE.abadan, at: 0.4, dur: 0.9, lift: 0.04 }],
      rings: [{ p: PLACE.abadan, r: 0.18, at: 1.2 }],
      flashes: [{ p: PLACE.abadan, at: 1.3 }],
      pins: [{ p: PLACE.abadan, text: "Abadan", at: 0.9 }],
      strips: [{ text: "GIANT REFINERY", xy: [1420, 720], at: 1.9, size: 48 }],
      slug: "ARCHIVE 07 // ABADAN" } },
    // "The British government owned more than half of the company, while Iran received only a small share of the profits."
    { a: c[9], type: "duo", slug: "ARCHIVE 08 // WHO GETS THE MONEY",
      lts: [{ title: "Anglo-Iranian Oil", slug: "51 PERCENT BRITISH GOVERNMENT", at: 0.3, out: r(10, 9, -0.1) }],
      p: {
        L: { who: "diplomatUK", wall: UK, flag: "uk", beats: B("hips smug yaw=0.45", [0.5, "cheer happy wag"], [r(10, 9, 0.6), "hold smug"]) },
        R: { who: "worker", wall: IRAN, flag: "iranShah", light: "#ffd0a0", beats: B("idle weary yaw=0.45", [r(10, 9, 0.2), "spread sad"], [r(10, 9, 1.7), "facepalm weary pitch=0.4"]) },
        cams: [[0, "two"], [r(10, 9), "closeR"]],
      } },

    // ---------------------------------------------------------------- Mosaddegh
    // "By 1950, Iranians wanted a better deal."
    { a: c[11], type: "crowd", slug: "ARCHIVE 09 // TEHRAN, 1950",
      p: {
        wall: "#4a3a2c", banner: "OUR OIL",
        people: [
          { who: "protester3", x: -2.3, beats: B("hips angry", [0.4, "cheer angry wag"]) },
          { who: "worker", x: -1.1, z: 0.1, beats: B("idle angry", [0.8, "point angry talk wag"]) },
          { who: "protester", x: 0.1, beats: B("hips angry", [0.6, "cheer angry talk hop"]) },
          { who: "driver", x: 1.2, z: 0.1, flip: true, beats: B("idle suspicious", [1.1, "point angry talk"]) },
          { who: "protester2", x: 2.3, flip: true, beats: B("idle angry", [0.9, "cheer angry"]) },
        ],
        cams: [[0, "wide"]],
      } },
    // "Across the Gulf, Saudi Arabia had just won half the profits ... The British company was slow to offer the same."
    { a: c[12], type: "duo", slug: "ARCHIVE 10 // FIFTY-FIFTY",
      lts: [{ title: "Fifty-fifty", slug: "SAUDI ARABIA AND ARAMCO, DECEMBER 1950", at: 0.4, out: 4.8 }],
      p: {
        L: { who: "sheikh2", wall: "#3a2e18", flag: "saudi", light: "#f0d8a0", beats: B("hips smug yaw=0.45", [1.2, "cheer happy wag"], [3.6, "hold smug nod"]) },
        R: { who: "driver", wall: US, flag: "usa", beats: B("idle neutral yaw=0.45", [2.2, "hold smug nod"], [3.9, "spread happy talk"]) },
        cams: [[0, "arc"], [3.2, "two"]],
      } },
    { a: c[13], type: "stage", slug: "ARCHIVE 11 // LONDON SAYS WAIT",
      p: { a: { who: "diplomatUK", beats: B("idle bored yaw=0.3", [0.6, "hips sleepy"], [1.5, "spread bored talk"]) }, wall: "#1f2a44", light: "#c8d8ff", cams: [[0, "close"]] } },
    // "One man turned that anger into a movement: Mohammad Mosaddegh."
    { a: c[14], type: "stage", slug: "ARCHIVE 12 // THE NATIONALIST",
      lts: [{ title: "Mohammad Mosaddegh", slug: "NATIONAL FRONT", at: 1.9, out: 4.0 }],
      p: { a: { who: "mosaddegh", beats: B("hips neutral yaw=0.3", [0.8, "point angry talk wag"], [2.6, "cheer angry wag"]) }, wall: "#24402c", cams: [[0, "wide"], [1.8, "close"]] } },
    // "He was a lawyer, an aristocrat, and a fierce nationalist, who often worked from his bed, and wept during his speeches."
    { a: c[15], type: "office", slug: "ARCHIVE 12 // THE NATIONALIST",
      p: {
        a: { who: "mosaddegh", beats: B("hold neutral yaw=0.3", [0.6, "point neutral talk"], [r(16, 15, 0.1), "idle sleepy pitch=0.3"], [r(16, 15, 1.7), "spread crying talk"]) },
        flag: "iranShah", wall: "#3a4a3a",
        cams: [[0, "wide"], [r(16, 15), "side"], [r(16, 15, 1.6), "low"]],
      } },
    // "In 1951, parliament voted to nationalize the oil, and Mosaddegh became prime minister."
    { a: c[17], type: "hall", slug: "ARCHIVE 13 // PARLIAMENT, 1951",
      lts: [{ title: "Spring 1951", slug: "IRAN TAKES ITS OIL", at: 0.4, out: 5.4 }],
      p: {
        acts: [
          { who: "driver", beats: B("idle neutral yaw=0.3", [1.4, "cheer happy wag"]) },
          { who: "mosaddegh", beats: B("hips neutral", [0.6, "point neutral talk"], [r(18, 17, 0.2), "cheer happy"]) },
          { who: "cleric", beats: B("idle neutral yaw=-0.3", [1.9, "hold smug nod"]) },
        ],
        wall: "#23402e", flag: "iranShah", emblem: "#d9b24a",
        stamp: { text: "NATIONALISED", at: 2.8 },
        cams: [[0, "wide"], [2.2, "low"], [r(18, 17), "close"]],
      } },

    // ---------------------------------------------------------------- Britain strikes back
    // "Britain was furious."
    { a: c[19], type: "office", slug: "ARCHIVE 14 // LONDON",
      p: { a: { who: "eden", beats: B("hips angry yaw=0.3", [0.2, "point angry talk stomp"]) }, flag: "uk", wall: "#3a3a4a", phone: [[0, 1.4]], cams: [[0, "low"]] } },
    // "It pulled out its technicians, sent warships to the Gulf, and led a worldwide boycott of Iranian oil."
    { a: c[20], type: "map", p: {
      center: [51.5, 28.6], grade: "charcoal", from: { h: 4.2, back: 4.4, side: 0.5, fov: 36, roll: 3 }, to: { h: 3.6, back: 3.8, side: -0.1, fov: 34, roll: 1 },
      fills: [{ pts: "iran", color: GREEN, op: 0.35, at: 0.1 }],
      routes: [{ a: [58.6, 24.9], b: PLACE.hormuz, at: 0.6, dur: 0.8, lift: 0.04 }, { a: PLACE.hormuz, b: [50.2, 28.6], at: 1.4, dur: 1.2, lift: 0.04 }],
      rings: [{ p: PLACE.abadan, r: 0.35, at: r(21, 20, 0.5), color: "#e0262e" }],
      pins: [{ p: PLACE.abadan, text: "Abadan", at: 0.4 }, { p: PLACE.hormuz, text: "Royal Navy", at: 1.2, color: INK }],
      strips: [{ text: "OIL BOYCOTT", xy: [560, 740], at: r(21, 20, 0.9), size: 52, bg: RED }],
      slug: "ARCHIVE 15 // THE BLOCKADE" } },
    // "Abadan fell silent, and Iran's income collapsed."
    { a: c[22], type: "chart", slug: "ARCHIVE 16 // IRAN'S OIL OUTPUT",
      p: {
        a: { who: "worker", beats: B("idle shocked yaw=0.5", [0.6, "spread shocked dur=0.5"], [2.0, "facepalm weary pitch=0.4"]) },
        title: "OIL OUTPUT // IRAN", points: [[0, 0.74], [0.5, 0.41], [1, 0.08]], draw: [0.3, 2.3], labels: ["1950", "1952"], color: "#b3141a", barrels: true, wall: "#2a241c",
        cams: [[0, "wide"]],
      } },
    // "London considered an invasion, but Washington said no."
    { a: c[23], type: "duo", slug: "ARCHIVE 17 // LONDON \u2013 WASHINGTON",
      p: {
        L: { who: "eden", wall: UK, flag: "uk", beats: B("hips angry yaw=0.45", [0.3, "point angry talk wag"], [2.4, "idle weary"]) },
        R: { who: "diplomatUS", wall: US, flag: "usa", beats: B("idle suspicious yaw=0.45", [1.7, "point neutral talk"], [2.6, "hips neutral"]) },
        stamp: { text: "NO", at: 2.3, w: 0.8 },
        cams: [[0, "two"]],
      } },
    // "When Mosaddegh learned that Britain was plotting against him, he closed its embassy."
    { a: c[24], type: "office", slug: "ARCHIVE 18 // TEHRAN, OCTOBER 1952",
      lts: [{ title: "October 1952", slug: "IRAN BREAKS WITH BRITAIN", at: 0.4, out: 4.2 }],
      p: {
        a: { who: "mosaddegh", beats: B("hold suspicious yaw=0.3", [1.2, "spread shocked dur=0.5"], [2.8, "point angry talk stomp"]) },
        flag: "iranShah", wall: "#3a4a3a",
        stamp: { text: "CLOSED", at: 3.7, ...BESIDE },
        cams: [[0, "desk"], [2.6, "low"]],
      } },
    // "So London turned to the Americans."
    { a: c[25], type: "map", p: {
      sheet: "world", center: [-38, 45], look: [-38, 44], from: { h: 18, back: 18.9, side: 1.0, fov: 36, roll: 3 }, to: { h: 17, back: 17.8, side: 0, fov: 35, roll: 1 },
      routes: [{ a: PLACE.london, b: PLACE.washington, at: 0.2, dur: 1.2, lift: 0.14 }],
      pins: [{ p: PLACE.london, text: "London", at: 0.1 }, { p: PLACE.washington, text: "Washington", at: 1.2 }],
      slug: "ARCHIVE 19 // ACROSS THE ATLANTIC" } },

    // ---------------------------------------------------------------- Ajax
    // "In January 1953, a new president took office: Dwight Eisenhower."
    { a: c[26], type: "office", slug: "ARCHIVE 20 // WASHINGTON, 1953",
      lts: [{ title: "Dwight Eisenhower", slug: "PRESIDENT FROM JANUARY 1953", at: 2.6, out: 5.3 }],
      p: {
        a: { who: "eisenhower", beats: B("hips smug yaw=0.3", [0.8, "cheer happy wag"], [3.0, "hold neutral nod"]) },
        flag: "usa", wall: "#2a3040",
        cams: [[0, "wide"], [2.4, "push"]],
      } },
    // "This time, the British did not talk about oil. They talked about communism."
    { a: c[27], type: "duo", slug: "ARCHIVE 21 // THE PITCH",
      p: {
        L: { who: "diplomatUK", wall: UK, flag: "uk", beats: B("hold neutral yaw=0.45", [0.5, "hold smug talk"], [2.6, "point shocked talk wag"]) },
        R: { who: "eisenhower", wall: US, flag: "usa", beats: B("idle suspicious yaw=0.45", [1.4, "hold neutral"], [3.1, "spread shocked dur=0.5"]) },
        cams: [[0, "two"], [2.2, "closeL"], [3.4, "closeR"]],
      } },
    // "A broken Iran, they warned, could fall to the Soviet Union."
    { a: c[28], type: "map", p: {
      center: [52, 36.5], from: { h: 5.4, back: 5.6, side: -0.5, fov: 36, roll: -3 }, to: { h: 4.8, back: 5.0, side: 0.2, fov: 34, roll: -1 },
      fills: [{ pts: "iran", color: GREEN, op: 0.5, at: 0.1 }, { pts: "iran", color: RED, op: 0.5, at: 2.2, dur: 1.2 }],
      borders: [{ pts: "iran", at: 0.1 }],
      routes: [{ a: [47.5, 42.5], b: [47.8, 37.6], at: 1.2, dur: 0.9 }, { a: [58.5, 42.5], b: [58.0, 37.0], at: 1.4, dur: 0.9 }],
      strips: [{ text: "SOVIET UNION", xy: [960, 300], at: 0.7, size: 46, bg: RED }, { text: "IRAN", p: [54.5, 32.5], at: 0.3, size: 40 }],
      slug: "ARCHIVE 22 // THE FEAR" } },
    // "Eisenhower's team agreed. The operation was given a code name: Ajax."
    { a: c[29], type: "hall", slug: "ARCHIVE 23 // JUNE 1953",
      lts: [{ title: "Operation Ajax", slug: "APPROVED JUNE 1953", at: r(30, 29, 0.5), out: 4.6 }],
      p: {
        acts: [
          { who: "envoy", beats: B("idle neutral yaw=0.3", [0.4, "hold smug nod"]) },
          { who: "eisenhower", beats: B("hips neutral", [0.7, "hold neutral nod"], [2.0, "point neutral talk"]) },
          { who: "diplomatUS", beats: B("idle suspicious yaw=-0.3", [1.0, "hold smug nod"]) },
        ],
        wall: "#1f2f55", flag: "usa", emblem: "#4f7fd0",
        stamp: { text: "AJAX", at: 3.5 },
        cams: [[0, "wide"], [r(30, 29), "low"]],
      } },
    // "In charge on the ground was Kermit Roosevelt, grandson of President Theodore Roosevelt."
    { a: c[31], type: "stage", slug: "ARCHIVE 24 // THE AGENT",
      lts: [{ title: "Kermit Roosevelt", slug: "CIA", at: 0.8, out: 4.4 }],
      p: { a: { who: "kermit", beats: B("hips smug yaw=0.3", [1.0, "hold smug nod"], [2.9, "spread smug talk"]) }, wall: "#1c2436", light: "#ffe0b0", cams: [[0, "wide"], [r(32, 31), "close"]] } },
    // "In Tehran, secret money flowed to newspapers, politicians and street gangs."
    { a: c[33], type: "office", slug: "ARCHIVE 25 // TEHRAN, SUMMER 1953",
      lts: [{ title: "Secret money", slug: "PRESS, POLITICIANS, STREET GANGS", at: 0.5, out: 4.2 }],
      p: {
        a: { who: "kermit", beats: B("hold smug yaw=0.3", [0.8, "point smug talk"], [3.0, "hold smug nod"]) },
        visitors: [{ who: "protester3", side: "R", enter: 1.4, beats: B("idle suspicious yaw=0.4", [2.6, "hold happy nod"]) }],
        flag: "iranShah", wall: "#3a342c", cash: [0.3, 3.2],
        cams: [[0, "push"], [1.8, "room"]],
      } },
    // "But the plan needed the Shah, and the young king was afraid."
    { a: c[34], type: "stage", slug: "ARCHIVE 26 // THE PALACE",
      lts: [{ title: "The Shah", slug: "MOHAMMAD REZA PAHLAVI, AGED 33", at: 0.4, out: 3.0 }],
      p: { a: { who: "shahYoung", beats: B("idle weary yaw=0.3", [0.8, "spread sad"], [2.0, "facepalm shocked pitch=0.3"]) }, wall: "#24402c", light: "#dfe6ff", cams: [[0, "wide"], [1.8, "close"]] } },
    // "After weeks of pressure, he signed a decree dismissing Mosaddegh."
    { a: c[35], type: "office", slug: "ARCHIVE 26 // THE PALACE",
      p: {
        a: { who: "shahYoung", beats: B("idle weary yaw=0.3", [1.6, "hold sad"], [2.6, "facepalm weary pitch=0.3"]) },
        visitors: [{ who: "kermit", side: "L", beats: B("hips smug yaw=0.4", [0.5, "point smug talk"], [2.4, "hold smug nod"]) }],
        flag: "iranShah", wall: "#3a4a3a",
        stamp: { text: "SIGNED", at: 2.4, ...BESIDE },
        cams: [[0, "wide"], [2.0, "low"]],
      } },
    // "On the night of August 15th, soldiers went to deliver it."
    { a: c[36], type: "map", p: {
      center: [51.4, 35.2], from: { h: 3.4, back: 3.6, side: -0.4, fov: 36, roll: -4 }, to: { h: 2.6, back: 2.8, side: 0.1, fov: 34, roll: -1 }, wash: "#3a2a4a",
      rings: [{ p: PLACE.tehran, r: 0.3, at: 0.6 }],
      pins: [{ p: PLACE.tehran, text: "Tehran", at: 0.4 }],
      strips: [{ text: "15 AUGUST 1953", xy: [1420, 700], at: 0.8, size: 50, bg: "#f2c23a", fg: "#14100c" }],
      tags: [{ text: "Around midnight", xy: [1420, 780], at: 1.2 }],
      slug: "ARCHIVE 27 // THE FIRST ATTEMPT" } },
    // "But Mosaddegh had been warned, and the officer was arrested instead."
    { a: c[37], type: "office", slug: "ARCHIVE 27 // THE FIRST ATTEMPT",
      p: {
        a: { who: "mosaddegh", beats: B("hips suspicious yaw=0.3", [0.6, "hips smug"], [1.9, "point angry talk wag"]) },
        visitors: [{ who: "officer2", side: "R", enter: 0.2, beats: B("hold neutral yaw=0.4", [2.0, "cheer shocked dur=0.4"]) }],
        flag: "iranShah", wall: "#3a4a3a",
        stamp: { text: "ARRESTED", at: 2.6, p: [1.05, 0.62, 1.0], w: 0.8, yaw: 0 },
        cams: [[0, "room"]],
      } },
    // "The Shah fled, first to Baghdad, and then to Rome."
    { a: c[38], type: "map", p: {
      sheet: "world", center: [32, 38.5], look: [32, 37.5], from: { h: 10.5, back: 11.0, side: 0.6, fov: 36, roll: 3 }, to: { h: 9.6, back: 10.1, side: -0.1, fov: 34, roll: 1 },
      routes: [{ a: PLACE.tehran, b: PLACE.baghdad, at: 0.4, dur: 0.6, lift: 0.1 }, { a: PLACE.baghdad, b: ROME, at: 1.3, dur: 1.1, lift: 0.14 }],
      pins: [{ p: PLACE.tehran, text: "Tehran", at: 0.2 }, { p: PLACE.baghdad, text: "Baghdad", at: 0.9, color: INK }, { p: ROME, text: "Rome", at: 2.2, color: INK }],
      strips: [{ text: "THE SHAH FLEES", xy: [960, 300], at: 0.5, size: 50 }],
      slug: "ARCHIVE 28 // 16 AUGUST 1953" } },
    // "The coup had failed. Roosevelt was told to come home. He stayed."
    { a: c[39], type: "stage", slug: "ARCHIVE 29 // GO HOME",
      p: { a: { who: "kermit", beats: B("facepalm weary yaw=0.3 pitch=0.3", [1.6, "hold suspicious"], [r(40, 39, -0.1), "hips smug"]) }, wall: "#1c2436", light: "#ffe0b0", stamp: { text: "FAILED", at: 0.8, out: r(40, 39, -0.15), p: [1.0, 1.35, 0.3], w: 1.1 }, cams: [[0, "wide"], [r(40, 39, -0.15), "close"]] } },

    // ---------------------------------------------------------------- 19 August
    // "On August 19th, crowds filled the streets of Tehran. Some had been paid. Others feared chaos, or truly supported the king."
    { a: c[41], type: "crowd", slug: "ARCHIVE 30 // 19 AUGUST 1953",
      lts: [{ title: "19 August 1953", slug: "THE STREETS OF TEHRAN", at: 0.4, out: 3.4 }],
      p: {
        wall: "#4a3a2c", banner: "LONG LIVE THE SHAH", light: "#ffb070",
        people: [
          { who: "protester3", x: -2.7, beats: B("cheer angry", [1.4, "cheer angry talk hop"], [r(42, 41, 0.3), "hold smug nod"]) },
          { who: "worker", x: -1.6, z: 0.15, beats: B("hips angry", [0.5, "cheer angry talk wag"]) },
          { who: "driver", x: -0.5, beats: B("idle shocked", [0.8, "point angry talk"], [r(42, 41, 1.6), "spread shocked"]) },
          { who: "protester", x: 0.6, z: 0.15, flip: true, beats: B("cheer angry", [1.1, "point angry talk wag"]) },
          { who: "cleric", x: 1.7, flip: true, beats: B("hips neutral", [1.7, "cheer happy wag"]) },
          { who: "driver3", x: 2.8, z: 0.1, flip: true, beats: B("idle weary", [2.2, "cheer neutral"]) },
        ],
        cams: [[0, "high"], [r(42, 41), "low"], [r(42, 41, 1.7), "push"]],
      } },
    // "Army units joined them, and tanks rolled toward Mosaddegh's house."
    { a: c[43], type: "table", slug: "ARCHIVE 31 // THE ARMY MOVES",
      p: {
        L: { who: "officer", at: [50.2, 33.4], beats: B("hips angry yaw=0.6", [0.5, "point angry talk wag"]) },
        slabs: [{ k: "iran", color: "#5f9a6a" }, { k: "iraq", color: "#c8a878", h: 0.03 }],
        tanks: { from: [55.4, 31.2], to: [52.2, 32.4], t0: 0.2, t1: 3.8, n: 3 },
        cams: [[0, "heroL"], [1.5, "high"]],
      } },
    // "After hours of fighting, it fell. As many as three hundred people were killed."
    { a: c[44], type: "office", slug: "ARCHIVE 32 // THE HOUSE FALLS",
      p: {
        a: { who: "mosaddegh", beats: B("spread shocked yaw=0.3", [0.7, "idle weary pitch=0.3"], [r(45, 44, 0.2), "facepalm crying pitch=0.4"]) },
        flag: "iranShah", wall: "#2c3230", phone: [[0, 1.2]],
        cams: [[0, "down"], [r(45, 44), "low"]],
      } },
    // "Mosaddegh escaped, and surrendered the next day."
    { a: c[46], type: "stage", slug: "ARCHIVE 33 // 20 AUGUST 1953",
      p: {
        a: { who: "mosaddegh", beats: B("cheer weary yaw=0.4", [1.0, "cheer sad"], [1.8, "idle sad"]) },
        b: { who: "officer", beats: B("hips angry yaw=0.4", [0.7, "point angry talk"]) },
        wall: "#2a2a30", light: "#dfe6ff", cams: [[0, "wide"]],
      } },
    // "And the Shah flew home in triumph."
    { a: c[47], type: "crowd", slug: "ARCHIVE 34 // THE RETURN",
      p: {
        wall: "#2f4a36", banner: "WELCOME HOME",
        people: [
          { who: "officer", x: -1.9, beats: B("hips smug", [0.3, "cheer happy wag"]) },
          { who: "shahYoung", x: -0.3, z: 0.2, h: 2.05, beats: B("cheer happy", [0.7, "cheer happy wag"]) },
          { who: "officer2", x: 1.4, flip: true, beats: B("idle happy", [0.5, "cheer happy hop"]) },
        ],
        cams: [[0, "push"]],
      } },

    // ---------------------------------------------------------------- aftermath
    // "Mosaddegh was sentenced to three years in prison, then kept under house arrest until his death in 1967."
    { a: c[48], type: "stage", slug: "ARCHIVE 35 // THE TRIAL",
      lts: [{ title: "The trial", slug: "SENTENCED 21 DECEMBER 1953", at: 0.3, out: 2.4 }, { title: "House arrest", slug: "UNTIL HIS DEATH IN 1967", at: r(49, 48, 0.3), out: 6.6 }],
      p: { a: { who: "mosaddegh", beats: B("hips angry yaw=0.3", [0.5, "point angry talk"], [r(49, 48, 0.2), "idle weary pitch=0.3"], [4.8, "idle sad pitch=0.4"]) }, wall: "#2a2a30", light: "#dfe6ff", stamp: { text: "GUILTY", at: 1.3, out: r(49, 48), p: [1.0, 1.35, 0.3], w: 1.1 }, cams: [[0, "wide"], [r(49, 48), "close"]] } },
    // "In 1954, a new oil deal was signed. The British lost their monopoly, and American companies took forty percent."
    { a: c[50], type: "hall", slug: "ARCHIVE 36 // THE CONSORTIUM, 1954",
      lts: [{ title: "The new deal", slug: "40% US // 40% BRITISH // 20% OTHERS", at: 0.5, out: 6.4 }],
      p: {
        acts: [
          { who: "diplomatUK", beats: B("idle neutral yaw=0.3", [1.2, "hold neutral nod"], [r(51, 50, 0.4), "facepalm weary pitch=0.3"]) },
          { who: "shahYoung", beats: B("hips smug", [0.8, "point neutral talk"], [r(51, 50, 0.9), "hold smug nod"]) },
          { who: "diplomatUS", beats: B("idle neutral yaw=-0.3", [1.6, "hold smug nod"], [r(51, 50, 1.9), "cheer happy wag"]) },
        ],
        wall: "#2a3a2e", emblem: "#d9b24a",
        stamp: { text: "40% US", at: r(51, 50, 2.6) },
        cams: [[0, "truck"], [r(51, 50), "low"]],
      } },
    // "The Shah ruled for another twenty-five years, with American weapons, and a feared secret police."
    { a: c[52], type: "office", slug: "ARCHIVE 37 // THE SHAH'S IRAN",
      lts: [{ title: "The Shah's Iran", slug: "1953 \u2013 1979", at: 0.3, out: 2.2 }, { title: "SAVAK", slug: "SECRET POLICE, FOUNDED 1957", at: 3.7, out: 5.4 }],
      p: {
        a: { who: "shah", beats: B("hips smug yaw=0.3", [0.7, "hold smug talk"], [r(53, 52, 0.2), "point smug talk"]) },
        visitors: [{ who: "officer", side: "R", enter: r(53, 52, 0.7), beats: B("hips suspicious yaw=0.4", [r(53, 52, 1.7), "point angry"]) }],
        flag: "iranShah", wall: "#3a4a3a",
        cams: [[0, "push"], [r(53, 52), "room"]],
      } },

    // ---------------------------------------------------------------- the shadow
    // "Historians still argue over how much was the CIA, and how much was Iran itself."
    { a: c[54], type: "duo", slug: "ARCHIVE 38 // THE ARGUMENT",
      p: {
        L: { who: "envoy", wall: US, flag: "usa", beats: B("hold neutral yaw=0.45", [0.8, "point neutral talk"], [3.2, "hold suspicious"]) },
        R: { who: "driver", wall: IRAN, flag: "iranShah", light: "#ffd0a0", beats: B("idle suspicious yaw=0.45", [2.0, "hold neutral nod"], [3.4, "point angry talk wag"]) },
        cams: [[0, "arc"], [3.0, "closeR"]],
      } },
    // "But in 1979, when students stormed the American embassy in Tehran, many said they were stopping another 1953."
    { a: c[55], type: "crowd", slug: "ARCHIVE 39 // TEHRAN, 1979",
      lts: [{ title: "4 November 1979", slug: "THE US EMBASSY IS STORMED", at: 0.6, out: 4.8 }],
      p: {
        wall: "#3a2a2e", banner: "1979", fire: true, light: "#ff9a60",
        people: [
          { who: "protester", x: -2.6, beats: B("cheer angry", [1.0, "cheer angry talk hop"], [5.6, "point angry talk wag"]) },
          { who: "protester2", x: -1.4, z: 0.15, beats: B("hips angry", [0.6, "cheer angry talk wag"]) },
          { who: "protester3", x: -0.2, beats: B("cheer angry", [1.6, "cheer angry talk hop"], [r(56, 55, 0.6), "point angry talk wag"]) },
          { who: "worker", x: 1.0, z: 0.15, flip: true, beats: B("idle angry", [0.9, "cheer angry wag"]) },
          { who: "cleric", x: 2.2, flip: true, beats: B("hips angry", [2.0, "point angry talk wag"]) },
        ],
        cams: [[0, "wide"], [2.6, "low"], [r(56, 55), "push"]],
      } },
    // "It took sixty years for the CIA to publicly admit its role."
    { a: c[57], type: "office", slug: "ARCHIVE 40 // DECLASSIFIED, 2013",
      lts: [{ title: "August 2013", slug: "THE CIA'S OWN HISTORY IS RELEASED", at: 0.3, out: 3.6 }],
      p: {
        a: { who: "envoy", beats: B("hold weary yaw=0.3", [0.7, "hold neutral talk"], [2.4, "spread weary"]) },
        flag: "usa", wall: "#2a3040", bills: [0.2, 2.2],
        stamp: { text: "ADMITTED", at: 2.4, ...BESIDE },
        cams: [[0, "push"], [2.0, "low"]],
      } },
    // "A few days in August had cast a very long shadow."
    { a: c[58], type: "stage", slug: "ARCHIVE 41 // THE LONG SHADOW",
      lts: [{ title: "August 1953", slug: "A FEW DAYS, A LONG SHADOW", at: 0.4, out: 4.0 }],
      p: { a: { who: "mosaddegh", beats: B("hips weary yaw=0.3", [1.0, "hold sad"], [2.4, "hips neutral"]) }, wall: "#24302a", light: "#f0d8b0", cams: [[0, "wide"]] } },
  ],
};
