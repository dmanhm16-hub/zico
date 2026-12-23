# Late Shift Heroes

Original 41 s wordless 2D slapstick short (1080p, 30 fps). Characters, story, art and sound are original.

- `film.js` – characters, props, shots; `draw(t)` paints any moment. `index.html` embeds the Bangers font (SIL OFL).
- `score.py out.wav` – music and effects (numpy, scipy).
- `node render.cjs still <dir> t1,t2` / `node render.cjs film <dir> 4` – needs Playwright; mux the frames and wav with ffmpeg.
