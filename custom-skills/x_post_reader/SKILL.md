# X Post Reader

Read a single public X (Twitter) post without a browser and without logging
into any X account. Use this FIRST whenever the user sends an x.com /
twitter.com post link and wants its content or a fact-check of it — the live
browser is usually blocked by X with a 403 bot wall, while this route works.

## How

Run the bundled script with the post URL (or user + status id):

    python3 ~/workspace/custom-skills/x_post_reader/fetch_x_post.py https://x.com/<user>/status/<id>

- Primary source: FxTwitter API (`api.fxtwitter.com/<user>/status/<id>`).
  Returns text, author, created time, likes/retweets/replies/views, media
  direct links, quoted post, and long-form article body when present.
- Fallback: vxTwitter API (`api.vxtwitter.com/...`) when FxTwitter fails.
  Engagement numbers there can be cached/stale.
- The official oEmbed endpoint returns empty responses from this machine;
  do not rely on it.

## Limits

- Single posts only: full threads and reply sections are incomplete via
  these APIs. For those, the live browser is still needed (and X may 403 it).
- What comes back is the public post as mirrored by a third-party API, not
  a view from the user's X account. Treat the numbers as approximate.
- Read-only: never post, like, retweet, or log in through this route.

## History

Described by the user on 2026-12-09 (crediting a post by @vincent_ddup);
no saved copy existed in this workspace, so the skill and script were
created and tested that day. First successful read: @jackluos3lpo status
2130288524276772899 (Northwest free-domain post), while the browser task
was stuck on X's 403 bot wall.
