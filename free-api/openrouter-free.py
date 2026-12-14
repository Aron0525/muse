#!/usr/bin/env python3
"""OpenRouter FREE models only (:free suffix or openrouter/free router). Usage: openrouter-free.py <prompt-file> [model]"""
import sys, json, urllib.request, pathlib
key = pathlib.Path.home().joinpath('workspace/secrets/openrouter-api-key.txt').read_text().strip()
prompt = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
model = sys.argv[2] if len(sys.argv) > 2 else 'openrouter/free'
assert model == 'openrouter/free' or model.endswith(':free'), 'free models only'
body = json.dumps({'model': model, 'messages': [{'role':'user','content':prompt}], 'max_tokens': 16000}).encode()
req = urllib.request.Request('https://openrouter.ai/api/v1/chat/completions', data=body,
    headers={'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'})
d = json.load(urllib.request.urlopen(req, timeout=600))
print(d['choices'][0]['message']['content'])
