// Render many stills with one browser: node tools/stills.mjs <outDir> <scale> <Comp:frame> [<Comp:frame> ...]
// Bundle first: npx remotion bundle src/index.ts --out-dir=build
import path from "node:path";
import fs from "node:fs";
import { openBrowser, renderStill, selectComposition } from "@remotion/renderer";

const [outDir, scaleArg, ...jobs] = process.argv.slice(2);
const scale = Number(scaleArg);
const serveUrl = path.resolve(process.env.BUILD ?? "build");
fs.mkdirSync(outDir, { recursive: true });
const browser = await openBrowser("chrome", {
  browserExecutable: process.env.CHROME ?? "/usr/bin/google-chrome",
  chromiumOptions: { gl: "angle" },
  chromeMode: "chrome-for-testing",
});
const comps = new Map();
for (const job of jobs) {
  const [id, fr] = job.split(":");
  if (!comps.has(id)) comps.set(id, await selectComposition({ serveUrl, id, puppeteerInstance: browser, timeoutInMilliseconds: 240000 }));
  const composition = comps.get(id);
  const output = path.join(outDir, `${id}_${String(fr).padStart(4, "0")}.jpg`);
  await renderStill({ composition, serveUrl, output, frame: Number(fr), scale, imageFormat: "jpeg", jpegQuality: 85, puppeteerInstance: browser, timeoutInMilliseconds: 240000, chromiumOptions: { gl: "angle" } });
  console.log(output);
}
await browser.close({ silent: true });
