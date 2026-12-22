// Flag textures for the film sets (drawn on a canvas, cached by key).
import { canvasTex } from "../inkbeat/core/kit";
import { usaTex } from "../gulf/Film";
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
  ussr: mk("ussr2", (g, w, h) => {
    const gold = "#f2c23a", red = "#c8201c";
    g.fillStyle = red;
    g.fillRect(0, 0, w, h);
    // the star: gold with a red heart
    g.fillStyle = gold;
    star(g, 170, 66, 34);
    g.fillStyle = red;
    star(g, 170, 66, 18);
    // the sickle: a crescent blade open to the left, with a short handle
    g.fillStyle = gold;
    g.beginPath();
    g.arc(166, 166, 62, -Math.PI * 0.42, Math.PI * 0.8);
    g.arc(154, 160, 55, Math.PI * 0.74, -Math.PI * 0.36, true);
    g.fill();
    g.lineCap = "round";
    g.strokeStyle = gold;
    g.lineWidth = 15;
    g.beginPath();
    g.moveTo(121, 203);
    g.lineTo(102, 222);
    g.stroke();
    // the hammer across it
    g.save();
    g.translate(168, 168);
    g.rotate(-Math.PI / 4);
    g.fillRect(-7, -40, 14, 108);
    g.fillRect(-32, -58, 58, 27);
    g.restore();
  }),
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
  // Egypt 1958-1972 (United Arab Republic)
  egypt67: mk("egy67", (g, w, h) => {
    bands(g, w, h, ["#c8201c", "#fbfbf7", "#1a1a1a"]);
    g.fillStyle = "#1d7a3a";
    star(g, w * 0.34, h / 2, 50);
    star(g, w * 0.66, h / 2, 50);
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
  // Austria-Hungary's merchant flag of 1869-1918, without the shields
  austrohung: mk("ah", (g, w, h) => {
    bands(g, w, h, ["#c8202e", "#fbfbf7", "#c8202e"]);
    g.fillStyle = "#2a7a3c";
    g.fillRect(w / 2, (h * 2) / 3, w / 2, h / 3 + 1);
  }),
  serbia: mk("srb", (g, w, h) => bands(g, w, h, ["#c8202e", "#1f3f8f", "#fbfbf7"])),
  // black-white-red: the German Empire, and again Germany's national colours from 1933
  reich: mk("dr", (g, w, h) => bands(g, w, h, ["#1a1a1a", "#fbfbf7", "#c8202e"])),
  poland: mk("pol", (g, w, h) => bands(g, w, h, ["#fbfbf7", "#d4213d"])),
  finland: mk("fin", (g, w, h) => {
    g.fillStyle = "#fbfbf7";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#1f3f8f";
    g.fillRect(w * 0.27, 0, 100, h);
    g.fillRect(0, h / 2 - 50, w, 100);
  }),
  japan: mk("jpn", (g, w, h) => {
    g.fillStyle = "#fbfbf7";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#bc002d";
    g.beginPath();
    g.arc(w / 2, h / 2, 112, 0, Math.PI * 2);
    g.fill();
  }),
  // Hungary 1956: the tricolour with the communist arms cut out of it
  hungary56: mk("hun", (g, w, h) => {
    bands(g, w, h, ["#c8202e", "#fbfbf7", "#2f7a4c"]);
    g.fillStyle = "#17141c";
    g.beginPath();
    g.ellipse(w / 2, h / 2, 74, 82, 0, 0, Math.PI * 2);
    g.fill();
  }),
  india: mk("ind", (g, w, h) => {
    bands(g, w, h, ["#ff9933", "#fbfbf7", "#138808"]);
    g.strokeStyle = "#1f2f8f";
    g.lineWidth = 7;
    g.beginPath();
    g.arc(w / 2, h / 2, 50, 0, Math.PI * 2);
    g.stroke();
    g.lineWidth = 3;
    for (let i = 0; i < 24; i++) {
      const a = (i * Math.PI) / 12;
      g.beginPath();
      g.moveTo(w / 2, h / 2);
      g.lineTo(w / 2 + Math.cos(a) * 50, h / 2 + Math.sin(a) * 50);
      g.stroke();
    }
  }),
  pakistan: mk("pak", (g, w, h) => {
    g.fillStyle = "#0f5a32";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#fbfbf7";
    g.fillRect(0, 0, w / 4, h);
    g.beginPath();
    g.arc(w * 0.62, h / 2, 100, 0, Math.PI * 2);
    g.fill();
    g.fillStyle = "#0f5a32";
    g.beginPath();
    g.arc(w * 0.66, h * 0.45, 92, 0, Math.PI * 2);
    g.fill();
    g.fillStyle = "#fbfbf7";
    star(g, w * 0.72, h * 0.36, 34);
  }),
  bangladesh: mk("bgd", (g, w, h) => {
    g.fillStyle = "#0a6a4e";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#f42a41";
    g.beginPath();
    g.arc(w * 0.45, h / 2, 122, 0, Math.PI * 2);
    g.fill();
  }),
  cyprus: mk("cyp", (g, w, h) => {
    g.fillStyle = "#fbfbf7";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#d57800";
    g.beginPath();
    ([[170, 210], [205, 165], [280, 160], [330, 130], [440, 82], [380, 145], [390, 180], [330, 215], [270, 238], [205, 236]] as const).forEach(([x, y]) => g.lineTo(x, y));
    g.closePath();
    g.fill();
    g.strokeStyle = "#4e6b30";
    g.lineWidth = 12;
    g.lineCap = "round";
    for (const k of [-1, 1]) {
      g.beginPath();
      g.arc(w / 2, 240, 80, Math.PI / 2 - k * 0.15, Math.PI / 2 - k * 0.95, k > 0);
      g.stroke();
    }
  }),
  // Greece's flag on land until 1978: a plain white cross on blue
  greece: mk("grc", (g, w, h) => {
    const u = h / 9, b = "#17407f"; // the striped flag, in the dark blue of 1970-1975
    bands(g, w, h, [b, "#fbfbf7", b, "#fbfbf7", b, "#fbfbf7", b, "#fbfbf7", b]);
    g.fillStyle = b;
    g.fillRect(0, 0, u * 5, u * 5);
    g.fillStyle = "#fbfbf7";
    g.fillRect(u * 2, 0, u, u * 5);
    g.fillRect(0, u * 2, u * 5, u);
  }),
  turkey: mk("tur", (g, w, h) => {
    g.fillStyle = "#e30a17";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#fbfbf7";
    g.beginPath();
    g.arc(w * 0.38, h / 2, 100, 0, Math.PI * 2);
    g.fill();
    g.fillStyle = "#e30a17";
    g.beginPath();
    g.arc(w * 0.42, h / 2, 80, 0, Math.PI * 2);
    g.fill();
    g.fillStyle = "#fbfbf7";
    star(g, w * 0.6, h / 2, 46);
  }),
  // Democratic Kampuchea: a yellow three-towered temple on red
  kampuchea: mk("dk", (g, w, h) => {
    g.fillStyle = "#c8102e";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#f2c23a";
    g.fillRect(170, 262, 260, 34);
    g.fillRect(195, 232, 210, 34);
    for (const [x, t] of [[215, 170], [300, 120], [385, 170]]) {
      g.beginPath();
      g.moveTo(x - 27, 235);
      g.lineTo(x - 22, t + 30);
      g.lineTo(x, t);
      g.lineTo(x + 22, t + 30);
      g.lineTo(x + 27, 235);
      g.fill();
    }
  }),
  grenada: mk("grd", (g, w, h) => {
    g.fillStyle = "#ce1126";
    g.fillRect(0, 0, w, h);
    const x0 = 56, y0 = 56, x1 = w - 56, y1 = h - 56;
    const tri = (c: string, pts: number[][]) => {
      g.fillStyle = c;
      g.beginPath();
      pts.forEach(([x, y]) => g.lineTo(x, y));
      g.fill();
    };
    tri("#fcd116", [[x0, y0], [x1, y0], [w / 2, h / 2]]);
    tri("#fcd116", [[x0, y1], [x1, y1], [w / 2, h / 2]]);
    tri("#0a7a4e", [[x0, y0], [x0, y1], [w / 2, h / 2]]);
    tri("#0a7a4e", [[x1, y0], [x1, y1], [w / 2, h / 2]]);
    g.fillStyle = "#ce1126";
    g.beginPath();
    g.arc(w / 2, h / 2, 48, 0, Math.PI * 2);
    g.fill();
    g.fillStyle = "#fcd116";
    star(g, w / 2, h / 2, 42);
    for (const y of [28, h - 28]) for (const x of [130, 300, 470]) star(g, x, y, 22);
  }),
  panama: mk("pan", (g, w, h) => {
    g.fillStyle = "#fbfbf7";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#c8202e";
    g.fillRect(w / 2, 0, w / 2, h / 2);
    star(g, w * 0.75, h * 0.75, 56);
    g.fillStyle = "#1f3f8f";
    g.fillRect(0, h / 2, w / 2, h / 2);
    star(g, w * 0.25, h * 0.25, 56);
  }),
  yugoslavia: mk("yug", (g, w, h) => bands(g, w, h, ["#1f3f8f", "#fbfbf7", "#c8202e"])),
  nato: mk("nato", (g, w, h) => {
    g.fillStyle = "#12357e";
    g.fillRect(0, 0, w, h);
    g.strokeStyle = "#fbfbf7";
    g.lineWidth = 9;
    g.beginPath();
    g.arc(w / 2, h / 2, 88, 0, Math.PI * 2);
    g.stroke();
    g.fillStyle = "#fbfbf7";
    star(g, w / 2, h / 2, 112, 4, 0.26);
  }),
  kuwait: mk("kwt", (g, w, h) => {
    bands(g, w, h, ["#0a7a3c", "#fbfbf7", "#ce1126"]);
    g.fillStyle = "#17141c";
    g.beginPath();
    g.moveTo(0, 0);
    g.lineTo(w / 4, h / 3);
    g.lineTo(w / 4, (h * 2) / 3);
    g.lineTo(0, h);
    g.fill();
  }),
  jordan: mk("jor", (g, w, h) => {
    bands(g, w, h, ["#17141c", "#fbfbf7", "#0a7a3c"]);
    g.fillStyle = "#ce1126";
    g.beginPath();
    g.moveTo(0, 0);
    g.lineTo(w / 2, h / 2);
    g.lineTo(0, h);
    g.fill();
    g.fillStyle = "#fbfbf7";
    star(g, w * 0.16, h / 2, 26, 7);
  }),
  // the Holy See: yellow and white, with a simplified pair of crossed keys
  vatican: mk("vat", (g, w, h) => {
    bands(g, w, h, ["#ffe000", "#fbfbf7"], true);
    g.lineWidth = 12;
    for (const [k, c] of [[-1, "#c9a227"], [1, "#9a9aa2"]] as const) {
      g.strokeStyle = c;
      g.beginPath();
      g.moveTo(w * 0.75 - k * 55, h / 2 + 70);
      g.lineTo(w * 0.75 + k * 45, h / 2 - 50);
      g.stroke();
      g.beginPath();
      g.arc(w * 0.75 - k * 62, h / 2 + 82, 18, 0, Math.PI * 2);
      g.stroke();
    }
  }),
  // ---- the vertical films
  none: mk("none", (g, w, h) => {
    g.fillStyle = "#3a3640";
    g.fillRect(0, 0, w, h);
  }),
  italy: mk("ita", (g, w, h) => {
    bands(g, w, h, ["#2f8f4e", "#fbfbf7", "#c8202e"], true);
    g.fillStyle = "#1f4fa0";
    g.fillRect(w / 2 - 54, h / 2 - 66, 108, 104);
    g.beginPath();
    g.moveTo(w / 2 - 54, h / 2 + 37);
    g.lineTo(w / 2 + 54, h / 2 + 37);
    g.lineTo(w / 2, h / 2 + 88);
    g.fill();
    g.fillStyle = "#c8202e";
    g.fillRect(w / 2 - 44, h / 2 - 56, 88, 94);
    g.fillStyle = "#fbfbf7";
    g.fillRect(w / 2 - 11, h / 2 - 56, 22, 112);
    g.fillRect(w / 2 - 44, h / 2 - 20, 88, 22);
  }),
  manchukuo: mk("mch", (g, w, h) => {
    g.fillStyle = "#f2c23a";
    g.fillRect(0, 0, w, h);
    ["#c8202e", "#1f4fa0", "#fbfbf7", "#17141c"].forEach((c, i) => {
      g.fillStyle = c;
      g.fillRect(0, i * 50, w * 0.42, 51);
    });
  }),
  roc: mk("roc", (g, w, h) => {
    g.fillStyle = "#c8202e";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#1c2f8a";
    g.fillRect(0, 0, w / 2, h / 2);
    g.fillStyle = "#fbfbf7";
    star(g, w / 4, h / 4, 78, 12, 0.6);
    g.fillStyle = "#1c2f8a";
    g.beginPath();
    g.arc(w / 4, h / 4, 43, 0, Math.PI * 2);
    g.fill();
    g.fillStyle = "#fbfbf7";
    g.beginPath();
    g.arc(w / 4, h / 4, 37, 0, Math.PI * 2);
    g.fill();
  }),
  // the League had no agreed flag, so a plain name board stands in for one
  league: mk("lea", (g, w, h) => {
    g.fillStyle = "#e8e2d0";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#1f3a6a";
    g.textAlign = "center";
    g.font = "700 74px Georgia, serif";
    g.fillText("LEAGUE", w / 2, 160);
    g.font = "700 50px Georgia, serif";
    g.fillText("OF NATIONS", w / 2, 250);
    g.fillRect(150, 290, 300, 6);
  }),
  egypt48: mk("egy48", (g, w, h) => {
    g.fillStyle = "#1f7a45";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#fbfbf7";
    g.beginPath();
    g.arc(w * 0.42, h / 2, 120, 0, Math.PI * 2);
    g.fill();
    g.fillStyle = "#1f7a45";
    g.beginPath();
    g.arc(w * 0.42 + 42, h / 2, 100, 0, Math.PI * 2);
    g.fill();
    g.fillStyle = "#fbfbf7";
    star(g, w * 0.47, h / 2 - 52, 24);
    star(g, w * 0.47, h / 2 + 56, 24);
    star(g, w * 0.55, h / 2, 24);
  }),
  bosnia92: mk("bih", (g, w, h) => {
    g.fillStyle = "#fbfbf7";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#1f3f9a";
    g.beginPath();
    g.moveTo(w / 2 - 95, 90);
    g.lineTo(w / 2 + 95, 90);
    g.lineTo(w / 2 + 95, 215);
    g.quadraticCurveTo(w / 2 + 85, 290, w / 2, 325);
    g.quadraticCurveTo(w / 2 - 85, 290, w / 2 - 95, 215);
    g.fill();
    g.save();
    g.clip();
    g.strokeStyle = "#f2c23a";
    g.lineWidth = 26;
    g.beginPath();
    g.moveTo(w / 2 - 110, 80);
    g.lineTo(w / 2 + 100, 330);
    g.stroke();
    g.restore();
    g.fillStyle = "#f2c23a";
    for (const [x, y] of [[-50, 175], [-20, 250], [55, 130], [50, 200], [0, 120]]) star(g, w / 2 + x, y, 17, 6, 0.4);
  }),
  srpska: mk("srp", (g, w, h) => bands(g, w, h, ["#c8202e", "#1f3f9a", "#fbfbf7"])),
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
