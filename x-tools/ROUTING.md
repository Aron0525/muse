# X / 全平台阅读工具路由

每次按任务选一个工具，不要全跑一遍。安装任何第三方工具前先审计代码。

| 任务 | 工具 | 用法 |
|---|---|---|
| 单条 X 帖秒读 | 自建 `fetch_x_post.py`（本仓库根目录） | `python3 fetch_x_post.py <url>` |
| 评论区/回复、博主时间线、趋势、搜帖/搜人 | x-post-reader (escape9th) | `xpost.py replies <url> --count 20` / `timeline <handle>` / `trending` / `search <q>` |
| 串文全文、X 长文（Article）、引用链、note 长帖 | muse-tan 的 x_thread + x_post_fetch (nyanshiba，只摘这两件) | `x_thread.py <url>`（`--json` / `--mode post` / `--media`） |
| 公众号/小红书/B站/YouTube/RSS/播客 | x-reader (runesleo) | `x-reader <url> --json` |
| 关键词实时搜 X | Grok x_search | 需 Grok 登录后使用 |

## 审计与限制（2026-12-15 实测）

- x-post-reader：标准库脚本，只 GET fxtwitter / vxtwitter / syndication 公开接口，无登录、无遥测；实测读出原帖 + 20 条回复。
- muse-tan 是作者整台机器的镜像仓，只摘需要的两件，不整仓安装；用默认模式，不用其可选直连模式。
- x-reader 体量大（含 web 服务面，不要对外暴露）；其 SSRF 防护与某些出口代理环境冲突时可能跑不通，不要为了绕过而改它的安全校验，改走浏览器。通用网页解析会经第三方 r.jina.ai，敏感链接慎用。
- 任何密钥只走本地安全存储，不进仓库、不进聊天记录。
