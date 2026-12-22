// A satellite map shot from data: fills, borders, rings, routes, flashes, pins, strips and tags, each with its own
// entry time, over the dark-graded imagery. Animate in this order: border, fill, routes, labels, one strip.
import type { V3 } from "../inkbeat/types";
import { BLOOD, Border, CHARCOAL, GULF, Pin, Ring, Route, Slug, Strip, Tag, WORLD, at, camAt, drift, outline, pathOf } from "../gulf/MapFilm";
import type { Shot } from "../gulf/MapFilm";

const cl = (x: number) => Math.max(0, Math.min(1, x));
const ease = (x: number) => {
  const t = cl(x);
  return t * t * (3 - 2 * t);
};
type LL = [number, number];
type Pts = string | LL[];
export type MapP = {
  sheet?: "gulf" | "world";
  center: LL;
  /** camera start and end: height above the map, distance back toward the viewer, sideways offset, lens, roll */
  from?: { h: number; back: number; side?: number; fov?: number; roll?: number };
  to?: { h: number; back: number; side?: number; fov?: number; roll?: number };
  look?: LL;
  grade?: "blood" | "charcoal";
  wash?: string;
  fills?: { pts: Pts; color: string; op?: number; at?: number; dur?: number; out?: number }[];
  borders?: { pts: Pts; at?: number; dur?: number; color?: string; close?: boolean; w?: number }[];
  rings?: { p: LL; r: number; at: number; color?: string }[];
  routes?: { a: LL; b: LL; at: number; dur?: number; lift?: number }[];
  flashes?: { p: LL; at: number }[];
  pins?: { p: LL; text: string; at: number; color?: string; fg?: string; up?: number; size?: number }[];
  strips?: { text: string; p?: LL; xy?: [number, number]; at: number; rot?: number; size?: number; bg?: string; fg?: string }[];
  tags?: { text: string; xy: [number, number]; at: number; size?: number; inv?: boolean }[];
  slug: string;
};
export const mapShot = (m: MapP, tall = false) => (u: number, t: number, dur: number): Shot => {
  const S = m.sheet === "world" ? WORLD : GULF;
  const f = at(S, m.center[0], m.center[1]);
  const lk = m.look ? at(S, m.look[0], m.look[1]) : f;
  const a = m.from ?? { h: 2.4, back: 3.0, side: -0.5, fov: 36, roll: -5 };
  const b = m.to ?? { h: a.h * 0.85, back: a.back * 0.88, side: (a.side ?? 0) + 0.6, fov: (a.fov ?? 36) - 2, roll: (a.roll ?? 0) * 0.4 };
  const cam = drift(
    camAt(
      [
        { t: 0, pos: [f[0] + (a.side ?? 0), a.h, f[2] + a.back], look: [lk[0], 0, lk[2]], fov: a.fov ?? 36, roll: a.roll ?? 0 },
        { t: dur, pos: [f[0] + (b.side ?? 0), b.h, f[2] + b.back], look: [lk[0], 0, lk[2] - 0.05], fov: b.fov ?? 34, roll: b.roll ?? 0 },
      ],
      u,
    ),
    t,
    0.003,
  );
  const pts = (p: Pts): V3[] => (typeof p === "string" ? outline(S, p as never) : p.map(([lo, la]) => at(S, lo, la)));
  const ll = (p: LL) => at(S, p[0], p[1]);
  return {
    sheet: S,
    cam,
    wash: m.wash ?? (m.grade === "charcoal" ? "#2a2a30" : "#8a2620"),
    washK: m.grade === "charcoal" ? 0.7 : 0.82,
    filter: m.grade === "charcoal" ? CHARCOAL : BLOOD,
    svg: (P) => (
      <>
        {(m.fills ?? []).map((x, i) => {
          const k = ease((u - (x.at ?? 0)) / (x.dur ?? 0.5)) * (x.out !== undefined ? 1 - ease((u - x.out) / 0.4) : 1);
          return k > 0 ? <path key={i} d={pathOf(P, pts(x.pts), true)} fill={x.color} opacity={(x.op ?? 0.35) * k} /> : null;
        })}
        {(m.borders ?? []).map((x, i) => (
          <Border key={i} P={P} pts={pts(x.pts)} close={x.close ?? true} grow={(u - (x.at ?? 0)) / (x.dur ?? 0.7)} w={x.w ?? 3} color={x.color} />
        ))}
        {(m.rings ?? []).map((x, i) => (
          <Ring key={i} P={P} c={ll(x.p)} r={x.r} grow={(u - x.at) / 0.6} spin={u * 0.5} n={40} w={x.r * 0.06} color={x.color ?? "#f2b23a"} />
        ))}
        {(m.routes ?? []).map((x, i) => (
          <Route key={i} P={P} a={ll(x.a)} b={ll(x.b)} grow={(u - x.at) / (x.dur ?? 0.8)} lift={x.lift ?? 0.08} />
        ))}
        {(m.flashes ?? []).map((x, i) => {
          const k = (u - x.at) / 0.55;
          if (k <= 0 || k >= 1) return null;
          const q = P(ll(x.p));
          return (
            <g key={i} opacity={1 - k}>
              <circle cx={q.x} cy={q.y} r={10 + 70 * ease(k)} fill="none" stroke="#fff" strokeWidth={5 * (1 - k)} />
              <circle cx={q.x} cy={q.y} r={18 * (1 - k)} fill="#fff" filter="url(#glow)" />
            </g>
          );
        })}
      </>
    ),
    html: (P) => (
      <>
        {(m.pins ?? []).map((x, i) => (
          <Pin key={i} P={P} p={ll(x.p)} text={x.text} k={(u - x.at) / 0.3} color={x.color} fg={x.fg} up={x.up} size={x.size ?? 26} />
        ))}
        {(m.strips ?? []).map((x, i) => {
          const q = x.p ? P(ll(x.p)) : { x: x.xy![0], y: x.xy![1] };
          return <Strip key={i} x={q.x} y={q.y} text={x.text} k={(u - x.at) / 0.25} rot={x.rot} size={x.size ?? 38} bg={x.bg} fg={x.fg} />;
        })}
        {(m.tags ?? []).map((x, i) => (
          <Tag key={i} x={x.xy[0]} y={x.xy[1]} text={x.text} k={(u - x.at) / 0.3} size={x.size ?? 30} inv={x.inv} />
        ))}
        <Slug text={m.slug} tall={tall} />
      </>
    ),
  };
};

