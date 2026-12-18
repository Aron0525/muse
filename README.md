# muse 工作流

Jacky 与 Muse 的日常工作流脚本存放处。

## video-workflow
视频下载 → ASR 转录 → 详细报告。
- `douyin_nocookie.py`：免 cookie 抖音下载（短链→aweme_id→移动端详情接口→CDN 直链，逻辑源自 jiuhunwl/short_videos，MIT）
- `workflow.py`：一键流水线，`python3 workflow.py <链接或文件> [--title 名称]`
- `transcribe.py`：faster-whisper large-v3-turbo 本地转录（长音频分块）

## free-api
免费模型分派（只用免费模型，脚本内拦截付费）：
- `zai-free.py`：智谱 GLM-4.7-Flash / GLM-4.5-Flash / GLM-4.6V-Flash
- `openrouter-free.py`：OpenRouter `:free` 模型
密钥从本地 `~/workspace/secrets/` 读取，不入库。

## fetch_x_post.py
读取单条 X 帖子（FxTwitter 主、vxTwitter 备）。

## 隐私护栏
公开仓库，API key / cookie / 邮箱等隐私信息永不入库：`.gitignore` 拦截密钥类文件，推送前跑 `python3 scripts/check-secrets.py .`，命中即停。

## x-tools
X / 全平台阅读工具路由：单帖、评论区、串文长文、公众号/小红书/B站各用哪个工具，含审计结论与已知限制，见 `x-tools/ROUTING.md`。

## custom-skills
全部自定义技能备份（思考方法、X 阅读、视频报告、老爷爷技能集等）。第三方 vendored 的 x-reader 未入库（上游文件含作者邮箱，触发隐私扫描），需要时从上游重新安装。

## agent-templates
AGENTS.md / SOUL.md / IDENTITY.md 模板备份。不含 MEMORY.md、USER.md、memory/ 等个人记忆与用户信息。

## free-api 补充
- `scaledown-free.py`：ScaleDown 免费 Summarize/Compress（密钥本地读取，不入库）
