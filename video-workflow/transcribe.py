#!/usr/bin/env python3
"""ASR step: faster-whisper large-v3-turbo, CPU int8, VAD.
Long audio is split into 10-minute chunks to bound memory (OOM-safe)."""
import sys, json, subprocess, tempfile, os, wave
import numpy as np
def load_wav(path):
    with wave.open(path) as w:
        frames=w.readframes(w.getnframes())
    return np.frombuffer(frames,dtype=np.int16).astype(np.float32)/32768.0
from pathlib import Path
from faster_whisper import WhisperModel

wav, out_prefix = sys.argv[1], sys.argv[2]
dur = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration",
    "-of","csv=p=0",wav],capture_output=True,text=True).stdout or 0)
CHUNK = 600
model = WhisperModel(str(Path.home()/"workspace/models/faster-whisper-large-v3-turbo"), device="cpu", compute_type="int8")
rows = []
starts = list(range(0, int(dur)+1, CHUNK)) if dur > CHUNK else [0]
with tempfile.TemporaryDirectory() as td:
    for st in starts:
        src = wav
        if len(starts) > 1:
            src = os.path.join(td, f"chunk{st}.wav")
            subprocess.run(["ffmpeg","-y","-v","error","-ss",str(st),"-t",str(CHUNK),
                            "-i",wav,src],check=True)
        segments, info = model.transcribe(load_wav(src), language=None, vad_filter=True,
            vad_parameters={"min_silence_duration_ms": 500})
        for s in segments:
            text = s.text.strip()
            if text:
                rows.append({"start": round(s.start+st,2), "end": round(s.end+st,2), "text": text})
                print(f"[{s.start+st:7.1f}] {text}", flush=True)
        print(f"chunk {st} done, rows={len(rows)}", flush=True)
def ts(sec):
    m,s = divmod(int(sec),60); h,m = divmod(m,60)
    return f"{h:02d}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"
Path(out_prefix+"-transcript.txt").write_text("\n".join(r["text"] for r in rows)+"\n",encoding="utf-8")
Path(out_prefix+"-transcript-timestamped.txt").write_text(
    "\n".join(f"[{ts(r['start'])}] {r['text']}" for r in rows)+"\n",encoding="utf-8")
json.dump({"duration":dur,"segments":rows},
    open(out_prefix+"-segments.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(f"DONE segments={len(rows)} chars={sum(len(r['text']) for r in rows)}")
