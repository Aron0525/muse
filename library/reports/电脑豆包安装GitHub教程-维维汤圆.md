# 电脑豆包安装 GitHub Visio 绘图 Skill 教程 — 维维汤圆

## 视频信息
- 作者：维维汤圆（抖音）
- 链接：https://v.douyin.com/LUxM7pc2zzA/ （aweme_id 7720577804505568851）
- 时长：约 15 秒（元数据 14977ms，下载文件实测 14.98s，一致）
- 文案：教程 电脑豆包-豆包工作指令：帮我安装 github 上 pengjunchi0/codex-visio-paper-figure-skill，装好之后，直接调用就可以绘图啦，科研绘图、论文绘图、图片转 Visio 可编辑都可以。#visio #科研绘图 #ppt #自从我开始用豆包工作 #豆包工作
- 来源说明：免 cookie 下载 + 本地 faster-whisper ASR。视频无口播（只有背景音乐，ASR 仅识别出歌词片段），内容信息来自文案 + 逐帧画面核查 + 公开资料核实该 GitHub 仓库。

## 一句话总结
这是一条 15 秒成果展示短片：让电脑端豆包按指令安装 GitHub 上的 codex-visio-paper-figure-skill，之后直接调用即可把图片/论文图重建成 Visio 可编辑图形；画面展示的是一张已在 Visio 中打开、可编辑的神经网络架构图。

## 完整内容梳理（按画面顺序）
1. 开头画面：曲面屏上打开 Microsoft Visio Professional，图题《多尺度卷积与窗口注意力融合网络》（River segmentation with multi-scale convolution and window attention），a 区「网络整体架构」：遥感输入 256²×3 → 3×3 Conv，旁有混合编码（Hybrid block）、跳跃门控（Skip gate）等模块，形状带选中框，说明是原生可编辑形状而非整图贴图。
2. 中段：放大到混合编码模块内部结构：X → LayerNorm，分两路 DWConv 3×3→GELU 与 Window MSA→Projection，拼接（Concat）后 1×1 Conv；右侧 Encoder 含 1×1 Conv、ReLU 等。连接线、箭头均为 Visio 连接符。
3. 结尾：拉远展示整张多面板论文图：整体架构（D1–D4 Attention Gate 逐级）、混合编码、窗口多头注意力（Q/K/V、Softmax）、多尺度特征图（热力图样式）等分区齐全，版式接近可直接投稿的论文配图。
全程无安装步骤演示、无豆包界面、无口播讲解；「教程」信息只在文案里的一条指令。

## 全部知识点清单
1. **核心指令**：在电脑端豆包（工作模式）里发一句话：「帮我安装 github 上 pengjunchi0/codex-visio-paper-figure-skill」，由 Agent 自行完成安装，之后「直接调用就可以绘图」。
2. **目标仓库真实存在**（已核实）：pengjunchi0/codex-visio-paper-figure-skill，MIT 协议，约 1.3k–1.4k stars（各索引站数据略有出入），当前版本 v1.1.1，skill 名 visio-image-rebuilder。
3. **Skill 功能**：把参考图片/截图/AI 生成图/已有 .vsdx 重建为 Microsoft Visio 原生可编辑形状、文本框、连接符与分组（不是整图当背景），并可从同一源文件导出 .vsdx、PNG、SVG、PDF、PPTX。
4. **三大脚本**：visio_rebuild_scaffold.ps1（重建脚手架、面板标定）、visio_page_tools.ps1（备份/导出/检查 .vsdx 包结构）、visio_export_formats.ps1（多格式导出）。
5. **硬性环境**：Windows + Microsoft Visio（走 Visio COM 自动化）+ PowerShell；导出 PPTX 还需 PowerPoint。非 Windows / 用 drawio 的人需自行改造接口。
6. **官方安装方式**（仓库 README，非视频演示）：git clone https://github.com/pengjunchi0/codex-visio-paper-figure-skill.git 到 "$env:USERPROFILE\.codex\skills\codex-visio-paper-figure-skill"，克隆到 Codex skills 目录后新开会话即可被发现；也有 npx skills add 等第三方安装路径。
7. **适用场景**：科研绘图、论文架构图/流程图、多面板图、图片转 Visio 可编辑；更适合结构图，数据图（折线/柱状等）不是其强项。
8. **画面例图结构**（展示成果，非教学内容）：遥感河流分割网络，含混合编码、跳跃门控、窗口多头注意力、多尺度特征图，证明复杂多面板图也能拆成可编辑元素。

## 可复现步骤（按文案+仓库说明整理，视频未演示）
1. 电脑装好豆包工作模式（或 Codex 等支持 skills 的 Agent）、Git、Microsoft Visio（Windows）。
2. 对 Agent 发指令：帮我安装 github 上 pengjunchi0/codex-visio-paper-figure-skill。
3. 若 Agent 不自动装，手动在 PowerShell 执行 git clone 到 skills 目录，重启 Agent 会话。
4. 给参考图并调用该 skill，要求重建为 Visio 可编辑图，检查形状/文本/连接线是否可编辑，再导出所需格式。

## 注意事项与坑
- **标题党成分**：叫「教程」但视频只有 15 秒成果展示，没有任何安装/调用步骤，照视频学不会操作，只能照文案指令+仓库 README。
- **「直接调用就可以」未验证**：豆包是否能顺利装上这个为 Codex 设计的 skill、装完调用效果如何，视频未展示过程；仓库官方路径是 Codex skills 目录，豆包的兼容性属作者自述，未核实。
- **环境门槛**：必须 Windows + 正版 Visio，Mac/Linux/无 Visio 者用不了完整功能；这点文案没提。
- **第三方脚本安全**：skill 含 PowerShell 脚本并通过 COM 操控 Visio，安装前应审代码；索引站明确提示 OpenAI 未审查该仓库。
- **效果预期**：复杂图重建质量取决于参考图清晰度与多轮校正（面板标定、防重叠校验），不是一键完美；画面例图是否由该 skill 一次生成、经多少人工修正，未说明。
- ASR 无有效口播内容；仓库 stars 数各来源不一致（1,269–1.4k），以 GitHub 实时数为准。

## 转录附件
同目录 transcript 文件仅含背景音乐歌词片段，无口播。
