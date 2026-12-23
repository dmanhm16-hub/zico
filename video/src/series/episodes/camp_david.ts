// Thirteen days at Camp David (5-17 September 1978). 9:16.
import { B } from "../beats";
import { PEOPLE } from "../cast";
import type { Episode } from "../Episode";
import { SHAPE } from "../maps";
import { TIMING } from "../timing.gen";

const T = TIMING.camp_david, c = T.c;
const r = (i: number, s: number, d = 0) => +(c[i] - c[s] + d).toFixed(2);

export const CAMP_DAVID: Episode = {
  id: "camp_david",
  title: "Thirteen days at Camp David",
  tall: true,
  len: T.len,
  cast: PEOPLE,
  shots: [
    // "In September 1978, Jimmy Carter took two enemies into the woods, and asked them to make peace."
    { a: 0, type: "outdoor", slug: "ARCHIVE 01 // CAMP DAVID",
      lts: [{ title: "September 1978", slug: "THE MOUNTAINS OF MARYLAND", at: 0.8, out: r(2, 0, -0.1) }],
      p: { set: "forest",
        people: [
          { who: "sadat", x: -0.6, z: -0.15, h: 1.8, beats: B("hips suspicious yaw=0.35", [c[1], "hips angry"], [r(2, 0, 0.9), "idle suspicious yaw=-0.3"]) },
          { who: "begin", x: 0.6, z: -0.15, h: 1.8, flip: true, beats: B("idle suspicious yaw=0.35", [c[1] + 0.4, "hips angry"], [r(2, 0, 1.3), "idle suspicious yaw=-0.3"]) },
          { who: "carterCamp", x: 0, z: -0.75, h: 2.05, beats: B("idle smug", [c[1] - 0.2, "spread smug talk dur=0.6"], [r(2, 0, 0.1), "hold smug talk nod"]) },
        ],
        cams: [[0, "wide"], [c[2], "low"]] } },
    // "Anwar Sadat led Egypt."
    { a: c[3], type: "office", slug: "ARCHIVE 02 // CAIRO",
      lts: [{ title: "Anwar Sadat", slug: "PRESIDENT OF EGYPT", at: 0.15, out: 1.85 }],
      p: { a: { who: "sadat", beats: B("idle neutral yaw=0.2", [0.5, "hips smug head=-5"]) }, flag: "far", wall: "#7a6444", papers: false, cams: [[0, "wide"]] } },
    // "Menachem Begin led Israel."
    { a: c[4], type: "office", slug: "ARCHIVE 03 // JERUSALEM",
      lts: [{ title: "Menachem Begin", slug: "PRIME MINISTER OF ISRAEL", at: 0.15, out: 1.85 }],
      p: { a: { who: "begin", beats: B("idle neutral yaw=-0.2", [0.5, "point neutral talk"]) }, flag: "israel", wall: "#4a5a78", papers: false, cams: [[0, "wide"]] } },
    // "Their countries had fought four wars in twenty-five years,"
    { a: c[5], type: "crowd", slug: "ARCHIVE 04 // 1948 TO 1973",
      p: { people: [
        { who: "egySoldier", x: -0.55, z: 0, beats: B("hips angry yaw=0.4", [0.4, "point angry talk wag"], [2.0, "hips angry talk stomp"]) },
        { who: "idfSoldier", x: 0.55, z: -0.05, flip: true, beats: B("idle angry yaw=0.4", [0.9, "point angry talk wag"], [2.3, "hips angry stomp"]) },
      ], banner: "48 / 56 / 67 / 73", wall: "#4a2a22", light: "#ffc890", cams: [[0, "push"]] } },
    // "and Israel still held Egypt's Sinai."
    { a: c[6], type: "map", p: {
      center: [33.6, 29.7], from: { h: 6.2, back: 4.0, side: -0.5, fov: 49, roll: -4 }, to: { h: 5.0, back: 3.3, side: 0.1, fov: 48, roll: 0 },
      borders: [{ pts: "egypt", at: 0.1, dur: 0.8, w: 2.4 }, { pts: "israel", at: 0.1, dur: 0.6, w: 2.6, color: "#7fb0ff" }, { pts: SHAPE.sinai, at: 0.3, dur: 0.8, w: 5, color: "#7fb0ff" }],
      fills: [{ pts: "israel", color: "#3f6fd0", op: 0.55, at: 0.2 }, { pts: SHAPE.sinai, color: "#3f6fd0", op: 0.55, at: 0.6 }],
      strips: [{ text: "SINAI", p: [33.65, 29.6], at: 0.8, size: 54, bg: "#1c2a55" }],
      tags: [{ text: "Held by Israel since 1967", xy: [540, 440], at: 0.9, size: 38 }],
      slug: "ARCHIVE 05 // THE SINAI" } },
    // "At Camp David, the two men argued so badly,"
    { a: c[7], type: "duo", slug: "ARCHIVE 06 // THE FIRST DAYS",
      p: {
        L: { who: "sadat", wall: "#5a4a2a", flag: "far", beats: B("hips angry yaw=0.45", [0.5, "point angry talk wag stomp"], [1.9, "hips angry talk"]) },
        R: { who: "begin", wall: "#1f3a6a", flag: "israel", beats: B("idle suspicious yaw=0.45", [1.0, "point angry talk wag"], [2.2, "spread angry talk dur=0.5"]) },
        cams: [[0, "arc"]],
      } },
    // "that Carter kept them apart."
    { a: c[8], type: "outdoor", slug: "ARCHIVE 07 // KEPT APART",
      p: { set: "forest",
        people: [
          { who: "sadat", x: -0.62, z: -0.1, walk: [-0.85, 0.3, 1.2], beats: B("idle angry yaw=-0.4", [0.6, "hips angry yaw=-0.5"]) },
          { who: "begin", x: 0.62, z: -0.1, flip: true, walk: [0.85, 0.5, 1.4], beats: B("idle angry yaw=-0.4", [0.9, "hips angry yaw=-0.5"]) },
          { who: "carterCamp", x: 0, z: 0.35, beats: B("idle shocked", [0.2, "spread weary talk dur=0.6"]) },
        ],
        cams: [[0, "wide"]] } },
    // "He carried the offers himself, from cabin to cabin."
    { a: c[9], type: "outdoor", slug: "ARCHIVE 08 // CABIN TO CABIN",
      p: { set: "forest", night: true,
        people: [{ who: "carterCamp", x: -0.75, z: 0.2, walk: [0.4, 0.1, 3.3], beats: B("hold neutral yaw=0.45", [1.6, "hold weary yaw=0.45"], [2.9, "hold weary yaw=0.3 head=5"]) }],
        cams: [[0, "wide"]] } },
    // "On day eleven, Sadat packed his bags, and asked for a helicopter."
    { a: c[11], type: "outdoor", slug: "ARCHIVE 09 // 15 SEPTEMBER 1978",
      lts: [{ title: "Day eleven", slug: "SADAT IS LEAVING", at: 0.2, out: r(12, 11, -0.1) }],
      p: { set: "forest",
        people: [{ who: "sadat", x: -0.1, z: 0, h: 1.8, beats: B("hips angry", [1.25, "idle angry head=5"], [r(12, 11, 0.2), "point angry talk"], [r(12, 11, 1.2), "hips angry"]) }],
        cases: { x: 0.68, z: 0.1, at: 1.3 }, heli: [r(12, 11, 0), r(12, 11, 1.7)], cams: [[0, "wide"], [r(12, 11, 0), "up"]] } },
    // "Carter put on a suit, and went to his cabin."
    { a: c[13], type: "outdoor", slug: "ARCHIVE 10 // SADAT'S CABIN",
      p: { set: "forest",
        people: [
          { who: "carter", x: -0.95, z: 0.25, walk: [-0.5, 0.5, 1.7], beats: B("hips neutral yaw=0.4", [0.6, "idle neutral yaw=0.45"], [1.75, "spread neutral talk yaw=0.45 dur=0.5"]) },
          { who: "sadat", x: 0.58, z: -0.1, flip: true, beats: B("hips angry yaw=0.4", [2.0, "idle suspicious"]) },
        ],
        cases: { x: 0.12, z: 0.75, at: -1 }, cams: [[0, "wide"]] } },
    // "Sadat stayed."
    { a: c[14], type: "stage", slug: "ARCHIVE 11 // THE ANSWER",
      p: { a: { who: "sadat", beats: B("idle suspicious", [0.3, "hold neutral nod head=4"]) }, wall: "#4a3a24", stamp: { text: "STAYED", at: 0.45, w: 1.3 }, cams: [[0, "wide"]] } },
    // "But on the last day, the talks were failing again."
    { a: c[15], type: "office", slug: "ARCHIVE 12 // 17 SEPTEMBER 1978",
      lts: [{ title: "Day thirteen", slug: "NO DEAL YET", at: 0.3, out: 2.6 }],
      p: { a: { who: "carter", beats: B("idle weary yaw=0.2", [1.1, "facepalm weary pitch=0.5"]) }, flag: "usa", wall: "#5a4a38", cams: [[0, "wide"]] } },
    // "Carter gave Begin photographs for his grandchildren, each one signed, by name."
    { a: c[16], type: "outdoor", slug: "ARCHIVE 13 // BEGIN'S CABIN",
      p: { set: "forest",
        people: [
          { who: "carterPhoto", x: -0.56, z: 0.05, beats: B("hold neutral yaw=0.4", [0.5, "hold smug talk nod yaw=0.45"], [r(17, 16, 0.2), "hold smug talk yaw=0.45"]) },
          { who: "begin", x: 0.6, z: -0.05, flip: true, beats: B("idle neutral yaw=0.4", [1.2, "idle shocked dur=0.4"], [r(17, 16, 0.4), "hips sad"]) },
        ],
        cams: [[0, "wide"], [r(17, 16, -0.05), "low"]] } },
    // "Begin read the names aloud, and wept."
    { a: c[18], type: "stage", slug: "ARCHIVE 14 // EIGHT GRANDCHILDREN",
      p: { a: { who: "beginPhoto", beats: B("hold neutral pitch=0.25", [0.2, "hold sad talk pitch=0.25"], [1.35, "hold crying pitch=0.3 head=5"]) }, wall: "#3a3226", cams: [[0, "low"]] } },
    // "That night, they had a deal."
    { a: c[19], type: "hall", slug: "ARCHIVE 15 // THE WHITE HOUSE",
      lts: [{ title: "The accords", slug: "SIGNED 1978", at: 0.05, out: 1.5 }],
      p: {
        acts: [
          { who: "sadat", beats: B("idle neutral yaw=0.3", [0.4, "hold smug nod"]) },
          { who: "carter", beats: B("idle smug", [0.25, "cheer smug talk"]) },
          { who: "begin", beats: B("idle neutral yaw=0.3", [0.6, "hold smug nod"]) },
        ],
        flag: "usa", wall: "#5a4a38", cams: [[0, "wide"]],
      } },
    // "Israel would leave the Sinai, and Egypt would recognize Israel."
    { a: c[20], type: "map", p: {
      center: [33.6, 30.2], from: { h: 5.2, back: 3.4, side: 0.4, fov: 48, roll: 3 }, to: { h: 5.8, back: 3.8, side: -0.2, fov: 49, roll: 0 },
      borders: [{ pts: "egypt", at: 0, dur: 0.6, w: 2.6, color: "#f2c23a" }, { pts: "israel", at: 0, dur: 0.6, w: 3.5, color: "#7fb0ff" }, { pts: SHAPE.sinai, at: 0.4, dur: 0.9, w: 5, color: "#f2c23a" }],
      fills: [{ pts: "israel", color: "#3f6fd0", op: 0.6, at: 0 }, { pts: "egypt", color: "#c89a2a", op: 0.4, at: 0.2 }, { pts: SHAPE.sinai, color: "#e8b83a", op: 0.5, at: 0.7 }],
      strips: [{ text: "BACK TO EGYPT", p: [33.5, 29.4], at: 0.7, size: 46, bg: "#f2c23a", fg: "#14100c" }, { text: "PEACE TREATY, 1979", xy: [540, 1390], at: r(21, 20, 0.3), size: 56 }],
      tags: [{ text: "Sinai fully returned in 1982", xy: [540, 440], at: 0.9, size: 38 }],
      slug: "ARCHIVE 16 // THE DEAL" } },
    // "The price was high."
    { a: c[22], type: "stage", slug: "ARCHIVE 17 // THE PRICE",
      p: { a: { who: "sadat", beats: B("hips neutral", [0.6, "idle weary pitch=0.3 head=5"]) }, wall: "#2a2a3a", light: "#cfe0ff", cams: [[0, "close"]] } },
    // "The Arab League suspended Egypt."
    { a: c[23], type: "hall", slug: "ARCHIVE 18 // THE ARAB LEAGUE, 1979",
      p: {
        acts: [
          { who: "sheikh2", beats: B("idle angry yaw=0.3", [0.5, "hips angry talk stomp"]) },
          { who: "officer", beats: B("idle angry", [0.2, "point angry talk stomp"]) },
          { who: "sheikh", beats: B("hips angry yaw=0.3", [0.8, "spread angry talk dur=0.5"]) },
        ],
        wall: "#24503a", emblem: "#d9b24a", stamp: { text: "SUSPENDED", at: 0.8 }, cams: [[0, "wide"]],
      } },
    // "The Palestinians, who were not at the table, still had no state."
    { a: c[24], type: "stage", slug: "ARCHIVE 19 // NOT AT THE TABLE",
      p: { a: { who: "palestinian", beats: B("idle weary", [0.9, "spread weary talk dur=0.6"], [2.4, "idle sad pitch=0.25 head=5"]) }, wall: "#4a3a30", cams: [[0, "wide"], [2.2, "close"]] } },
    // "And in 1981, Egyptian extremists killed Sadat."
    { a: c[25], type: "stage", slug: "ARCHIVE 20 // CAIRO",
      lts: [{ title: "6 October 1981", slug: "KILLED AT A MILITARY PARADE", at: 0.4, out: 3.9 }],
      p: { a: { who: "sadatUni", beats: B("hips smug", [1.6, "idle neutral head=-3"], [2.9, "idle weary pitch=0.3 head=5"]) }, wall: "#1c2238", light: "#b8c8ff", cams: [[0, "wide"]] } },
    // "But the peace he signed outlived him."
    { a: c[26], type: "outdoor", slug: "ARCHIVE 21 // SEPTEMBER 1978",
      p: { set: "forest", night: true,
        people: [
          { who: "sadat", x: -0.68, z: 0.05, beats: B("hips smug yaw=0.3", [0.9, "hold smug nod"]) },
          { who: "begin", x: 0.68, z: 0.05, flip: true, beats: B("idle smug yaw=0.3", [1.2, "hold smug nod"]) },
          { who: "carter", x: 0, z: -0.75, h: 2.05, beats: B("idle smug", [0.4, "spread smug dur=0.6"]) },
        ],
        cams: [[0, "crane"]] } },
  ],
};
