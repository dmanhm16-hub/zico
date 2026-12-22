// The Iran hostage crisis, 1979-1981. c[i] is the start of clause i of series/scripts/hostage_crisis.txt; r(i, s) is
// clause i measured from the start of a shot that opens on clause s.
import { B } from "../beats";
import { PEOPLE } from "../cast";
import type { Episode } from "../Episode";
import { PLACE, SHAPE } from "../maps";
import { TIMING } from "../timing.gen";

const T = TIMING.hostage_crisis, c = T.c;
const r = (i: number, s: number, d = 0) => +(c[i] - c[s] + d).toFixed(2);
const RED = "#c1272d", GREEN = "#2e7a4a", INK = "#0c0c10", GOLD = "#f2c23a";
const IRAN = "#2f4a36", US = "#23407e";
// a stamp beside the face in the office close-up, and beside the figure on a wide stage
const BESIDE = { p: [0.41, 1.45, 0.05] as [number, number, number], w: 0.6, yaw: 0.15 };
const STAGE_R = { p: [1.0, 1.35, 0.3] as [number, number, number], w: 1.1 };
const DESERT: [number, number] = [55.9, 33.07], NIMITZ: [number, number] = [59.2, 24.6];
const MARRAKESH: [number, number] = [-8.0, 31.6], NASSAU: [number, number] = [-77.3, 25.0], MEXICO: [number, number] = [-99.1, 19.4], ALGIERS: [number, number] = [3.06, 36.75];
const ISFAHAN: [number, number] = [51.67, 32.65], SHIRAZ: [number, number] = [52.53, 29.6], TABRIZ: [number, number] = [46.29, 38.07], MASHHAD: [number, number] = [59.6, 36.3];

