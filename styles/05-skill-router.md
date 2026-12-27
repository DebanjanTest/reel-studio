# Topic-to-Skill Router (`Reel studio`)

> Single entry point when the user supplies **only a topic**. Load only the files and skills each stage actually needs — never load unrelated plugins.

---

## Verified Local Tool Status (`2026-12-26`)

| Tool | Status on This Machine | Working Fallback |
| --- | --- | --- |
| `node` / `npm` | **OK** (`v26.15.1` / `11.21.3`) | — |
| `hyperframes` | **OK** (`npx.cmd --yes hyperframes@0.10.60`, `0.10.68` available) | Use `npx.cmd` on Windows PowerShell |
| `ffmpeg` / `ffprobe` | **OK** (`9.1` via `winget`, under `WinGet\Packages\Gyan.FFmpeg...`) | — |
| `uv` / `uvx` | **OK** (`0.14.0` via `winget`) | Manages isolated Python for `mcp-for-blender` |
| `msedge-tts` (npm) | **OK** (in scratch `tts-test/`) | Free neural VO (`en-US-AndrewNeural`, `en-US-BrianNeural`, `en-US-AriaNeural`, `en-IN-NeerjaExpressiveNeural`) |
| `image-generator` subagent | **OK** (transient HTTP 503 capacity errors) | Retry once, then draw SVG/CSS or composite real rendered frames via FFmpeg |
| Blender `5.3.1` + `blender` MCP | **SERVER + ADDON INSTALLED (needs GUI enable)** | `blender_mcp.py` installed `2026-12-27` (`uvx mcp-for-blender install-addon`). Enable `'Interface: MCP for Blender'` in Blender → click `Start MCP Server` (port `9876`). See `3d-rules.md`. |
| Installed motion plugins | **OK** (`remotion-skills`, `lottie-motion-design`, `iart-motion-skills`, `blender-skills` [95], `anthropic-skills`, `explainer-video`) | Use `motion-design` & `iart-motion-skills` for easing/choreography inside HyperFrames; `remotion-skills` only if asked |
| System Python 3 | **OK** (`3.12.10` at `%LOCALAPPDATA%\Programs\Python\Python312\python.exe`) | Runs `hookscore.py`, `title.py`, `retention.py`, `swipe.py`, and `design` `.py` scripts natively (use full path if current shell hasn't refreshed PATH) |
| ElevenLabs MCP | **NOT CONFIGURED** | Use `msedge-tts` npm fallback (only when `"voiced"` is requested) |
| Edge TTS CLI | **MISSING** (needs Python 3) | Use `msedge-tts` npm package via Node.js |
| Diffusion Studio (`watch`) | **NOT VERIFIED / LIKELY MISSING** | Inspect rendered MP4 directly with `read_file` (`VideoOptions`: `frames` + `audio`) + `ffprobe` |
| `reverse-any-video` / `style-sampling` | **PLAN-GATED** (HyperFrames Pro) | Check `hyperframes auth status` before using |

---

## A. Topic Intake & Mandatory Style Question

**Two-Lineup Flow (`2026-12-27`):**
`New idea (no style specified)` → **Ask: 3D vs Pixelated** → **Hand off strictly to that lineup's 2 files ONLY** → **Deliver 4-file `export/` bundle**.

- **Mandatory Follow-Up Question:** Whenever the user gives a new topic/idea **WITHOUT specifying a style**, **DO NOT start building yet.** Stop and ask:
  > *"Which style would you like? Would it be the **3D style** or the **pixelated style** (trained on the 6 Instagram reference videos)?"*
- **Skip the question** only if the user already named `"3D"`, `"pixel"` / `"pixelated"` / `"8-bit"`, or an explicit archived style ID.
- **Once chosen, open ONLY that lineup's 2 files:**
  - **3D** → **[3d-rules.md](3d-rules.md) + [3d-styles.md](3d-styles.md) ONLY** *(do NOT read `00-rules.md` or `04-silent-cutaway-blueprint.md`)*.
  - **Pixelated** → **[00-rules.md](00-rules.md) + [04-silent-cutaway-blueprint.md](04-silent-cutaway-blueprint.md) ONLY** *(do NOT read `3d-rules.md` or `3d-styles.md`)*.
- **Optional extras:** sub-format (`A`/`B`/`C`/`E` for Pixelated), length, platform (`Instagram`, `YouTube`, or both). Ask 1 extra question only if the topic itself is too vague to research accurately.

---

## B. Style Routing (`pixel` vs `3d`)

| Selected Style / Topic Type | Open ONLY These Files | Benchmark / Active Reference(s) |
| --- | --- | --- |
| **3D** *(any 3D topic, cutaway, or character comedy)* | **[3d-rules.md](3d-rules.md) + [3d-styles.md](3d-styles.md)** | `export/how-turbo-works-v2.mp4` (`santas-worst-gift-ever.mp4` char override) + `DhcFk55T8Rq`, `DhazUU_oXQO`, `Dhbq6nBR7NV` |
| **Pixelated** — engines, turbines, rockets, ships, heavy machines (`A`) | [00-rules.md](00-rules.md) + [04-silent-cutaway-blueprint.md](04-silent-cutaway-blueprint.md) | `export/how-turbo-works.mp4` + `Df7WCLIhioY`, `DfcuzI1tX9i` |
| **Pixelated** — multi-stage energy/power/signal pipelines (`B`) | [00-rules.md](00-rules.md) + [04-silent-cutaway-blueprint.md](04-silent-cutaway-blueprint.md) | `DgvFhhQxzSm` |
| **Pixelated** — human body, injuries, reflexes, health (`C`) | [00-rules.md](00-rules.md) + [04-silent-cutaway-blueprint.md](04-silent-cutaway-blueprint.md) | `DhPKGhxi9nS`, `DgRR0GwyWZN` |
| **Pixelated** — household machines, tools, sewing, locks, clocks (`E`) | [00-rules.md](00-rules.md) + [04-silent-cutaway-blueprint.md](04-silent-cutaway-blueprint.md) | `DhSQk6nBnNB` |
| Explicit override: non-3D UI/collage/editorial cutout (`style-1`, `style-2`, `style-9`) | [01-style-catalog.md](01-style-catalog.md) | Archived refs in `old References/` |

- **User override always wins.**
- Check `export/` before building and rotate backgrounds so consecutive Reels never repeat the same world + accent color.

---

## C. Pixelated Production Pipeline *(For 3D pipeline, see [3d-rules.md §8](3d-rules.md#8-3d-skills-to-load-minimal-pipeline))*

| Stage | Skill(s) to Load | Action & Local Caveat |
| --- | --- | --- |
| 1. Research | Built-in web/doc search *(science DB/literature skills only when topic needs them)* | Verify every number, measurement, and named institution source; save to `projects/<slug>/sources.md`. |
| 2. Structure & Hook | `yt-script` + `04-silent-cutaway-blueprint.md` | Lock sub-format (`A`/`B`/`C`/`E`), design `0–3s` hook, speed ramp / time-lapse clock, leader pins, and `2–6` word micro-captions. Score hook with `hookscore.py --hook "..."` (`Python 3.12`; target `>= 72`). |
| 3. Build & Art Direction | `hyperframes` → `hyperframes-cli`, `hyperframes-registry`, `modern-web-guidance`, `motion-art-direction`, `motion-design` | Read `hyperframes` first. Lock a **different background world** from the previous export via `motion-art-direction` + [00-rules.md §3](00-rules.md#3-anti-repetition--diversity-mandatory). |
| 4. Pixel Engine | Canvas `270×480` → ×4 Bayer-dithered cutaway | Seek-safe paused GSAP timeline, crisp pixel outlines, color-coded particle flows. |
| 5. Audio & Foley | `media-use` + FFmpeg `lavfi` | Silent beat-locked mechanical/biological foley + sub-bass/chiptune pulse (`SLOW-MO` pitch-down, `REAL SPEED` ramp). `msedge-tts` VO only if user says `"voiced"`. |
| 6. Thumbnail | `image-generator` (fallback: SVG/CSS/FFmpeg), `banner-design` / `design`, `yt-package` | Pixel-art cutaway poster matching sub-format (`A`/`B`/`C`/`E`), `<= 3–4` words, **0 shared content words** with YT title, 4:5 grid-safe. Lint with `title.py`. |
| 7. In-Depth Captions | `yt-seo` + `04-silent-cutaway-blueprint.md §5` | Separate IG + YT copy files in `export/` with `How it works:` 4–6 concrete bullets + named `Sources:` + tags `<= 15`. |
| 8. Verify | `hyperframes check`, `snapshot`, `ffprobe`, `read_file` (`VideoOptions`) | `0` errors on `check --json`, inspect contact sheet, render `--quality delivery`, probe specs, inspect final MP4 frames + muxed audio. |

---

## D. On-Request Only (Never Auto-Load)

| User Says | Skill | Caveat |
| --- | --- | --- |
| "recreate this video" | `reverse-any-video` | HyperFrames Pro feature (`auth status` first) |
| "clone this animation or section" | `reanimate` | Needs Bun + Playwright setup on first run |
| "make it in this series style" | `style-sampling` | HyperFrames Pro feature (`auth status` first) |
| "why are people leaving" *(with CSV)* | `yt-retention` | `retention.py` needs Python 3 |
| "what's working in my niche" | `yt-viral` | `swipe.py` needs Python 3 |
| "audit my channel" | `yt-audit` | Read `voice.md` if present; manual scoring if Python 3 missing |
| "plan my week" | `yt-plan` | Ask hours available + half-made drafts |

**Never load** `gsd-*`, `swarm`, cloud, or Firebase skills for Reel production unless the user explicitly asks.

---

## E. Safety Gate

- Building, checking, and rendering into `projects/<slug>/` are autonomous.
- **Stop and ask** before **deleting or overwriting anything in `export/`**, or **publishing/posting** anywhere.
