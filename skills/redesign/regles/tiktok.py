# /// script
# requires-python = "==3.12.*"
# dependencies = ["yt-dlp[default,curl-cffi]", "faster-whisper", "av<18"]  # av 19 removed an arg faster-whisper 1.2.1 uses
# ///
"""Télécharge des TikToks, transcrit l'audio et extrait des images clés.

Usage : uv run tiktok.py URL [URL ...]
Sortie : tiktoks/<id>/  video.mp4, info.txt, transcript.txt, frame_N.jpg
"""
import subprocess
import sys
from pathlib import Path

import yt_dlp
from faster_whisper import WhisperModel

FRAMES = 6
OUT = Path.cwd() / "tiktoks"


def process(url, model):
    opts = {"outtmpl": str(OUT / "%(id)s" / "video.%(ext)s"), "format": "mp4/best", "quiet": True}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url)
    d = OUT / info["id"]
    video = next(d.glob("video.*"))
    dur = info.get("duration") or 60
    (d / "info.txt").write_text(
        f"url: {url}\nauteur: {info.get('uploader')}\ndurée: {dur}s\n"
        f"vues: {info.get('view_count')}\nlikes: {info.get('like_count')}\n\n"
        f"{info.get('description') or info.get('title') or ''}\n",
        encoding="utf-8",
    )
    segments, meta = model.transcribe(str(video))
    lines = [f"[{s.start:5.1f}s] {s.text.strip()}" for s in segments]
    (d / "transcript.txt").write_text(f"langue: {meta.language}\n" + "\n".join(lines) + "\n", encoding="utf-8")
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", str(video),
         "-vf", f"fps={FRAMES}/{dur},scale=480:-2", "-frames:v", str(FRAMES), str(d / "frame_%d.jpg")],
        check=True,
    )
    print(f"OK {d}")


if __name__ == "__main__":
    model = WhisperModel("small", device="cpu", compute_type="int8")
    for url in sys.argv[1:]:
        try:
            process(url, model)
        except Exception as e:  # une vidéo cassée ne bloque pas les suivantes
            print(f"ECHEC {url}: {e}", file=sys.stderr)
