#!/usr/bin/env python3
"""Fetch a single public X (Twitter) post via public mirror APIs.

Primary: FxTwitter API (api.fxtwitter.com) - no account, no login.
Fallback: vxTwitter API (api.vxtwitter.com) - engagement numbers may lag.

Usage:
    python3 fetch_x_post.py https://x.com/<user>/status/<id>
    python3 fetch_x_post.py <user> <id>

Prints a readable summary: author, time, text, likes/retweets/replies/views,
media links, quoted post, and article body when present.
This reads the public post as mirrored by a third-party API; it does NOT log
into anyone's X account. Threads/replies are only partially available.
"""
import json
import re
import sys
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (fetch_x_post.py)"}


def parse_target(argv):
    if len(argv) == 2:
        m = re.search(r"(?:x\.com|twitter\.com)/([^/]+)/status/(\d+)", argv[1])
        if m:
            return m.group(1), m.group(2)
    if len(argv) == 3:
        return argv[1].lstrip("@"), argv[2]
    sys.exit("usage: fetch_x_post.py <post-url> | <user> <status-id>")


def get_json(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def show_fx(user, sid):
    d = get_json(f"https://api.fxtwitter.com/{user}/status/{sid}")
    t = d.get("tweet")
    if not t:
        raise ValueError("fxtwitter: no tweet in response")
    a = t.get("author", {})
    print(f"AUTHOR: {a.get('name')} @{a.get('screen_name')}")
    print(f"CREATED: {t.get('created_at')}")
    print(f"LIKES: {t.get('likes')}  RETWEETS: {t.get('retweets')}  "
          f"REPLIES: {t.get('replies')}  VIEWS: {t.get('views')}")
    print("---TEXT---")
    print(t.get("text") or "")
    art = t.get("article")
    if art:
        print("---ARTICLE---")
        blocks = (art.get("content") or {}).get("blocks") or []
        for b in blocks:
            if b.get("text"):
                print(b["text"])
    q = t.get("quote")
    if q:
        qa = q.get("author", {})
        print(f"---QUOTE of @{qa.get('screen_name')}---")
        print(q.get("text") or "")
    media = (t.get("media") or {}).get("all") or []
    for m in media:
        print(f"MEDIA[{m.get('type')}]: {m.get('url')}")


def show_vx(user, sid):
    d = get_json(f"https://api.vxtwitter.com/{user}/status/{sid}")
    if not d.get("text"):
        raise ValueError("vxtwitter: no text in response")
    print(f"AUTHOR: {d.get('user_name')} @{d.get('user_screen_name')}")
    print(f"CREATED: {d.get('date')}")
    print(f"LIKES: {d.get('likes')}  RETWEETS: {d.get('retweets')}  "
          f"REPLIES: {d.get('replies')}")
    print("---TEXT---")
    print(d.get("text") or "")
    for m in d.get("media_extended") or []:
        print(f"MEDIA[{m.get('type')}]: {m.get('url')}")


def main():
    user, sid = parse_target(sys.argv)
    try:
        show_fx(user, sid)
        print("SOURCE: fxtwitter")
    except Exception as e:
        print(f"fxtwitter failed ({e}); falling back to vxtwitter", file=sys.stderr)
        show_vx(user, sid)
        print("SOURCE: vxtwitter")


if __name__ == "__main__":
    main()
