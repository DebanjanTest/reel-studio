"""Minimal official-API CLI publisher for Reel Studio (YouTube Shorts + Instagram Reels).

Usage:
  python tools/post_reel.py <slug>                 # safe dry-run (default)
  python tools/post_reel.py <slug> --publish       # upload to YouTube + Instagram
  python tools/post_reel.py <slug> --publish --youtube-only
  python tools/post_reel.py <slug> --publish --instagram-only
  python tools/post_reel.py --self-test            # verify caption parser & bundle check
"""

import argparse
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOLS = pathlib.Path(__file__).resolve().parent
EXPORT_DIR = ROOT / "export"
ENV_FILE = TOOLS / ".env"
CLIENT_SECRET = TOOLS / "client_secret.json"
YT_TOKEN = TOOLS / "youtube_token.json"
YT_SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


def load_env(path: pathlib.Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def parse_youtube_caption(text: str) -> tuple[str, str, list[str]]:
    sections: dict[str, list[str]] = {"TITLE": [], "DESCRIPTION": [], "TAGS": []}
    current = None
    for line in text.replace("\r\n", "\n").split("\n"):
        key = line.strip().rstrip(":").upper()
        if line.strip().endswith(":") and key in sections:
            current = key
            continue
        if current:
            sections[current].append(line)
    title = " ".join(x.strip() for x in sections["TITLE"] if x.strip())
    desc = "\n".join(sections["DESCRIPTION"]).strip()
    tags_raw = " ".join(x.strip() for x in sections["TAGS"] if x.strip())
    tags = [t.strip() for t in re.split(r",", tags_raw) if t.strip()][:15]
    if not title:
        raise ValueError("YouTube caption file is missing TITLE: block")
    return title[:100], desc[:5000], tags


def load_bundle(slug: str) -> dict:
    paths = {
        "video": EXPORT_DIR / f"{slug}.mp4",
        "thumb": EXPORT_DIR / f"{slug}-thumbnail.jpg",
        "yt_txt": EXPORT_DIR / f"{slug}-youtube-caption.txt",
        "ig_txt": EXPORT_DIR / f"{slug}-instagram-caption.txt",
    }
    missing = [str(p) for p in paths.values() if not p.exists() or p.stat().st_size == 0]
    if missing:
        raise FileNotFoundError("Missing/empty export file(s):\n  - " + "\n  - ".join(missing))
    yt_title, yt_desc, yt_tags = parse_youtube_caption(paths["yt_txt"].read_text(encoding="utf-8"))
    ig_caption = paths["ig_txt"].read_text(encoding="utf-8").strip()[:2200]
    return {
        **paths,
        "size_mb": round(paths["video"].stat().st_size / (1024 * 1024), 2),
        "yt_title": yt_title,
        "yt_desc": yt_desc,
        "yt_tags": yt_tags,
        "ig_caption": ig_caption,
    }


def find_ffmpeg() -> str:
    found = shutil.which("ffmpeg")
    if found:
        return found
    winget = pathlib.Path.home() / "AppData" / "Local" / "Microsoft" / "WinGet" / "Packages"
    for match in winget.glob("Gyan.FFmpeg*/**/bin/ffmpeg.exe"):
        return str(match)
    return "ffmpeg"


def remux_for_instagram(src: pathlib.Path, dst: pathlib.Path) -> None:
    # Re-encode to strict H.264/yuv420p/AAC-48kHz + faststart to avoid Meta ProcessingFailedError.
    cmd = [
        find_ffmpeg(), "-y", "-i", str(src),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "fast", "-crf", "21",
        "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "128k",
        "-movflags", "+faststart", str(dst),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def upload_youtube(bundle: dict, privacy: str, publish_at: str | None = None) -> str:
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload

    if not CLIENT_SECRET.exists():
        raise FileNotFoundError(f"Missing {CLIENT_SECRET}. Download Desktop OAuth JSON from Google Cloud Console.")

    creds = Credentials.from_authorized_user_file(str(YT_TOKEN), YT_SCOPES) if YT_TOKEN.exists() else None
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT_SECRET), YT_SCOPES)
            creds = flow.run_local_server(port=0)
        YT_TOKEN.write_text(creds.to_json(), encoding="utf-8")

    yt = build("youtube", "v3", credentials=creds)
    body = {
        "snippet": {
            "title": bundle["yt_title"],
            "description": bundle["yt_desc"],
            "tags": bundle["yt_tags"],
            "categoryId": "28",  # Science & Technology
        },
        "status": {
            "privacyStatus": "private" if publish_at else privacy,
            "selfDeclaredMadeForKids": False,
            **({"publishAt": publish_at} if publish_at else {}),
        },
    }
    media = MediaFileUpload(str(bundle["video"]), mimetype="video/mp4", chunksize=-1, resumable=True)
    req = yt.videos().insert(part="snippet,status", body=body, media_body=media)
    resp = None
    while resp is None:
        _, resp = req.next_chunk()
    vid_id = resp["id"]
    thumb_path = bundle["thumb"]
    last_err = None
    for attempt in range(1, 3):
        try:
            time.sleep(5 if attempt == 1 else 10)
            tr = yt.thumbnails().set(
                videoId=vid_id,
                media_body=MediaFileUpload(str(thumb_path), mimetype="image/jpeg"),
            ).execute()
            slots = (tr.get("items") or [{}])[0]
            sar = slots.get("shortsAspectRatio", {}).get("url", "MISSING")
            mr = slots.get("maxres", {}).get("url", "MISSING")
            print(f"  Thumbnail OK ({thumb_path.name}): shortsAspectRatio={sar}")
            print(f"  Thumbnail maxres={mr}")
            last_err = None
            break
        except Exception as exc:
            last_err = exc
    if last_err is not None:
        print(f"  [warn] thumbnail set failed after 2 attempts: {last_err}")
    return f"https://youtube.com/shorts/{vid_id}"


