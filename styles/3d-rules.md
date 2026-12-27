# 3D Video Lineup — Production Rules (`styles/3d-rules.md`)

> **Use ONLY these two files for every 3D video:**
> 1. [3d-rules.md](3d-rules.md) — rules, intake, tool status, camera/background gates, audio, validation, export.
> 2. [3d-styles.md](3d-styles.md) — the 3 Instagram reference analyses, master keyword bank (camera, lens, lighting, PBR, atmosphere, Blender/Three.js/Python libs), 10 dynamic detailed backgrounds, and frame prompt template.
>
> **Do NOT mix Pixelated (`00-rules.md`, `04-silent-cutaway-blueprint.md`) rules or caption boxes into 3D videos.**

---

## 1. Intake & Safety Gate
- **Autonomous build** starts once the user has chosen **3D** (either explicitly in their message or by answering the mandatory **3D vs Pixelated** question in `05-skill-router.md`).
- Store working files under `projects/<slug>/` with verified claims in `projects/<slug>/sources.md`.
- **Stop and ask before** deleting or overwriting anything in `export/`, or publishing/posting publicly.

## 2. Verified 3D Tool Stack (`2026-12-27`)
| Tool | Status | Path / Notes |
| --- | --- | --- |
| **Three.js** | **OK (via CDN `r147` UMD or ESM `r188`)** | Default zero-bundler in `index.html`: `https://unpkg.com/three@0.147.0/build/three.min.js`. *(Not installed globally in npm; `threejs-*` skills target `r188` ESM — adapt syntax or use import map.)* |
| **Blender** | **OK (`5.3.1`)** | `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe` |
| **Blender MCP (`mcp-for-blender`)** | **SERVER + ADDON INSTALLED (needs GUI enable)** | Server configured in `%USERPROFILE%\.gemini\config\mcp_config.json` (`uvx mcp-for-blender`). Addon installed at `%APPDATA%\Blender Foundation\Blender\5.3\scripts\addons\blender_mcp.py`. **One-time user step:** open Blender → Preferences → Add-ons → enable **`Interface: MCP for Blender`** → 3D Viewport sidebar (`N`) → click **`Start MCP Server`** (port `9876`). Until connected, default to **Three.js WebGL**. |
| **HyperFrames CLI** | **OK** | `npx.cmd --yes hyperframes@0.10.60` (use `npx.cmd` on Windows PowerShell) |
| **FFmpeg / FFprobe** | **OK (`9.1`)** | `WinGet\Packages\Gyan.FFmpeg...` |
| **Python 3** | **OK (`3.12.10`)** | `%LOCALAPPDATA%\Programs\Python\Python312\python.exe` (runs `hookscore.py`, `title.py`, `retention.py`, `swipe.py`) |
| **msedge-tts (npm)** | **OK** | Free neural VO in scratch `tts-test/` (`en-US-AndrewNeural`, `en-US-BrianNeural`, `en-US-AriaNeural`, `en-IN-NeerjaExpressiveNeural`) |
| **image-generator** | **OK** (intermittent 503) | Retry once, then composite poster from real rendered frames via FFmpeg |

## 3. Anti-Bluntness & Mandatory Prompt Expansion Rule
> **NEVER write blunt prompts like `"make it look real"`, `"nice lighting"`, or `"cool 3D background"`.**
> All 3 Instagram reference reels (`DhcFk55T8Rq`, `DhazUU_oXQO`, `Dhbq6nBR7NV`) prove that vague prompts produce flat toy boxes — **naming exact techniques transforms every frame**.

