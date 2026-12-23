// The Yellow Fleet: fourteen ships stuck in the Suez Canal, 1967-1975. 9:16.
import { B } from "../beats";
import { PEOPLE } from "../cast";
import type { Episode } from "../Episode";
import { PLACE, SHAPE } from "../maps";
import { TIMING } from "../timing.gen";

const T = TIMING.yellow_fleet, c = T.c;
const r = (i: number, s: number, d = 0) => +(c[i] - c[s] + d).toFixed(2);
type LL = [number, number];
const LAKE: LL = [32.38, 30.33];
const EIGHT = ["uk", "usa", "france", "germany", "poland", "bulgaria", "czech", "sweden"];

export const YELLOW_FLEET: Episode = {
  id: "yellow_fleet",
  title: "The Yellow Fleet",
  tall: true,
  len: T.len,
  cast: PEOPLE,
  shots: [
    // "Fourteen ships entered the Suez Canal. They were stuck there for eight years."
    { a: 0, type: "outdoor", slug: "ARCHIVE 01 // THE SUEZ CANAL",
      p: { set: "deck", cargo: true, people: [{ who: "capUK", x: 0, z: 0.2, beats: B("hips smug", [0.9, "point smug talk"], [r(1, 0, 0.1), "idle neutral"], [r(1, 0, 0.8), "spread shocked dur=0.5"]) }],
        stamp: { text: "8 YEARS", at: r(1, 0, 0.9) }, cams: [[0, "wide"]] } },
    // "On June 5th, 1967, a convoy was halfway through,"
    { a: c[2], type: "map", p: {
      center: [33.0, 30.5], from: { h: 3.6, back: 2.6, side: -0.5, fov: 46, roll: -4 }, to: { h: 3.0, back: 2.2, side: 0.2, fov: 45, roll: 0 },
      fills: [{ pts: "egypt", color: "#c1272d", op: 0.2, at: 0.1 }, { pts: "israel", color: "#3f6fd0", op: 0.4, at: 0.3 }],
      borders: [{ pts: SHAPE.canal, close: false, at: 0.5, dur: 1.0, w: 7, color: "#6ec1ff" }],
      routes: [{ a: [32.75, 29.2], b: LAKE, at: 1.6, dur: 2.2 }],
      strips: [{ text: "5 JUNE 1967", xy: [540, 440], at: 0.4, size: 74, bg: "#f2c23a", fg: "#14100c" }, { text: "14 SHIPS", p: [33.9, 29.4], at: 2.4, size: 48 }],
      pins: [{ p: PLACE.portSaid, text: "Port Said", at: 0.8, up: 70, size: 34 }, { p: PLACE.suez, text: "Suez", at: 1.1, up: 70, size: 34 }],
      slug: "ARCHIVE 02 // THE CONVOY" } },
    // "when war broke out between Israel and its Arab neighbours."
    { a: c[3], type: "duo", slug: "ARCHIVE 03 // THE SIX-DAY WAR",
      p: {
        L: { who: "nasser", wall: "#5a1a20", flag: "uar", beats: B("hips angry yaw=0.45", [0.4, "point angry talk wag"]) },
        R: { who: "eshkol", wall: "#1f3a6a", flag: "israel", light: "#ffd0a0", beats: B("idle angry yaw=0.45", [0.9, "point angry talk stomp"]) },
        stamp: { text: "WAR", at: 0.6 }, cams: [[0, "arc"]],
      } },
    // "Egypt blocked the canal at both ends."
    { a: c[4], type: "map", p: {
      center: [32.9, 30.6], from: { h: 3.0, back: 2.2, side: 0.4, fov: 45, roll: 3 }, to: { h: 2.8, back: 2.0, side: -0.1, fov: 45, roll: 0 },
      borders: [{ pts: SHAPE.canal, close: false, at: 0, dur: 0.3, w: 7, color: "#6ec1ff" }],
      strips: [{ text: "BLOCKED", p: [32.55, 31.6], at: 0.9, size: 58, bg: "#c8141e" }, { text: "BLOCKED", p: [32.8, 29.55], at: 1.3, size: 58, bg: "#c8141e", rot: 3 }],
      flashes: [{ p: PLACE.portSaid, at: 0.85 }, { p: PLACE.suez, at: 1.25 }],
      slug: "ARCHIVE 04 // THE TRAP" } },
    // "The ships dropped anchor in the Great Bitter Lake."
    { a: c[5], type: "outdoor", slug: "ARCHIVE 05 // MID-CANAL",
      lts: [{ title: "Great Bitter Lake", slug: "SUEZ CANAL, EGYPT", at: 0.2, out: 2.8 }],
      p: { set: "deck", cargo: true, people: [
        { who: "capDE", x: -0.55, z: 0.1, beats: B("hips neutral yaw=0.3", [0.9, "point neutral talk"]) },
        { who: "seamanSE", x: 0.58, z: 0, flip: true, beats: B("idle weary yaw=0.3", [1.4, "spread shocked dur=0.4"]) },
      ], cams: [[0, "wide"]] } },
    // "On one bank stood Egypt's army. On the other, Israel's."
    { a: c[6], type: "duo", slug: "ARCHIVE 06 // THE TWO BANKS",
      p: {
        L: { who: "egySoldier", wall: "#5a3a20", flag: "uar", beats: B("hips angry yaw=0.45", [0.5, "point angry talk"]) },
        R: { who: "idfSoldier", wall: "#1f3a6a", flag: "israel", light: "#ffd0a0", beats: B("idle neutral yaw=0.45", [r(7, 6, 0.2), "point angry talk stomp"]) },
        cams: [[0, "two"]],
      } },
    // "And in the middle, the crews."
    { a: c[8], type: "outdoor", slug: "ARCHIVE 07 // THE CREWS",
      p: { set: "deck", cargo: true, people: [
        { who: "seamanFR", x: -0.58, z: 0.1, beats: B("idle shocked yaw=-0.5", [0.8, "idle shocked yaw=0.5"]) },
        { who: "seamanUS", x: 0.58, z: 0, beats: B("idle shocked yaw=0.5", [0.6, "facepalm weary"]) },
      ], cams: [[0, "wide"]] } },
    // "They came from eight countries, from both sides of the Cold War."
    { a: c[9], type: "outdoor", slug: "ARCHIVE 08 // EAST AND WEST",
      lts: [{ title: "Eight countries", slug: "FROM EAST AND WEST", at: 0.2, out: r(11, 9, -0.4) }],
      p: { set: "deck", cargo: true, bunting: EIGHT, people: [
        { who: "seamanUS", x: -0.62, z: 0.1, beats: B("hips suspicious yaw=0.4", [r(10, 9, 0.4), "hips suspicious yaw=0.6 head=4"]) },
        { who: "capUK", x: 0, z: -0.7, beats: B("idle suspicious", [1.2, "hips suspicious"]) },
        { who: "capBG", x: 0.62, z: 0.05, flip: true, beats: B("idle suspicious yaw=0.4", [r(10, 9, 0.8), "hips suspicious yaw=0.6 head=4"]) },
      ], cams: [[0, "wide"]] } },
    // "So what did they do? They started a club."
    { a: c[11], type: "hall", slug: "ARCHIVE 09 // THE CLUB",
      lts: [{ title: "October 1967", slug: "GREAT BITTER LAKE ASSOCIATION", at: 0.2, out: 3.0 }],
      p: { acts: [
        { who: "capUK", beats: B("idle neutral yaw=0.3", [r(12, 11, 0.5), "hold smug nod"]) },
        { who: "capPL", beats: B("hips neutral", [r(12, 11, 0.1), "cheer smug talk"]) },
        { who: "capDE", beats: B("idle neutral yaw=0.3", [r(12, 11, 0.8), "hold smug nod"]) },
      ], wall: "#2c4a5a", emblem: "#f2c23a", stamp: { text: "FRIENDS", at: r(12, 11, 0.55) }, cams: [[0, "wide"]] } },
    // "They shared food, stories, and a lot of beer."
    { a: c[13], type: "outdoor", slug: "ARCHIVE 10 // AFTER DARK",
      p: { set: "deck", cargo: true, night: true, people: [
        { who: "seamanUSmug", x: -0.6, z: 0.1, beats: B("hold smug yaw=0.3", [0.9, "hold smug talk"], [2.0, "hold smug nod"]) },
        { who: "capBGmug", x: 0.6, z: 0, flip: true, beats: B("hold smug yaw=0.3", [1.4, "hold smug nod"], [2.2, "hold smug talk hop"]) },
      ], cams: [[0, "push"]] } },
    // "They drew their own stamps. Collectors still hunt for them."
    { a: c[14], type: "stage", slug: "ARCHIVE 11 // THE POST OFFICE",
      p: { a: { who: "artist", beats: B("hold neutral", [0.4, "hold smug talk wag=8"], [2.0, "hold smug nod"]) }, wall: "#4a3a30", light: "#ffe8c8", postage: [0.35, 0.85, 1.35], cams: [[0, "wide"]] } },
    // "In 1968, they even held their own Olympics."
    { a: c[15], type: "outdoor", slug: "ARCHIVE 12 // THE GAMES",
      lts: [{ title: "October 1968", slug: "BITTER LAKE OLYMPICS", at: 0.2, out: 3.7 }],
      p: { set: "deck", cargo: true, bunting: EIGHT, people: [
        { who: "seamanSE", x: -1.0, z: -0.8, walk: [0.5, 0.5, 3.8], beats: B("idle angry yaw=0.6", [0.6, "point angry"], [2.6, "cheer shocked"]) },
        { who: "capPL", x: -1.0, z: 0.1, walk: [0.85, 0.5, 3.4], beats: B("hips angry yaw=0.6", [0.6, "point angry"], [2.8, "cheer smug"]) },
      ], cams: [[0, "wide"]] } },
    // "Poland won."
    { a: c[16], type: "outdoor", slug: "ARCHIVE 13 // THE WINNER",
      p: { set: "deck", cargo: true, flag: "poland", people: [{ who: "capPL", x: 0, z: 0.2, beats: B("hips smug", [0.3, "cheer smug talk hop wag"]) }], stamp: { text: "1ST", at: 0.4, w: 0.9 }, cams: [[0, "low"]] } },
    // "Year after year, desert sand blew over the decks, and turned the ships yellow."
    { a: c[17], type: "outdoor", slug: "ARCHIVE 14 // THE SAND",
      p: { set: "deck", cargo: true, sand: [0.3, 3.8], people: [
        { who: "seamanUS", x: -0.58, z: 0.1, beats: B("idle weary yaw=0.3", [1.0, "facepalm weary"], [3.0, "idle weary head=6"]) },
        { who: "seamanFR", x: 0.6, z: 0, flip: true, beats: B("hips weary yaw=0.3", [1.6, "facepalm weary"], [3.3, "spread weary dur=0.6"]) },
      ], cams: [[0, "wide"]] } },
    // "The world called them the Yellow Fleet."
    { a: c[19], type: "outdoor", slug: "ARCHIVE 15 // THE NAME",
      lts: [{ title: "The Yellow Fleet", slug: "1967 -- 1975", at: 0.2, out: 2.2 }],
      p: { set: "deck", cargo: true, sand: 1, people: [], cams: [[0, "crane"]] } },
    // "In 1975, the canal was finally cleared."
    { a: c[20], type: "map", p: {
      center: [33.0, 30.6], from: { h: 2.8, back: 2.0, side: -0.4, fov: 45, roll: -3 }, to: { h: 3.4, back: 2.5, side: 0.2, fov: 45, roll: 0 },
      fills: [{ pts: "egypt", color: "#d9a04a", op: 0.2, at: 0.1 }],
      borders: [{ pts: SHAPE.canal, close: false, at: 0.6, dur: 1.4, w: 9, color: "#6ec1ff" }],
      routes: [{ a: LAKE, b: [32.5, 32.4], at: 2.0, dur: 1.4 }],
      strips: [{ text: "1975", xy: [540, 440], at: 0.3, size: 100, bg: "#f2c23a", fg: "#14100c" }, { text: "CANAL OPEN", p: [33.7, 30.0], at: 1.7, size: 56, bg: "#1c6a4a" }],
      slug: "ARCHIVE 16 // THE CANAL REOPENS" } },
    // "Only two ships, both German, could still sail home on their own engines."
    { a: c[21], type: "outdoor", slug: "ARCHIVE 17 // HOMEWARD",
      lts: [{ title: "Two of fourteen", slug: "NORDWIND AND MUNSTERLAND", at: 0.3, out: 3.9 }],
      p: { set: "deck", cargo: true, sand: 1, flag: "germany", people: [
        { who: "capDE", x: -0.55, z: 0.1, beats: B("hips neutral yaw=0.2", [0.8, "hips smug head=-4"], [2.4, "point smug talk"]) },
        { who: "sailor2", x: 0.58, z: 0, flip: true, beats: B("idle neutral yaw=0.3", [1.3, "idle smug nod"], [2.8, "cheer smug talk hop"]) },
      ], cams: [[0, "wide"]] } },
    // "In Hamburg, thirty thousand people came to cheer."
    { a: c[22], type: "crowd", slug: "ARCHIVE 18 // THE HOMECOMING",
      lts: [{ title: "Hamburg", slug: "24 MAY 1975", at: 0.2, out: 2.9 }],
      p: { people: [
        { who: "driver", x: -0.45, z: -1.5, h: 2.45, beats: B("idle smug yaw=0.2", [0.7, "cheer smug talk hop wag"]) },
        { who: "driver2", x: 0.5, z: -1.55, h: 2.45, flip: true, beats: B("cheer smug yaw=0.2", [1.1, "cheer shocked talk hop"]) },
        { who: "hostageW2", x: -0.55, z: 0.3, h: 1.45, beats: B("cheer smug yaw=0.3", [0.5, "cheer smug talk hop"]) },
        { who: "driver3", x: 0.55, z: 0.25, h: 1.45, flip: true, beats: B("idle smug yaw=0.3", [0.9, "cheer smug talk hop wag"]) },
      ], banner: "WILLKOMMEN", wall: "#4a4a5a", cams: [[0, "wide"]] } },
    // "Two armies fought over that canal."
    { a: c[23], type: "duo", slug: "ARCHIVE 19 // THE FRONT LINE",
      p: {
        L: { who: "egySoldier", wall: "#5a3a20", flag: "uar", beats: B("point angry yaw=0.45 talk", [1.0, "hips angry"]) },
        R: { who: "idfSoldier", wall: "#1f3a6a", flag: "israel", light: "#ffd0a0", beats: B("hips angry yaw=0.45", [0.6, "point angry talk"]) },
        cams: [[0, "arc"]],
      } },
    // "And right between them, men who were meant to be enemies, became friends."
    { a: c[24], type: "outdoor", slug: "ARCHIVE 20 // GREAT BITTER LAKE",
      p: { set: "deck", cargo: true, sand: 1, bunting: EIGHT, people: [
        { who: "seamanUSmug", x: -0.64, z: 0.1, beats: B("hold neutral yaw=0.3", [1.4, "hold smug talk"], [3.0, "hold smug nod"]) },
        { who: "capUKmug", x: 0, z: -0.7, beats: B("hold neutral", [1.9, "hold smug nod"], [3.3, "hold smug talk"]) },
        { who: "capPLmug", x: 0.64, z: 0.05, flip: true, beats: B("hold neutral yaw=0.3", [2.3, "hold smug talk hop"], [3.6, "hold smug nod"]) },
      ], cams: [[0, "wide"]] } },
  ],
};
