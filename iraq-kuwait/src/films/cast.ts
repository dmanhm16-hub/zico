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
};
Object.assign(CAST, CAST_FILMS);