For **every** 3D scene/frame prompt and `scene3d.js` / `bpy` build spec, **require concrete keywords from ALL 7 categories** in [3d-styles.md](3d-styles.md):
1. **Geometry & Detail** (e.g., `boolean cutting`, `voxel remeshing`, `high-poly models`, `displacement`, `edge wear`, `weathering`, `instancing`, beveled housings — never bare boxes/cones!).
2. **Material & PBR Maps** (e.g., `procedural noise`, `ridged noise`, `normal maps`, `roughness map`, `ambient occlusion`, `subsurface scattering`, `clearcoat`, `sheen`, `transmission`, `iridescence`).
3. **Camera Movement & Framing** (distinct shot size + motion per beat: `top-down camera`, `face zoom`, `dolly-in`, `orbit arc`, `tracking shot`, `low-angle hero`, `crane drop`, `whip pan`, `parallax sweep`, `camera path` spline).
4. **Lens & Focus** (e.g., `35mm` / `50mm` / `85mm` / `macro lens`, `shallow depth of field`, `background blurred` / `bokeh`, `rack focus`, `anamorphic`).
5. **Lighting & Sky** (e.g., `HDRI sky`, `physical sky at sunrise`, `global illumination`, `soft shadows`, `shadow maps`, `planar reflection`, `rim light`, color temperature in Kelvin).
6. **Atmosphere & Particles** (e.g., `volumetric fog`, `volumetric light`, `volumetric smoke`, `dust simulation`, `instanced particles`, `skid decals`, `birds` / floating dust motes).
7. **Post-Processing & Color Grade** (e.g., `motion blur`, `color grade`, `UnrealBloomPass` / bloom, ACES filmic tone mapping, subtle film grain).

