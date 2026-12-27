# Reels Studio — Style & Execution Index

> **Mandatory Intake Gate (`2026-12-27`):** Reel Studio runs **two completely separate lineups**:
> 1. **Pixelated Lineup (`pixel` / `style-8-silent-cutaway`)** — trained on the 6 active Instagram refs in `style-reference/` (benchmark: [how-turbo-works.mp4](export/how-turbo-works.mp4)). **Read ONLY:** [00-rules.md](styles/00-rules.md) + [04-silent-cutaway-blueprint.md](styles/04-silent-cutaway-blueprint.md).
> 2. **3D Lineup (`3d` / `style-3d`)** — separate rules, 3 Instagram 3D reference analyses, camera/PBR/atmosphere keyword bank, and 10 dynamic detailed backgrounds (benchmark: [how-turbo-works-v2.mp4](export/how-turbo-works-v2.mp4); character comedy override: [santas-worst-gift-ever.mp4](export/santas-worst-gift-ever.mp4)). **Read ONLY:** [3d-rules.md](styles/3d-rules.md) + [3d-styles.md](styles/3d-styles.md).
>
> **Whenever a new idea arrives WITHOUT a style specified, STOP and ask first before building:**
> *"Which style would you like? Would it be the **3D style** or the **pixelated style** (trained on the 6 Instagram reference videos)?"*

---

## Lineup File Map
- **Router:** [05-skill-router.md](styles/05-skill-router.md) — Intake prompt, verified tools, and strict 2-lineup handoff.
- **3D Lineup (use BOTH files ONLY):**
  - [3d-rules.md](styles/3d-rules.md) — All 3D rules, tool status (Three.js + Blender 5.3.1 + MCP addon), prompt-expansion gate, dynamic background rule, audio, validation, export.
  - [3d-styles.md](styles/3d-styles.md) — 3 IG 3D refs (`DhcFk55T8Rq`, `DhazUU_oXQO`, `Dhbq6nBR7NV`), master keyword bank (camera, lens/DoF, PBR, lighting, VFX, `bpy`/Three.js/Python libs), 10 detailed worlds, prompt template, 3D variants.
- **Pixelated Lineup (use BOTH files ONLY):**
  - [00-rules.md](styles/00-rules.md) — Pixelated rules, hooks, anti-repetition, audio, quality gates.
  - [04-silent-cutaway-blueprint.md](styles/04-silent-cutaway-blueprint.md) — 6 active IG refs (`Df7WCLIhioY`, `DfcuzI1tX9i`, `DgvFhhQxzSm`, `DgRR0GwyWZN`, `DhPKGhxi9nS`, `DhSQk6nBnNB`), `how-turbo-works.mp4` benchmark, description/sources template.
- **Archived non-3D styles:** [01-style-catalog.md](styles/01-style-catalog.md) (`style-1`, `style-2`, `style-9`), [03-editorial-cutout.md](styles/03-editorial-cutout.md).
- **Redirect stub:** [02-3d-module.md](styles/02-3d-module.md) (moved into `3d-rules.md` + `3d-styles.md`).

---

## Active Reference Sets (`style-reference/`)
- **Pixelated (6 active reels, benchmark `how-turbo-works.mp4`):**
  - **A — Telemetry Cutaway:** `Df7WCLIhioY` (`@8BitEngineering`, 497.5k likes), `DfcuzI1tX9i` (`@8BitEngineering`, 174.3k likes)
  - **B — Question-Chain Cutaway:** `DgvFhhQxzSm` (`@engineeredwithin`, 22.9k likes)
  - **C — Anatomy & Time-Lapse Cutaway:** `DhPKGhxi9nS` (`@8bit Explainers`, 180.6k likes), `DgRR0GwyWZN` (`@8bitScience`, 135.3k likes)
  - **E — Craft & Mechanism Cutaway:** `DhSQk6nBnNB` (`@8bit mechanism`, 8.0k likes)
- **3D (3 active reels in `style-reference/3d-references/`, benchmark `how-turbo-works-v2.mp4`):**
  - `DhcFk55T8Rq` (`@mridulnanda`, Snow Rally — 12 keywords), `DhazUU_oXQO` (`@suyash.tldr`, Kailash Temple — 6 hero + 7 finish keywords), `Dhbq6nBR7NV` (`@aiuniqreate`, Volcano Rally — 10 keywords) → full breakdown in [3d-styles.md](styles/3d-styles.md).
- Previous archived references remain untouched in `style-reference/old References/`.

> **Audio Defaults:** **Pixelated** defaults to silent beat-locked foley (`22–35s`). **3D** defaults to voiced `msedge-tts` over `0.14` ducked music (`30–60s`). Either flips if the user says `"voiced"` or `"silent"`.

---

## Channel Audit & Export/Posting Standard (`<your-channel>`)

**Example Audit Baseline (customize for your channel):** Short-form explainers leak viewers in the first `4–7s` when hooks lack concrete numbers or repeat thumbnail words. Track AVD, CTR, and `title.py` / `hookscore.py` scores per upload.

### Mandatory Export Bundle (`export/`)
Save **4 separate files** per Reel *(stop and ask before deleting or overwriting existing files in `export/`, or posting)*:
- `<slug>.mp4` — `1080×1920`, `30` or `60 fps`, **`22–35s`** default for house style (`30–60s` when explicitly voiced/extended), `h264` + `aac`.
- `<slug>-thumbnail.jpg` — Custom 9:16 **cel-shaded / Bayer-dithered pixel-art cutaway poster** matching the chosen sub-format (`A`/`B`/`C`/`E` — dark navy `+` blueprint grid for `A`, warm cream industrial plaque for `B`, dark sagittal anatomy cross-section for `C`, warm workshop kraft-paper cutaway for `E`), key art + blocky pixel title centered in the **4:5 grid-safe zone**, **`<= 4` words max** (`<= 3` ideal per `yt-package`).
- `<slug>-instagram-caption.txt` — **In-depth breakdown** following [04-silent-cutaway-blueprint.md §5](styles/04-silent-cutaway-blueprint.md#5-in-depth-description--caption-standard-extracted-from-the-6-refs): hook line → 1–2 sentence setup → **`How it works:` 4–6 concrete bullets** → scale/beat note → simplification/safety note → named `Sources:` → question CTA + `5–7` hashtags.
- `<slug>-youtube-caption.txt` — Title **`<= 55` chars**, **concrete number/stakes**, **0 repeated content words with the thumbnail**, timestamped breakdown + same in-depth mechanism bullets + named `Sources:`, focused tags (`<= 15`). Check for stray non-breaking spaces.

### Posting, Channel Lane & Re-Audit Cadence
- **Channel Lane (`<your-channel>`):** Keep your channel focused on one clear niche (e.g., **tech, engineering, machines, and how-it-works explainers**). Hold off-niche comedy/story shorts on a separate page.
- **Active A/B Test (Pixelated Silent vs 3D Voiced):** Post `how-turbo-works.mp4` (**pixelated silent**) and `how-turbo-works-v2.mp4` (**3D voiced**) 3 days apart and compare their YouTube Studio **Audience Retention CSVs** to see which of your two active styles holds viewers better.
- **Cadence:** **1 Short every 2–3 days** (never drop 2+ in one day like Dec 22–23). Hold off on 6-minute long-form until Short first-15s retention stabilizes.
- **Re-audit loop:** Export a per-second YouTube Studio Audience Retention CSV for the best vs worst Short and run `/yt-retention` (`retention.py` now runs with Python 3.12).
