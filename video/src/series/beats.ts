// A short notation for acting beats.
//   B("hips angry yaw=0.3", [0.6, "point angry talk wag"], [2.1, "facepalm weary pitch=0.5 dur=0.8"])
// The first item is the pose the shot opens on; each later item is [time in the shot, "pose expr flags..."].
// Flags: talk, nod (booleans); wag, hop, stomp (default sizes when bare); key=value for any number.
import type { Beat } from "../gulf/DarkFilm";

const DEF: Record<string, number> = { wag: 10, hop: 0.1, stomp: 0.03 };
const parse = (s: string, t: number): Beat => {
  const [pose, expr, ...rest] = s.trim().split(/\s+/);
  const b: Beat = { t, pose, expr: expr ?? "neutral" };
  for (const f of rest) {
    const [k, v] = f.split("=");
    if (v === undefined) {
      if (k === "talk" || k === "nod") (b as Record<string, unknown>)[k] = true;
      else (b as Record<string, unknown>)[k] = DEF[k] ?? 1;
    } else (b as Record<string, unknown>)[k] = Number(v);
  }
  return b;
};
export const B = (first: string, ...rest: [number, string][]): Beat[] => [parse(first, -1), ...rest.map(([t, s]) => parse(s, t))];
