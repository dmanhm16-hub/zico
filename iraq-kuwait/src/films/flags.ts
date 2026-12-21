// Flag textures for the film sets (drawn on a canvas, cached by key).
import { canvasTex } from "../inkbeat/core/kit";
import { usaTex, ussrTex } from "../gulf/Film";
import { flagTex } from "../gulf/Look";

type G = CanvasRenderingContext2D;
const star = (g: G, x: number, y: number, r: number, n = 5, k = 0.42) => {
  g.beginPath();
  for (let i = 0; i < n * 2; i++) {
    const a = (i * Math.PI) / n - Math.PI / 2, q = i % 2 ? r * k : r;
    g.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q);
  }
  g.closePath();
  g.fill();
};
const bands = (g: G, w: number, h: number, cols: string[], vertical = false) =>
  cols.forEach((c, i) => {
    g.fillStyle = c;
    if (vertical) g.fillRect((w * i) / cols.length, 0, w / cols.length + 1, h);
    else g.fillRect(0, (h * i) / cols.length, w, h / cols.length + 1);
  });
const mk = (id: string, draw: (g: G, w: number, h: number) => void) => () => canvasTex("flag_" + id, 600, 400, (g, w, h) => draw(g as G, w, h));

export const FLAGS: Record<string, () => ReturnType<typeof canvasTex>> = {
  iraq: flagTex,
  usa: usaTex,
  ussr: ussrTex,
  argentina: mk("arg", (g, w, h) => {
    bands(g, w, h, ["#74acdf", "#fbfbf7", "#74acdf"]);
    g.fillStyle = "#f6b40e";
    star(g, w / 2, h / 2, 46, 16, 0.55);
    g.fillStyle = "#e09a0a";
    g.beginPath();
    g.arc(w / 2, h / 2, 22, 0, Math.PI * 2);
    g.fill();
  }),
  uk: mk("uk", (g, w, h) => {
    g.fillStyle = "#1f3f8f";
    g.fillRect(0, 0, w, h);
    const diag = (col: string, lw: number) => {
      g.strokeStyle = col;
      g.lineWidth = lw;
      g.beginPath();
      g.moveTo(0, 0);
      g.lineTo(w, h);
      g.moveTo(w, 0);
      g.lineTo(0, h);
      g.stroke();
    };
    diag("#fbfbf7", 72);
    diag("#c8202e", 26);
    g.fillStyle = "#fbfbf7";
    g.fillRect(w / 2 - 60, 0, 120, h);
    g.fillRect(0, h / 2 - 60, w, 120);
    g.fillStyle = "#c8202e";
    g.fillRect(w / 2 - 36, 0, 72, h);
    g.fillRect(0, h / 2 - 36, w, 72);
  }),
  russia: mk("rus", (g, w, h) => bands(g, w, h, ["#fbfbf7", "#1c3f9a", "#d52b1e"])),
  ukraine: mk("ukr", (g, w, h) => bands(g, w, h, ["#1f5fbf", "#f7d117"])),
  cuba: mk("cuba", (g, w, h) => {
    bands(g, w, h, ["#1f3fa0", "#fbfbf7", "#1f3fa0", "#fbfbf7", "#1f3fa0"]);
    g.fillStyle = "#d21f26";
    g.beginPath();
    g.moveTo(0, 0);
    g.lineTo(w * 0.43, h / 2);
    g.lineTo(0, h);
    g.fill();
    g.fillStyle = "#fbfbf7";
    star(g, w * 0.15, h / 2, 48);
  }),
  // the Khalq-era flag of the Democratic Republic of Afghanistan (1978-80): red, a gold emblem at the hoist
  afghanistan: mk("afg", (g, w, h) => {
    g.fillStyle = "#c8201c";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#f2c23a";
    star(g, 92, 78, 30);
    g.strokeStyle = "#f2c23a";
    g.lineWidth = 8;
    g.beginPath();
    g.arc(92, 96, 52, 0.2 * Math.PI, 0.8 * Math.PI);
    g.stroke();
  }),
  // the black-red-green tricolour of the old Afghan state, carried by many rebel groups
  afghanOld: mk("afgold", (g, w, h) => bands(g, w, h, ["#1a1a1a", "#c8201c", "#1f7a3c"], true)),
  nkorea: mk("nk", (g, w, h) => {
    bands(g, w, h, ["#1f4fa0", "#fbfbf7", "#c8201c", "#c8201c", "#c8201c", "#c8201c", "#fbfbf7", "#1f4fa0"]);
    g.fillStyle = "#fbfbf7";
    g.beginPath();
    g.arc(w * 0.36, h / 2, 78, 0, Math.PI * 2);
    g.fill();
    g.fillStyle = "#c8201c";
    star(g, w * 0.36, h / 2, 72);
  }),
  skorea: mk("sk", (g, w, h) => {
    g.fillStyle = "#fbfbf7";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#c8202e";
    g.beginPath();
    g.arc(w / 2, h / 2, 90, Math.PI, Math.PI * 2);
    g.fill();
    g.fillStyle = "#1f3f8f";
    g.beginPath();
    g.arc(w / 2, h / 2, 90, 0, Math.PI);
    g.fill();
    g.fillStyle = "#1a1a1a";
    for (const [x, y] of [[0.17, 0.2], [0.83, 0.2], [0.17, 0.8], [0.83, 0.8]]) for (let i = 0; i < 3; i++) g.fillRect(w * x - 40, h * y - 30 + i * 22, 80, 13);
  }),
  china: mk("prc", (g, w, h) => {
    g.fillStyle = "#de2910";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#ffde00";
    star(g, 100, 100, 60);
    for (const [x, y] of [[200, 40], [240, 80], [240, 140], [200, 180]]) star(g, x, y, 20);
  }),
  egypt: mk("egy", (g, w, h) => {
    bands(g, w, h, ["#c8201c", "#fbfbf7", "#1a1a1a"]);
    g.fillStyle = "#c09a3a";
    g.beginPath();
    g.arc(w / 2, h / 2, 44, 0, Math.PI * 2);
    g.fill();
  }),
  israel: mk("isr", (g, w, h) => {
    g.fillStyle = "#fbfbf7";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#1f3fa0";
    g.fillRect(0, 40, w, 50);
    g.fillRect(0, h - 90, w, 50);
    g.strokeStyle = "#1f3fa0";
    g.lineWidth = 12;
    for (const a of [-Math.PI / 2, Math.PI / 2]) {
      g.beginPath();
      for (let i = 0; i < 3; i++) {
        const q = a + (i * 2 * Math.PI) / 3;
        g.lineTo(w / 2 + Math.cos(q) * 70, h / 2 + Math.sin(q) * 70);
      }
      g.closePath();
      g.stroke();
    }
  }),
  france: mk("fra", (g, w, h) => bands(g, w, h, ["#1f3fa0", "#fbfbf7", "#d21f26"], true)),
  gdr: mk("gdr", (g, w, h) => {
    bands(g, w, h, ["#1a1a1a", "#d21f26", "#f2c23a"]);
    g.strokeStyle = "#f2c23a";
    g.lineWidth = 10;
    g.beginPath();
    g.arc(w / 2, h / 2, 58, 0, Math.PI * 2);
    g.stroke();
  }),
  frg: mk("frg", (g, w, h) => bands(g, w, h, ["#1a1a1a", "#d21f26", "#f2c23a"])),
  czechoslovakia: mk("cs", (g, w, h) => {
    bands(g, w, h, ["#fbfbf7", "#d21f26"]);
    g.fillStyle = "#1f3fa0";
    g.beginPath();
    g.moveTo(0, 0);
    g.lineTo(w / 2, h / 2);
    g.lineTo(0, h);
    g.fill();
  }),
  nvietnam: mk("nvn", (g, w, h) => {
    g.fillStyle = "#d21f26";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#ffde00";
    star(g, w / 2, h / 2, 110);
  }),
  svietnam: mk("svn", (g, w, h) => {
    g.fillStyle = "#f7d117";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#d21f26";
    for (let i = 0; i < 3; i++) g.fillRect(0, h / 2 - 70 + i * 52, w, 32);
  }),
  iran: mk("irn", (g, w, h) => bands(g, w, h, ["#239f40", "#fbfbf7", "#da0000"])),
  georgia: mk("geo", (g, w, h) => {
    g.fillStyle = "#fbfbf7";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#e8112d";
    g.fillRect(w / 2 - 36, 0, 72, h);
    g.fillRect(0, h / 2 - 36, w, 72);
    for (const [x, y] of [[0.25, 0.25], [0.75, 0.25], [0.25, 0.75], [0.75, 0.75]]) {
      g.fillRect(w * x - 10, h * y - 34, 20, 68);
      g.fillRect(w * x - 34, h * y - 10, 68, 20);
    }
  }),
  un: mk("un", (g, w, h) => {
    g.fillStyle = "#4b92db";
    g.fillRect(0, 0, w, h);
    g.strokeStyle = "#fbfbf7";
    g.lineWidth = 9;
    for (const r of [34, 62, 90]) {
      g.beginPath();
      g.arc(w / 2, h / 2, r, 0, Math.PI * 2);
      g.stroke();
    }
    g.beginPath();
    g.moveTo(w / 2 - 90, h / 2);
    g.lineTo(w / 2 + 90, h / 2);
    g.moveTo(w / 2, h / 2 - 90);
    g.lineTo(w / 2, h / 2 + 90);
    g.stroke();
  }),
};
export const flag = (id?: string) => (id && FLAGS[id] ? FLAGS[id]() : FLAGS.un());
