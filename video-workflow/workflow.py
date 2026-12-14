#!/usr/bin/env python3
"""Video workflow: download -> ASR -> report skeleton.

Usage:
  workflow.py <url-or-file> [--cookies cookies.txt] [--title NAME]
- Douyin URLs: MediaCrawler (Aron0525/media-downloader) cookie mode via local
  proxy bridge 127.0.0.1:18080 (started if needed).
- Other URLs: yt-dlp.
- Local file: skip download.
Output: ~/workspace/video-reports/<slug>/ with video, wav, transcripts,
metadata.json and report.md (analysis section filled by Muse afterwards).
"""
import argparse, json, os, re, shutil, socket, subprocess, sys, time
from pathlib import Path

HOME = Path.home()
MC = HOME / "workspace/tools/media-downloader-src"
ASR_PY = HOME / "workspace/asr/venv/bin/python"
YTDLP = HOME / "workspace/tools/bin/yt-dlp"
BRIDGE = HOME / "workspace/tools/clash-proxy/bridge.py"

def run(cmd, **kw):
    print("+", " ".join(str(c) for c in cmd)[:200], flush=True)
    return subprocess.run(cmd, check=True, **kw)

def ensure_bridge():
    s = socket.socket()
    try:
        s.settimeout(2); s.connect(("127.0.0.1", 18080)); s.close(); return
    except OSError:
        pass
    subprocess.Popen([sys.executable, str(BRIDGE)],
                     stdout=open("/tmp/bridge.log", "ab"), stderr=subprocess.STDOUT)
    time.sleep(2)

def download_douyin(url, cookies):
    ensure_bridge()
    # resolve v.douyin.com short link to canonical video URL / aweme id
    aweme_id = None
    m = re.search(r"/video/(\d+)", url)
    if m:
        aweme_id = m.group(1)
    else:
        head = subprocess.run(["curl", "-sI", "-x", "http://127.0.0.1:18080",
                               "--max-time", "30", url],
                              capture_output=True, text=True).stdout
        m = re.search(r"/(?:share/)?video/(\d+)", head)
        if m:
            aweme_id = m.group(1)
            url = f"https://www.douyin.com/video/{aweme_id}"
            print("resolved", url, flush=True)
    started = time.time()
    cookie_str = ""
    if cookies:
        pairs = []
        for line in Path(cookies).read_text(encoding="utf-8").splitlines():
            parts = line.split("\t")
            if len(parts) >= 7 and not line.startswith("#"):
                pairs.append(f"{parts[5]}={parts[6]}")
        cookie_str = "; ".join(pairs)
    run([str(MC / ".venv/bin/python"), "main.py", "--platform", "dy",
         "--lt", "cookie", "--cookies", cookie_str, "--type", "detail",
         "--specified_id", url, "--get_media", "true", "--get_comment", "false",
         "--headless", "true", "--save_data_option", "jsonl",
         "--enable_ip_proxy", "true", "--ip_proxy_provider_name", "static",
         "--static_proxy_url", "http://127.0.0.1:18080"], cwd=MC)
    if aweme_id:
        target = MC / "data/dy/media" / aweme_id / "video.mp4"
        if target.exists() and target.stat().st_mtime >= started - 5:
            return target
        raise SystemExit(f"download failed: {target} not produced (cookies expired?)")
    vids = [p for p in (MC / "data/dy/media").glob("*/video.mp4")
            if p.stat().st_mtime >= started - 5]
    if not vids:
        raise SystemExit("download failed: no new video.mp4 produced (cookies expired?)")
    return sorted(vids, key=lambda p: p.stat().st_mtime, reverse=True)[0]

def download_ytdlp(url, outdir):
    run([str(YTDLP), "--no-check-certificates", "--no-playlist", "--proxy", "http://127.0.0.1:18080", "--socket-timeout", "60", "--retries", "10",
         "-o", str(outdir / "video.%(ext)s"), url])
    vids = [p for p in outdir.glob("video.*") if p.suffix != ".wav"]
    if not vids:
        raise SystemExit("download failed: yt-dlp produced nothing")
    return vids[0]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("--cookies", default=str(HOME / "workspace/tools/video-workflow/douyin-cookies.txt"))
    ap.add_argument("--title")
    a = ap.parse_args()
    slug = re.sub(r"[^\w\-]+", "-", a.title or Path(a.source).stem or "video").strip("-")[:60] or "video"
    outdir = HOME / "workspace/video-reports" / slug
    outdir.mkdir(parents=True, exist_ok=True)
    meta = {"source": a.source, "slug": slug, "started": time.strftime("%Y-%m-%d %H:%M:%S")}
    if Path(a.source).exists():
        video = outdir / ("video" + Path(a.source).suffix)
        if Path(a.source).resolve() != video.resolve():
            shutil.copy2(a.source, video)
    elif "douyin.com" in a.source:
        video = outdir / "video.mp4"
        try:
            run([sys.executable, str(Path(__file__).parent / "douyin_nocookie.py"), a.source, str(video)])
            if not (video.exists() and video.stat().st_size > 100000):
                raise RuntimeError("nocookie download too small")
            meta["download_route"] = "nocookie-amemv"
        except Exception as e:
            print(f"nocookie route failed ({e}), falling back to cookies", flush=True)
            src = download_douyin(a.source, a.cookies)
            shutil.copy2(src, video)
            meta["aweme_id"] = src.parent.name
            meta["download_route"] = "mediacrawler-cookies"
    else:
        video = download_ytdlp(a.source, outdir)
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                            "format=duration,size", "-of", "json", str(video)],
                           capture_output=True, text=True)
    meta["probe"] = json.loads(probe.stdout or "{}").get("format", {})
    wav = outdir / "audio.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(video),
         "-vn", "-ac", "1", "-ar", "16000", str(wav)])
    run([str(ASR_PY), str(Path(__file__).parent / "transcribe.py"),
         str(wav), str(outdir / slug)])
    transcript = (outdir / f"{slug}-transcript.txt").read_text(encoding="utf-8")
    meta["transcript_chars"] = len(transcript)
    (outdir / "metadata.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    report = outdir / "report.md"
    if not report.exists():
        report.write_text(
            f"# 视频报告：{a.title or slug}\n\n- 来源：{a.source}\n"
            f"- 时长：{float(meta['probe'].get('duration', 0)):.0f} 秒\n"
            f"- 转录字数：{len(transcript)}\n\n## 内容分析\n\n（待 Muse 阅读转录后填写）\n\n"
            f"## 转录全文\n\n见 {slug}-transcript.txt（带时间戳版 {slug}-transcript-timestamped.txt）\n",
            encoding="utf-8")
    print("OUTPUT_DIR", outdir)

if __name__ == "__main__":
    main()
