// The king, the president and the warship (USS Quincy, 14 February 1945). 9:16.
import { B } from "../beats";
import { PEOPLE } from "../cast";
import type { Episode } from "../Episode";
import { TIMING } from "../timing.gen";

const T = TIMING.quincy, c = T.c;
const r = (i: number, s: number, d = 0) => +(c[i] - c[s] + d).toFixed(2);
type LL = [number, number];
const JEDDAH: LL = [39.17, 21.49], LAKE: LL = [32.4, 30.33];

export const QUINCY: Episode = {
  id: "quincy",
  title: "The king, the president and the warship",
  tall: true,
  len: T.len,
  cast: PEOPLE,
  shots: [
    // "In February 1945, a king slept in a tent, on the deck of an American warship."
    { a: 0, type: "outdoor", slug: "ARCHIVE 01 // THE RED SEA",
      lts: [{ title: "February 1945", slug: "ABOARD A US DESTROYER", at: 0.8, out: r(2, 0, 0.1) }],
      p: { set: "deck", night: true, tent: true, flag: "usa",
        people: [{ who: "ibnSaud", x: 0, z: 0.2, beats: B("idle sleepy", [2.0, "idle bored yaw=0.2"], [c[1], "hips smug head=-4"]) }],
        cams: [[0, "push"], [c[1], "low"]] } },
    // "He had even brought his own sheep."
    { a: c[2], type: "outdoor", slug: "ARCHIVE 02 // THE KING'S DINNER",
      p: { set: "deck", night: true,
        people: [
          { who: "sailor", x: -0.62, z: -0.5, beats: B("idle shocked yaw=0.3", [0.5, "spread shocked dur=0.4 talk"]) },
          { who: "sailor2", x: 0.62, z: -0.6, flip: true, beats: B("idle neutral yaw=0.3", [0.8, "facepalm weary pitch=0.4"]) },
        ],
        sheep: [[-0.55, 0, 0.95], [0.6, 0, 1.0], [0.02, 0, 0.35]], cams: [[0, "wide"]] } },
    // "His name was Ibn Saud, the founder of Saudi Arabia."
    { a: c[3], type: "office", slug: "ARCHIVE 03 // SAUDI ARABIA",
      lts: [{ title: "King Ibn Saud", slug: "FOUNDER OF SAUDI ARABIA, 1932", at: 0.2, out: 3.3 }],
      p: { a: { who: "ibnSaud", beats: B("idle neutral yaw=0.2", [0.6, "hips smug head=-5"], [2.2, "hold neutral nod talk"]) }, flag: "saudi", wall: "#7a6444", papers: false, cams: [[0, "wide"]] } },
    // "Seven years earlier, American engineers had struck oil under his desert."
    { a: c[5], type: "outdoor", slug: "ARCHIVE 04 // DAMMAM, 1938",
      p: { set: "desert", gush: r(6, 5, 0.9),
        people: [
          { who: "driller", x: -0.62, z: 0.2, beats: B("hips weary yaw=0.3", [r(6, 5, 1.0), "cheer shocked talk"], [r(6, 5, 1.9), "cheer smug talk wag"]) },
          { who: "driller2", x: 0.64, z: 0, flip: true, beats: B("point neutral yaw=0.3", [r(6, 5, 1.25), "spread shocked dur=0.4"], [r(6, 5, 2.1), "cheer smug talk"]) },
        ],
        cams: [[0, "wide"], [r(6, 5, 0.75), "up"]] } },
    // "Now, the American president wanted to meet him."
    { a: c[7], type: "office", slug: "ARCHIVE 05 // WASHINGTON",
      lts: [{ title: "Franklin Roosevelt", slug: "PRESIDENT OF THE UNITED STATES", at: 0.3, out: 2.85 }],
      p: { a: { who: "fdr", beats: B("idle neutral yaw=-0.2", [0.7, "point smug talk wag=6"], [1.9, "hold smug nod"]) }, flag: "usa", wall: "#4a5570", cams: [[0, "ots"]] } },
    // "Franklin Roosevelt was on his way home from Yalta. He waited on a cruiser, the Quincy, in the Great Bitter Lake, on the Suez Canal."
    { a: c[8], type: "map", p: {
      center: [35.9, 26.6], from: { h: 7.4, back: 4.6, side: -0.5, fov: 50, roll: -4 }, to: { h: 6.0, back: 3.8, side: 0.2, fov: 49, roll: 0 },
      borders: [{ pts: "saudi", at: 0.2, dur: 1.2, w: 2.4, color: "#4fae74" }, { pts: "egypt", at: 0.5, dur: 1.2, w: 2.0 }],
      fills: [{ pts: "saudi", color: "#1f8a4c", op: 0.32, at: 0.8 }],
      routes: [{ a: JEDDAH, b: LAKE, at: r(9, 8, 0.2), dur: 2.2, lift: 0.1 }],
      rings: [{ p: LAKE, r: 0.32, at: r(10, 8, 0.1) }],
      pins: [{ p: JEDDAH, text: "The king: Jeddah", at: r(9, 8, 0), up: 60, size: 34 }, { p: LAKE, text: "USS Quincy", at: r(10, 8, 0), up: 90, size: 40, color: "#2a4fa0" }],
      strips: [{ text: "GREAT BITTER LAKE", xy: [540, 1380], at: r(10, 8, 0.4), size: 56 }],
      tags: [{ text: "14 February 1945", xy: [540, 440], at: 0.7, size: 40 }],
      slug: "ARCHIVE 06 // THE MEETING" } },
    // "Roosevelt gave the king one of his own wheelchairs, and later, an airplane."
    { a: c[11], type: "outdoor", slug: "ARCHIVE 07 // USS QUINCY",
      p: { set: "deck", flag: "usa",
        people: [
          { who: "fdr", x: -0.56, z: 0, chair: true, beats: B("hold smug yaw=0.4", [0.5, "point smug talk wag=6"], [2.6, "hold smug nod"], [r(12, 11, 0.4), "point smug talk"]) },
          { who: "ibnSaud", x: 0.6, z: -0.1, flip: true, beats: B("idle neutral yaw=0.4", [1.5, "spread shocked dur=0.4"], [2.3, "hold smug nod"], [r(12, 11, 0.7), "cheer smug talk"]) },
        ],
        gift: { x: 0.42, z: 0.85, at: 1.35 },
        plane: [r(12, 11, 0.1), r(12, 11, 2.6)], cams: [[0, "wide"], [r(12, 11, 0), "up"]] } },
    // "But on one question, they could not agree."
    { a: c[13], type: "duo", slug: "ARCHIVE 08 // ONE QUESTION",
      p: {
        L: { who: "fdr", chair: true, wall: "#1f3a6a", flag: "usa", beats: B("idle smug yaw=0.45", [0.8, "hips suspicious"]) },
        R: { who: "ibnSaud", wall: "#24503a", flag: "saudi", light: "#ffd0a0", beats: B("idle neutral yaw=0.45", [1.2, "hips angry"]) },
        cams: [[0, "two"]],
      } },
    // "Roosevelt wanted a home for the Jewish people in Palestine."
    { a: c[14], type: "map", p: {
      center: [35.6, 31.6], from: { h: 3.6, back: 2.4, side: -0.4, fov: 48, roll: -3 }, to: { h: 3.0, back: 2.0, side: 0.1, fov: 47, roll: 0 },
      borders: [{ pts: "israel", at: 0.2, dur: 1.0, w: 4, color: "#f2c23a" }],
      fills: [{ pts: "israel", color: "#f2c23a", op: 0.35, at: 0.8 }],
      strips: [{ text: "PALESTINE", xy: [540, 1360], at: 1.0, size: 66, bg: "#f2c23a", fg: "#14100c" }],
      tags: [{ text: "Under British rule in 1945", xy: [540, 440], at: 1.4, size: 38 }],
      slug: "ARCHIVE 09 // PALESTINE" } },
    // "The king said no."
    { a: c[15], type: "stage", slug: "ARCHIVE 10 // THE ANSWER",
      p: { a: { who: "ibnSaud", beats: B("idle suspicious", [0.35, "hips angry head=4 talk"]) }, wall: "#24403a", stamp: { text: "NO", at: 0.6, w: 0.9 }, cams: [[0, "wide"]] } },
    // "So Roosevelt made a promise: no decision, without asking Arabs and Jews."
    { a: c[16], type: "office", slug: "ARCHIVE 11 // THE LETTER",
      lts: [{ title: "5 April 1945", slug: "ROOSEVELT WRITES TO THE KING", at: r(17, 16, 0.1), out: r(18, 16, -0.4) }],
      p: { a: { who: "fdr", beats: B("hold neutral yaw=0.2", [0.6, "point neutral talk"], [r(17, 16, 0), "spread neutral talk dur=0.5"], [r(17, 16, 1.6), "hold smug nod"]) }, flag: "usa", wall: "#4a5570", cams: [[0, "wide"], [r(17, 16, 0), "low"]] } },
    // "Eight weeks later, Roosevelt was dead."
    { a: c[18], type: "stage", slug: "ARCHIVE 12 // 12 APRIL 1945",
      p: { a: { who: "sailor", beats: B("idle sad", [1.0, "idle crying pitch=0.3 head=6"]) }, wall: "#1c2238", light: "#b8c8ff", cams: [[0, "low"]] } },
    // "But the partnership lived on. American companies pumped the oil,"
    { a: c[19], type: "outdoor", slug: "ARCHIVE 13 // THE OIL FIELDS",
      p: { set: "desert",
        people: [
          { who: "driller", x: -0.62, z: 0.1, beats: B("hold smug yaw=0.4", [0.9, "hold smug talk nod"], [2.2, "point smug talk wag"]) },
          { who: "ibnSaud", x: 0.64, z: 0, flip: true, beats: B("hips smug yaw=0.4", [1.5, "hold smug nod"]) },
        ],
        gush: r(20, 19, 0.2), cams: [[0, "push"]] } },
    // "and America helped protect the kingdom."
    { a: c[21], type: "map", p: {
      center: [44.6, 25.2], from: { h: 7.4, back: 4.4, side: 0.5, fov: 50, roll: 3 }, to: { h: 6.8, back: 4.0, side: 0, fov: 49, roll: 0 },
      borders: [{ pts: "saudi", at: 0.1, dur: 0.9, w: 4, color: "#4fae74" }],
      fills: [{ pts: "saudi", color: "#1f8a4c", op: 0.45, at: 0.4 }],
      pins: [{ p: [50.1, 26.3], text: "Dhahran: US airfield", at: 0.9, up: 80, size: 34, color: "#2a4fa0" }],
      slug: "ARCHIVE 14 // THE KINGDOM" } },
    // "People call it oil for security. Yet historians doubt that deal was ever agreed on the ship."
    { a: c[22], type: "duo", slug: "ARCHIVE 15 // THE LEGEND",
      p: {
        L: { who: "fdr", chair: true, wall: "#1f3a6a", flag: "usa", beats: B("hold smug yaw=0.45", [0.5, "hold smug talk nod"], [r(23, 22, 0.6), "spread suspicious dur=0.5"]) },
        R: { who: "ibnSaud", wall: "#24503a", flag: "saudi", light: "#ffd0a0", beats: B("hold smug yaw=0.45", [1.0, "hips smug nod"], [r(23, 22, 1.0), "idle suspicious"]) },
        stamp: { text: "NOT PROVEN", at: r(23, 22, 0.75) }, cams: [[0, "arc"], [r(23, 22, 0), "two"]],
      } },
    // "It began with something simpler: a handshake, a wheelchair, and a tent on a warship."
    { a: c[24], type: "outdoor", slug: "ARCHIVE 16 // FEBRUARY 1945",
      p: { set: "deck", flag: "usa",
        people: [
          { who: "fdr", x: -0.56, z: 0, chair: true, beats: B("idle smug yaw=0.4", [r(25, 24, -0.1), "point smug talk"], [r(25, 24, 1.2), "hold smug nod"]) },
          { who: "ibnSaud", x: 0.62, z: -0.1, flip: true, beats: B("idle smug yaw=0.4", [r(25, 24, 0.1), "hold smug nod"], [r(25, 24, 1.4), "hips smug"]) },
        ],
        cams: [[0, "push"]] } },
    { a: c[26], type: "outdoor", slug: "ARCHIVE 17 // FEBRUARY 1945",
      p: { set: "deck", night: true, tent: true, flag: "usa",
        people: [{ who: "ibnSaud", x: 0, z: 0.2, beats: B("idle smug", [1.0, "idle sleepy"]) }],
        sheep: [[-0.75, 0, 0.8], [0.75, 0, 0.7]], cams: [[0, "crane"]] } },
  ],
};
