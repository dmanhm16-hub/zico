// The player for the JSON-defined films: picks the shot for each frame, runs its scene or map, adds bars.
// Audio is mixed afterwards (narration + effects + music) with ffmpeg, so the compositions are silent.
import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { useFonts } from "../inkbeat/core/frame";
import { View } from "../inkbeat/core/View";
import { Cutout, Redraw, useLiveSprites } from "../gulf/Cutout";
import { Bars, NOIR } from "../gulf/Dark";
import { perform } from "../gulf/DarkFilm";
import type { Reg } from "../gulf/DarkFilm";
import { Frame as MapFrame, WORLD, useSheets } from "../gulf/MapFilm";
import { SHEETS, mapLower, mapShot, sceneShot } from "./scenes";
import type { MapSpec, Spec } from "./scenes";
import { CAST_FILMS } from "./cast";

import { FR, setTall } from "../gulf/format";

export type FilmDef = { id: string; len: number; tall?: boolean; shots: Spec[] };
import falklands from "./falklands.json";
import crimea from "./crimea.json";
import cuba from "./cuba.json";
import afghanistan from "./afghanistan.json";
import iraq2003 from "./iraq2003.json";
import ww1 from "./ww1.json";
import poland from "./poland.json";
import winterwar from "./winterwar.json";
import barbarossa from "./barbarossa.json";
import pearlharbor from "./pearlharbor.json";
import airlift from "./airlift.json";
import iran53 from "./iran53.json";
import hungary from "./hungary.json";
import u2 from "./u2.json";
import sinoindia from "./sinoindia.json";
import sixday from "./sixday.json";
import bangladesh from "./bangladesh.json";
import yomkippur from "./yomkippur.json";
import cyprus from "./cyprus.json";
import cambodia from "./cambodia.json";
import hostage from "./hostage.json";
import grenada from "./grenada.json";
import panama from "./panama.json";
import kosovo from "./kosovo.json";
import ukraine from "./ukraine.json";
import korea from "./korea.json";
import suez from "./suez.json";
import berlin from "./berlin.json";
import prague from "./prague.json";
import tonkin from "./tonkin.json";
import iraniraq from "./iraniraq.json";
import georgia from "./georgia.json";
import ussr91 from "./ussr91.json";
import wallfall from "./wallfall.json";
import afghan01 from "./afghan01.json";
import bosnia from "./bosnia.json";
import desertstorm from "./desertstorm.json";
import israel48 from "./israel48.json";
import kargil from "./kargil.json";
import partition47 from "./partition47.json";
import bayofpigs from "./bayofpigs.json";
import dday from "./dday.json";
import stalingrad from "./stalingrad.json";
import france40 from "./france40.json";
import munich38 from "./munich38.json";
import russojap from "./russojap.json";
import manchuria from "./manchuria.json";
import midway from "./midway.json";
import hiroshima from "./hiroshima.json";
import china79 from "./china79.json";
import saigon75 from "./saigon75.json";
import dienbienphu from "./dienbienphu.json";
export const FILMS: Record<string, FilmDef> = {
  falklands: falklands as unknown as FilmDef,
  crimea: crimea as unknown as FilmDef,
  cuba: cuba as unknown as FilmDef,
  afghanistan: afghanistan as unknown as FilmDef,
  iraq2003: iraq2003 as unknown as FilmDef,
  ww1: ww1 as unknown as FilmDef,
  poland: poland as unknown as FilmDef,
  winterwar: winterwar as unknown as FilmDef,
  barbarossa: barbarossa as unknown as FilmDef,
  pearlharbor: pearlharbor as unknown as FilmDef,
  airlift: airlift as unknown as FilmDef,
  iran53: iran53 as unknown as FilmDef,
  hungary: hungary as unknown as FilmDef,
  u2: u2 as unknown as FilmDef,
  sinoindia: sinoindia as unknown as FilmDef,
  sixday: sixday as unknown as FilmDef,
  bangladesh: bangladesh as unknown as FilmDef,
  yomkippur: yomkippur as unknown as FilmDef,
  cyprus: cyprus as unknown as FilmDef,
  cambodia: cambodia as unknown as FilmDef,
  hostage: hostage as unknown as FilmDef,
  grenada: grenada as unknown as FilmDef,
  panama: panama as unknown as FilmDef,
  kosovo: kosovo as unknown as FilmDef,
  ukraine: ukraine as unknown as FilmDef,
  korea: korea as unknown as FilmDef,
  suez: suez as unknown as FilmDef,
  berlin: berlin as unknown as FilmDef,
  prague: prague as unknown as FilmDef,
  tonkin: tonkin as unknown as FilmDef,
  iraniraq: iraniraq as unknown as FilmDef,
  georgia: georgia as unknown as FilmDef,
  ussr91: ussr91 as unknown as FilmDef,
  wallfall: wallfall as unknown as FilmDef,
  afghan01: afghan01 as unknown as FilmDef,
  bosnia: bosnia as unknown as FilmDef,
  desertstorm: desertstorm as unknown as FilmDef,
  israel48: israel48 as unknown as FilmDef,
  kargil: kargil as unknown as FilmDef,
  partition47: partition47 as unknown as FilmDef,
  bayofpigs: bayofpigs as unknown as FilmDef,
  dday: dday as unknown as FilmDef,
  stalingrad: stalingrad as unknown as FilmDef,
  france40: france40 as unknown as FilmDef,
  munich38: munich38 as unknown as FilmDef,
  russojap: russojap as unknown as FilmDef,
  manchuria: manchuria as unknown as FilmDef,
  midway: midway as unknown as FilmDef,
  hiroshima: hiroshima as unknown as FilmDef,
  china79: china79 as unknown as FilmDef,
  saigon75: saigon75 as unknown as FilmDef,
  dienbienphu: dienbienphu as unknown as FilmDef,
};
export const filmFrames = (id: string) => Math.round(FILMS[id].len * 30);

