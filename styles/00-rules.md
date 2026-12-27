# Pixelated Cutaway Lineup — Execution, Hook, Diversity & Quality Rules

> **Scope:** Applies **ONLY to Pixelated (`pixel` / `style-8-silent-cutaway`) and non-3D videos.** For **3D videos**, do NOT use this file — use **`styles/3d-rules.md`** + **`styles/3d-styles.md`** ONLY.
>
> **Mandatory Intake + Autonomous Mode:** If a new video idea does **not** specify **3D** or **Pixelated**, **stop and ask first:** *"Which style would you like? Would it be the **3D style** or the **pixelated style** (trained on the 6 Instagram reference videos)?"* Once **Pixelated** is confirmed, plan the script and frame-by-frame specs internally, then build, check, and render new files autonomously. Store working projects under `projects/<slug>/` (verified claims in `projects/<slug>/sources.md`). **Stop and ask before deleting or overwriting anything in `export/`, or publishing/posting.**

---

## 1. Hook & Retention Script Architecture
- **0–3s Scroll-Stopper:** Never open with `"How does X work?"`, `"What is X?"`, or slow chronological setup. Open with one of the 6 **Negative Hook** triggers, a relatable cold-open physical mishap (`DhPKGhxi9nS`, `DgRR0GwyWZN`), or a **concrete number/contrast** (`1,470 TONNES. / 0 SPARK PLUGS`, `2 TURNS = 1 STITCH`):
  1. *Call Out the Mistake* — "You're probably using [X] wrong…"
  2. *Bust the Myth* — "Everyone thinks [X], but…"
  3. *Warning Signs* — "If your [X] does this, stop…"
  4. *Hard Truth* — "Nobody tells you why [X] actually…"
  5. *Stop Doing This* — "Quit doing [X] before…"
  6. *Confessions & Regrets* — "I wasted months doing [X] until…"
- **Hook Gate:**
  - Run `yt-script/hookscore.py --hook "..."` (`Python 3.12` installed) and target **`>= 72` (`STRONG`)**; fix the weakest property it flags before finalizing.
  - Written backup checklist (if running without Python):
    - [ ] First 6 words contain `"you"`/`"your"`, a mistake/warning, a relatable mishap, or a concrete number/failure
    - [ ] Contains at least 1 concrete number, named part, or failure cost (no vague adjectives)
    - [ ] Leaves an open question/tension unclosed (does not answer itself in sentence 1)
    - [ ] Visual conflict or cutaway payoff proof appears inside `0–3s`