def upload_instagram(bundle: dict) -> str:
    import requests

    ig_id = os.environ.get("IG_USER_ID", "").strip()
    token = os.environ.get("IG_ACCESS_TOKEN", "").strip()
    ver = os.environ.get("IG_GRAPH_VERSION", "v22.0").strip()
    if not ig_id or not token:
        raise ValueError("Set IG_USER_ID and IG_ACCESS_TOKEN in tools/.env")

    with tempfile.TemporaryDirectory() as td:
        ig_mp4 = pathlib.Path(td) / "reel_ig.mp4"
        print("  Remuxing MP4 for Meta specs (yuv420p / 48kHz / faststart)...")
        remux_for_instagram(bundle["video"], ig_mp4)
        file_size = ig_mp4.stat().st_size

        # Step 1: create resumable Reels container
        r1 = requests.post(
            f"https://graph.facebook.com/{ver}/{ig_id}/media",
            data={
                "access_token": token,
                "media_type": "REELS",
                "upload_type": "resumable",  # must be lowercase per Meta docs
                "caption": bundle["ig_caption"],
                "thumb_offset": "500",
            },
            timeout=60,
        )
        r1.raise_for_status()
        init = r1.json()
        cid, uri = init["id"], init["uri"]

        # Step 2: upload raw binary directly to rupload.facebook.com (no public URL needed)
        with ig_mp4.open("rb") as fh:
            r2 = requests.post(
                uri,
                headers={
                    "Authorization": f"OAuth {token}",
                    "offset": "0",
                    "file_size": str(file_size),
                    "Content-Type": "application/octet-stream",
                },
                data=fh,
                timeout=180,
            )
        r2.raise_for_status()

        # Step 3: poll container until FINISHED
        for _ in range(30):
            rs = requests.get(
                f"https://graph.facebook.com/{ver}/{cid}",
                params={"fields": "status_code,status", "access_token": token},
                timeout=30,
            )
            rs.raise_for_status()
            st = rs.json()
            code = st.get("status_code")
            if code == "FINISHED":
                break
            if code in {"ERROR", "EXPIRED"}:
                raise RuntimeError(f"Instagram processing failed: {st}")
            time.sleep(5)
        else:
            raise TimeoutError(f"Instagram container {cid} did not finish processing in 150s")

        # Step 4: publish
        rp = requests.post(
            f"https://graph.facebook.com/{ver}/{ig_id}/media_publish",
            data={"creation_id": cid, "access_token": token},
            timeout=60,
        )
        rp.raise_for_status()
        return rp.json()["id"]


