// Flags as canvas textures, simplified but true to the period: the flag a country flew in the year of the episode.
import type * as THREE from "three";
import { canvasTex } from "../inkbeat/core/kit";

type G = CanvasRenderingContext2D;
const star = (g: G, x: number, y: number, R: number, r = R * 0.42, rot = -Math.PI / 2) => {
  g.beginPath();
  for (let i = 0; i < 10; i++) {
    const a = rot + (i * Math.PI) / 5, q = i % 2 ? r : R;
    g.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q);
  }
  g.closePath();
  g.fill();
};
const bands = (g: G, w: number, h: number, cols: string[], vertical = false) =>
  cols.forEach((c, i) => {
    g.fillStyle = c;
    if (vertical) g.fillRect((i * w) / cols.length, 0, w / cols.length + 1, h);
    else g.fillRect(0, (i * h) / cols.length, w, h / cols.length + 1);
  });
const crescent = (g: G, x: number, y: number, r: number, bg: string, fg = "#fbfbf7", off = 0.32) => {
  g.fillStyle = fg;
  g.beginPath();
  g.arc(x, y, r, 0, 7);
  g.fill();
  g.fillStyle = bg;
  g.beginPath();
  g.arc(x + r * off, y - r * 0.05, r * 0.82, 0, 7);
  g.fill();
};