Use the exact copy-ready template in [3d-styles.md §5](3d-styles.md#5-mandatory-scene--frame-prompt-template).

## 4. Dynamic Background Diversity Rule (NO Repeated Backgrounds)
- **Banned Default:** Flat `#0B0E1A` dark-navy voids, empty studio black, or reusing the same sky/floor/palette as the last 3D export.
- **Before starting any 3D video:** check `export/` and pick a **different world** from the **10 Detailed Background Worlds** in [3d-styles.md §4](3d-styles.md#4-10-dynamic-detailed-background-worlds).
- **Mandatory 3-Layer Depth in Every Background:**
  1. **Foreground framing** (out-of-focus props, railings, sparks, dust motes, branches, silhouettes).
  2. **Midground hero stage** (textured floor/bench/road/terrain receiving crisp `soft shadows`, contact AO, decals/tracks).
  3. **Background horizon & sky** (`HDRI sky` / gradient dome / volumetric haze + distant mountains, trusses, buildings, clouds, or moving ambient life like birds/steam/traffic).

## 5. Hook, Script & Shot Plan
- **0–3s Scroll-Stopper:** Never open with `"How does X work?"`, `"What is X?"`, or slow setup. Open with a **Negative Hook** (mistake / myth / warning / hard truth / stop doing / confession), a **concrete number/contrast**, or an **instant before/after transformation**.
- **Hook Score Gate:** Run `yt-script/hookscore.py --hook "..."` via Python 3.12; target **`>= 72` (`STRONG`)** before building.
- **Retention Arc (`70 → 90`):** Start mid-action (`70/100`), dolly/cut closer to reveal hidden mechanics (`90/100`), show payoff/consequence at full energy, and **bookend-loop** into frame `0:00`.
- **On-Screen Micro-Labels:** Keep lower-third/HUD text crisp (`>= 28px`, WCAG AA contrast, max 2 short lines, safe zones `top <= 132px` / `bottom >= 360px` clear) — never dump walls of text over the 3D scene. Put full bullets, caveats, and named `Sources:` in the IG/YT captions.

## 6. Deterministic Render Contract (HyperFrames + Three.js / Blender)
- **HyperFrames Three.js path (default):**
  - Canvas `<canvas id="stage3d" width="1080" height="1920">` with `preserveDrawingBuffer: true`.
  - **Seek-safe paused GSAP timeline:** `tl = gsap.timeline({ paused: true, onUpdate: () => renderAt(state.t) })` exposed at `window.__timelines["main"] = tl`.
  - **Forbidden:** `requestAnimationFrame`, `setInterval`, `setTimeout`, `Date.now()`, unseeded `Math.random()`, repeat-infinite tweens, runtime network fetches. Use deterministic `hash01(i)` for particles/noise.
  - **Framing & Collision:** Compute `new THREE.Box3().setFromObject(mesh)` so parts never clip and stay centered inside the 9:16 portrait frustum.
- **Blender MCP path (once GUI addon is connected):**
  - Build/render assets or `.glb`/image sequences via `bpy` / `mcp-for-blender` using exact Cycles/Eevee settings in [3d-styles.md §3](3d-styles.md#3-threejs-blender-bpy--python-3d-library-map), then composite/sync audio inside HyperFrames.

## 7. Audio Defaults
- **3D Default — Voiced (`msedge-tts` npm):** `en-US-AndrewNeural` or `en-US-BrianNeural` (vary across consecutive exports; use `en-IN-NeerjaExpressiveNeural` / `en-US-AriaNeural` for character casts) over a ducked topic-matched music bed (`data-volume="0.14"`). Probe every clip with `ffprobe`; if a line overruns its beat, trim silence / bump rate slightly instead of truncating.
- **Silent Opt-In:** Only if the user explicitly asks for `"silent"`, use beat-locked mechanical/environmental foley + ambient synth pulse.
- Sync SFX (`pop.mp3`, `whoosh.mp3`, `tick.mp3`, FFmpeg `lavfi` impacts/sweeps) to exact camera cuts and particle bursts.

## 8. 3D Skills to Load (Minimal Pipeline)
1. **Research:** built-in search → `projects/<slug>/sources.md`.
2. **Script & Hook:** `yt-script` (`hookscore.py >= 72`).
3. **Art Direction & Motion:** `motion-art-direction`, `motion-design`, `modern-web-guidance`.
4. **3D Engine:** `threejs-fundamentals`, `threejs-geometry`, `threejs-materials`, `threejs-textures`, `threejs-lighting`, `threejs-shaders`, `threejs-animation`, `threejs-postprocessing` *(+ `blender-skills`: `environment-artist`, `lighting`, `materials`, `lookdev`, `camera-cinematography`, `vfx-fx`, `biome-worlds` when Blender MCP is connected)*.
5. **Composition & Build:** `hyperframes` → `hyperframes-cli`, `hyperframes-registry`.
6. **Audio:** `media-use` + `msedge-tts` + FFmpeg `lavfi`.
7. **Thumbnail & SEO:** `image-generator` (fallback: FFmpeg real-frame poster), `banner-design`/`design`, `yt-package` (`title.py`), `yt-seo`.

## 9. Validation & Mandatory 4-File Export Bundle
1. `npx.cmd --yes hyperframes@0.10.60 check --json` → **0 errors** (Lint, Runtime, Layout, Contrast, Craft, Audio).
2. `npx.cmd --yes hyperframes@0.10.60 snapshot --at ... --json` → inspect contact sheet (background richness, lighting, DoF/framing, shadows, text contrast, zero clipping).
3. `npx.cmd --yes hyperframes@0.10.60 render --quality delivery -o "export/<slug>.mp4"`.
4. Verify with `ffprobe` (`1080×1920`, `30fps`, `h264`, `aac`, `30–60s`, nonzero size) **and** inspect decoded frames + muxed audio with `read_file` (`VideoOptions`).
5. **Export bundle in `export/` (4 files only):** `<slug>.mp4`, `<slug>-thumbnail.jpg` (`<= 3–4` words, 0 shared content words with YT title, 4:5 grid-safe), `<slug>-instagram-caption.txt`, `<slug>-youtube-caption.txt` (in-depth `How it works:` bullets + simplification note + named `Sources:` + tags `<= 15`).
6. **YouTube Thumbnail Lock (`post_reel.py`):** Always push the exact generated `<slug>-thumbnail.jpg` (never an auto-extracted frame), wait/retry once after `videos.insert()`, and print both `shortsAspectRatio` (`1080×1920`) and `maxres` (`1280×720`) URLs returned by YouTube to verify the cover applied before reporting done.
