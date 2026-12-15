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