const DRAW: Record<string, (g: G, w: number, h: number) => void> = {
  // Ottoman Empire 1844-1922: red, a white crescent and star
  ottoman: (g, w, h) => {
    g.fillStyle = "#c8102e";
    g.fillRect(0, 0, w, h);
    crescent(g, w * 0.4, h / 2, h * 0.27, "#c8102e");
    g.fillStyle = "#fbfbf7";
    star(g, w * 0.62, h / 2, h * 0.13, h * 0.055, Math.PI);
  },
  // the plain red banner of the 1917 revolution (the Soviet state flag came later)
  red: (g, w, h) => {
    g.fillStyle = "#b3141a";
    g.fillRect(0, 0, w, h);
  },
  // Iraq 1963-1991: red, white, black, three green stars
  iraq: (g, w, h) => {
    bands(g, w, h, ["#d8262c", "#fbfbf7", "#1a1a1e"]);
    g.fillStyle = "#1f8a4c";
    for (const x of [0.28, 0.5, 0.72]) star(g, w * x, h / 2, 38, 16);
  },
  // Iran under the Shah: green, white, red, the lion and sun in the middle
  iranShah: (g, w, h) => {
    bands(g, w, h, ["#239f40", "#fbfbf7", "#da0000"]);
    g.fillStyle = "#e0a526";
    g.beginPath();
    g.arc(w / 2, h / 2 - 8, 34, 0, 7);
    g.fill();
    g.fillStyle = "#b36b14";
    g.fillRect(w / 2 - 46, h / 2 + 14, 92, 18);
    g.fillStyle = "#f2c23a";
    for (let i = 0; i < 12; i++) {
      const a = (i * Math.PI) / 6;
      g.fillRect(w / 2 + Math.cos(a) * 40 - 3, h / 2 - 8 + Math.sin(a) * 40 - 3, 6, 6);
    }
  },
  // Islamic Republic of Iran (from 1980): green, white, red, a red emblem in the middle
  iran79: (g, w, h) => bands(g, w, h, ["#239f40", "#fbfbf7", "#da0000"]), // the plain tricolour of 1979, before the July 1980 emblem
  iranIR: (g, w, h) => {
    bands(g, w, h, ["#239f40", "#fbfbf7", "#da0000"]);
    g.strokeStyle = "#da0000";
    g.lineWidth = 9;
    g.beginPath();
    g.arc(w / 2 - 16, h / 2, 30, Math.PI * 0.6, Math.PI * 1.4);
    g.stroke();
    g.beginPath();
    g.arc(w / 2 + 16, h / 2, 30, -Math.PI * 0.4, Math.PI * 0.4);
    g.stroke();
    g.fillStyle = "#da0000";
    g.fillRect(w / 2 - 4, h / 2 - 40, 8, 80);
  },
  // Egypt 1953-1958: green, white crescent, three white stars
  egypt56: (g, w, h) => {
    g.fillStyle = "#1f8a4c";
    g.fillRect(0, 0, w, h);
    crescent(g, w * 0.46, h / 2, 95, "#1f8a4c", "#fbfbf7", -0.32);
    g.fillStyle = "#fbfbf7";
    star(g, w * 0.56, h * 0.32, 24);
    star(g, w * 0.6, h * 0.5, 24);
    star(g, w * 0.56, h * 0.68, 24);
  },
  // United Arab Republic flag, used by Egypt 1958-1972: red, white, black, two green stars
  uar: (g, w, h) => {
    bands(g, w, h, ["#ce1126", "#fbfbf7", "#1a1a1e"]);
    g.fillStyle = "#1f8a4c";
    for (const x of [0.38, 0.62]) star(g, w * x, h / 2, 38, 16);
  },
  // Federation of Arab Republics, flown by Egypt and Syria in 1973: red, white, black, a gold hawk in the middle
  far: (g, w, h) => {
    bands(g, w, h, ["#ce1126", "#fbfbf7", "#1a1a1e"]);
    g.fillStyle = "#c09a2a";
    g.beginPath();
    g.moveTo(w / 2, h / 2 - 52);
    g.lineTo(w / 2 + 70, h / 2 - 10);
    g.lineTo(w / 2 + 30, h / 2 + 4);
    g.lineTo(w / 2 + 22, h / 2 + 52);
    g.lineTo(w / 2 - 22, h / 2 + 52);
    g.lineTo(w / 2 - 30, h / 2 + 4);
    g.lineTo(w / 2 - 70, h / 2 - 10);
    g.closePath();
    g.fill();
  },
  // Syria 1963-1972: red, white, black, three green stars
  syria: (g, w, h) => {
    bands(g, w, h, ["#ce1126", "#fbfbf7", "#1a1a1e"]);
    g.fillStyle = "#1f8a4c";
    for (const x of [0.3, 0.5, 0.7]) star(g, w * x, h / 2, 34, 14);
  },
  // Jordan: black, white, green, a red chevron with a white seven-pointed star
  jordan: (g, w, h) => {
    bands(g, w, h, ["#1a1a1e", "#fbfbf7", "#1f8a4c"]);
    g.fillStyle = "#ce1126";
    g.beginPath();
    g.moveTo(0, 0);
    g.lineTo(w * 0.5, h / 2);
    g.lineTo(0, h);
    g.fill();
    g.fillStyle = "#fbfbf7";
    g.beginPath();
    for (let i = 0; i < 14; i++) {
      const a = -Math.PI / 2 + (i * Math.PI) / 7, q = i % 2 ? 9 : 22;
      g.lineTo(w * 0.17 + Math.cos(a) * q, h / 2 + Math.sin(a) * q);
    }
    g.fill();
  },
  // Israel: white, two blue stripes, the blue Star of David
  israel: (g, w, h) => {
    g.fillStyle = "#fbfbf7";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#0038b8";
    g.fillRect(0, h * 0.1, w, h * 0.15);
    g.fillRect(0, h * 0.75, w, h * 0.15);
    g.strokeStyle = "#0038b8";
    g.lineWidth = 11;
    for (const rot of [-Math.PI / 2, Math.PI / 2]) {
      g.beginPath();
      for (let i = 0; i < 3; i++) {
        const a = rot + (i * Math.PI * 2) / 3;
        g.lineTo(w / 2 + Math.cos(a) * 62, h / 2 + Math.sin(a) * 62);
      }
      g.closePath();
      g.stroke();
    }
  },
  // United Kingdom: the Union Flag
  uk: (g, w, h) => {
    g.fillStyle = "#012169";
    g.fillRect(0, 0, w, h);
    const diag = (lw: number, c: string) => {
      g.strokeStyle = c;
      g.lineWidth = lw;
      g.beginPath();
      g.moveTo(0, 0);
      g.lineTo(w, h);
      g.moveTo(w, 0);
      g.lineTo(0, h);
      g.stroke();
    };
    diag(h * 0.2, "#fbfbf7");
    diag(h * 0.07, "#c8102e");
    g.fillStyle = "#fbfbf7";
    g.fillRect(w / 2 - h * 0.17, 0, h * 0.34, h);
    g.fillRect(0, h / 2 - h * 0.17, w, h * 0.34);
    g.fillStyle = "#c8102e";
    g.fillRect(w / 2 - h * 0.1, 0, h * 0.2, h);
    g.fillRect(0, h / 2 - h * 0.1, w, h * 0.2);
  },
  france: (g, w, h) => bands(g, w, h, ["#002395", "#fbfbf7", "#ed2939"], true),
  germany: (g, w, h) => bands(g, w, h, ["#1a1a1e", "#d8161e", "#f2c23a"]),
  poland: (g, w, h) => bands(g, w, h, ["#fbfbf7", "#dc143c"]),
  bulgaria: (g, w, h) => bands(g, w, h, ["#fbfbf7", "#1f8a5c", "#d62612"]),
  sweden: (g, w, h) => {
    g.fillStyle = "#1a5a9a";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#f2c23a";
    g.fillRect(w * 0.3, 0, w * 0.12, h);
    g.fillRect(0, h * 0.4, w, h * 0.2);
  },
  czech: (g, w, h) => {
    bands(g, w, h, ["#fbfbf7", "#d7141a"]);
    g.fillStyle = "#11457e";
    g.beginPath();
    g.moveTo(0, 0);
    g.lineTo(w / 2, h / 2);
    g.lineTo(0, h);
    g.fill();
  },
  portugal: (g, w, h) => {
    g.fillStyle = "#c8202a";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#1f6a34";
    g.fillRect(0, 0, w * 0.4, h);
    g.strokeStyle = "#f2c23a";
    g.lineWidth = 12;
    g.beginPath();
    g.arc(w * 0.4, h / 2, h * 0.2, 0, 7);
    g.stroke();
    g.fillStyle = "#fbfbf7";
    g.fillRect(w * 0.4 - h * 0.09, h * 0.39, h * 0.18, h * 0.22);
    g.fillStyle = "#2a3f8a";
    g.fillRect(w * 0.4 - h * 0.035, h * 0.44, h * 0.07, h * 0.12);
  },
  netherlands: (g, w, h) => bands(g, w, h, ["#ae1c28", "#fbfbf7", "#21468b"]),
  usa: (g, w, h) => {
    for (let i = 0; i < 13; i++) {
      g.fillStyle = i % 2 ? "#fbfbf7" : "#c8322c";
      g.fillRect(0, (i * h) / 13, w, h / 13 + 1);
    }
    g.fillStyle = "#2a3f7a";
    g.fillRect(0, 0, w * 0.42, (h * 7) / 13);
    g.fillStyle = "#fbfbf7";
    for (let r = 0; r < 4; r++) for (let c = 0; c < 5; c++) star(g, 34 + c * 54, 30 + r * 48, 12);
  },
  ussr: (g, w, h) => {
    g.fillStyle = "#c8201c";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#f2c23a";
    star(g, 110, 70, 26);
    g.strokeStyle = "#f2c23a";
    g.lineWidth = 12;
    g.beginPath();
    g.arc(110, 150, 40, Math.PI * 0.1, Math.PI * 1.1);
    g.stroke();
    g.fillRect(70, 120, 70, 12);
  },
  // Saudi Arabia: green with a white sword (the inscription is left out, not imitated)
  saudi: (g, w, h) => {
    g.fillStyle = "#006c35";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#fbfbf7";
    g.fillRect(w * 0.22, h * 0.7, w * 0.56, 10);
    g.fillRect(w * 0.7, h * 0.66, 8, 26);
  },
  // Canada: red, white, red with a plain maple leaf shape
  canada: (g, w, h) => {
    g.fillStyle = "#fbfbf7";
    g.fillRect(0, 0, w, h);
    g.fillStyle = "#d52b1e";
    g.fillRect(0, 0, w / 4, h);
    g.fillRect((w * 3) / 4, 0, w / 4, h);
    const half: [number, number][] = [[0, -130], [28, -78], [62, -96], [50, -22], [88, -58], [98, -34], [136, -42], [118, -2], [140, 14], [74, 66], [82, 90], [8, 80], [10, 140]];
    g.beginPath();
    half.forEach(([x, y], i) => (i ? g.lineTo(w / 2 + x, h / 2 + y) : g.moveTo(w / 2 + x, h / 2 + y)));
    [...half].reverse().forEach(([x, y]) => g.lineTo(w / 2 - x, h / 2 + y));
    g.closePath();
    g.fill();
  },
  // Algeria: green and white halves, a red crescent and star
  algeria: (g, w, h) => {
    g.fillStyle = "#006233";
    g.fillRect(0, 0, w / 2, h);
    g.fillStyle = "#fbfbf7";
    g.fillRect(w / 2, 0, w / 2, h);
    g.fillStyle = "#d21034";
    g.beginPath();
    g.arc(w / 2, h / 2, 105, 0.62, Math.PI * 2 - 0.62);
    g.arc(w / 2 + 34, h / 2, 82, Math.PI * 2 - 0.72, 0.72, true);
    g.closePath();
    g.fill();
    star(g, w / 2 + 52, h / 2, 44, 17, Math.PI);
  },
  un: (g, w, h) => {
    g.fillStyle = "#5b92e5";
    g.fillRect(0, 0, w, h);
    g.strokeStyle = "#fbfbf7";
    g.lineWidth = 8;
    for (const r of [30, 60, 90]) {
      g.beginPath();
      g.arc(w / 2, h / 2, r, 0, 7);
      g.stroke();
    }
  },
};
export type FlagKey = keyof typeof DRAW;
export const flag = (k: string): THREE.Texture => canvasTex("flag_" + k, 760, 440, DRAW[k] ?? DRAW.un);
