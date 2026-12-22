// The series cast: one drawn family, told apart by hair, hats and clothes. Real people are caricatures in this style
// and are always named in a lower third.
type Ch = Record<string, unknown>;
const robe = (color: string, accent = "#d9b24a"): Ch => ({ type: "robe", color, accent, plain: true });
const suit = (color: string, accent = "#c8322c"): Ch => ({ type: "suit", color, accent });
const uniform = (color: string, accent = "#d9b24a"): Ch => ({ type: "uniform", color, accent });

export const PEOPLE: Record<string, Ch> = {
  // leaders
  saddam: { hair: "side", hairColor: "#2e2219", facial: "walrus", outfit: { ...suit("#37353b", "#8f8b82"), db: true } },
  saddamUni: { hair: "side", hairColor: "#2e2219", facial: "walrus", hat: "beret", hatColor: "#2e3a26", outfit: uniform("#4a5a3a") },
  khomeini: { hair: "none", hat: "turban", hatColor: "#1c1a1e", beard: true, hairColor: "#e8e4dc", facial: "big", outfit: robe("#24222a", "#4a4650") },
  shah: { hair: "side", hairColor: "#8a847c", outfit: uniform("#2f3a52") },
  nasser: { hair: "side", hairColor: "#3a3a3e", facial: "moustache", outfit: suit("#2e3440", "#6a7a8a") },
  eden: { hair: "side", hairColor: "#9a948c", facial: "moustache", outfit: suit("#3a3a44", "#c8322c") },
  mollet: { hair: "short", hairColor: "#5a4a3a", glasses: true, outfit: suit("#2f3f6a", "#c8322c") },
  benGurion: { hair: "sides", hairColor: "#f0ede6", outfit: suit("#6a6a60", "#3a6ab0") },
  dayan: { hair: "short", hairColor: "#2a2420", outfit: uniform("#6a6a48"), glasses: false },
  eshkol: { hair: "none", hairColor: "#c8c2b8", glasses: true, outfit: suit("#3a3e48", "#3a6ab0") },
  hussein: { hair: "short", hairColor: "#2a2420", facial: "moustache", outfit: uniform("#5a5a40") },
  sadat: { hair: "short", hairColor: "#2a2420", facial: "moustache", outfit: suit("#3a3530", "#d9b24a") },
  assad: { hair: "short", hairColor: "#3a3a3e", facial: "moustache", outfit: suit("#2e3440", "#c8322c") },
  faisal: { hair: "none", hat: "ghutra", facial: "moustache", hairColor: "#3a3a3e", outfit: robe("#2a2620") },
  nixon: { hair: "side", hairColor: "#3a3026", outfit: suit("#2a3a5a", "#c8322c") },
  mosaddegh: { hair: "sides", hairColor: "#d8d2c8", outfit: suit("#5a5248", "#6a5a3a") },
  kermit: { hair: "side", hairColor: "#4a3a2a", glasses: true, outfit: suit("#6a5a44", "#2a3f7a") },
  shahYoung: { hair: "side", hairColor: "#2a2420", outfit: uniform("#2f3a52") },
  kissinger: { hair: "curly", hairColor: "#6a5a4a", glasses: true, outfit: suit("#33363f", "#3a5a9a") },
  meir: { hair: "long", hairColor: "#a8a29a", outfit: suit("#4a4654", "#8a8a9a") },
  dutch: { hair: "side", hairColor: "#c9a45a", glasses: true, outfit: suit("#3a4a5a", "#e07a20") },
  eisenhower: { hair: "none", hairColor: "#d8d2c8", outfit: suit("#4a4a52", "#2a3f7a") },
  sovietPaper: { hair: "sides", hairColor: "#8a8a90", outfit: suit("#4a4650", "#a82020"), prop: "paper" },
  khomeiniMic: { hair: "none", hat: "turban", hatColor: "#1c1a1e", beard: true, hairColor: "#e8e4dc", facial: "big", outfit: robe("#24222a", "#4a4650"), prop: "mic" },
  // types
  officer: { hair: "short", hairColor: "#2a2420", facial: "moustache", hat: "cap", hatColor: "#3a4a3a", outfit: uniform("#4a5a3a") },
  officer2: { hair: "short", hairColor: "#4a3a2a", hat: "cap", hatColor: "#3a4a3a", outfit: uniform("#3f4f36") },
  soldier: { hair: "short", hairColor: "#2a2420", hat: "helmet", hatColor: "#4a5a3a", outfit: uniform("#556b3f") },
  diplomatUS: { hair: "side", hairColor: "#b9b3ad", outfit: suit("#243a66") },
  diplomatUK: { hair: "side", hairColor: "#6a5a4a", hat: "tophat", hatColor: "#1a1a1e", outfit: suit("#2a2a30") },
  diplomatFR: { hair: "short", hairColor: "#3a2a20", facial: "moustache", outfit: suit("#2f3f6a") },
  soviet: { hair: "sides", hairColor: "#8a8a90", outfit: suit("#4a4650", "#a82020") },
  envoy: { hair: "short", hairColor: "#6a4a2a", outfit: suit("#3b3540", "#6ec1ff") },
  sheikh: { hair: "none", hat: "ghutra", facial: "moustache", hairColor: "#2a2018", outfit: robe("#3a2c28") },
  sheikh2: { hair: "none", hat: "ghutra", facial: "big", hairColor: "#4a3a2a", outfit: robe("#e8e2d6", "#a89a7a") },
  cleric: { hair: "none", hat: "turban", hatColor: "#f0ece4", beard: true, hairColor: "#5a4a3a", outfit: robe("#3a3428", "#6a6050") },
  worker: { hair: "short", hairColor: "#2a2420", facial: "moustache", hat: "cap", hatColor: "#5a3a2a", outfit: { type: "hoodie", color: "#4a5a6a", accent: "#c8322c" } },
  protester: { hair: "curly", hairColor: "#1a1410", facial: "moustache", outfit: { type: "hoodie", color: "#5a4a3a", accent: "#c8322c" }, prop: "paper" },
  protester2: { hair: "long", hairColor: "#1a1410", outfit: robe("#1c1a1e", "#3a3640"), prop: "paper" },
  protester3: { hair: "short", hairColor: "#2a2018", beard: true, outfit: { type: "hoodie", color: "#3a4a3a", accent: "#d9b24a" }, prop: "flag" },
  driver: { hair: "side", hairColor: "#6a4a2a", outfit: suit("#5a4a3a", "#d9b24a") },
  driver2: { hair: "bun", hairColor: "#8a5a2a", outfit: { type: "hoodie", color: "#6a3a3a", accent: "#f2c23a" } },
  driver3: { hair: "short", hairColor: "#3a2a1a", glasses: true, hat: "cap", hatColor: "#2a3f7a", outfit: { type: "hoodie", color: "#2a4a6a", accent: "#fff" } },
  oilman: { hair: "none", hat: "ghutra", facial: "moustache", hairColor: "#2a2018", outfit: robe("#e8e2d6", "#a89a7a"), prop: "paper" },
};
