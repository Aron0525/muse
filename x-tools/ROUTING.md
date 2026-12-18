# X / 全平台阅读工具路由（2026-12-15 安装审计后）

每次按任务选工具，不要全跑一遍。

| 任务 | 工具 | 命令 |
|---|---|---|
| 单条 X 帖秒读 | 自建 x_post_reader（已有） | `python3 ~/workspace/custom-skills/x_post_reader/fetch_x_post.py <url>` |
| 评论区/回复、博主时间线、粉丝/关注、趋势、搜帖/搜人 | 1. x-post-reader (escape9th) | `python3 ~/workspace/custom-skills/x-post-reader/scripts/xpost.py replies <url> --count 20` / `timeline <handle>` / `trending` / `search <q>` |
| 串文全文、X 长文(Article)、引用链、note 长帖 | 2. muse-tan x_thread (nyanshiba) | `python3 ~/workspace/custom-skills/muse-tan/custom.x_thread/bin/x_thread.py <url>`（`--json` / `--mode post` / `--media`） |
| 公众号/小红书/B站/YouTube/RSS/Telegram/播客 | 4. x-reader (runesleo) | `~/workspace/custom-skills/x-reader/.venv/bin/x-reader <url> --json` |
| 关键词实时搜 X | grok_x_search（已装，Grok 未登录，暂不可用） | 登录后用 |

## 已知限制（实测 2026-12-15）
- 1、2 实测可用：1 读出原帖+20条回复；2 读出帖子全文（串文模式）。
- 4 已安装（venv，doctor 核心 OK），但在本机出口代理环境下被其 SSRF 防护拦截：fake-IP DNS + 直连 DoH 被代理 TLS 拦截，B站/example/X 均 FAIL。不是工具恶意，是环境不兼容；公众号/小红书等在本机暂时跑不通，需等出口环境变化或改走浏览器。不要为了绕过而改它的安全校验。
- 4 的可选件未装：yt-dlp（本机已有 ~/workspace/tools/bin/yt-dlp）、Playwright 登录态、Telegram、Groq 转写——需要时再装，密钥只走 .env/安全卡，不进聊天。
- 4 会把通用网页 URL 发给 r.jina.ai 解析（第三方），敏感链接慎用；Groq 转写仅在设了 GROQ_API_KEY 时才发送音频，未设不发。

## 审计结论（2026-12-15）
- 1 x-post-reader：370行标准库脚本，只 GET api.fxtwitter.com/api.vxtwitter.com/cdn.syndication.twimg.com，无文件写、无密钥读取、无遥测。干净。
- 2 muse-tan：只装了 custom.x_thread + x_post_fetch（仓库其余技能未装）。标准库，只连 syndication + x.com 页面，写文件仅限 --media 下载图到 ~/workspace/x-thread-media 和可选 debug 日志。干净。
- 4 x-reader：约1.35万行，依赖 requests/feedparser/dotenv/loguru/idna/html5lib。无 eval/exec/混淆/远程代码执行；外连均为目标平台 + r.jina.ai +（可选）api.groq.com；usage_metrics 为本地可选统计；login.py 是用户主动登录存 cookie（未启用）。干净，但体量大、含 web 服务面，不要对外暴露 x-reader-web。