def self_test() -> None:
    sample = "TITLE:\nTest Title 300\n\nDESCRIPTION:\nLine 1\nLine 2\n\nTAGS:\nturbo, cars, shorts\n"
    t, d, tags = parse_youtube_caption(sample)
    assert t == "Test Title 300", t
    assert d == "Line 1\nLine 2", d
    assert tags == ["turbo", "cars", "shorts"], tags
    try:
        parse_youtube_caption("DESCRIPTION:\nNo title here")
        raise AssertionError("Expected ValueError for missing TITLE")
    except ValueError:
        pass
    print("self-test OK")


def main() -> int:
    parser = argparse.ArgumentParser(description="Post a Reel Studio export bundle to YouTube Shorts & Instagram Reels.")
    parser.add_argument("slug", nargs="?", help="Export bundle slug (e.g. how-turbo-works-v2)")
    parser.add_argument("--publish", action="store_true", help="Actually upload (default is safe dry-run)")
    parser.add_argument("--youtube-only", action="store_true")
    parser.add_argument("--instagram-only", action="store_true")
    parser.add_argument("--privacy", choices=["private", "unlisted", "public"], default=None)
    parser.add_argument("--publish-at", default=None, help="Schedule publish (RFC 3339 UTC, e.g. 2026-12-27T14:30:00Z)")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        self_test()
        return 0
    if not args.slug:
        parser.error("Provide an export slug or --self-test")

    load_env(ENV_FILE)
    privacy = args.privacy or os.environ.get("YOUTUBE_PRIVACY", "private")
    do_yt = not args.instagram_only
    do_ig = not args.youtube_only

    bundle = load_bundle(args.slug)
    print(f"=== BUNDLE: {args.slug} ({bundle['size_mb']} MB) ===")
    print(f"Video:  {bundle['video']}")
    print(f"Thumb:  {bundle['thumb']}")
    if do_yt:
        print(f"YT Title ({len(bundle['yt_title'])} chars): {bundle['yt_title']}")
        print(f"YT Tags ({len(bundle['yt_tags'])}): {', '.join(bundle['yt_tags'])}")
        sched = f" | publishAt={args.publish_at}" if args.publish_at else ""
        eff_priv = "private" if args.publish_at else privacy
        print(f"YT Privacy: {eff_priv}{sched} | client_secret.json={'OK' if CLIENT_SECRET.exists() else 'MISSING'}")
    if do_ig:
        ig_ok = bool(os.environ.get("IG_USER_ID") and os.environ.get("IG_ACCESS_TOKEN"))
        print(f"IG Caption ({len(bundle['ig_caption'])} chars): {bundle['ig_caption'].splitlines()[0][:80]}...")
        print(f"IG Creds: {'OK' if ig_ok else 'MISSING (set IG_USER_ID & IG_ACCESS_TOKEN in tools/.env)'}")

    if not args.publish:
        print("\n[DRY-RUN] Nothing uploaded. Add --publish once credentials are in place.")
        return 0

    if do_yt:
        print("\nUploading to YouTube Shorts...")
        print("YouTube OK:", upload_youtube(bundle, privacy, args.publish_at))
    if do_ig:
        print("\nUploading to Instagram Reels...")
        print("Instagram OK: media_id =", upload_instagram(bundle))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
