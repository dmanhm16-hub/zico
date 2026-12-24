---
name: ai-robox-videos
description: Create viral surreal miniature-town 3D storytime reels ("In this town, [one impossible rule]") distilled from 57.4M views of blocky toy-box Roblox-style storytelling — featuring saturated sky-blue & sunset/noir mood arcs, R6 blocky characters with swappable expressive 2D faces, lowercase dynamic-scale neon-yellow (#e3ff0f) captions at y=67%, "See that guy?" micro-vignettes, golden picture-frame flashbacks, radial anime speed-lines, triple split-screens, plain-sight clue twists, and 4th-wall endings. Builds with HyperFrames + Three.js + ElevenLabs voice casting & generation (if connected, otherwise outputs ready-to-record narration script) + Epidemic Sound music & SFX. Use whenever the user asks for "ai robox videos", "ai roblox videos", "goopie style", "in this town" story reel, surreal Roblox-style 3D storytime, or miniature-world mystery short.
---

# AI Robox Videos — Surreal Miniature-Town 3D Storytime Skill

Distilled frame-by-frame from **10 top-performing `@goopie.yt` reels (57,410,633 combined views, 2.94M–12.88M each)** — measuring every cut, camera optical-flow vector, color/lighting shift, edge density, BPM pulse, silence drop, SFX transient, bass hit, sentence rhythm, character silhouette, prop easter egg, and caption animation.

**Read before building:**
1. `STYLE-GUIDE.md` — exhaustive production bible (psychology, 6-act structure, narration/voice, music & SFX mastering, animation/transitions, blocky 3D design, mood lighting, camera rigs, color tokens, dynamic yellow captions).
2. `SCRIPT-TEMPLATES.md` — `"In this town..."` concept generator, fill-in-the-blank 6-act beat sheet, 4 proven twist endings, `"See that guy?"` citizen bank, plain-sight clue planting, and narration output formats.
3. `REEL-ANALYSES.md` — full quantitative benchmark matrix + deep individual breakdown of all 10 reference reels (57.4M views).

4. `LOCAL-FALLBACK.md` — working voice/music/SFX pipeline and lessons for sessions without ElevenLabs or Epidemic Sound (reference project: `videos/cat-sun/`).

**Starter templates:** `templates/` (`index.html`, `caption-overlay.css`, `world-3d.js`) — deterministic HyperFrames **1080×1920 vertical, 30 fps** Three.js starter with blocky R6 characters, green frog mascot, swappable comic faces, dynamic word-importance yellow captions, floating overhead score counters, golden flashback frame, radial speed-lines, and mood lighting switcher.

> **Originality rule:** Master the story grammar, pacing, lighting drama, and visual tricks — never copy a reference channel's exact scripts, plots, or character names verbatim. Create your own signature mascot outfit, hero name, sidekick animal, and original impossible town rules.

---

## End-to-End Build Workflow

### 1. Concept & Script (target: 115–130 s, 380–450 words)
Follow the 6-act architecture in `SCRIPT-TEMPLATES.md`:
1. **Hook (0–3.5 s):** `"In this town, [one crisp impossible rule]."` — zero preamble, show the impossible world at extreme scale on frame `0.0 s`.
2. **Mythic Stakes (3.5–9 s):** Drop an odd mythic number (`"300 years"`, `"500 years"`, `"10,000 mattresses"`, `"144 floors"`, `"five million straws"`) + show a visual metaphor (golden balance scale, golden flashback picture frame, split-world wall).
3. **Citizen Gag + Hero Intro (9–18 s):** `"See that guy? [1 hilarious citizen suffering/abusing the rule]."` → `"My name is [Hero]."`
4. **World-Building Micro-Vignettes (18–75 s):** 4–5 fast, concrete mini-scenes (grandma, mayor, teacher, shopkeeper/animal NPC, town rule sign) + **plant 1 visual clue in plain sight** (rewarding rewatches!).
5. **Turning Point & Climax (75–105 s):** Shift lighting mood (**golden-hour sunset / deep indigo night / red alarm**), break Rule #1, uncover the twist.
6. **Ending (105–126 s) — Pick 1 of 4 proven closers:**
   - *Plain-Sight Rewatch Bait:* `"And you? It was in this video the whole time. Since the very first shot, did you see it before I did?"`
   - *4th-Wall Phone/Door Loop:* Hero finds the viewer's screen/room and asks `"Have you checked your [basement/floor]?"` → match-cut back to `t=0.0 s`.
   - *Haunting Cliffhanger:* Slow narration to **75–103 WPM**, ominous visual reveal (glowing eyes, red wanted card).
   - *Deadpan Meta / Comment CTA:* Single-word deflation (`"Bro."`) or in-universe comment prompt (e.g., floating fake comments `"FREE [HERO]"`).

**Rhythm check:**
- **Sentence length:** **5.5–6.3 words/sentence** (punchy staccato micro-sentences — never dense paragraphs!).
- **Speaking speed:** **190–210 WPM** (median **201.8 WPM**; slow down to **~135 WPM** for silent visual-gag stories or **75–105 WPM** in the final haunting 15 s).
- **Word count:** **380–450 words** for a ~120–130 s reel (or **140–170 words** for a 45 s cut).

### 2. Build the 3D World & Visuals (HyperFrames + Three.js)
1. Load `/hyperframes` for the render contract.
2. Scaffold: `npx hyperframes init <dir> --skip-skills --skill=hyperframes`.
3. Copy `templates/index.html`, `templates/caption-overlay.css`, and `templates/world-3d.js` into the project.
4. Configure **1080×1920 vertical, 30 fps** (all 10 reference reels are 30 fps — crisp motion, fast renders, authentic Roblox-machinima feel!).
5. Use `world-3d.js` modular building blocks:
   - **Blocky R6 glossy-plastic characters** (beveled limbs, cylindrical head, chunky stylized hair, bold signature chest emblem — adapt outfits per theme while keeping the hero's signature color+emblem!).
   - **Oversized-eye sidekick mascot** (e.g., cute green frog/duck/cat riding the hero's shoulder, wearing tiny theme props like a crown or space helmet!).
   - **Swappable 2D comic `CanvasTexture` faces** (10+ expressions cached once at startup — swap on *every* emotional beat, even micro-reactions across consecutive lines!).
   - **Hyper-saturated toy-box default palette** (brightness **`158–195/255`**, saturation **`108–160/255`**) + **instant story-act mood shifts**:
     - `day`: bright cobalt sky `#3673bb` + fluffy white clouds + crisp shadows
     - `sunset`: warm amber/purple dusk sky for Act 3 despair / mystery reveals
     - `night`: deep indigo `#0f1749` + glowing emissive moon / lanterns / stars
     - `noir`: rainy dark slate `#1b1a29` + wet glossy cobblestone reflections + volumetric spotlights
     - `alarm`: flashing red `#ff2a2a` bounce light for crisis climaxes
   - **World-building text signs & props** (readable diegetic signs: `YEARS: 300 / GOLD FOUND: 0`, `STRAWS MOVED: 9`, `ELEVATOR: COMING SOON`, `NEVER OPEN THIS DOOR`).
   - **Signature VFX & Transitions:**
     - **White radial anime speed-lines** during supersonic zooms/recursion jumps
     - **Golden ornate picture-frame bezel** around `"300 years ago"` flashback shots
     - **Horizontal triple split-screen** or **vertical split-world** when contrasting two realms
     - **White flash cut** on dramatic snaps/powers/reveals
     - **Volumetric god-ray light cones** on treasure/climax reveals
     - **Ambient floating particles** (straw, snow, dust, rain, glowing orbs, floating 3D `Z` icons)
   - **Camera rules:** **Never leave the camera static** (measured static average: **1.1%**). Use **32% dolly-in**, **22% subtle breathing drift**, **17% fast tracking**, **11% dolly-out**, **7% tilt**, **5% pan**, **4% orbit/roll**.
6. Wire **every animation strictly to `renderAt(t)`** inside `window.__timelines["main"]` (paused GSAP timeline) so `npx hyperframes snapshot` and renders are 100% deterministic.

### 3. Voiceover, Music & Sound Design

#### Connector Routing Rules (Always Check First)
1. **Voiceover — ElevenLabs Connector (Picking the Right Voice Is Critical!):**
   - **If the ElevenLabs connector IS connected:** **Always pick the right voice FIRST — do NOT just grab the default voice.** List/search available voices in ElevenLabs and match the measured profile across all 10 reference reels (spectral centroid **`~2,059 Hz`**):
     - **Profile:** Warm, curious, youthful storyteller (early-to-mid 20s feel), crisp phone-speaker clarity, conversational bedtime-fable warmth × subtle conspiratorial mystery × dry comedic timing.
     - **Avoid:** Deep booming movie-trailer bass, flat corporate/newsreader monotone, hyper-shouting hype, breathy ASMR whisper, or heavy vocal fry.
     - **Range check:** Must sound natural both at brisk curious setup (**195–210 WPM**) **and** hushed dramatic slowdown (**75–103 WPM**) during cliffhangers/twists.
     - **Starting voice settings:** `stability: 0.35–0.50` (expressive, never robotic), `similarity_boost: 0.75–0.85`, `style: 0.20–0.40`, `speed: 1.02–1.10` (keep natural dramatic pauses — `~20 pauses/min`, do NOT rush to 260 WPM!).
     - **Audition & lock:** When choosing between 2–3 candidate voices, audition the opening hook (`"In this town, ... See that guy?"`) first or ask the user to pick — then **lock the chosen voice ID for all future episodes** so viewers recognize the channel instantly.
     - Generate `assets/audio/vo.mp3`, then obtain word-level timestamps (ElevenLabs alignment or `faster-whisper`) so `#e3ff0f` dynamic captions, face swaps, cuts, and SFX lock cleanly to real speech.
   - **If ElevenLabs is NOT connected:** Do **not** fake or omit narration. Output **both**:
     1. A **clean TTS-ready spoken script** (zero stage tags, word count + runtime estimate at 202 WPM) + a concise **ElevenLabs voice-casting brief** so the user picks the right voice manually.
     2. A **beat-synced cue table** (`Time | Beat | Spoken Line | Expression/Mood | Caption Highlight | Epidemic Sound SFX Cue`).
     Keep `<audio id="vo">` wired in `index.html` so dropping in `assets/audio/vo.mp3` works instantly.
2. **Music Bed & Sound Effects — Epidemic Sound Connector (Mandatory):**
   - **Always use the Epidemic Sound connector** (`SearchRecordings`, `SearchSoundEffects`, then `DownloadRecording` / `DownloadSoundEffect` → download into `assets/audio/`) for **both** the continuous mood-matched music bed and every single SFX hit.
   - If Epidemic Sound is unavailable in a session, clearly tell the user and list the exact music/SFX search queries & timestamps needed — never silently drop sound design.

#### Measured Broadcast Mastering Targets (All 10 Reels — EBU R128 Audited)
- **Integrated LUFS:** **`-14.1 LUFS`** (9/10 reels literally exact `-14.1 LUFS`, 1 at `-14.2`!), **LRA `2.3–4.1 LU`** (median **`3.1 LU`**, `6.7 LU` on cinematic recursion), **True Peak `-0.8` to `-3.1 dBFS`** (median **`-2.2 dBFS`**).
- **Overall RMS loudness:** **`-17.1` to `-17.5 dB RMS`** (mean **`-17.28 dB`**).
- **Dynamic range (P95 − P10):** **`15.2–17.6 dB`** (median **`16.6 dB`** — noticeably *more cinematic breathing room* than fast-cut engineering reels!).
- **Music/ambience floor (P10):** **`-27.7` to `-30.0 dB`** (median **`-29.3 dB`** — subtle whimsical/mysterious bed sitting **~11–13 dB** beneath the narrator, dropping out cleanly on **2–4 dramatic silence dips ≥ 0.6 s**!).
- **SFX density:** **`6.1–7.5` transients/10 s** (median **`7.11/10 s`** — ~1 crisp hit every **1.4 s**!).
- **Sub-bass hits:** **`28–42` bass hits per reel** (median **`32.5`** — heavy atmospheric booms, giant footsteps, door slams, reveals!).
- Place every `<audio>` clip with `id`, `class="clip"`, `data-start`, `data-duration`, aligning `moments.peak` (`npx hyperframes audio <file> --json`) 1 frame after the visual hit.

### 4. Dynamic Word-Importance Captions (Signature Look — 1080p Pixel-Audited!)
Use `templates/caption-overlay.css`:
- **Position:** Dead-center horizontally, **`y = 67.0%`** (`1286 px` of `1920 px` — pixel-locked across **10/10 reels** at `66.7–67.2%`!).
- **Case & Color:** **Lowercase** (preserving proper nouns like `Bartholomew`, `Eli`, `Jerome`, `Ben`, `Dave`), **electric neon yellow-lime (`#e3ff0f` — measured `#e0fc06` to `#e3ff13` across all 10/10 reels!)** with heavy **`#111111` stroke (`paint-order: stroke fill`)** + crisp drop shadow.
- **Dynamic Importance Scale-Pop:** Show **1 word at a time** — scale key nouns, verbs, and numbers **HUGE (`62–80 px`)** and tiny connectors/articles (`the`, `a`, `in`, `is`, `it`, `my`, `to`, `and`, `did`, `was`) **SMALL (`28–42 px`)**! Pop in with `scale 0.72 → 1.08 → 1.0` over `0.10 s`.
- **Optional Floating Overhead Status Counters** (for score/rule/money worlds like *Aura Farming* or *Breaking the Law*): bright **GREEN (`#22c55e`)** for positive/reward, **WHITE** for zero, **RED (`#ef4444`)** for negative/penalty — anchored directly above characters' heads!

### 5. QA & Render Gates
1. `npx hyperframes check --json` — fix all warnings.
2. Snapshot **at least 12 key beats** (`--at 0.0,1.5,4.0,8.5,15,35,55,75,92,108,118,end`) and inspect visually:
   - Frame `0.0 s` immediately shows the **impossible world at absurd scale**?
   - Hero silhouette and eyes completely clear of captions (`y = 67.0%`)?
   - Plain-sight clue actually visible early in the reel (if using rewatch-bait ending)?
   - Distinct lighting/sky shift in Act 3 climax?
   - Expressive 2D face swaps matching every emotion beat?
   - Final shot cleanly loops to frame 0 (or nails the cliffhanger/punchline)?
3. Render `renders/final.mp4` (1080×1920, 30 fps) and optionally encode a crisp CRF 20–21 share copy with `ffmpeg`.

---

## Pitfalls to Avoid
- **Starting too small:** Frame `0.0 s` must show the *entire absurd premise* visually (giant haystack towering over tiny houses, giant shark mouth containing a city, split ocean/desert wall).
- **Speaking too fast:** Unlike 260 WPM engineering comedy, surreal storytime needs **breathing room (~195–210 WPM, ~6 words/sentence, real pauses)** so viewers feel wonder, dread, and humor.
- **Flat lighting all reel:** Always shift time-of-day or color temperature at the climax (day → sunset → indigo night / red alarm → day resolution).
- **Static uniform captions:** Flat white sentences kill the signature rhythm — use **`#e3ff0f` neon-yellow single-word captions at `y = 67.0%` with dynamic size contrast** (and preserve proper-noun capitals).
- **Forgetting diegetic clues:** Environmental signs, background props, and a tiny clue planted early double rewatch rate and comment velocity.
- **Re-drawing CanvasTextures every frame:** Cache all 2D comic face textures once on load and swap `material.map` references.
