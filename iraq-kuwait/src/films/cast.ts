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
  ulbricht: { hair: "sides", hairColor: "#5a5048", facial: "goatee", glasses: true, outfit: { type: "suit", color: "#3a3a40", accent: "#7a1c1c" } },
  eGuard: { hair: "none", hat: "helmet", hatColor: "#5a5e58", outfit: { type: "uniform", color: "#6a6e60", accent: "#2a2a24" } },
  berliner: { hair: "short", hairColor: "#6a4a2a", outfit: { type: "suit", color: "#4a4038", accent: "#8a8a90", plain: true } },
  // Prague 1968
  dubcek: { hair: "side", hairColor: "#4a3a2e", outfit: { type: "suit", color: "#3a3e46", accent: "#c8201c" } },
  czech: { hair: "curly", hairColor: "#5a3a24", outfit: { type: "suit", color: "#5a4a3a", accent: "#d8d2c8", plain: true } },
  // Gulf of Tonkin 1964
  johnson: { hair: "side", hairColor: "#8a8680", outfit: { type: "suit", color: "#2c3440", accent: "#3a5a9a" } },
  ho: { hair: "sides", hairColor: "#c4bfb8", facial: "goatee", outfit: { type: "suit", color: "#a8946a", accent: "#a8946a", plain: true } },
  navy: { hair: "none", hat: "cap", hatColor: "#f0ece4", outfit: { type: "uniform", color: "#1c2236", accent: "#d9b25a" } },
  mcnamara: { hair: "side", hairColor: "#2a2420", glasses: true, outfit: { type: "suit", color: "#2a2c34", accent: "#6a6a70" } },
  // Iran-Iraq 1980
  khomeini: { hair: "none", hat: "turban", hatColor: "#26262c", beard: "long", hairColor: "#8e9098", outfit: { type: "robe", color: "#3a3230", accent: "#1a1a1e", plain: true } },
  shah: { hair: "side", hairColor: "#6a6460", outfit: { type: "uniform", color: "#2a3e5a", accent: "#d9b25a", medals: true } },
  basij: { hair: "short", hairColor: "#1c1816", beard: true, outfit: { type: "uniform", color: "#4a5a3a", accent: "#2a2a24", plain: true } },
  iraqSoldier: { hair: "none", hat: "helmet", hatColor: "#6a6a48", outfit: { type: "uniform", color: "#6a6a4a", accent: "#c8201c" } },
  // Georgia 2008
  saakashvili: { hair: "short", hairColor: "#2a2420", outfit: { type: "suit", color: "#2a3140", accent: "#c8201c" } },
  medvedev: { hair: "short", hairColor: "#6a5444", outfit: { type: "suit", color: "#262a33", accent: "#1c3f9a" } },
  sarkozy: { hair: "side", hairColor: "#3a3432", outfit: { type: "suit", color: "#23262e", accent: "#1f3fa0" } },
  geoSoldier: { hair: "none", hat: "helmet", hatColor: "#4a5038", outfit: { type: "uniform", color: "#56603f", accent: "#c8201c" } },
  // First World War 1914
  franz: { hair: "short", hairColor: "#4a3426", facial: "big", outfit: { type: "uniform", color: "#5f7f9a", accent: "#d9b25a", medals: true } },
  princip: { hair: "short", hairColor: "#1c1816", outfit: { type: "suit", color: "#3a3438", accent: "#d8d2c8", plain: true } },
  fjoseph: { hair: "sides", hairColor: "#e8e4dc", facial: "walrus", outfit: { type: "uniform", color: "#e4e0d4", accent: "#c8202e", medals: true } },
  wilhelm: { hair: "side", hairColor: "#4a3a2e", facial: "big", outfit: { type: "uniform", color: "#4a5a5e", accent: "#d9b25a", medals: true } },
  tsar: { hair: "side", hairColor: "#6a4a2e", beard: true, outfit: { type: "uniform", color: "#4a5a42", accent: "#d9b25a", medals: true } },
  tommy: { hair: "none", hat: "helmet", hatColor: "#6a6246", outfit: { type: "uniform", color: "#7a6e4a", accent: "#2a2a24" } },
  // Poland 1939
  hitler: { hair: "side", hairColor: "#1c1614", facial: "tooth", outfit: { type: "suit", color: "#5a4a38", accent: "#1a1a1a" } },
  wehr: { hair: "none", hat: "helmet", hatColor: "#4a5250", outfit: { type: "uniform", color: "#5a6660", accent: "#2a2a24" } },
  polSoldier: { hair: "none", hat: "helmet", hatColor: "#6a6448", outfit: { type: "uniform", color: "#76704e", accent: "#2a2a24" } },
  chamberlain: { hair: "side", hairColor: "#6a6460", facial: "moustache", outfit: { type: "suit", color: "#26282e", accent: "#6a6a70" } },
  // Winter War 1939 and the East 1941
  finn: { hair: "none", hat: "helmet", hatColor: "#eef0f4", outfit: { type: "uniform", color: "#e6e9ee", accent: "#8a8f98", plain: true } },
  mannerheim: { hair: "short", hairColor: "#6a6460", facial: "moustache", hat: "cap", hatColor: "#7a8088", outfit: { type: "uniform", color: "#828a92", accent: "#d9b25a", medals: true } },
  sovWinter: { hair: "none", hat: "helmet", hatColor: "#e2e6ea", outfit: { type: "uniform", color: "#dfe3e8", accent: "#a82020", plain: true } },
  // Pearl Harbor 1941
  yamamoto: { hair: "short", hairColor: "#1c1816", hat: "cap", hatColor: "#1c2236", outfit: { type: "uniform", color: "#202a44", accent: "#d9b25a", medals: true } },
  tojo: { hair: "none", hairColor: "#1c1816", glasses: true, facial: "moustache", outfit: { type: "uniform", color: "#8a7e54", accent: "#c8201c", medals: true } },
  fdr: { hair: "side", hairColor: "#8a8680", glasses: true, outfit: { type: "suit", color: "#2c3440", accent: "#1a1a24" } },
  // Berlin Airlift 1948
  truman: { hair: "side", hairColor: "#a8a49c", glasses: true, outfit: { type: "suit", color: "#5a6070", accent: "#8f1c1c", db: true } },
  pilot: { hair: "short", hairColor: "#6a4a2a", hat: "cap", hatColor: "#6a5a3a", outfit: { type: "uniform", color: "#6a4a30", accent: "#d8c8a0", plain: true } },
  berlinKid: { hair: "curly", hairColor: "#c79a5c", outfit: { type: "suit", color: "#6a4a3a", accent: "#d8d2c8", plain: true } },
  // Iran 1953
  mosaddegh: { hair: "sides", hairColor: "#d8d2c8", outfit: { type: "suit", color: "#4a4038", accent: "#6a6a70" } },
  churchill: { hair: "none", outfit: { type: "suit", color: "#26282e", accent: "#2a3a6a" } },
  ciaman: { hair: "side", hairColor: "#4a3a2e", glasses: true, outfit: { type: "suit", color: "#7a6e5a", accent: "#2a2a30" } },
  iranian: { hair: "short", hairColor: "#1c1816", facial: "moustache", outfit: { type: "suit", color: "#4a443c", accent: "#d8d2c8", plain: true } },
  // Hungary 1956
  nagy: { hair: "side", hairColor: "#5a5048", facial: "walrus", glasses: true, outfit: { type: "suit", color: "#3a3a40", accent: "#6a6a70" } },
  hunRebel: { hair: "none", hat: "beret", hatColor: "#26262c", prop: "flag", outfit: { type: "suit", color: "#5a4a3a", accent: "#2f7a4c", plain: true } },
  // U-2 1960
  powers: { hair: "none", hat: "helmet", hatColor: "#e4e4e0", outfit: { type: "uniform", color: "#8a9078", accent: "#4a5038", plain: true } },
  powersSuit: { hair: "short", hairColor: "#1c1816", outfit: { type: "suit", color: "#34343c", accent: "#6a6a70" } },
  // China and India 1962
  nehru: { hair: "sides", hairColor: "#e0dcd4", hat: "topi", hatColor: "#f4f1ea", outfit: { type: "suit", color: "#4a4038", accent: "#c8202e", plain: true } },
  dalai: { hair: "buzz", hairColor: "#3a322e", glasses: true, outfit: { type: "robe", color: "#8a2a24", accent: "#d99a2a", plain: true } },
  indSoldier: { hair: "none", hat: "helmet", hatColor: "#6a6a48", outfit: { type: "uniform", color: "#7a7450", accent: "#2a2a24" } },
  pla: { hair: "none", hat: "cap", hatColor: "#5a6a42", outfit: { type: "uniform", color: "#647048", accent: "#c8201c" } },
  // The Middle East 1967 and 1973
  israeli: { hair: "none", hat: "helmet", hatColor: "#6a6a4a", outfit: { type: "uniform", color: "#767650", accent: "#2a2a24" } },
  eshkol: { hair: "side", hairColor: "#8a8680", glasses: true, outfit: { type: "suit", color: "#3a3e48", accent: "#3a5a9a" } },
  hussein: { hair: "short", hairColor: "#1c1816", facial: "moustache", outfit: { type: "uniform", color: "#8a7a50", accent: "#d9b25a", medals: true } },
  sadat: { hair: "sides", hairColor: "#2a2420", facial: "moustache", outfit: { type: "uniform", color: "#3a4a6a", accent: "#d9b25a", medals: true } },
  sadatSuit: { hair: "sides", hairColor: "#2a2420", facial: "moustache", outfit: { type: "suit", color: "#3a3a44", accent: "#7a2a2a" } },
  begin: { hair: "sides", hairColor: "#5a5450", glasses: true, outfit: { type: "suit", color: "#2c2e36", accent: "#3a5a9a" } },
  meir: { hair: "curly", hairColor: "#9a958e", outfit: { type: "suit", color: "#5a5a62", accent: "#d8d2c8", plain: true } },
  egSoldier: { hair: "none", hat: "helmet", hatColor: "#9a8a5e", outfit: { type: "uniform", color: "#a8966a", accent: "#2a2a24" } },
  // Bangladesh 1971
  mujib: { hair: "side", hairColor: "#3a3430", facial: "moustache", glasses: true, outfit: { type: "suit", color: "#1f2024", accent: "#1f2024", plain: true } },
  yahya: { hair: "side", hairColor: "#4a4440", outfit: { type: "uniform", color: "#8a7e54", accent: "#d9b25a", medals: true } },
  indira: { hair: "short", hairColor: "#3a3436", outfit: { type: "robe", color: "#8a3a4a", accent: "#e0b45a", plain: true } },
  bengali: { hair: "short", hairColor: "#1c1816", outfit: { type: "suit", color: "#5a6a4a", accent: "#d8d2c8", plain: true } },
  pakSoldier: { hair: "none", hat: "helmet", hatColor: "#6a6a42", outfit: { type: "uniform", color: "#7c7648", accent: "#2a2a24" } },
  // Cyprus 1974
  makarios: { hair: "none", hat: "kalimavkion", hatColor: "#1d1d24", beard: "long", hairColor: "#3a3436", outfit: { type: "robe", color: "#1f1f25", accent: "#d9b25a", plain: true } },
  ecevit: { hair: "side", hairColor: "#1c1816", facial: "moustache", outfit: { type: "suit", color: "#3a4a62", accent: "#c8202e" } },
  junta: { hair: "short", hairColor: "#2a2420", hat: "cap", hatColor: "#4f5a3c", glasses: true, outfit: { type: "uniform", color: "#5a6240", accent: "#d9b25a", medals: true } },
  turkSoldier: { hair: "none", hat: "helmet", hatColor: "#55603f", outfit: { type: "uniform", color: "#626a46", accent: "#c8202e" } },
  cypriot: { hair: "short", hairColor: "#1c1816", facial: "moustache", outfit: { type: "suit", color: "#6a5a44", accent: "#d8d2c8", plain: true } },
  unSoldier: { hair: "none", hat: "helmet", hatColor: "#4b92db", outfit: { type: "uniform", color: "#6a7050", accent: "#4b92db" } },
  // Cambodia 1978
  polpot: { hair: "side", hairColor: "#1c1816", outfit: { type: "suit", color: "#26262a", accent: "#26262a", plain: true } },
  krouge: { hair: "none", hat: "cap", hatColor: "#26262a", outfit: { type: "uniform", color: "#2c2c30", accent: "#c8201c", plain: true } },
  vnSoldier: { hair: "none", hat: "helmet", hatColor: "#4a5a38", outfit: { type: "uniform", color: "#566a44", accent: "#c8201c" } },
  deng: { hair: "short", hairColor: "#2a2624", outfit: { type: "suit", color: "#4a4e56", accent: "#4a4e56", plain: true } },
  villager: { hair: "short", hairColor: "#1c1816", outfit: { type: "robe", color: "#2e2e34", accent: "#8a2a24", plain: true } },
  // Iran 1979 and the Reagan years
  carter: { hair: "side", hairColor: "#c0a070", outfit: { type: "suit", color: "#34405a", accent: "#8f1c1c" } },
  reagan: { hair: "side", hairColor: "#5a3a26", outfit: { type: "suit", color: "#4a3a30", accent: "#8f1c1c" } },
  iranStudent: { hair: "curly", hairColor: "#1c1816", beard: true, outfit: { type: "suit", color: "#56604a", accent: "#d8d2c8", plain: true } },
  hostage: { hair: "short", hairColor: "#6a4a2a", glasses: true, outfit: { type: "suit", color: "#8a8a90", accent: "#4a5a7a", plain: true } },
  bishop: { skin: "#b98560", hair: "curly", hairColor: "#1c1816", beard: true, outfit: { type: "suit", color: "#5a6a4a", accent: "#5a6a4a", plain: true } },
  grenRebel: { skin: "#a5744c", hair: "none", hat: "beret", hatColor: "#4a5a34", outfit: { type: "uniform", color: "#5e6a44", accent: "#c8201c" } },
  islander1: { skin: "#b07c55", hair: "curly", hairColor: "#1c1816", outfit: { type: "suit", color: "#d8b45a", accent: "#f2ead8", plain: true } },
  islander2: { skin: "#9c6c48", hair: "short", hairColor: "#1c1816", outfit: { type: "suit", color: "#3f7a6a", accent: "#f2ead8", plain: true } },
  medstudent: { hair: "curly", hairColor: "#8a5a34", outfit: { type: "suit", color: "#d8dce2", accent: "#3a5a9a", plain: true } },
  grenSoldier: { hair: "none", hat: "beret", hatColor: "#4a5a34", outfit: { type: "uniform", color: "#5e6a44", accent: "#c8201c" } },
  // Panama 1989
  noriega: { hair: "short", hairColor: "#1c1816", hat: "cap", hatColor: "#4a5236", outfit: { type: "uniform", color: "#5e6a48", accent: "#d9b25a", medals: true } },
  noriegaT: { hair: "short", hairColor: "#1c1816", outfit: { type: "suit", color: "#8a7a5a", accent: "#d8d2c8", plain: true } },
  bushsr: { hair: "side", hairColor: "#6a5a4a", glasses: true, outfit: { type: "suit", color: "#262c3c", accent: "#8f1c1c" } },
  nuncio: { hair: "sides", hairColor: "#d8d2c8", glasses: true, outfit: { type: "robe", color: "#1f1f25", accent: "#8a2a4a", plain: true } },
  ranger: { hair: "none", hat: "helmet", hatColor: "#4f5a3c", outfit: { type: "uniform", color: "#5c6848", accent: "#2a2a24" } },
  // Kosovo 1999
  milosevic: { hair: "short", hairColor: "#c4beb4", outfit: { type: "suit", color: "#2a2c34", accent: "#8f1c1c" } },
  clinton: { hair: "side", hairColor: "#a8a49c", outfit: { type: "suit", color: "#26304a", accent: "#c79a2a" } },
  kla: { hair: "short", hairColor: "#1c1816", hat: "beret", hatColor: "#7a1c24", outfit: { type: "uniform", color: "#4e5a3e", accent: "#c8201c" } },
  serbPolice: { hair: "none", hat: "helmet", hatColor: "#2a3a5a", outfit: { type: "uniform", color: "#3a4a6a", accent: "#2a2a24" } },
  refugee: { hair: "long", hairColor: "#4a3a2e", outfit: { type: "suit", color: "#6a5a5a", accent: "#d8d2c8", plain: true } },
  // Ukraine 2022
  zelensky: { hair: "short", hairColor: "#2a2018", beard: true, outfit: { type: "uniform", color: "#56603f", accent: "#4a5236", plain: true } },
  ukrSoldier: { hair: "none", hat: "helmet", hatColor: "#5a6240", outfit: { type: "uniform", color: "#66704a", accent: "#f2c23a" } },
  ruSoldier: { hair: "none", hat: "helmet", hatColor: "#3a4434", outfit: { type: "uniform", color: "#465238", accent: "#c8201c" } },
};
Object.assign(CAST, CAST_FILMS);
