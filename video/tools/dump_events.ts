// Prints the sound events of every episode as JSON (cuts, lower thirds, stamps, pops), read from the same configs
// the films are drawn from. usage: npx -y tsx tools/dump_events.ts > out/events.json
import { EPISODES } from "../src/series/episodes";

const out: Record<string, unknown> = {};
for (const ep of EPISODES) {
  const cuts: number[] = [], lts: number[] = [], stamps: number[] = [], pops: number[] = [], bills: number[] = [];
  ep.shots.forEach((s, i) => {
    if (i > 0) cuts.push(s.a);
    if (s.type === "map") {
      const m = s.p;
      for (const x of [...(m.pins ?? []), ...(m.strips ?? [])]) pops.push(s.a + x.at);
      for (const x of m.flashes ?? []) stamps.push(s.a + x.at);
      return;
    }
    for (const l of s.lts ?? []) lts.push(s.a + l.at);
    const p = s.p as { stamp?: { at: number }; glyph?: { at: number }; bills?: [number, number]; gift?: { at: number }; cases?: { at: number }; reactor?: { boom?: number }; postage?: number[] };
    if (p.stamp) stamps.push(s.a + p.stamp.at);
    if (p.reactor?.boom !== undefined) stamps.push(s.a + p.reactor.boom);
    if (p.glyph) pops.push(s.a + p.glyph.at);
    for (const x of p.postage ?? []) pops.push(s.a + x);
    if (p.gift) pops.push(s.a + p.gift.at);
    if (p.cases) pops.push(s.a + p.cases.at);
    if (p.bills) for (let k = 0; k < 14; k++) bills.push(s.a + p.bills[0] + (k / 14) * (p.bills[1] - p.bills[0]) * 0.9 + 0.17);
  });
  out[ep.id] = { len: ep.len, tall: !!ep.tall, cuts, lts, stamps, pops, bills };
}
console.log(JSON.stringify(out, null, 1));
