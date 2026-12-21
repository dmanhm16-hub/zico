// The cast of the five films, as drawn-rig specs (the same cut-out style as the Gulf film).
import { CAST } from "../gulf/DarkFilm";

export const CAST_FILMS: Record<string, Record<string, unknown>> = {
  // Falklands 1982
  galtieri: { hair: "side", hairColor: "#5a524c", hat: "cap", hatColor: "#3f4a36", outfit: { type: "uniform", color: "#4b5a3e", accent: "#d9b25a", medals: true } },
  thatcher: { hair: "curly", hairColor: "#c79a5c", outfit: { type: "suit", color: "#1f3a7a", accent: "#e8e2d0", plain: true } },
  anaya: { hair: "short", hairColor: "#3a3430", hat: "cap", hatColor: "#1c2236", outfit: { type: "uniform", color: "#202a44", accent: "#d9b25a", medals: true } },
  lami: { hair: "side", hairColor: "#6a625a", hat: "cap", hatColor: "#2a3e5a", glasses: true, outfit: { type: "uniform", color: "#34506e", accent: "#d9b25a", medals: true } },
  argSoldier: { hair: "none", hat: "helmet", hatColor: "#4f5a3c", outfit: { type: "uniform", color: "#56603f", accent: "#2a2a24" } },
  // Crimea 2014
  putin: { hair: "short", hairColor: "#b9a58c", outfit: { type: "suit", color: "#262a33", accent: "#8f1c1c" } },
  putinPen: { hair: "short", hairColor: "#b9a58c", prop: "pen", outfit: { type: "suit", color: "#262a33", accent: "#8f1c1c" } },
  yanukovych: { hair: "side", hairColor: "#6b5d50", outfit: { type: "suit", color: "#3f4250", accent: "#1f5fbf" } },
  greenman: { hair: "none", hat: "helmet", hatColor: "#3a4434", glasses: true, outfit: { type: "uniform", color: "#465238", accent: "#2a2e24", plain: true } },
  // Cuba 1962
  kennedy: { hair: "side", hairColor: "#8a5634", outfit: { type: "suit", color: "#2a3140", accent: "#28407a" } },
  khrushchev: { hair: "none", hairColor: "#9a9690", outfit: { type: "suit", color: "#3a3940", accent: "#a82020", medals: true } },
  castro: { hair: "short", hairColor: "#231a14", beard: true, hat: "cap", hatColor: "#4f5a3c", outfit: { type: "uniform", color: "#56603f", accent: "#2a2a24" } },
  // Afghanistan 1979
  brezhnev: { hair: "side", hairColor: "#4a4644", outfit: { type: "suit", color: "#35343a", accent: "#a82020", medals: true, db: true } },
  amin: { hair: "side", hairColor: "#262022", facial: "moustache", outfit: { type: "suit", color: "#4a4440", accent: "#c8201c" } },
  taraki: { hair: "sides", hairColor: "#d8d2c8", outfit: { type: "suit", color: "#3c3a3e", accent: "#8a8a90" } },
  karmal: { hair: "side", hairColor: "#3a3432", outfit: { type: "suit", color: "#3c3e46", accent: "#c8201c" } },
  polit1: { hair: "none", hairColor: "#9a9690", glasses: true, outfit: { type: "suit", color: "#3a3940", accent: "#7a1c1c" } },
  polit2: { hair: "sides", hairColor: "#bcb6ac", outfit: { type: "suit", color: "#2e3036", accent: "#7a1c1c", medals: true } },
  rebel: { hair: "none", hat: "beret", hatColor: "#8a7a5a", beard: true, hairColor: "#2a2018", outfit: { type: "robe", color: "#6a5a44", accent: "#3a3024", plain: true } },
  sovSoldier: { hair: "none", hat: "helmet", hatColor: "#55603f", outfit: { type: "uniform", color: "#5e6a48", accent: "#a82020" } },
  // Iraq 2003
  bush: { hair: "side", hairColor: "#7c726a", outfit: { type: "suit", color: "#232c44", accent: "#b3202a" } },
  powell: { hair: "short", hairColor: "#a4a09a", prop: "vial", outfit: { type: "suit", color: "#2c2f38", accent: "#4a6a9a" } },
  inspector: { hair: "sides", hairColor: "#d8d2c8", glasses: true, outfit: { type: "suit", color: "#3b4a5a", accent: "#4b92db" } },
  kay: { hair: "short", hairColor: "#8a8680", glasses: true, outfit: { type: "suit", color: "#3a3a40", accent: "#6a6a70" } },
  usSoldier: { hair: "none", hat: "helmet", hatColor: "#b8a27a", outfit: { type: "uniform", color: "#a8946a", accent: "#5a4a30" } },
  // Korea 1950
  kim: { hair: "short", hairColor: "#1c1816", outfit: { type: "suit", color: "#3e4a3a", accent: "#c8201c" } },
  rhee: { hair: "sides", hairColor: "#e0dcd4", outfit: { type: "suit", color: "#2f3644", accent: "#1f4fa0" } },
  stalin: { hair: "short", hairColor: "#6a6460", facial: "moustache", outfit: { type: "uniform", color: "#8a8470", accent: "#c8201c", medals: true } },
  macarthur: { hair: "none", hat: "cap", hatColor: "#6a5a3a", glasses: true, outfit: { type: "uniform", color: "#a8946a", accent: "#d9b25a" } },
  mao: { hair: "side", hairColor: "#1c1816", outfit: { type: "suit", color: "#5a5e58", accent: "#5a5e58", plain: true } },
  nkSoldier: { hair: "none", hat: "cap", hatColor: "#4f5a3c", outfit: { type: "uniform", color: "#5a6240", accent: "#c8201c" } },
  gi: { hair: "none", hat: "helmet", hatColor: "#4f5a3c", outfit: { type: "uniform", color: "#5a6240", accent: "#2a2a24" } },
  // Suez 1956
  nasser: { hair: "short", hairColor: "#1c1816", facial: "moustache", outfit: { type: "suit", color: "#3a3a40", accent: "#2a7a3a" } },
  eden: { hair: "side", hairColor: "#4a4038", facial: "moustache", outfit: { type: "suit", color: "#2a2c34", accent: "#8f1c1c" } },
  mollet: { hair: "side", hairColor: "#5a5048", glasses: true, outfit: { type: "suit", color: "#30343e", accent: "#1f3fa0" } },
  bengurion: { hair: "sides", hairColor: "#f0ece4", outfit: { type: "suit", color: "#6a6a62", accent: "#3a5a9a", plain: true } },
  eisenhower: { hair: "none", outfit: { type: "suit", color: "#3a3e48", accent: "#3a5a9a" } },
  para: { hair: "none", hat: "beret", hatColor: "#8a1c2a", outfit: { type: "uniform", color: "#6a6a48", accent: "#2a2a24" } },
  // Berlin 1961
  ulbricht: { hair: "sides", hairColor: "#5a5048", beard: true, glasses: true, outfit: { type: "suit", color: "#3a3a40", accent: "#7a1c1c" } },
  eGuard: { hair: "none", hat: "helmet", hatColor: "#5a5e58", outfit: { type: "uniform", color: "#6a6e60", accent: "#2a2a24" } },
  berliner: { hair: "short", hairColor: "#6a4a2a", outfit: { type: "suit", color: "#4a4038", accent: "#8a8a90", plain: true } },
  // Prague 1968
  dubcek: { hair: "side", hairColor: "#4a3a2e", outfit: { type: "suit", color: "#3a3e46", accent: "#c8201c" } },
  czech: { hair: "curly", hairColor: "#5a3a24", outfit: { type: "suit", color: "#5a4a3a", accent: "#d8d2c8", plain: true } },
  // Gulf of Tonkin 1964
  johnson: { hair: "side", hairColor: "#8a8680", outfit: { type: "suit", color: "#2c3440", accent: "#3a5a9a" } },
  ho: { hair: "sides", hairColor: "#e8e4dc", beard: true, outfit: { type: "suit", color: "#a8946a", accent: "#a8946a", plain: true } },
  navy: { hair: "none", hat: "cap", hatColor: "#f0ece4", outfit: { type: "uniform", color: "#1c2236", accent: "#d9b25a" } },
  mcnamara: { hair: "side", hairColor: "#2a2420", glasses: true, outfit: { type: "suit", color: "#2a2c34", accent: "#6a6a70" } },
  // Iran-Iraq 1980
  khomeini: { hair: "none", hat: "ghutra", hatColor: "#141414", beard: true, hairColor: "#e8e4dc", outfit: { type: "robe", color: "#1a1a1e", accent: "#3a3a3e", plain: true } },
  shah: { hair: "side", hairColor: "#6a6460", outfit: { type: "uniform", color: "#2a3e5a", accent: "#d9b25a", medals: true } },
  basij: { hair: "short", hairColor: "#1c1816", beard: true, outfit: { type: "uniform", color: "#4a5a3a", accent: "#2a2a24", plain: true } },
  iraqSoldier: { hair: "none", hat: "helmet", hatColor: "#6a6a48", outfit: { type: "uniform", color: "#6a6a4a", accent: "#c8201c" } },
  // Georgia 2008
  saakashvili: { hair: "short", hairColor: "#2a2420", outfit: { type: "suit", color: "#2a3140", accent: "#c8201c" } },
  medvedev: { hair: "short", hairColor: "#6a5444", outfit: { type: "suit", color: "#262a33", accent: "#1c3f9a" } },
  sarkozy: { hair: "side", hairColor: "#3a3432", outfit: { type: "suit", color: "#23262e", accent: "#1f3fa0" } },
  geoSoldier: { hair: "none", hat: "helmet", hatColor: "#4a5038", outfit: { type: "uniform", color: "#56603f", accent: "#c8201c" } },
};
Object.assign(CAST, CAST_FILMS);