// Places that several episodes need (lon, lat)
export const PLACE: Record<string, LL> = {
  baghdad: [44.37, 33.31], basra: [47.82, 30.5], tehran: [51.39, 35.69], abadan: [48.3, 30.35], khorramshahr: [48.18, 30.43], ahvaz: [48.68, 31.32],
  cairo: [31.24, 30.04], portSaid: [32.3, 31.26], suez: [32.55, 29.96], ismailia: [32.27, 30.6], aswan: [32.9, 24.09], sharm: [34.33, 27.91], tiran: [34.45, 27.98], eilat: [34.95, 29.56],
  gaza: [34.45, 31.5], jerusalem: [35.21, 31.77], telAviv: [34.78, 32.08], amman: [35.93, 31.95], damascus: [36.29, 33.51], golan: [35.78, 33.0],
  riyadh: [46.7, 24.7], hormuz: [56.3, 26.6], paris: [2.35, 48.85], london: [-0.13, 51.5], washington: [-77.0, 38.9], rotterdam: [4.48, 51.92], moscow: [37.6, 55.75], lajes: [-27.1, 38.76],
};
// Hand-plotted shapes (lon, lat) for the episodes; coarse on purpose, they are drawn at regional scale.
export const SHAPE: Record<string, LL[]> = {
  sinai: [[32.3, 31.25], [33.6, 31.05], [34.25, 31.3], [34.9, 29.5], [34.85, 29.45], [34.5, 28.4], [34.2, 27.75], [33.3, 28.4], [33.0, 29.0], [32.75, 29.7], [32.55, 29.95], [32.35, 30.3], [32.3, 30.8]],
  canal: [[32.3, 31.26], [32.31, 30.9], [32.27, 30.6], [32.35, 30.38], [32.48, 30.25], [32.55, 29.96]],
  gazaStrip: [[34.22, 31.32], [34.36, 31.28], [34.56, 31.53], [34.49, 31.6]],
  westBank: [[34.95, 31.38], [35.0, 31.85], [35.0, 32.35], [35.22, 32.55], [35.56, 32.4], [35.55, 31.75], [35.45, 31.35], [35.2, 31.35]],
  golanHeights: [[35.62, 32.7], [35.85, 32.7], [35.95, 33.0], [35.85, 33.28], [35.65, 33.25], [35.63, 32.95]],
  khuzestan: [[48.0, 30.45], [47.7, 31.0], [47.85, 31.8], [47.4, 32.4], [48.0, 32.75], [49.1, 32.6], [50.0, 31.6], [50.2, 30.6], [49.6, 30.15], [49.0, 30.35], [48.55, 29.95]],
  shatt: [[47.43, 31.0], [47.6, 30.75], [47.82, 30.5], [48.02, 30.45], [48.18, 30.43], [48.3, 30.35], [48.45, 30.1], [48.55, 29.95]],
};