- **Detailed Mechanism:** Every beat must explain *how* and *why* (cause → physical/biological mechanism → concrete numbers), not vague slogans. Write full technical depth, verified numbers, simplification caveats, and named sources into the caption/description using [04-silent-cutaway-blueprint.md §5](04-silent-cutaway-blueprint.md#5-in-depth-description--caption-standard-extracted-from-the-6-refs).
- **70 → 90 Retention Arc:** Start mid-action (70/100), slow down to show the hidden mechanism (90/100), reveal the sequence/time-lapse payoff, ramp back to real speed, and **bookend-loop** into frame `0:00`.

## 2. Internal Frame-by-Frame Shot Plan (Before Coding)
Plan every beat before writing HTML/JS:
- **Cutaway-First Visuals:** Match every step to a **Bayer-dithered / cel-shaded pixel-art cutaway** (exterior → X-ray → zoomed mechanism → leader pins / live telemetry → payoff → loop) — never walls of text cards. Keep on-screen micro-captions crisp (**`2–6` words** max, split-thought phrasing).
- **Exact Placement:** Coordinates/zones for every cutaway layer, moving part, leader pin, and telemetry badge (never a static slideshow).
- **Camera & Speed Ramps:** Movement path, zoom-ins, `REAL SPEED → SLOW-MO (1/50–1024x) → REAL SPEED` speed ramps, or time-lapse jumps (`11 MIN → DAY 14`).
- **Color Situations:** Sub-format palette (`A` dark navy, `B` warm cream plaques, `C` dark sagittal anatomy, `E` warm workshop kraft-paper) + 1 accent color per reel.
- **Drop Types:** Explicit entrance (`whip-drop`, `spring-drop`, `stamp-drop`, `pin-drop`, `dolly-cut`) synced to foley hits.

## 3. Anti-Repetition & Diversity (Mandatory)
Check `export/` before starting any new Reel. **Never reuse the same `Sub-Format + Background World + Color Accent` as the previous export** unless the user explicitly locks a style ID (see [05-skill-router.md](05-skill-router.md#b-topic--default-style)).
- **Banned Default Habit:** Do **NOT** keep falling back to flat dark-navy `#0B0E1A` blueprint voids on every video.
- **6-World Background Rotation Pool (pick a DIFFERENT world from the last export):**
  1. **Warm Daylight Workshop** — sunlit wood bench, warm cream wall, mustard/teal accents (`E-craft-mechanism`, `DhSQk6nBnNB`)
  2. **Aged Drafting Paper / Cream Studio** — `#EDE4D1` architectural paper, subtle crosshairs, red/cobalt ink (`B-question-chain`, `DgvFhhQxzSm`)
  3. **Industrial Steel Engine Bay** — brushed gunmetal/slate bay, overhead warm sodium + cool steel rim lights (`A-telemetry-cutaway`)
  4. **Dark Surgical Cross-Section** — deep charcoal `#121417` sagittal cutaway w/ crisp marrow/crimson/cyan tissue dithering (`C-anatomy-timelapse`, `DgRR0GwyWZN`)
  5. **Bright Sky / Exterior Horizon** — crisp outdoor daylight sky gradient, ground plane, atmospheric perspective (vehicles, aviation, space launch)
  6. **Warm Tungsten Lab / Home Interior** — cozy tiled/wooden room with practical amber lamp & pixel steam/dust particles
- Rotate cleanly across **`A-telemetry-cutaway`**, **`B-question-chain`**, **`C-anatomy-timelapse`**, and **`E-craft-mechanism`** (matching topic type first) so no two consecutive Pixelated exports share a sub-format + background world + accent color.
- Archived non-3D override formats (available when explicitly requested):
  - **Format B — Split-Screen / Versus (`style-1`)**
  - **Format D — Live Chart / Timeline (`style-1`)**
  - **Format E — Layered Paper Collage (`style-2`/`style-9`)**
- *(All 3D styles and rules live separately in [3d-rules.md](3d-rules.md) + [3d-styles.md](3d-styles.md).)*

## 4. Audio & Quality Gates
- **Pixelated Style Default — Silent Foley + Beat-Locked Pulse (`pixel` / `style-8-silent-cutaway`):** Matches all **6 active references** in `style-reference/` and `how-turbo-works.mp4`. **Zero voiceover**; instead use a **low ambient/sub-bass or playful chiptune pulse** (counts as the `> 15s` music bed!) synced directly to physical motion (e.g., `102 RPM = 1 thud/beat`, pitched/slowed during `SLOW-MO`, sped up on `REAL SPEED`), plus crisp tactile mechanical/biological foley (`pop.mp3`, `whoosh.mp3`, `tick.mp3`, FFmpeg `lavfi` thuds/clicks/zaps). Switch to `msedge-tts` VO (`en-US-AndrewNeural` / `en-US-BrianNeural`, ducked `0.14` music) only if the user explicitly says `"voiced"`.
- **Registry First:** Check `hyperframes-registry` (`catalog` / `add`) before hand-building transitions or overlays.
- **Pre-Render & Export Gate:** Pass `hyperframes check` (0 Lint/Runtime/Motion/Audio errors, WCAG AA Contrast, `>= 28px` readable text, safe zones). Export packaging rules live in [styles.md](../styles.md#mandatory-export-bundle-export).