export const FilmPlayer: React.FC<{ film: string }> = ({ film }) => {
  const def = FILMS[film];
  setTall(def.tall ?? false);
  const fonts = useFonts();
  const sheetIds = Array.from(new Set(def.shots.filter((s): s is MapSpec => s.type === "map").map((s) => s.sheet)));
  const sheets = useSheets([WORLD, ...sheetIds.map((k) => SHEETS[k]).filter((s) => s && s !== WORLD)]);
  const f = useCurrentFrame();
  const s = f / 30;
  let i = 0;
  while (i < def.shots.length - 1 && s >= def.shots[i + 1].s) i++;
  const sp = def.shots[i];
  const len = (i + 1 < def.shots.length ? def.shots[i + 1].s : def.len) - sp.s;
  const u = s - sp.s;
  const t = 1.2 + s;
  const { sh, reg } = React.useMemo(() => {
    const reg: Reg = {};
    const sh = sp.type === "map" ? null : sceneShot(sp, u, t, reg, len);
    return { sh, reg };
  }, [f, film]);
  const live = useLiveSprites(reg);
  if (!fonts || !sheets) return <AbsoluteFill style={{ background: "#000" }} />;
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {sh ? (
        <>
          <View key={i} mood={sh.mood} cam={sh.cam} t={t} focus={sh.focus} blur={sh.blur} sky={false} width={FR.W} height={FR.H}>
            {sh.scene}
            <Redraw ver={live.ver} done={live.done} />
          </View>
          {sh.overlay}
        </>
      ) : sp.type === "map" ? (
        <>
          <MapFrame sh={mapShot(sp, u, t, len)} id={i} />
          {mapLower(sp, u)}
        </>
      ) : null}
      {def.tall ? null : <Bars />}
    </AbsoluteFill>
  );
};

/** every new character in a row, for checking the drawings */
export const CastSheet: React.FC<{ from: number }> = ({ from }) => {
  const fonts = useFonts();
  const ids = Object.keys(CAST_FILMS).slice(from, from + 7);
  const f = useCurrentFrame();
  const { acts, reg } = React.useMemo(() => {
    const reg: Reg = {};
    const acts = ids.map((id, i) => perform(reg, id, [{ t: -1, pose: i % 2 ? "hips" : "point", expr: i % 3 ? "angry" : "smug", yaw: 0.3 }], 1, 1 + i, i));
    return { acts, reg };
  }, [f, from]);
  const live = useLiveSprites(reg);
  if (!fonts) return <AbsoluteFill style={{ background: "#000" }} />;
  const cam = { pos: [0, 1.2, 8.5] as [number, number, number], look: [0, 1.05, 0] as [number, number, number], fov: 34 };
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <View mood={NOIR} cam={cam} t={1} focus={[0, 1, 0]} blur={0.2} sky={false} width={1920} height={1080}>
        <pointLight position={[0, 4, 4]} intensity={30} distance={14} decay={2} color="#fff0e0" />
        {acts.map((a, i) => (
          <Cutout key={i} sprite={a.sprite} p={[(i - (ids.length - 1) / 2) * 1.55, 0, 0]} h={1.9} cam={cam.pos} lit />
        ))}
        <Redraw ver={live.ver} done={live.done} />
      </View>
      <div style={{ position: "absolute", bottom: 60, left: 0, right: 0, display: "flex", justifyContent: "space-around", color: "#fff", font: "700 26px monospace" }}>
        {ids.map((id) => (
          <span key={id}>{id}</span>
        ))}
      </div>
    </AbsoluteFill>
  );
};
