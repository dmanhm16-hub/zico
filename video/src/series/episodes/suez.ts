// The Suez Crisis (1956).
import { B } from "../beats";
import { PEOPLE } from "../cast";
import type { Episode } from "../Episode";
import { PLACE, SHAPE } from "../maps";
import { TIMING } from "../timing.gen";

const T = TIMING.suez, c = T.c;
const r = (i: number, s: number, d = 0) => +(c[i] - c[s] + d).toFixed(2);

export const SUEZ: Episode = {
  id: "suez",
  title: "The Suez Crisis",
  len: T.len,
  cast: PEOPLE,
  shots: [
    // 0  "In late October 1956, Israel invaded Egypt's Sinai."
    { a: 0, type: "map", p: {
      center: [33.4, 30.1], from: { h: 3.4, back: 3.6, side: -0.6, fov: 36, roll: -5 }, to: { h: 2.9, back: 3.1, side: 0.1, fov: 34, roll: -2 },
      fills: [{ pts: "egypt", color: "#c1272d", op: 0.22 }, { pts: "israel", color: "#1c2a55", op: 0.4, at: 0.2 }, { pts: SHAPE.sinai, color: "#e0262e", op: 0.45, at: 1.4, dur: 1.0 }],
      borders: [{ pts: SHAPE.sinai, at: 0.4, dur: 1.0 }, { pts: SHAPE.canal, close: false, at: 0.8, dur: 0.8, color: "#6ec1ff", w: 4 }],
      routes: [{ a: [34.5, 31.1], b: [33.3, 30.6], at: 1.0 }, { a: [34.7, 30.4], b: [33.4, 29.9], at: 1.3 }, { a: [34.9, 29.6], b: [34.2, 28.3], at: 1.6 }],
      strips: [{ text: "SINAI", p: [33.6, 29.4], at: 1.8, size: 42 }, { text: "ISRAEL", p: [35.3, 31.4], at: 0.4, size: 32, rot: 3 }, { text: "EGYPT", p: [31.3, 29.2], at: 0.6, size: 32 }],
      tags: [{ text: "29 October 1956", xy: [1380, 820], at: 2.4 }],
      slug: "ARCHIVE 01 // SINAI" } },
    // 1  "Days later, British and French troops landed at the Suez Canal."
    { a: c[1], type: "duo", slug: "ARCHIVE 02 // PORT SAID",
      lts: [{ title: "Britain and France", slug: "LANDINGS AT PORT SAID -- 5-6 NOV", at: 0.3, out: 3.8 }],
      p: {
        L: { who: "eden", wall: "#1f2f5a", flag: "uk", beats: B("hips angry yaw=0.45", [0.4, "point angry talk wag lean=-0.06"], [2.6, "hips smug head=-5"]) },
        R: { who: "mollet", wall: "#3a3f6a", flag: "france", light: "#c0c8ff", beats: B("hips neutral yaw=0.45", [0.9, "point angry talk wag stomp"], [3.0, "hips smug nod"]) },
        stamp: { text: "INVASION", at: 1.6 },
        cams: [[0, "arc"], [2.3, "two"]],
      } },
    // 2  "Why? It began that July,"
    { a: c[2], type: "stage", slug: "ARCHIVE 03 // THE QUESTION",
      lts: [],
      p: { a: { who: "eden", beats: B("hips smug yaw=0.2", [0.3, "spread smug head=-7 dur=0.8"], [r(3, 2), "point suspicious yaw=0.6 head=5"]) }, wall: "#1f2a4a", glyph: { ch: "?", at: 0.15 }, cams: [[0, "wide"], [r(3, 2), "close"]] } },
    // 3  "when Egypt's president, Gamal Abdel Nasser, nationalised the Suez Canal Company,"
    { a: c[4], type: "office", slug: "ARCHIVE 04 // ALEXANDRIA",
      lts: [{ title: "Gamal Abdel Nasser", slug: "PRESIDENT OF EGYPT", at: 0.2, out: r(5, 4, -0.2) }, { title: "The canal is seized", slug: "26 JULY 1956", at: r(5, 4, 0.1), out: r(6, 4, -0.1) }],
      p: { a: { who: "nasser", beats: B("hold neutral yaw=0", [0.5, "hips smug head=-4"], [r(5, 4), "point angry talk wag stomp lean=-0.06"], [r(5, 4, 1.6), "cheer happy hop=0.1"]) }, flag: "egypt56", stamp: { text: "NATIONALISED", at: r(5, 4, 1.4), p: [0.5, 1.2, 0.5], w: 1.0, yaw: -0.3 }, cams: [[0, "push"], [r(5, 4), "side"]] } },
    // 4  "owned largely by British and French shareholders."
    { a: c[6], type: "hall", slug: "ARCHIVE 05 // THE COMPANY",
      lts: [{ title: "The Suez Canal Company", slug: "BRITISH AND FRENCH SHAREHOLDERS", at: 0.2, out: 2.9 }],
      p: {
        acts: [
          { who: "diplomatUK", beats: B("idle smug yaw=0.3", [0.6, "spread shocked dur=0.5"]) },
          { who: "envoy", beats: B("hips neutral", [0.9, "facepalm weary pitch=0.5"]) },
          { who: "diplomatFR", beats: B("idle smug yaw=-0.3", [1.2, "spread shocked dur=0.5"]) },
        ],
        wall: "#1f3a2a", emblem: "#d9b24a",
        cams: [[0, "wide"], [1.5, "low"]],
      } },
    // 5  "He needed money for the Aswan Dam, after America and Britain had withdrawn their funding."
    { a: c[7], type: "duo", slug: "ARCHIVE 06 // ASWAN",
      lts: [{ title: "The Aswan High Dam", slug: "US AND BRITISH LOANS PULLED -- JULY 1956", at: 0.3, out: 5.0 }],
      p: {
        L: { who: "nasser", wall: "#1f5a3a", flag: "egypt56", light: "#b0e0c0", beats: B("hold neutral yaw=0.45", [0.4, "spread neutral talk"], [r(8, 7, 0.4), "spread shocked dur=0.5"], [r(8, 7, 1.8), "hips angry"]) },
        R: { who: "diplomatUS", wall: "#23407e", flag: "usa", beats: B("hips smug yaw=0.45", [r(8, 7, 0.1), "hips smug yaw=-0.3 head=-4"], [r(8, 7, 0.7), "hips smug yaw=0.4 head=4"], [r(8, 7, 1.3), "idle smug nod"]) },
        cams: [[0, "two"], [r(8, 7), "closeR"], [r(8, 7, 1.7), "closeL"]],
      } },
    // 6  "For Britain, the canal was the lifeline of its oil and its empire."
    { a: c[9], type: "map", p: {
      sheet: "world", center: [26, 38], look: [28, 37], from: { h: 9, back: 9.5, side: -1.2, fov: 36, roll: -4 }, to: { h: 8, back: 8.4, side: 0.2, fov: 34, roll: -1 },
      routes: [{ a: PLACE.hormuz, b: PLACE.suez, at: 0.4, dur: 1.0, lift: 0.05 }, { a: PLACE.suez, b: PLACE.london, at: 1.3, dur: 1.2, lift: 0.06 }],
      pins: [{ p: PLACE.suez, text: "Suez Canal", at: 0.9, color: "#f2b23a", fg: "#14080c", up: 70 }, { p: PLACE.london, text: "London", at: 2.3 }],
      strips: [{ text: "LIFELINE", xy: [1340, 300], at: 1.8, size: 60, bg: "#c1272d" }],
      tags: [{ text: "Gulf oil to Britain", xy: [1340, 380], at: 2.2 }],
      grade: "charcoal",
      slug: "ARCHIVE 07 // THE ROUTE" } },
    // 7  "Prime Minister Anthony Eden saw Nasser as a new Mussolini."
    { a: c[10], type: "office", slug: "ARCHIVE 08 // LONDON",
      lts: [{ title: "Anthony Eden", slug: "BRITISH PRIME MINISTER", at: 0.3, out: 3.8 }],
      p: { a: { who: "eden", beats: B("idle suspicious yaw=-0.2", [0.6, "hips angry yaw=0.4 head=4"], [1.8, "point angry talk wag stomp lean=-0.07"]) }, flag: "uk", wall: "#6a6a72", phone: [[0.0, 0.8]], cams: [[0, "desk"], [1.7, "low"]] } },
    // 8  "France blamed Nasser for backing the rebels in Algeria."
    { a: c[11], type: "stage", slug: "ARCHIVE 09 // PARIS",
      lts: [{ title: "Guy Mollet", slug: "FRENCH PRIME MINISTER", at: 0.2, out: 1.8 }, { title: "Algeria", slug: "FRANCE BLAMES NASSER", at: 2.0, out: 3.3 }],
      p: {
        a: { who: "mollet", beats: B("hips angry yaw=0.6", [0.3, "point angry talk wag lean=-0.07 yaw=0.8"]) },
        b: { who: "nasser", beats: B("idle neutral yaw=0.5", [0.9, "spread shocked dur=0.5"], [2.2, "hips smug head=-5"]) },
        wall: "#22305a", cams: [[0, "two"], [1.8, "closeR"]],
      } },
    // 9  "And Israel wanted to stop raids from Gaza, and break Egypt's blockade of the Straits of Tiran."
    { a: c[12], type: "map", p: {
      center: [34.4, 29.9], from: { h: 2.6, back: 2.8, side: -0.4, fov: 36, roll: -4 }, to: { h: 2.2, back: 2.4, side: 0.2, fov: 34, roll: -1 },
      fills: [{ pts: "israel", color: "#1c2a55", op: 0.45 }, { pts: "egypt", color: "#c1272d", op: 0.22 }, { pts: SHAPE.gazaStrip, color: "#e0262e", op: 0.7, at: 0.3 }],
      flashes: [{ p: [34.55, 31.42], at: 0.6 }, { p: [34.7, 31.2], at: 1.0 }, { p: [34.45, 31.55], at: 1.4 }],
      rings: [{ p: PLACE.tiran, r: 0.08, at: r(13, 12, 0.2), color: "#e0262e" }],
      pins: [{ p: PLACE.gaza, text: "Gaza", at: 0.4, up: 60 }, { p: PLACE.eilat, text: "Eilat", at: r(13, 12, 0.6), color: "#0c0c10" }, { p: PLACE.tiran, text: "Straits of Tiran", at: r(13, 12, 0.4), color: "#f2b23a", fg: "#14080c", up: 90 }],
      strips: [{ text: "BLOCKADE", xy: [1360, 330], at: r(13, 12, 1.0), size: 56, bg: "#c1272d" }],
      slug: "ARCHIVE 10 // GAZA AND TIRAN" } },
    // 10 "So the three made a secret plan at Sevres: Israel would attack, and Britain and France would step in as peacekeepers, and take the canal."
    { a: c[14], type: "hall", slug: "ARCHIVE 11 // SEVRES",
      lts: [{ title: "The Protocol of S\u00E8vres", slug: "22-24 OCTOBER 1956 -- SECRET", at: 0.3, out: 3.8 }, { title: "The plan", slug: "ISRAEL ATTACKS, THEN 'PEACEKEEPERS'", at: r(15, 14, 0.2), out: r(17, 14, -0.3) }],
      p: {
        acts: [
          { who: "diplomatUK", beats: B("idle suspicious yaw=0.4", [r(16, 14, 0.3), "point smug talk wag"]) },
          { who: "benGurion", beats: B("hips neutral", [r(15, 14), "point angry talk wag stomp"], [r(16, 14, 1.5), "hips smug nod"]) },
          { who: "diplomatFR", beats: B("idle suspicious yaw=-0.4", [r(16, 14, 0.8), "hold smug talk"]) },
        ],
        wall: "#2a2236", emblem: "#8a6ad0",
        stamp: { text: "SECRET", at: 1.6, p: [0.45, 0.55, 0.9], w: 1.1 },
        cams: [[0, "truck"], [r(15, 14), "low"], [r(16, 14, 0.5), "close"]],
      } },
    // 11 "Militarily, it worked."
    { a: c[17], type: "stage", slug: "ARCHIVE 12 // NOVEMBER 1956",
      lts: [],
      p: { a: { who: "diplomatUK", beats: B("hips smug yaw=0.6", [0.2, "cheer happy hop wag"]) }, b: { who: "diplomatFR", beats: B("hips smug yaw=0.5", [0.45, "cheer happy hop wag"]) }, wall: "#2a3a2a", cams: [[0, "two"]] } },
    // 12 "Politically, it was a disaster. America and the Soviet Union demanded they leave,"
    { a: c[18], type: "duo", slug: "ARCHIVE 13 // UN, NEW YORK",
      lts: [{ title: "A political disaster", slug: "WASHINGTON AND MOSCOW SAY: LEAVE", at: 0.3, out: 4.6 }],
      p: {
        L: { who: "eisenhower", wall: "#23407e", flag: "usa", beats: B("hips angry yaw=0.45", [r(19, 18, 0.1), "point angry talk wag stomp lean=-0.06"]) },
        R: { who: "soviet", wall: "#8a2420", flag: "ussr", beats: B("hips angry yaw=0.45", [r(19, 18, 0.6), "point angry talk wag stomp lean=-0.06"]) },
        stamp: { text: "WITHDRAW", at: r(19, 18, 1.8), p: [1.15, 1.08, 0.75], w: 0.7, yaw: -0.15 },
        cams: [[0, "arc"], [r(19, 18), "closeL"], [r(19, 18, 1.2), "closeR"]],
      } },
    // 13 "and by the spring, they were all gone."
    { a: c[20], type: "map", p: {
      center: [33.4, 30.1], from: { h: 2.9, back: 3.1, side: 0.1, fov: 34, roll: -2 }, to: { h: 3.6, back: 3.9, side: 0.4, fov: 34, roll: 0 },
      fills: [{ pts: "egypt", color: "#c1272d", op: 0.22 }, { pts: "israel", color: "#1c2a55", op: 0.4 }, { pts: SHAPE.sinai, color: "#e0262e", op: 0.45, out: 0.3 }],
      borders: [{ pts: SHAPE.canal, close: false, at: 0, dur: 0.01, color: "#6ec1ff", w: 4 }],
      strips: [{ text: "WITHDRAWN", xy: [1300, 330], at: 0.8, size: 64, bg: "#f4f1ea", fg: "#c1272d" }],
      tags: [{ text: "Last troops out: March 1957", xy: [1300, 420], at: 1.2 }],
      slug: "ARCHIVE 14 // SPRING 1957" } },
  ],
};
