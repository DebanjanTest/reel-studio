# Active Style 1 Blueprint — Pixelated Cutaway (`pixel` / `style-8-silent-cutaway`)

> **Active Pixelated Style (`2026-12-27`):** Pair with **[00-rules.md](00-rules.md)** ONLY. Do **not** start this style silently when the user omits a style — ask the mandatory **3D vs Pixelated** question in [05-skill-router.md](05-skill-router.md#a-topic-intake--mandatory-style-question) first. *(All 3D styles & rules are separated into `3d-rules.md` + `3d-styles.md`.)*
>
> **Gold Benchmark Output:** **`export/how-turbo-works.mp4`** (`30.0s`, `13,268,060` bytes, `1080×1920`, rendered from `270×480` Bayer-dithered pixel canvas scaled ×4). Structure to match on `A-telemetry-cutaway`:
> - **5 framed telemetry HUD boxes:** top-left speed pill (`▶ REAL SPEED` / `‖ SLOW 1/20` / `‖ SLOW 1/50` / `‖ SLOW 1/12`), top-right metric bar (`BOOST 0.8–1.5 BAR`), centered 2-line white-bordered caption box (`300,000 RPM. ZERO BELTS.` → split-thought steps → `1,900 KM/H BLADE TIPS`), bottom-left numbered stage badge (`[0] OVERVIEW`..`[6] FULL BOOST`), bottom-right live readout box (`176,000–300,000 RPM`).
> - **Clean mechanical flow:** color-coded pixel particle streams (orange exhaust left, cyan intake air right, yellow oil/heat), thin white leader pins (`EXHAUST IN`, `TURBINE WHEEL`, `CENTER SHAFT`, `OIL BEARING`, `AIR IN`, `COMPRESSOR`, `INTERCOOLER`, `WASTEGATE`), smooth pan/zoom between components, and seamless loop back to `[0] OVERVIEW`.
>
> **Trained on the 6 active Instagram references** in `style-reference/` (previous styles archived untouched in `style-reference/old References/`).
>
> **Core DNA:** **High-craft Bayer-dithered / cel-shaded 8-bit cutaway animation** (`1080×1920`, `30` or `60 fps`, **`22–35s`**) + **instant hook** + **speed ramp or time-lapse progression** + **surgical micro-captions (`2–6` words) & leader pins** + **zero voiceover with beat-locked foley / bass / chiptune pulse** + **deep cited technical/medical description below the video**.

---

## 1. The 6 Active Reference Benchmarks (`style-reference/`)

| Reel ID | Handle | Topic | Likes | Specs | Dur | Sub-Format | Verified Visual & Audio Signature |
| --- | --- | --- | ---: | --- | ---: | --- | --- |
| `Df7WCLIhioY` | `@8BitEngineering` | Radial Engine | **497.5k** | `720×1280`, 30fps | `24.5s` | **A — Telemetry Cutaway** | Dark-navy dithered pixel cutaway, speed ramp, top bordered box, leader pins, `FIRING ORDER` strip, analog RPM dial, WWII→modern escalation, cited sources |
| `DhPKGhxi9nS` | `@8bit Explainers` | "Wrong Pipe" (Spit) | **180.6k** | `720×1280`, 30fps | `25.7s` | **C — Anatomy & Time-Lapse** | Relatable cold open (silent meeting cough), sagittal pixel anatomy, hero cyan `SPIT` drop, yellow nerve sparks, 2 minimal labels, correct-path contrast, medical disclaimer + sources |
| `DfcuzI1tX9i` | `@8BitEngineering` | Ship Diesel (`RT-flex96C`) | **174.3k** | `720×1280`, 30fps | `33.1s` | **A — Telemetry Cutaway** | Dark-navy dithered diesel cutaway, `1/50 → REAL SPEED` ramp, live stroke ruler (`2.5 M`), `FIRING ORDER`, **beat-locked industrial thuds (`102 RPM = 1 turn/beat`)**, deep bulleted caption |
| `DgRR0GwyWZN` | `@8bitScience` | Stubbed Toe | **135.3k** | **`1080×1920`, 60fps** | `27.0s` | **C — Anatomy & Time-Lapse** | Painful cold open (foot slams table leg + yellow shockwave rings + `"OOF!"`), sagittal Bayer-dithered bone/marrow/fat/capillary cutaway, **`SLOW` → `11 MIN → 25 MIN → 40 MIN → DAY 1 → DAY 6 → DAY 14`** healing badges, chiptune synth + cellular action (`PLATELETS`, `MACROPHAGE`, `LYMPH`) |
| `DgvFhhQxzSm` | `@engineeredwithin` | Helicopter Turbine | **22.9k** | `720×1280`, 30fps | `33.1s` | **B — Question-Chain** | Warm cream/gold isometric pixel cutaway, numbered Q&A plaques (`1–5`) w/ hazard-stripe borders, persistent top RPM dashboard (`1024x SLOW → x2 FASTER!`), part pins (`STARTER`, `24V`, `SPARK`, `4x SLOWER`) |
| `DhSQk6nBnNB` | `@8bit mechanism` | Sewing Machine Stitch | **8.0k** | **`1080×1920`, 60fps** | `27.0s` | **E — Craft & Mechanism** | Warm cel-shaded dithered mechanical cutaway w/ **thick black ink outlines**, **pinned kraft-paper perforated banner tags** (`NOT A KNOT. JUST A LOOP.`, `THE HOOK GRABS IT`, `AROUND THE BOBBIN`, `2 TURNS = 1 STITCH`), high-contrast color-coded moving paths (orange vs cyan), upbeat rhythmic mechanical pulse, **satisfying macro payoff (heart stitch!)** |

> *(Retired: `D-pure-3d-xray` from `DhSCrFND7os` — 158 likes, zero text/labels — was moved to `old References/`. Never ship a silent cutaway with zero hook/micro-captions.)*

---

## 2. In-Depth Image & Rendering Style (Strict Visual Spec)

Target **`1080×1920`** (`30` or `60 fps`), **pixel-art / ordered Bayer-dithered shading with crisp 2–4px dark comic ink outlines** — never glossy SaaS cards, corporate gradients, or photographic stock:

- **Palette & Surface Texture:**
  - **Sub-Format A (Heavy Industrial):** Deep dark navy void (`#0B0E1A`), brushed slate/steel dithered cross-sections, warm amber combustion glow (`#FACC15`/`#FB923C`), cyan airflow (`#38BDF8`), bright white crisp leader lines with circular pin dots.
  - **Sub-Format B (Multi-Stage System):** Soft warm studio backdrop, isometric machine cutaway, cream/parchment plaques (`#F4E9CC`) with dark ink border + black/yellow **hazard-stripe bottom bar** + signal red numbered circles (`1–5`).
  - **Sub-Format C (Body & Biology):** Deep charcoal/black sagittal void, layered anatomical textures built with visible Bayer dithering (spongy marrow dots, yellow fat globules, striated pink muscle, crimson arteries, cyan lymph/saliva hero droplets, bright yellow nerve impulse sparks).
  - **Sub-Format E (Everyday Mechanisms & Crafts):** Warm workshop lighting, saturated vintage housing (cream/teal/mustard) with **bold black ink contours**, cross-hatch/dither shading, **color-coded interacting paths** (e.g. `#F97316` orange top thread vs `#38BDF8` cyan bobbin thread), and **pinned perforated kraft-paper banner cards** (`#F5E8C7` w/ corner tack dot).
- **Thumbnail / Cover Image Style (`<slug>-thumbnail.jpg`):** Same cel-shaded / Bayer-dithered pixel-art cutaway aesthetic inside the **4:5 grid-safe zone**, blocky 8-bit pixel title (`<= 3–4` words, **0 shared content words** with YouTube title), high-contrast cutaway hero matching the exact video sub-format palette (`A`/`B`/`C`/`E`).
- **Rendering Rule:** Draw at low logical pixel resolution (e.g., `270×480` or `360×640`) with `image-rendering: pixelated` (Canvas 2D) or crisp quantized Bayer-dithered pixel SVG scaled cleanly to `1080×1920` so pixels stay razor sharp!
- **Background Rotation Mandate:** **Never lock every video to `#0B0E1A` navy void.** Rotate across the **6-world background pool** in [00-rules.md §3](00-rules.md#3-anti-repetition--diversity-mandatory) (warm workshop, cream drafting paper, industrial steel bay, surgical charcoal, daylight exterior, tungsten room) with animated pixel airflow/spark/cell particles.

---

## 3. Sub-Formats (Pick One — Never Mix)

### A. Telemetry Cutaway (`Df7WCLIhioY`, `DfcuzI1tX9i`)
- **Best For:** Engines, turbines, pistons, ships, rockets, industrial machines (anything with **RPM, stroke, pressure, or firing order**).
- **Rollout (`24–33s`):**
  1. `0–4s` **Hook + Real Speed:** Exterior hero + top bordered pixel box carrying a **concrete number/contrast** (`1,470 TONNES. / 0 SPARK PLUGS`, never `"How does X work?"` — `[reference quote only]`) + instant X-ray peel.
  2. `4–8s` **Speed Ramp Down:** `‖ SLOWING...` → `1/50` → `1/24` → `1/12` → `1/6` zooming into **1 repeating cylinder/unit**.
  3. `8–17s` **Core Mechanism:** 2-part split sentence in top box (`SQUEEZED AIR GETS HOT ENOUGH TO...` → `...LIGHT THE FUEL: NO SPARK PLUG!`), thin white leader pins (`FUEL INJECTOR`, `PISTON`, `AIR PORTS`, `CROSSHEAD`), and a **live vertical stroke ruler** (`2.5 M`).
  4. `17–22s` **Sequence Sync:** Pull out to all units and light up the **`FIRING ORDER` grid** (`1 3 4 7 2 5 6`) locked to combustion flashes + audio thuds.
  5. `22–28s` **Ramp Up + Payoff:** Accelerate back to `▶ REAL SPEED`, show output shaft/propeller, tie RPM to beat (`102 TURNS A MINUTE: ONE PER BEAT`).
  6. `28–33s` **Bookend Loop:** Pull out to exact `0:00` exterior frame.

### B. Question-Chain Cutaway (`DgvFhhQxzSm`)
- **Best For:** Multi-step energy or cause-effect pipelines (`Battery → Starter → Spark → Turbine → Gearbox → Output`).
- **Rollout (`28–33s`):** Exterior hero + persistent top RPM dashboard → sequential numbered plaques (`1`–`5`) answering 3-word questions (`WHAT STARTS IT?` → `WHAT MAKES FIRE?` → `WHY THE FIRE?` → `WHY GEARS?` → `UP TO THE BLADES`) with `1024x SLOW → x2 FASTER!` ramp, optional red answer sub-pills (`4x SLOWER`), end-to-end glow payoff (`ALL TOGETHER`), and clean loop reset. *(Avoid ending on `"How does X work?"`.)*

### C. Anatomy & Time-Lapse Cutaway (`DhPKGhxi9nS`, `DgRR0GwyWZN`)
- **Best For:** Human body, injuries, reflexes, everyday mishaps, biology, health science.
- **Rollout (`24–28s`):**
  1. `0–2s` **Relatable Cold Open:** Universal painful/embarrassing moment (coughing in a silent meeting, stubbing a toe into a table leg w/ shockwave rings + `"OOF!"`). Instant emotional stop-scroll — minimal/zero text.
  2. `2–6s` **Instant Sagittal Cutaway (`SLOW` badge):** Peel skin open to reveal Bayer-dithered bone/tissue/airway/capillaries + 2–3 crisp leader pins (`JOINT JAMMED`, `CAPILLARIES TORN`, `TOE BONE INTACT` or `SPIT`, `VOCAL CORDS`).
  3. `6–21s` **Either Time-Lapse Healing (`DgRR0GwyWZN`) OR Nerve-Trigger Mechanism (`DhPKGhxi9nS`):**
     - *Time-lapse:* Step top-left clock badge smoothly (`11 MIN → 25 MIN → 40 MIN → DAY 1 → DAY 6 → DAY 14`) synced to color/cell stages (`BLOOD LEAKS OUT` → `SWELLING` → `PLATELETS PLUG THE LEAK` → `MACROPHAGE EATS RED CELLS` → `BRUISE FADES`).
     - *Reflex/mishap:* Highlight 1 hero particle → yellow nerve sparks → clearing action → awkward comedic reaction beat → **normal/correct-path replay**.
  4. `21–27s` **Resolved Loop:** Healed tissue / calm smile fading seamlessly into `0:00`.

### E. Craft & Mechanism Cutaway (`DhSQk6nBnNB`)
- **Best For:** Household machines, locks, sewing machines, printers, zippers, clocks, everyday clever mechanisms.
- **Rollout (`24–28s`):**
  1. `0–2s` **Hero + Kraft Banner Hook:** Angled 3/4 workshop view w/ pinned perforated kraft-paper tag + crisp contrast subtitle (**`NOT A KNOT. JUST A LOOP.`**).
  2. `2–12s` **Color-Coded Macro Cutaway:** Cut straight into the hidden mechanism with 2+ bold contrasting moving paths (e.g., orange thread vs cyan thread); drop crisp kraft-paper tags synced to each physical handoff (`THE HOOK GRABS IT`, `AROUND THE BOBBIN`).
  3. `12–19s` **Cycle Formula Beat:** Repeat one full slowed cycle + show the punchy equation banner (`2 TURNS = 1 STITCH`), synced to rhythmic mechanical clicks/clunks.
  4. `19–27s` **Satisfying Payoff Loop:** Pull back to real-speed finished result doing something visually delightful (e.g., stitching a glowing orange heart across the fabric!).

---

## 4. Exact Audio & Voiceover Style
- **Primary Default (`style-8-silent-cutaway` — Matches All 6 Active Refs):** **NO voiceover.**
  - **Music Bed:** Low sub-bass pulse (`A`), steady industrial synth (`B`), bouncy chiptune/8-bit synth groove (`C`), or crisp rhythmic mechanical beat (`E`). Counts as the required `> 15s` music bed ([00-rules.md](00-rules.md#4-audio--quality-gates)).
  - **Physics-Locked Foley:** Sync thuds, needle clicks, coughs, bone bonks, cell pops, and spark zaps directly to frame events. Smoothly pitch-down / slow pulses during `SLOW-MO`, accelerate on `REAL SPEED`.
- **Opt-In Voiced Mode (ONLY when user asks for `"voiced"` / `"voiceover"`):**
  - Calm, precise documentary narrator (`msedge-tts`, e.g., `en-US-BrianNeural` or `en-US-AndrewNeural`) over ducked music (`0.14`) — same **fact-dense, zero-fluff tone** as the caption descriptions below, timed strictly inside visual cuts. Never add loud hype-y shouting or emoji-speak.

---

## 5. In-Depth Description & Caption Standard (Extracted from the 6 Refs)

Match the exact depth and structure of `Df7WCLIhioY`, `DfcuzI1tX9i`, and `DhPKGhxi9nS` in `<slug>-instagram-caption.txt` and `<slug>-youtube-caption.txt`:

```text
<Line 1: Concrete number/scale or hyper-relatable hook — NO "How does X work?">

<1–2 sentence physical setup: what it is, where it sits, core dimensions or surprise contrast.>

How it works:
• <Concrete part + number/measurement or exact step 1>
• <Cause → physical/biological mechanism step 2>
• <Contrast / myth-bust ("No spark plugs: ...") step 3>
• <Sequence / timing / exit step 4>
• <Big payoff ("...turns the propeller directly. No gearbox.")>

<1–2 lines: beat-sync note / bigger sibling / historical escalation / fun scale comparison.>

<1 honest simplification or safety note: "Simplified visuals for educational purposes." (or doctor note for anatomy).>

Sources:
• <Named institution / article title — real verified source only, never invented>

<1 short question CTA? 👇>

#tag1 #tag2 #tag3 #tag4 #tag5 #tag6
```

**On-Screen Typography Rules:**
- **Font:** Crisp pixel/bitmap mono (`JetBrains Mono` bold uppercase, or bundled pixel font via `@font-face`), minimum **`28px`** at `1080×1920`, WCAG AA contrast (`>= 3:1` large, `>= 4.5:1` small).
- **Word Budget:** **`2–6` words per card** (max 2 short lines). Keep the center **40–65% of the frame completely clear** for the cutaway.
- **Safe Zones:** Top HUD inside safe area (`top: 292px` max clearance if targeting all 3 platforms, or compact upper frame edge for `style-8` checking `hyperframes check`), bottom banners above `bottom: 360px`–`430px`.

---

## 6. Build Checklist
1. Save verified facts & named institutions to `projects/<slug>/sources.md` before writing copy.
2. Pick **1 sub-format (`A`, `B`, `C`, or `E`)** from `05-skill-router.md` (apply anti-repetition against last export).
3. Build **quantized Bayer-dithered pixel-art cutaway** (`22–35s`, `1080×1920`, `30` or `60 fps`), seek-safe paused GSAP timeline, crisp `2–6` word micro-captions + leader pins.
4. Add **beat-locked foley + bass/chiptune pulse** (or `msedge-tts` VO only if user asked `"voiced"`).
5. Generate matching **pixel-cutaway thumbnail** (`<= 3–4` words, 0 shared words with YT title, 4:5 grid-safe) + **in-depth bulleted & sourced captions** (§5).
6. Run `hyperframes check --json` (0 errors) → inspect `snapshot` contact sheet → `render --quality delivery` → `ffprobe` → `read_file` (`VideoOptions`) check on final MP4.