export const HOSTAGE_CRISIS: Episode = {
  id: "hostage_crisis",
  title: "The Iran Hostage Crisis",
  len: T.len,
  cast: PEOPLE,
  shots: [
    // ---------------------------------------------------------------- cold open
    // "On November 4th, 1979, Iranian students climbed the gates of the American embassy in Tehran,"
    { a: 0, type: "crowd", slug: "ARCHIVE 01 // TEHRAN, NOVEMBER 1979",
      lts: [{ title: "4 November 1979", slug: "THE US EMBASSY, TEHRAN", at: 0.6, out: 5.4 }],
      p: {
        wall: "#3a2a2e", banner: "US EMBASSY", light: "#ff9a60",
        people: [
          { who: "protester", x: -2.6, beats: B("hips angry", [0.6, "cheer angry talk hop"], [4.2, "point angry talk wag"]) },
          { who: "protester2", x: -1.4, z: 0.15, beats: B("idle angry", [1.0, "cheer angry talk wag"]) },
          { who: "protester3", x: -0.2, beats: B("cheer angry", [2.2, "cheer angry talk hop"], [5.4, "point angry talk"]) },
          { who: "worker", x: 1.0, z: 0.15, flip: true, beats: B("hips angry", [0.8, "point angry talk wag"], [4.8, "cheer angry"]) },
          { who: "driver3", x: 2.2, flip: true, beats: B("idle angry", [1.6, "cheer angry wag"]) },
        ],
        cams: [[0, "wide"], [2.9, "low"], [5.4, "push"]],
      } },
    // "and took the people inside hostage."
    { a: c[1], type: "duo", slug: "ARCHIVE 02 // INSIDE THE EMBASSY",
      p: {
        L: { who: "protester3", wall: IRAN, light: "#ffb080", beats: B("point angry yaw=0.45", [0.4, "point angry talk wag"]) },
        R: { who: "blind2", wall: US, flag: "usa", beats: B("cheer sad yaw=0.45", [1.0, "cheer weary"]) },
        cams: [[0, "two"]],
      } },
    // "They planned to stay for a few days. It lasted four hundred and forty-four."
    { a: c[2], type: "stage", slug: "ARCHIVE 02 // INSIDE THE EMBASSY",
      p: { a: { who: "protester", beats: B("hips smug yaw=0.3", [0.5, "hold smug talk"], [r(3, 2, 0.7), "spread shocked dur=0.5"]) }, wall: "#3a2a26", stamp: { text: "444 DAYS", at: r(3, 2, 0.6), ...STAGE_R }, cams: [[0, "wide"]] } },
    // "How did a student protest help bring down an American president?"
    { a: c[4], type: "stage", slug: "ARCHIVE 03 // THE QUESTION",
      p: { a: { who: "carter", beats: B("idle weary yaw=0.3", [0.6, "spread shocked"], [2.2, "hold suspicious"]) }, wall: "#1c2436", light: "#c8d8ff", glyph: { ch: "?", at: 0.3 }, cams: [[0, "wide"], [2.1, "wide"]] } },

    // ---------------------------------------------------------------- the Shah
    // "It began with a sick man."
    { a: c[5], type: "stage", slug: "ARCHIVE 04 // THE EXILE",
      p: { a: { who: "shah", beats: B("idle weary yaw=0.3", [0.6, "facepalm weary pitch=0.4"]) }, wall: "#24302a", light: "#dfe6ff", cams: [[0, "close"]] } },
    // "In January 1979, the Shah of Iran had fled a revolution."
    { a: c[6], type: "office", slug: "ARCHIVE 04 // THE EXILE",
      lts: [{ title: "Mohammad Reza Shah", slug: "LEFT IRAN 16 JANUARY 1979", at: 0.5, out: 4.6 }],
      p: {
        a: { who: "shah", beats: B("hold suspicious yaw=0.3", [1.4, "spread shocked dur=0.5"], [3.0, "facepalm weary pitch=0.3"]) },
        visitors: [{ who: "officer", side: "R", enter: 0.7, beats: B("idle shocked yaw=0.4", [1.8, "point shocked talk"]) }],
        flag: "iranShah", wall: "#3a4a3a", phone: [[0.2, 1.8]],
        cams: [[0, "room"], [2.8, "low"]],
      } },
    // "He moved from country to country,"
    { a: c[7], type: "map", p: {
      sheet: "world", center: [-22, 34], look: [-22, 33], from: { h: 19, back: 19.5, side: 0.8, fov: 37, roll: 3 }, to: { h: 18, back: 18.6, side: 0, fov: 36, roll: 1 },
      routes: [{ a: PLACE.tehran, b: PLACE.aswan, at: 0.0, dur: 0.35, lift: 0.1 }, { a: PLACE.aswan, b: MARRAKESH, at: 0.35, dur: 0.35, lift: 0.12 }, { a: MARRAKESH, b: NASSAU, at: 0.7, dur: 0.45, lift: 0.14 }, { a: NASSAU, b: MEXICO, at: 1.1, dur: 0.3, lift: 0.1 }],
      pins: [{ p: PLACE.tehran, text: "Tehran", at: 0 }, { p: PLACE.aswan, text: "Egypt", at: 0.3, color: INK }, { p: MARRAKESH, text: "Morocco", at: 0.65, color: INK }, { p: NASSAU, text: "Bahamas", at: 1.1, color: INK }],
      slug: "ARCHIVE 05 // COUNTRY TO COUNTRY" } },
    // "and he was dying of cancer."
    { a: c[8], type: "stage", slug: "ARCHIVE 05 // COUNTRY TO COUNTRY",
      p: { a: { who: "shah", beats: B("idle sad yaw=0.3 pitch=0.3", [0.6, "idle weary pitch=0.5"]) }, wall: "#1c2230", light: "#b8c8ff", cams: [[0, "wide"]] } },
    // "Powerful friends in America, Henry Kissinger among them, urged President Carter to let him in."
    { a: c[9], type: "duo", slug: "ARCHIVE 06 // THE PRESSURE",
      lts: [{ title: "Henry Kissinger", slug: "FORMER SECRETARY OF STATE", at: 1.5, out: 3.6 }, { title: "Jimmy Carter", slug: "PRESIDENT OF THE UNITED STATES", at: 4.0, out: 5.8 }],
      p: {
        L: { who: "kissinger", wall: "#3a3040", light: "#ffd0a0", beats: B("hold neutral yaw=0.45", [0.6, "hold smug talk"], [2.6, "point neutral talk wag"]) },
        R: { who: "carter", wall: US, flag: "usa", light: "#b8c8ff", beats: B("idle suspicious yaw=0.45", [3.2, "hips weary"], [4.6, "facepalm weary pitch=0.3"]) },
        cams: [[0, "arc"], [3.9, "closeR"]],
      } },
    // "Carter feared what might happen to his embassy. But in October, he said yes."
    { a: c[10], type: "office", slug: "ARCHIVE 07 // WASHINGTON, OCTOBER 1979",
      p: {
        a: { who: "carter", beats: B("hold suspicious yaw=0.3", [0.8, "spread weary talk"], [r(11, 10, 0.2), "idle weary"], [r(11, 10, 0.9), "hold neutral nod"]) },
        flag: "usa", wall: "#2a3040",
        stamp: { text: "ADMITTED", at: r(11, 10, 0.9), ...BESIDE },
        cams: [[0, "push"], [r(11, 10), "low"]],
      } },

    // ---------------------------------------------------------------- Tehran reacts
    // "In Tehran, the news landed like a bomb."
    { a: c[12], type: "crowd", slug: "ARCHIVE 08 // TEHRAN",
      p: {
        wall: "#4a3028", light: "#ff9a60", fire: true,
        people: [
          { who: "worker", x: -2.0, beats: B("idle shocked", [0.7, "cheer angry talk hop"]) },
          { who: "protester2", x: -0.7, z: 0.1, beats: B("spread shocked", [0.9, "point angry talk wag"]) },
          { who: "cleric", x: 0.6, beats: B("idle shocked", [0.6, "point angry talk"]) },
          { who: "protester", x: 1.9, z: 0.1, flip: true, beats: B("hips angry", [0.8, "cheer angry talk wag"]) },
        ],
        cams: [[0, "low"]],
      } },
    // "Iranians remembered 1953, when America helped the Shah take back his throne."
    { a: c[13], type: "duo", slug: "ARCHIVE 09 // FLASHBACK, 1953",
      lts: [{ title: "August 1953", slug: "A COUP WITH CIA HELP", at: 0.6, out: 5.2 }],
      p: {
        L: { who: "kermit", wall: US, flag: "usa", beats: B("hold smug yaw=0.45", [1.6, "point smug talk"], [3.6, "hips smug"]) },
        R: { who: "shahYoung", wall: IRAN, flag: "iranShah", light: "#ffd0a0", beats: B("idle weary yaw=0.45", [2.8, "hips smug"], [4.0, "cheer happy wag"]) },
        cams: [[0, "arc"], [3.6, "closeR"]],
      } },
    // "Many were sure it was about to happen again."
    { a: c[14], type: "stage", slug: "ARCHIVE 10 // AGAIN?",
      p: { a: { who: "protester2", beats: B("hold suspicious yaw=0.3", [0.7, "spread shocked talk"]) }, wall: "#3a2a26", light: "#ffc890", cams: [[0, "close"]] } },
    // "So a group of students made a plan. They would occupy the embassy, and make the world listen."
    { a: c[15], type: "hall", slug: "ARCHIVE 11 // THE STUDENTS' PLAN",
      lts: [{ title: "The students", slug: "FROM TEHRAN'S UNIVERSITIES", at: 0.5, out: 4.6 }],
      p: {
        acts: [
          { who: "protester", beats: B("idle suspicious yaw=0.3", [1.0, "hold smug nod"], [r(16, 15, 1.4), "cheer angry"]) },
          { who: "protester3", beats: B("hips neutral", [0.5, "point neutral talk"], [r(16, 15, 0.3), "point angry talk wag"]) },
          { who: "protester2", beats: B("idle neutral yaw=-0.3", [1.6, "hold suspicious"], [r(16, 15, 1.7), "point angry"]) },
        ],
        wall: "#3a2a26", emblem: "#c8322c",
        stamp: { text: "OCCUPY", at: r(16, 15, 0.8) },
        cams: [[0, "truck"], [r(16, 15), "low"]],
      } },

    // ---------------------------------------------------------------- the takeover
    // "Sixty-six Americans were seized. Some were blindfolded, and paraded before the cameras."
    { a: c[17], type: "crowd", slug: "ARCHIVE 12 // THE HOSTAGES",
      lts: [{ title: "66 Americans", slug: "SEIZED IN TEHRAN", at: 0.4, out: 4.6 }],
      p: {
        wall: "#3a3230", light: "#e8d8c0",
        people: [
          { who: "protester3", x: -2.5, beats: B("hips angry", [0.7, "point angry talk"], [3.2, "cheer angry wag"]) },
          { who: "blind1", x: -1.2, z: 0.15, beats: B("idle sad", [1.6, "idle weary pitch=0.3"]) },
          { who: "blind2", x: 0.0, beats: B("idle weary", [2.2, "idle sad pitch=0.3"]) },
          { who: "blind3", x: 1.2, z: 0.15, beats: B("idle sad", [2.9, "idle weary"]) },
          { who: "protester", x: 2.5, flip: true, beats: B("idle angry", [1.1, "point angry talk wag"]) },
        ],
        cams: [[0, "push"], [r(18, 17), "low"]],
      } },
    // "By most accounts, Ayatollah Khomeini had not been told. But when he saw the cheering crowds, he gave the students his blessing."
    { a: c[19], type: "office", slug: "ARCHIVE 13 // QOM",
      lts: [{ title: "Ayatollah Khomeini", slug: "LEADER OF THE REVOLUTION", at: 0.5, out: 3.6 }],
      p: {
        a: { who: "khomeini", beats: B("idle suspicious yaw=0.3", [1.2, "hold suspicious"], [r(20, 19, 1.5), "hold neutral nod"], [r(20, 19, 2.6), "hold smug talk nod"]) },
        visitors: [{ who: "cleric", side: "R", enter: 0.5, beats: B("hold neutral yaw=0.4", [1.5, "point neutral talk"], [r(20, 19, 0.8), "cheer happy"]) }],
        flag: "iran79", wall: "#33403a",
        stamp: { text: "APPROVED", at: r(20, 19, 2.7), ...BESIDE },
        cams: [[0, "room"], [r(20, 19, 1.4), "low"]],
      } },
    // "Two days later, Iran's moderate prime minister resigned."
    { a: c[21], type: "stage", slug: "ARCHIVE 14 // 6 NOVEMBER 1979",
      lts: [{ title: "Mehdi Bazargan", slug: "PRIME MINISTER", at: 0.4, out: 3.3 }],
      p: { a: { who: "bazargan", beats: B("hold weary yaw=0.3", [1.0, "spread weary talk"], [2.3, "idle sad pitch=0.3"]) }, wall: "#2a3a34", light: "#dfe6ff", stamp: { text: "RESIGNED", at: 2.4, ...STAGE_R }, cams: [[0, "wide"]] } },
    // "The hard-liners were now in charge."
    { a: c[22], type: "hall", slug: "ARCHIVE 14 // 6 NOVEMBER 1979",
      p: {
        acts: [
          { who: "cleric", beats: B("hold smug yaw=0.3", [0.8, "hold smug nod"]) },
          { who: "khomeini", beats: B("idle neutral", [0.6, "point neutral talk"]) },
          { who: "protester3", beats: B("hips smug yaw=-0.3", [1.0, "cheer angry"]) },
        ],
        wall: "#23302a", flag: "iran79", emblem: "#4a8a5a",
        cams: [[0, "low"]],
      } },

    // ---------------------------------------------------------------- the standoff
    // "The students had one demand: send back the Shah. Carter refused."
    { a: c[23], type: "duo", slug: "ARCHIVE 15 // THE DEMAND",
      p: {
        L: { who: "protester", wall: IRAN, flag: "iran79", light: "#ffb080", beats: B("hips angry yaw=0.45", [0.4, "point angry talk"], [1.7, "point angry talk wag stomp"]) },
        R: { who: "carter", wall: US, flag: "usa", light: "#b8c8ff", beats: B("idle suspicious yaw=0.45", [1.9, "hips weary"], [r(24, 23, 0.2), "point neutral talk"]) },
        stamp: { text: "NO", at: r(24, 23, 0.35), p: [0.3, 1.2, 0.3], w: 0.55 },
        cams: [[0, "closeL"], [1.7, "two"]],
      } },
    // "He stopped buying Iranian oil, and froze billions of dollars of Iranian money."
    { a: c[25], type: "office", slug: "ARCHIVE 16 // WASHINGTON, NOVEMBER 1979",
      lts: [{ title: "Sanctions", slug: "OIL BANNED 12 NOV // ASSETS FROZEN 14 NOV", at: 0.4, out: 4.4 }],
      p: {
        a: { who: "carter", beats: B("hips angry yaw=0.3", [0.5, "point angry talk"], [2.4, "hold neutral talk"], [3.4, "hips neutral"]) },
        flag: "usa", wall: "#2a3040", bills: [0.3, 2.2],
        stamp: { text: "FROZEN", at: 3.0, ...BESIDE },
        cams: [[0, "desk"], [2.2, "low"]],
      } },
    // "Thirteen hostages, all of them women or African Americans, were set free. The rest were not."
    { a: c[26], type: "crowd", slug: "ARCHIVE 17 // NOVEMBER 1979",
      lts: [{ title: "Thirteen go home", slug: "19 AND 20 NOVEMBER 1979", at: 0.5, out: 4.4 }],
      p: {
        wall: "#2a3448", light: "#ffd9a8",
        people: [
          { who: "hostageW", x: -1.8, beats: B("idle weary", [1.0, "spread happy"], [2.8, "cheer happy wag"]) },
          { who: "hostageW2", x: -0.5, z: 0.15, beats: B("idle neutral", [1.6, "hold happy"], [3.2, "cheer happy"]) },
          { who: "freed", x: 0.8, beats: B("idle weary", [1.3, "spread happy talk"], [3.5, "cheer happy hop"]) },
          { who: "freed2", x: 2.0, z: 0.15, flip: true, beats: B("idle neutral", [2.0, "cheer happy wag"]) },
        ],
        cams: [[0, "wide"], [2.7, "push"]],
      } },
    { a: c[27], type: "stage", slug: "ARCHIVE 17 // NOVEMBER 1979",
      p: { a: { who: "blind1", beats: B("idle sad yaw=0.2 pitch=0.3", [0.7, "idle weary pitch=0.4"]) }, wall: "#1c1a22", light: "#b8c8ff", cams: [[0, "wide"]] } },

    // ---------------------------------------------------------------- the Canadian caper
    // "But not everyone had been caught. Six Americans had slipped away, and were hiding with Canadian diplomats."
    { a: c[28], type: "duo", slug: "ARCHIVE 18 // THE SIX",
      lts: [{ title: "Six in hiding", slug: "SHELTERED BY CANADA'S DIPLOMATS", at: r(29, 28, 0.4), out: 5.9 }],
      p: {
        L: { who: "driver", wall: "#2a2a34", light: "#c8d0ff", beats: B("idle shocked yaw=0.45", [0.8, "hold suspicious"], [r(29, 28, 1.6), "spread weary talk"]) },
        R: { who: "canadian", wall: "#4a2a2a", flag: "canada", light: "#ffd0a0", beats: B("idle suspicious yaw=0.45", [r(29, 28, 1.2), "hold neutral nod"], [r(29, 28, 2.9), "hold happy talk"]) },
        cams: [[0, "closeL"], [r(29, 28), "arc"]],
      } },
    // "In January 1980, the CIA got them out, disguised as a film crew, scouting locations for a movie that did not exist."
    { a: c[30], type: "crowd", slug: "ARCHIVE 19 // JANUARY 1980",
      lts: [{ title: "The fake film crew", slug: "CANADIAN PASSPORTS, A CIA PLAN", at: 0.5, out: 5.2 }],
      p: {
        wall: "#2c2a44", banner: "ARGO", light: "#ffe0a0",
        people: [
          { who: "director", x: -1.9, beats: B("hips smug", [0.7, "point smug talk"], [r(31, 30, 0.4), "spread happy talk"]) },
          { who: "driver2", x: -0.6, z: 0.15, beats: B("idle weary", [1.6, "hold neutral nod"], [4.0, "hold smug"]) },
          { who: "driver", x: 0.7, beats: B("idle suspicious", [2.4, "hold smug"], [r(31, 30, 1.2), "cheer happy"]) },
          { who: "driver3", x: 2.0, z: 0.15, flip: true, beats: B("idle shocked", [2.9, "hold neutral nod"], [r(31, 30, 0.8), "hips smug"]) },
        ],
        cams: [[0, "wide"], [3.0, "low"], [r(31, 30), "push"]],
      } },

    // ---------------------------------------------------------------- the months, the raid
    // "For the others, the months dragged on."
    { a: c[32], type: "stage", slug: "ARCHIVE 20 // CAPTIVITY",
      p: { a: { who: "hostage2", beats: B("idle bored yaw=0.3", [0.8, "facepalm weary pitch=0.4"]) }, wall: "#1c1a22", light: "#b8c8ff", cams: [[0, "low"]] } },
    // "Every night, American television counted the days."
    { a: c[33], type: "chart", slug: "ARCHIVE 21 // EVERY NIGHT",
      p: {
        a: { who: "envoy", beats: B("point neutral yaw=0.5", [0.4, "point neutral talk"], [1.9, "facepalm weary pitch=0.3"]) },
        title: "DAYS IN CAPTIVITY", points: [[0, 0.06], [0.5, 0.42], [1, 0.8]], draw: [0.2, 2.1], labels: ["DAY 1", "DAY 150"], barrels: false, wall: "#1f2a44",
        cams: [[0, "wide"]],
      } },
    // "In April, Carter ran out of patience, and sent in the commandos."
    { a: c[34], type: "office", slug: "ARCHIVE 22 // APRIL 1980",
      p: {
        a: { who: "carter", beats: B("hips angry yaw=0.3", [0.6, "point angry talk stomp"], [2.4, "point neutral talk"]) },
        visitors: [{ who: "commando", side: "R", enter: 0.9, beats: B("hips neutral yaw=0.4", [2.5, "hold neutral nod"]) }],
        flag: "usa", wall: "#2a3040",
        cams: [[0, "push"], [1.9, "room"]],
      } },
    // "Eight helicopters flew toward a secret airstrip in the Iranian desert."
    { a: c[35], type: "map", p: {
      center: [55.5, 30], from: { h: 5.6, back: 5.8, side: -0.5, fov: 36, roll: -3 }, to: { h: 4.8, back: 5.0, side: 0.2, fov: 34, roll: -1 },
      fills: [{ pts: "iran", color: GREEN, op: 0.4, at: 0 }], borders: [{ pts: "iran", at: 0 }],
      routes: [{ a: NIMITZ, b: DESERT, at: 0.5, dur: 2.2, lift: 0.08 }],
      rings: [{ p: DESERT, r: 0.25, at: 2.4 }],
      pins: [{ p: NIMITZ, text: "USS Nimitz", at: 0.3, color: INK }, { p: DESERT, text: "Desert One", at: 2.3 }, { p: PLACE.tehran, text: "Tehran", at: 0.1 }],
      strips: [{ text: "OPERATION EAGLE CLAW", xy: [560, 760], at: 1.0, size: 44 }],
      slug: "ARCHIVE 23 // 24 APRIL 1980" } },
    // "They hit a wall of dust. Only five arrived fit for the mission. It needed six, so it was called off."
    { a: c[36], type: "stage", slug: "ARCHIVE 24 // DESERT ONE", 
      p: {
        a: { who: "commando", beats: B("idle shocked yaw=0.4", [0.5, "facepalm shocked pitch=0.2"], [1.8, "spread weary talk"], [r(37, 36, 0.4), "idle weary pitch=0.3"]) },
        wall: "#7a5a34", floor: "#8a6a40", light: "#ffc070",
        stamp: { text: "5 OF 8", at: 2.0, out: r(37, 36), ...STAGE_R },
        cams: [[0, "wide"], [r(37, 36), "close"]],
      } },
    // "Then, in the dark, a helicopter struck a transport plane. Eight American servicemen were killed."
    { a: c[38], type: "crowd", slug: "ARCHIVE 24 // DESERT ONE",
      lts: [{ title: "25 April 1980", slug: "EIGHT SERVICEMEN KILLED", at: r(39, 38, 0.1), out: 5.2 }],
      p: {
        wall: "#1a1410", light: "#ff8a40", fire: true, 
        people: [
          { who: "commando", x: -1.4, beats: B("spread shocked", [1.4, "cheer shocked dur=0.4"], [r(39, 38, 0.2), "facepalm sad pitch=0.4"]) },
          { who: "commando2", x: 0.1, z: 0.15, beats: B("idle shocked", [1.7, "spread shocked"], [r(39, 38, 0.5), "idle sad pitch=0.4"]) },
          { who: "commando3", x: 1.6, flip: true, beats: B("idle suspicious", [1.5, "facepalm shocked"], [r(39, 38, 0.8), "idle sad pitch=0.3"]) },
        ],
        cams: [[0, "low"], [r(39, 38), "push"]],
      } },
    // "Iran scattered the hostages across the country, to stop anyone from trying again."
    { a: c[40], type: "map", p: {
      center: [53, 32.6], from: { h: 5.2, back: 5.4, side: 0.5, fov: 36, roll: 3 }, to: { h: 4.7, back: 4.9, side: -0.1, fov: 34, roll: 1 },
      fills: [{ pts: "iran", color: GREEN, op: 0.45, at: 0 }], borders: [{ pts: "iran", at: 0 }],
      routes: [{ a: PLACE.tehran, b: TABRIZ, at: 0.6 }, { a: PLACE.tehran, b: ISFAHAN, at: 0.9 }, { a: PLACE.tehran, b: SHIRAZ, at: 1.2 }, { a: PLACE.tehran, b: MASHHAD, at: 1.5 }],
      pins: [{ p: PLACE.tehran, text: "Tehran", at: 0.2 }, { p: TABRIZ, text: "Tabriz", at: 1.3, color: INK }, { p: ISFAHAN, text: "Isfahan", at: 1.6, color: INK }, { p: SHIRAZ, text: "Shiraz", at: 1.9, color: INK }, { p: MASHHAD, text: "Mashhad", at: 2.2, color: INK }],
      strips: [{ text: "SCATTERED", xy: [1480, 780], at: 2.6, size: 50, bg: RED }],
      slug: "ARCHIVE 25 // HIDDEN" } },

    // ---------------------------------------------------------------- everything changes
    // "In July, the Shah died in Egypt. The man at the center of the crisis was gone. The hostages were not."
    { a: c[41], type: "duo", slug: "ARCHIVE 26 // CAIRO",
      lts: [{ title: "27 July 1980", slug: "THE SHAH DIES IN CAIRO", at: 0.3, out: r(42, 41, 0.4) }],
      p: {
        L: { who: "sadat", wall: "#3a3228", flag: "far", light: "#f0d8a0", beats: B("idle sad yaw=0.45", [0.9, "hold sad talk"], [3.0, "idle weary pitch=0.3"]) },
        R: { who: "blind1", wall: "#1c1a22", light: "#9fb4ff", beats: B("idle weary yaw=0.45", [r(42, 41, 2.6), "idle sad pitch=0.3"]) },
        cams: [[0, "closeL"], [r(42, 41, 2.55), "closeR"]],
      } },
    // "Then, in September, Iraq invaded Iran,"
    { a: c[43], type: "map", p: {
      center: [48.2, 31.8], from: { h: 3.8, back: 4.0, side: -0.5, fov: 36, roll: -4 }, to: { h: 3.3, back: 3.5, side: 0.1, fov: 34, roll: -1 },
      fills: [{ pts: "iraq", color: "#6a5a2a", op: 0.4, at: 0 }, { pts: "iran", color: GREEN, op: 0.4, at: 0 }, { pts: SHAPE.khuzestan, color: RED, op: 0.55, at: 1.0 }],
      borders: [{ pts: "iran", at: 0 }],
      routes: [{ a: [46.2, 31.6], b: PLACE.ahvaz, at: 0.5, dur: 0.6 }, { a: PLACE.basra, b: PLACE.khorramshahr, at: 0.7, dur: 0.5 }, { a: [45.2, 33.2], b: [46.6, 33.6], at: 0.9, dur: 0.5 }],
      strips: [{ text: "22 SEPTEMBER 1980", xy: [960, 320], at: 0.5, size: 48, bg: RED }],
      slug: "ARCHIVE 27 // IRAQ INVADES" } },
    // "and Tehran badly needed its frozen money."
    { a: c[44], type: "office", slug: "ARCHIVE 28 // TEHRAN",
      p: {
        a: { who: "cleric", beats: B("facepalm weary yaw=0.3 pitch=0.3", [0.8, "spread shocked talk"]) },
        flag: "iranIR", wall: "#33403a", bills: [0, 1.8], phone: [[0.2, 1.6]],
        cams: [[0, "desk"]],
      } },
    // "In November, exactly one year after the embassy fell, Americans voted."
    { a: c[45], type: "crowd", slug: "ARCHIVE 29 // 4 NOVEMBER 1980",
      p: {
        wall: "#2a3448", banner: "VOTE HERE", light: "#ffe0b0",
        people: [
          { who: "driver2", x: -2.0, beats: B("hips angry", [1.0, "hold angry talk"]) },
          { who: "driver3", x: -0.7, z: 0.15, beats: B("idle weary", [1.6, "point angry talk"]) },
          { who: "driver", x: 0.6, beats: B("idle suspicious", [2.2, "hold neutral nod"]) },
          { who: "hostageW2", x: 1.9, z: 0.15, flip: true, beats: B("idle bored", [2.8, "point angry talk wag"]) },
        ],
        cams: [[0, "wide"], [2.3, "low"]],
      } },
    // "Carter lost in a landslide to Ronald Reagan."
    { a: c[46], type: "duo", slug: "ARCHIVE 29 // 4 NOVEMBER 1980",
      lts: [{ title: "Ronald Reagan", slug: "WINS 44 OF 50 STATES", at: 1.0, out: 2.7 }],
      p: {
        L: { who: "carter", wall: "#2a2c38", light: "#9fb4ff", beats: B("idle weary yaw=0.45", [0.5, "facepalm sad pitch=0.4"]) },
        R: { who: "reagan", wall: "#5a2428", flag: "usa", light: "#ffd9a8", beats: B("hips smug yaw=0.45", [1.0, "cheer happy wag"]) },
        cams: [[0, "two"]],
      } },

    // ---------------------------------------------------------------- the deal
    // "Algeria carried messages between two governments that refused to meet."
    { a: c[47], type: "hall", slug: "ARCHIVE 30 // THE GO-BETWEEN",
      p: {
        acts: [
          { who: "diplomatUS", beats: B("hips suspicious yaw=-0.4", [2.6, "hips angry"]) },
          { who: "algerian", beats: B("hold neutral", [0.6, "hold neutral talk yaw=-0.4"], [2.2, "hold neutral talk yaw=0.4"]) },
          { who: "cleric", beats: B("hips suspicious yaw=0.4", [2.9, "hips angry"]) },
        ],
        wall: "#24402e", flag: "algeria", emblem: "#4a9a6a",
        cams: [[0, "wide"]],
      } },
    // "On January 19th, 1981, they had a deal: the hostages, for nearly eight billion dollars of Iran's own money."
    { a: c[48], type: "hall", slug: "ARCHIVE 31 // ALGIERS",
      lts: [{ title: "The Algiers Accords", slug: "19 JANUARY 1981", at: 0.4, out: 6.8 }],
      p: {
        acts: [
          { who: "diplomatUS", beats: B("idle neutral yaw=0.3", [1.6, "hold neutral nod"], [r(49, 48, 1.4), "hold weary talk"]) },
          { who: "algerian", beats: B("hold neutral", [0.8, "spread happy talk"], [r(49, 48, 0.4), "hold smug nod"]) },
          { who: "cleric", beats: B("idle suspicious yaw=-0.3", [2.4, "hold neutral nod"], [r(49, 48, 2.2), "hold smug"]) },
        ],
        wall: "#24402e", flag: "algeria", emblem: "#4a9a6a",
        stamp: { text: "$8 BILLION", at: r(49, 48, 1.3) },
        cams: [[0, "truck"], [r(49, 48), "low"]],
      } },
    // "The next day, Reagan took the oath of office."
    { a: c[50], type: "stage", slug: "ARCHIVE 32 // WASHINGTON, 20 JANUARY 1981",
      p: { a: { who: "reagan", beats: B("point neutral yaw=0.3", [0.5, "point neutral talk"], [1.8, "cheer happy wag"]) }, wall: "#23407e", light: "#ffe6c0", cams: [[0, "wide"]] } },
    // "Minutes later, the hostages flew out of Tehran."
    { a: c[51], type: "map", p: {
      sheet: "world", center: [28, 38], look: [28, 37], from: { h: 11.5, back: 12, side: 0.6, fov: 36, roll: 3 }, to: { h: 10.6, back: 11.1, side: -0.1, fov: 34, roll: 1 },
      routes: [{ a: PLACE.tehran, b: ALGIERS, at: 0.5, dur: 1.8, lift: 0.14 }],
      pins: [{ p: PLACE.tehran, text: "Tehran", at: 0.2 }, { p: ALGIERS, text: "Algiers", at: 2.1, color: INK }],
      strips: [{ text: "AFTER 444 DAYS", xy: [960, 300], at: 0.8, size: 52, bg: GOLD, fg: "#14100c" }],
      slug: "ARCHIVE 33 // FREE" } },
    // "Fifty-two Americans were finally going home. They were welcomed as heroes."
    { a: c[52], type: "crowd", slug: "ARCHIVE 34 // HOME",
      lts: [{ title: "52 Americans", slug: "FREE AFTER 444 DAYS", at: 0.4, out: 2.9 }],
      p: {
        wall: "#2a3448", banner: "WELCOME HOME", light: "#ffd890",
        people: [
          { who: "driver2", x: -2.6, beats: B("hips happy", [0.7, "cheer happy hop"]) },
          { who: "hostage", x: -1.3, z: 0.15, beats: B("idle weary", [0.9, "spread crying"], [r(53, 52, 0.2), "cheer happy wag"]) },
          { who: "hostage2", x: 0.0, beats: B("idle weary", [1.2, "cheer happy"], [r(53, 52, 0.4), "cheer happy hop"]) },
          { who: "hostageW", x: 1.3, z: 0.15, beats: B("idle sad", [0.6, "spread happy"], [r(53, 52, 0.6), "cheer happy wag"]) },
          { who: "driver3", x: 2.6, flip: true, beats: B("idle happy", [0.4, "cheer happy wag"]) },
        ],
        cams: [[0, "wide"], [2.2, "push"]],
      } },

    // ---------------------------------------------------------------- the shadow
    // "But the two countries never made peace. There has been no American embassy in Tehran since."
    { a: c[54], type: "duo", slug: "ARCHIVE 35 // NO PEACE",
      p: {
        L: { who: "diplomatUS", wall: US, flag: "usa", beats: B("hips suspicious yaw=0.45", [1.0, "point angry talk"]) },
        R: { who: "cleric", wall: IRAN, flag: "iranIR", light: "#ffd0a0", beats: B("hips suspicious yaw=0.45", [1.4, "point angry talk"]) },
        cams: [[0, "two"]],
      } },
    { a: c[55], type: "map", p: {
      center: [51.4, 35.2], grade: "charcoal", from: { h: 3.6, back: 3.8, side: -0.4, fov: 36, roll: -4 }, to: { h: 3.0, back: 3.2, side: 0.1, fov: 34, roll: -1 },
      rings: [{ p: PLACE.tehran, r: 0.3, at: 0.5, color: "#e0262e" }],
      pins: [{ p: PLACE.tehran, text: "Tehran", at: 0.2 }],
      strips: [{ text: "NO US EMBASSY", xy: [1400, 720], at: 0.9, size: 50, bg: RED }],
      tags: [{ text: "Ties cut April 1980", xy: [1400, 800], at: 1.5 }],
      slug: "ARCHIVE 36 // SINCE 1979" } },
    // "The old building is a museum now, with anti-American murals on its walls."
    { a: c[56], type: "crowd", slug: "ARCHIVE 37 // THE OLD EMBASSY",
      p: {
        wall: "#5a4a3a", banner: "MUSEUM", light: "#ffe6c0",
        people: [
          { who: "protester2", x: -1.5, beats: B("hold neutral", [1.2, "point neutral talk"]) },
          { who: "driver", x: 0.1, z: 0.15, beats: B("idle neutral", [1.8, "hold suspicious nod"]) },
          { who: "canadian", x: 1.6, flip: true, beats: B("idle bored", [2.4, "spread shocked"]) },
        ],
        cams: [[0, "wide"], [2.2, "push"]],
      } },
    // "One side remembers 1979. The other remembers 1953. And neither has forgotten."
    { a: c[57], type: "duo", slug: "ARCHIVE 38 // TWO MEMORIES",
      lts: [{ title: "1979", slug: "THE EMBASSY", at: 0.4, out: 2.6 }, { title: "1953", slug: "THE COUP", at: 3.4, out: 5.6 }],
      p: {
        L: { who: "hostage", wall: US, flag: "usa", beats: B("hips weary yaw=0.45", [0.8, "hold sad talk"], [r(58, 57, 0.2), "hips angry"]) },
        R: { who: "protester3", wall: IRAN, flag: "iranIR", light: "#ffd0a0", beats: B("hips suspicious yaw=0.45", [3.6, "point angry talk"], [r(58, 57, 0.5), "hips angry"]) },
        cams: [[0, "closeL"], [3.05, "closeR"], [r(58, 57), "crane"]],
      } },
  ],
};
