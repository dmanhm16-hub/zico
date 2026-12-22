// One composition for every episode: the config (episodes/*.ts) is pure data -- shot start times, scene type and
// parameters, slugs and lower thirds -- so the same data also drives the sound effects (tools/dump_events.ts).
import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { useFonts } from "../inkbeat/core/frame";
import { View } from "../inkbeat/core/View";
import { Redraw, useLiveSprites } from "../gulf/Cutout";
import { Bars } from "../gulf/Dark";
import { CAST, LowerThird, Slug } from "../gulf/DarkFilm";
import type { Reg } from "../gulf/DarkFilm";
import { Frame as MapFrame, GULF, WORLD, useSheets } from "../gulf/MapFilm";
import { mapShot } from "./maps";
import type { MapP } from "./maps";
import { chart, crowd, duo, hall, office, stage, table } from "./scenes";
import { outdoor } from "./outdoor";
import type { OutdoorP } from "./outdoor";
import type { ChartP, CrowdP, DuoP, HallP, OfficeP, SceneOut, StageP, TableP } from "./scenes";

export const FPS = 30;
export type LT = { title: string; slug: string; at: number; out: number };
type CharBase = { a: number; slug: string; lts?: LT[] };
export type ShotDef =
  | (CharBase & { type: "stage"; p: StageP })
  | (CharBase & { type: "office"; p: OfficeP })
  | (CharBase & { type: "duo"; p: DuoP })
  | (CharBase & { type: "hall"; p: HallP })
  | (CharBase & { type: "chart"; p: ChartP })
  | (CharBase & { type: "table"; p: TableP })
  | (CharBase & { type: "crowd"; p: CrowdP })
  | (CharBase & { type: "outdoor"; p: OutdoorP })
  | { a: number; type: "map"; p: MapP };
/** tall: 1080x1920 with its own cameras and no letterbox (episode 8 on); map strips and tags are then placed in that frame */
export type Episode = { tall?: boolean; id: string; title: string; len: number; cast: Record<string, Record<string, unknown>>; shots: ShotDef[] };

const BUILD: Record<string, (p: never, tall?: boolean) => (u: number, t: number, reg: Reg, dur: number) => SceneOut> = {
  stage: stage as never,
  office: office as never,
  duo: duo as never,
  hall: hall as never,
  chart: chart as never,
  table: table as never,
  crowd: crowd as never,
  outdoor: outdoor as never,
};
const ease = (x: number) => {
  const t = Math.max(0, Math.min(1, x));
  return t * t * (3 - 2 * t);
};

const Credit: React.FC<{ tall?: boolean }> = ({ tall }) => (
  <div style={{ position: "absolute", ...(tall ? { left: 70, bottom: 380 } : { right: 120, bottom: 140 }), font: '700 18px "Courier New", Courier, monospace', letterSpacing: "0.08em", color: "rgba(243,236,220,.55)", textShadow: "0 2px 8px rgba(0,0,0,.9)" }}>
    {"Map imagery \u00A9 Esri, Maxar, Earthstar Geographics"}
  </div>
);

export const EpisodeFilm: React.FC<{ ep: Episode }> = ({ ep }) => {
  const W = ep.tall ? 1080 : 1920, H = ep.tall ? 1920 : 1080;
  const fonts = useFonts();
  const sheets = useSheets([GULF, WORLD]);
  const f = useCurrentFrame();
  const s = f / FPS;
  let i = 0;
  while (i < ep.shots.length - 1 && s >= ep.shots[i + 1].a) i++;
  const sd = ep.shots[i];
  const end = i + 1 < ep.shots.length ? ep.shots[i + 1].a : ep.len;
  const u = s - sd.a;
  const t = 1.2 + s;
  Object.assign(CAST, ep.cast);
  const { sh, reg } = React.useMemo(() => {
    const reg: Reg = {};
    const sh = sd.type === "map" ? null : BUILD[sd.type](sd.p as never, ep.tall)(u, t, reg, end - sd.a);
    return { sh, reg };
  }, [f]);
  const live = useLiveSprites(reg);
  if (!fonts || !sheets) return <AbsoluteFill style={{ background: "#000" }} />;
  const fade = Math.min(ease(s / 0.5), 1 - ease((s - (ep.len - 0.7)) / 0.6));
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <AbsoluteFill style={{ opacity: fade }}>
        {sd.type !== "map" && sh ? (
          <>
            <View key={i} mood={sh.mood} cam={sh.cam} t={t} focus={sh.focus} blur={sh.blur} sky={false} width={W} height={H}>
              {sh.scene}
              <Redraw ver={live.ver} done={live.done} />
            </View>
            {/* a chart's close-up fills the corner with its own caption, so the slug stays with the opening set-up */}
            {sd.type === "chart" && u >= (sd.p.cams?.[1]?.[0] ?? Infinity) ? null : <Slug text={sd.slug} tall={ep.tall} />}
            {(sd.lts ?? []).map((l, j, all) => (
              // the old line is gone before the next one types on
              <LowerThird key={j} title={l.title} slug={l.slug} tall={ep.tall} u={u} at={l.at} out={Math.min(l.out, all[j + 1] ? all[j + 1].at - 0.3 : Infinity)} />
            ))}
          </>
        ) : sd.type === "map" ? (
          <>
            <MapFrame sh={mapShot(sd.p, ep.tall)(u, s, end - sd.a)} id={i} w={W} h={H} />
            <Credit tall={ep.tall} />
          </>
        ) : null}
      </AbsoluteFill>
      {ep.tall ? null : <Bars />}
    </AbsoluteFill>
  );
};
