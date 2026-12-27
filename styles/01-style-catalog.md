# Non-3D Visual Styles Catalog (Pixelated + Archived 2D Styles)

> **3D Styles Moved (`2026-12-27`):** All 3D styles (`style-4-cinematic-3d`, `style-6-stylized-3d-character`, `style-3-3d-diorama-2d-chars`, `style-5-retro-kinetic-tv`, `style-7-game-art-pack`) now live in the separate, self-contained 3D lineup: **[3d-rules.md](3d-rules.md)** + **[3d-styles.md](3d-styles.md)**.
>
> Whenever a user submits a new topic without naming a style, **ask whether they want 3D or Pixelated before building** ([05-skill-router.md](05-skill-router.md#a-topic-intake--mandatory-style-question)).

---

## Active Pixelated Style — `pixel` (`style-8-silent-cutaway`)
- **Gold Benchmark Output:** **`export/how-turbo-works.mp4`** (`30.0s`, `1080×1920`, `270×480` Bayer-dithered cutaway scaled ×4, `[0] OVERVIEW`..`[6] FULL BOOST`, 5 framed HUD boxes, color-coded pixel flow particles, silent beat-locked foley).
- **Active Refs (`style-reference/`):** `Df7WCLIhioY.mp4` (`@8BitEngineering`, Radial Engine, 497.5k), `DfcuzI1tX9i.mp4` (`@8BitEngineering`, Ship Diesel, 174.3k), `DgvFhhQxzSm.mp4` (`@engineeredwithin`, Helicopter, 22.9k), `DgRR0GwyWZN.mp4` (`@8bitScience`, Stubbed Toe, 135.3k), `DhPKGhxi9nS.mp4` (`@8bit Explainers`, "Wrong Pipe", 180.6k), `DhSQk6nBnNB.mp4` (`@8bit mechanism`, Sewing Machine, 8.0k) → full blueprint in [04-silent-cutaway-blueprint.md](04-silent-cutaway-blueprint.md).
- **Use When:** The user chooses **pixelated** (or says `"pixel"`, `"8-bit"`, `"silent cutaway"`).
- **Duration & Output:** **`22–35s`** (`24–33s` sweet spot), `1080×1920`, `30` or `60 fps`.
- **Sub-Formats (pick 1 — never mix):**
  - `A-telemetry-cutaway` — dithered machine/engine cutaway + speed ramp + live ruler / boost bar + `FIRING ORDER` or numbered stages + RPM readout
  - `B-question-chain` — warm cream/gold isometric cutaway + numbered Q&A plaques (`1–5`) + hazard-stripe borders + RPM dashboard
  - `C-anatomy-timelapse` — relatable cold open + sagittal Bayer-dithered anatomy cutaway + hero particle/damage + `SLOW` → `11 MIN → DAY 14` progression or correct-path contrast
  - `E-craft-mechanism` — warm cel-shaded dithered mechanical cutaway w/ thick ink outlines + **pinned kraft-paper perforated banner tags** + color-coded threads/paths + macro payoff
- **Engine:** HTML5 Canvas (`270×480` → ×4 `image-rendering: pixelated`) / pixel-art SVG driven by a seek-safe paused GSAP timeline. **Zero voiceover by default** (beat-locked foley + sub-bass/chiptune pulse; VO opt-in on request).
- **Captions & Descriptions:** Short top/bottom bordered pixel micro-cards (`2–6` words, split-thought phrasing), thin leader-line pins, **PLUS full in-depth mechanism bullets + simplification note + named `Sources:` in the IG/YT descriptions** (`04-silent-cutaway-blueprint.md §5`).
- **Forbidden Overlap:** No subtitle walls, no Vox paper cutouts (`style-2`), no blue 4-corner selection boxes (`style-1`).

---

## Archived / Override-Only Non-3D Styles (`style-reference/old References/`)

### `style-1-grid-motion` (2D/2.5D UI & Kinetic Motion)
- **Archived Refs:** `DhPKZ2qymX5.mp4`, `Dgs-cJJIxC2.mp4`
- **Engine:** HyperFrames HTML/CSS + GSAP + `hyperframes add` UI/chart blocks.
- **Canvas & Look:** Dark perspective grid (`#070B14`), rim-lit UI panels, animated cursors, whip-blur card swaps.
- **Captions:** Top-center `Space Grotesk` / `Inter`; **1 emphasized word** inside a **4-corner-node blue vector selection box**.
- **Forbidden Overlap:** No paper cutouts (`style-2`), no stroked yellow lower-thirds (`style-3`).

### `style-2-vox-collage` (Editorial Paper Cutout)
- **Archived Refs:** `DhOmdI8Tylz.mp4`
- **Engine:** HyperFrames HTML/SVG + paper/halftone textures + `grain-overlay`.
- **Canvas & Look:** Warm cream paper (`#F2ECE1`), masking-taped cutouts, bold red `Anton` headlines tucked *behind* foreground cutouts, stop-motion jitter.
- **Captions:** Dark-ink lower-third pill with Vox red/amber active word.
- **Forbidden Overlap:** No dark neon grids (`style-1`).

### `style-9-editorial-cutout` (Blueprint-Grid Editorial Cutout & Scale Analogies)
- **Archived Refs:** `DhQ2iysziPS.mp4` ([03-editorial-cutout.md](03-editorial-cutout.md))
- **Engine:** HyperFrames HTML/SVG + monochrome/halftone cutouts + framed topic photos + `grain-overlay`.
- **Canvas & Look:** Warm aged architectural grid (`#E8E1D3`) with faint `+` crosshairs, 3-color ink palette (`#171614`, `#E03C24`, `#254EDB`), Rule-of-3 checklists, scale analogies.
- **Captions:** Subtle lower-third strip (`2–4` words on light pill) with thin red underline.
- **Forbidden Overlap:** No dark neon perspective grids (`style-1`).
