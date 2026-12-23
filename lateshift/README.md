# Late Shift Heroes

Original 41 s wordless 2D slapstick short (1080p, 30 fps). Characters, story, art and sound are original.

- `core.js` helpers and the layer lighting, `cast.js` characters and props, `world.js` street, camera and finishing, `shots.js` the shot list; `draw(t)` paints any moment. `index.html` embeds the Bangers font (SIL OFL).
- `score.py out.wav` – music and effects (numpy, scipy).
- `node render.cjs still <dir> t1,t2` / `node render.cjs film <dir> 4` – needs Playwright; then `./encode.sh <frames> <wav> <out.mp4>`.
