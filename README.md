# Reel Studio

An open-source template for generating vertical **9:16 (`1080×1920`)** explainer Reels & YouTube Shorts using **HyperFrames**, **Three.js**, **Blender**, **FFmpeg**, and a free official-API CLI publisher (`tools/post_reel.py`).

## Two Separate Style Lineups

Whenever you give your AI coding agent a new topic without specifying a style, it pauses and asks which lineup to use:

| Lineup | Use For | Rules & Style Sheet (read both only) | Audio & Length Default |
| --- | --- | --- | --- |
| **Pixelated Cutaway** | Bayer-dithered 8-bit cutaway explainers (`A` telemetry, `B` question-chain, `C` anatomy/time-lapse, `E` craft/mechanism) | [`styles/00-rules.md`](styles/00-rules.md) + [`styles/04-silent-cutaway-blueprint.md`](styles/04-silent-cutaway-blueprint.md) | Silent beat-locked foley + pulse, `22–35s` (`voiced` opt-in) |
| **3D Lineup** | Procedural `Three.js` / `Blender` 3D cutaways with PBR maps, dynamic camera moves, particle flows, and 10 rotating background worlds | [`styles/3d-rules.md`](styles/3d-rules.md) + [`styles/3d-styles.md`](styles/3d-styles.md) | Voiced (`msedge-tts`) over ducked music (`0.14`), `30–60s` (`silent` opt-in) |

See [`styles.md`](styles.md) and [`styles/05-skill-router.md`](styles/05-skill-router.md) for the full routing flow.

## Repository Structure

```text
reel-studio/
├── styles.md                # Top-level index & 2-lineup intake gate
├── styles/
│   ├── 00-rules.md          # Pixelated rules, hooks, anti-repetition, quality gates
│   ├── 04-silent-cutaway-blueprint.md
│   ├── 3d-rules.md          # Self-contained 3D rules & prompt-expansion gate
│   ├── 3d-styles.md         # 3D keyword bank, 10 background worlds, prompt template
│   ├── 05-skill-router.md   # Intake router & tool matrix
│   ├── 01-style-catalog.md  # Non-3D archived style references
│   └── 03-editorial-cutout.md
├── sfx/                     # Starter SFX (pop.mp3, tick.mp3, whoosh.mp3)
├── tools/
│   ├── post_reel.py         # Free official-API YouTube Shorts & Instagram Reels publisher
│   ├── requirements.txt     # Python dependencies for post_reel.py
│   └── .env.example         # Credential template (copy to tools/.env locally)
├── export/                  # Gitignored — generated 4-file export bundles
├── projects/                # Gitignored — working HyperFrames projects
├── raw-videos/              # Gitignored — local raw footage
└── style-reference/         # Gitignored — local reference clips (never commit 3rd-party videos)
```

## Prerequisites

- **Node.js** (22+) for [HyperFrames CLI](https://github.com/heygen-com/hyperframes) (`npx hyperframes@0.10.60`)
- **FFmpeg & FFprobe** on `PATH` (for media probing, audio prep, and MP4 optimization)
- **Python 3.10+** for `tools/post_reel.py` (optional: `hookscore.py` / `title.py` scripts)
- **Optional:** **Blender 5.x** + `mcp-for-blender` addon (`uvx mcp-for-blender install-addon`) for Blender-assisted 3D assets
- **Optional:** `msedge-tts` (npm) for free neural voiceovers

## Quick Start

1. **Clone this template** and install publisher dependencies (if you want CLI uploading):
   ```bash
   git clone https://github.com/<you>/reel-studio.git
   cd reel-studio
   pip install -r tools/requirements.txt
   ```
2. **Generate a Reel** by pointing your AI coding agent at this folder and giving a topic:
   - Your agent reads `styles.md`, asks **3D or Pixelated?**, then loads **only** that lineup's two files (`3d-rules.md` + `3d-styles.md` for 3D, or `00-rules.md` + `04-silent-cutaway-blueprint.md` for Pixelated).
   - Each finished Reel outputs a **4-file bundle** into `export/`:
     - `<slug>.mp4` (`1080×1920`, H.264 + AAC)
     - `<slug>-thumbnail.jpg` (`1080×1920`, 4:5 grid-safe)
     - `<slug>-instagram-caption.txt`
     - `<slug>-youtube-caption.txt` (`Title:`, `Description:`, `Tags:`)
3. **Customize for your channel:** edit `<your-channel>` and posting cadence in [`styles.md`](styles.md), and place any personal reference clips inside `style-reference/` (gitignored automatically).

## Free CLI Publisher (`tools/post_reel.py`)

Uses official **YouTube Data API v3** and **Meta Graph API** (`upload_type=resumable` — zero public video hosting needed).

### YouTube Shorts Setup
1. Create a Google Cloud project → enable **YouTube Data API v3**.
2. Create an OAuth **Desktop app** client → save JSON as `tools/client_secret.json` (gitignored).
3. Add your Gmail as a Test User under OAuth Consent Screen / Audience.

### Instagram Reels Setup (Optional)
1. Use an Instagram **Creator** or **Business** account linked to a free Facebook Page.
2. Create a Meta Developer App → add **Instagram Graph API** (`instagram_basic`, `instagram_content_publish`, `pages_show_list`).
3. Copy `tools/.env.example` to `tools/.env` (gitignored) and fill in `IG_USER_ID` and `IG_ACCESS_TOKEN`.

### Commands
```bash
# Safe self-test & dry-run (default — uploads nothing)
python tools/post_reel.py --self-test
python tools/post_reel.py <slug> --youtube-only

# Upload now or schedule (RFC 3339 UTC, e.g. 20:00 IST = 14:30 UTC)
python tools/post_reel.py <slug> --publish --youtube-only --privacy public
python tools/post_reel.py <slug> --publish --youtube-only --publish-at 2026-12-27T14:30:00Z
python tools/post_reel.py <slug> --publish --instagram-only
```

## Contributing & Safety

- Never commit `.env`, `client_secret*.json`, `youtube_token*.json`, or third-party reference videos.
- PRs improving style rules, prompt templates, or cross-platform tooling are welcome.

## License

[MIT](LICENSE)
