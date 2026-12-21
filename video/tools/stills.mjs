// Render one still per shot of an episode from a bundle, with one browser.
// node tools/stills.mjs <bundleDir> <compId> <outDir> <frame,frame,...>
import { openBrowser, renderStill, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
import path from "node:path";
const [bundle, id, outDir, list] = process.argv.slice(2);
fs.mkdirSync(outDir, { recursive: true });
const browser = await openBrowser("chrome-for-testing", { browserExecutable: "/opt/pw-browsers/chromium", chromiumOptions: { gl: "swangle" } });
const serveUrl = path.resolve(bundle);
const composition = await selectComposition({ serveUrl, id, puppeteerInstance: browser, timeoutInMilliseconds: 240000 });
for (const f of list.split(",").map(Number)) {
  const output = path.join(outDir, String(f).padStart(4, "0") + ".jpg");
  await renderStill({ serveUrl, composition, frame: f, output, imageFormat: "jpeg", scale: 0.3334, puppeteerInstance: browser, timeoutInMilliseconds: 240000, chromiumOptions: { gl: "swangle" } });
  console.log("still", f);
}
await browser.close({ silent: true });
