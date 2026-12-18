#!/usr/bin/env python3
"""ScaleDown free (Dec 2026 unlimited). Summarize/Compress only."""
import json, sys, urllib.request, pathlib
KEY = pathlib.Path.home().joinpath("workspace/secrets/scaledown-api-key.txt").read_text().strip()
def call(url, body):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type":"application/json","x-api-key":KEY,"Authorization":f"Bearer {KEY}"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)
def summarize(text, instruction="Summarize concisely in Chinese, keep key facts and numbers."):
    d = call("https://api.scaledown.ai/v1/chat/completions", {"model":"summarize","messages":[{"role":"system","content":instruction},{"role":"user","content":text}]})
    return d["choices"][0]["message"]["content"]
def compress(text, rate=0.5, prompt="Summarize the workflow"):
    d = call("https://api.scaledown.ai/compress/raw/", {"context":text,"prompt":prompt,"scaledown":{"rate":rate}})
    return d
if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv)>1 else "summarize"
    text = sys.stdin.read()
    print(summarize(text) if mode=="summarize" else json.dumps(compress(text), ensure_ascii=False)[:3000])
