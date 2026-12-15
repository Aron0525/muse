# 视频工作流：下载 → ASR → 报告

一条命令跑完：`python3 ~/workspace/tools/video-workflow/workflow.py <链接或文件> [--cookies cookies.txt] [--title 标题]`

- 抖音链接：免 cookie 下载（douyin_nocookie.py，短链→aweme_id→移动端详情接口→CDN 直链）；cookie 模式仅作兜底，默认不用。
- 其他平台（YouTube/B站/X 等）：yt-dlp 下载。
- 本地文件：跳过下载直接转录。
- ASR：faster-whisper large-v3-turbo（本地模型目录 ~/workspace/models/faster-whisper-large-v3-turbo，勿用模型名否则会去 Hugging Face 重下；wav 由脚本自己解码，勿把路径传给 faster-whisper，PyAV 版本不兼容会崩），中文，带时间戳。
- 产出：~/workspace/video-reports/<标题>/ 下含 video、audio.wav、转录 txt（纯文本+时间戳）、segments.json、metadata.json、report.md。
- report.md 的「内容分析」由 Muse 读完转录后填写，再交付用户。

## 用户定版流程（2026-12-12）
用户发抖音链接 → Muse 下载视频 → 提取文字（ASR 转录）→ 生成报告。
报告要求：非常详细，完整总结视频内容，包含完整的全部知识点。
报告结构：视频信息 / 一句话总结 / 完整内容梳理（按时间顺序）/ 全部知识点清单（逐条，含工具、命令、参数、原理）/ 可复现步骤 / 注意事项与坑 / 转录全文附件。
- Cookie 政策（2026-12-13 用户定版，取代此前保持登录）：抖音已切免 cookie 路线，存量 cookie 已删除，不再保存登录态；免 cookie 路线真坏了才找用户商量。
