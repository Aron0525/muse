#!/usr/bin/env python3
"""Z.AI free models only (glm-4.7-flash / glm-4.5-flash / glm-4.6v-flash). Usage: zai-free.py <prompt-file> [model]"""
import sys, json, urllib.request, pathlib
key = pathlib.Path.home().joinpath('workspace/secrets/zai-api-key.txt').read_text().strip()
prompt = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
models = [sys.argv[2]] if len(sys.argv) > 2 else ['glm-4.5-flash', 'glm-4.7-flash']
assert all(m in ('glm-4.7-flash','glm-4.5-flash','glm-4.6v-flash') for m in models), 'free models only'
for m in models:
    body = json.dumps({'model': m, 'messages': [{'role':'user','content':prompt}], 'max_tokens': 16000}).encode()
    req = urllib.request.Request('https://api.z.ai/api/paas/v4/chat/completions', data=body,
        headers={'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=600))
        print(d['choices'][0]['message']['content']); break
    except Exception as e:
        print(f'[{m} failed: {e}]', file=sys.stderr)
