# Anthropic「2小时课程」详细报告 — 锦鲤同学转发

## 视频信息
- 来源帖：锦鲤同学 @loi_jinli，2026-12-22，https://x.com/loi_jinli/status/2135220030405059035
- 原帖：Scarlett @AItechscarlett，2026-07-26，https://x.com/AItechscarlett/status/2081378398832869661 （英文原版话术：朋友靠写 prompt 年入 120 万美元；锦鲤版改成「卖 agent 赚了100万」）
- 视频：1小时55分35秒（6934.7秒），852×480，已完整下载核对时长
- **来源说明（重要）**：本地 ASR 因内存吃紧卡死已停止；本报告基于下载视频抽帧核对 + 四段演讲各自的公开逐字稿/详细记录交叉验证写成，不是本地 ASR 全文。逐字稿来源见文末。

## 一句话总结
这不是一门「2小时 Anthropic 课程」，而是把四场不同年份的 Code w/ Claude 演讲拼在一起：提示词调试、Labs 产品方法、Prompting 101、Agent 提示词；内容本身是真干货，但「赚100万/120万美元」与课程无任何因果证据，纯引流话术。

## 拼接结构（抽帧实测）
1. **0–约34分**《The Prompting Playbook》Margot van Laar，Anthropic Applied AI，Code w/ Claude London 2026
2. **约34–61分**《Designing with Claude: From prompt to production》Dan Carey，Anthropic Labs PM，讲 Claude Design 10周上线
3. **约61–85分**《Prompting 101》Hannah Moran & Christian Ryan，Code w/ Claude 2025（Claude 4 发布期）
4. **约85–115分**《Prompting for Agents》Hannah Moran & Jeremy，紧接上一场

## 完整内容梳理

### 第一段 Prompting Playbook（Margot）
- 两种真实场景：维护线上老 prompt（多人改、无主人、模型迁移后失效）与从零建 agent。多数提示词工作是调试，不是新写。
- 先建 eval 再改 prompt：无评估无法判断改动是进步还是退步。迁移失效分行为变化（可提示修复）与能力缺口（提示救不了）。
- Eval 三类用例：control（必过）、edge（历史失败）、capability boundary（该转人工/拒绝）。
- 案例：虚构电信 Meridian Mobile 客服，5 个用例（基础套餐查询、按比例计费、预付费政策、账单错误转人工、老套餐热点流量）。
- 通用卫生：删「你是真人」假身份、删网页爬取垃圾（hero image/cookie 横幅）、用 XML 标签分 role/guidelines/policy/tone。仅结构清理就让预付费场景从挂到过。
- 输出契约：prompt 里定 XML 输出格式 + harness 里加 stop sequence 截断闭合标签；复杂 schema 用 structured outputs。修复不全在 prompt，harness 同等重要。
- 失败模式1 信息扣留：老模型时代的防御补丁「别给错套餐细节，指去 URL」，新模型更听话反而扣住已有数据（5GB 热点）。修法：平衡指令，账户数据为准。防御补丁要版本管理并注明原因。
- 失败模式2 计算：写「CRITICAL 必须算对」没用，指令不增加能力。给 calculate_proration 工具，prompt 指示调用、API 注册 schema、harness 实现数学，全过。
- 失败模式3 转人工权衡：只写转人工成本 $8，模型过度避免转人工。把不转的代价（退款+信任）也写上，模型才能权衡。
- 第二场景排班 agent：8 员工、硬约束，eval 用 Python 函数数违规（硬规则不用 LLM judge）。
- 五种方案实测：Sonnet 4.6 简单 prompt 全挂；Opus 4.7 违规大降仍挂；Opus 4.7+adaptive thinking 全过但 3 倍 token/延迟（约100秒）；Sonnet+更好 prompt 过2/5，失败是输出 token 耗尽；**generate→evaluate→repair 三段循环全过且 token/延迟更低**，evaluator 还可运行时加软约束（「Harry 不想和 Sally 同班」）不用改代码。
- 从零建 prompt 四步：极简起步（role/数据/任务与完成定义/输出形态）→ 跑 eval 看失败模式并泛化 → 只为失败加结构（字段/工具/判据，而非 NEVER/CRITICAL 喊话，避免长禁令清单）→ 需要结构化处理时拆多段调用而非一个 prompt 编号步骤。

### 第二段 Designing with Claude（Dan Carey）
- Claude Design：与 Claude 协作做设计/原型/幻灯片，3 人团队约 10 周从想法到上线，50–100 次迭代循环。
- Labs 是「bet factory」：约一打小团队探索模型前沿，下注、实验、加倍赢家、折叠输家；Claude Code、MCP、Skills、Claude Design、Chrome 扩展都出自 Labs。
- 节奏：每天和用户+研究员聊（「请向我抱怨」「最近什么让你惊讶」）、每天/隔天上线、不预测未来，ship→watch→learn。
- 动因：Claude Code 让工程师太快，瓶颈从「做功能」移到「决定做什么」，PM/设计师需要自己的加速器。
- 起源：设计师 Nate 周末原型（Agent SDK+薄 IDE 壳+已有 skill），Slack 分享即路线图。
- 不写 PRD/vision doc/OKR：文档不精确，两人看同一文档想出两个产品；原型具体可摸。原型周期压到几分钟：和队友聊问题→录音转录→喂 Claude Design 要几个方案。
- Pitch-off 验证：第一次用 Claude Design 做 pitch-off，后半场 100% 提案都是现场用它做的原型/幻灯片，证明值得加倍。
- 团队 1→3→5：1 人找 magic（多数 bet 死在这步，几小时到几天）→3 人探索→5 人上线；人人做一切（工程师聊用户、PM 写代码、设计师做数据），角色边界溶解，协调成本最低。

### 第三段 Prompting 101（Hannah & Christian）
- 案例：瑞典车险理赔表+手绘事故草图，判断责任方。V1 裸 prompt 把车祸认成滑雪事故。
- 五要素结构：任务描述、动态内容、详细指令、示例、结尾重申关键点；XML 标签做分隔符最强。
- V2 加任务/语气上下文（车险系统、输入是什么、不确定别下结论）→ 认对车祸但结论含糊。
- V3 静态背景进 system prompt（表格17行勾选、A/B 两车两列含义）→ 还利于 prompt caching。
- V4 分步指令且顺序重要：先逐项读表勾选，再结合看草图，最后判责。
- V5 输出格式：最终结论包 `<final_verdict>` 标签便于解析。
- Extended thinking vs prompt engineering：thinking 是给更多思考时间的好起点、看思考轨迹反推改 system prompt；缺点是重复造轮子费 token、temperature=1 可复现性差。提示词是经验科学：写初版→用例测试→迭代。

### 第四段 Prompting for Agents（Hannah & Jeremy）
- Agent 定义：模型在循环中使用工具；三件套环境/工具/system prompt，越简单越好。
- 该不该建 agent 四问：任务够复杂吗（能写清步骤就用 workflow）、够有价值吗（<$0.1 用 workflow，>$1 才考虑 agent）、每部分都可做吗（工具/信息给不到就缩小范围）、错误成本/发现难度（高→只读或人机协同，低→放手 agent）。
- 好用例：编码（设计文档→PR 路径不确定、高价值、测试兜底）、搜索（引用可纠错）、computer use（可重试）、数据分析（终点明确过程未知）。
- Think like your agent：模拟自己只看到工具描述和返回，会不会困惑；人看不懂 agent 也看不懂。
- 给合理启发式：提示词是概念工程（不可逆性、积极程度要定义清边界）；研究 agent 找到答案要停、简单问题 <5 次工具调用复杂 10–15 次——像带新实习生一样明说。
- 工具选择要教：Sonnet/Opus 4 能扛约100个工具，但哪个任务用哪个工具、公司语境默认搜 Slack 等必须明说；工具名简单准确、描述像给同事的函数、相似工具合并别给六个搜索。
- 引导思考：首个 thinking block 先规划（复杂度/工具预算/信源/成功标准）；interleaved thinking 在工具调用间反思结果质量、要不要验证/加免责，别默认搜索结果为真。
- 副作用：指令「一直搜到最高质量信源」会让 agent 搜到上下文耗尽；要给停止条件，改动常需回滚。
- 上下文管理：Claude 4 200k；compaction 约190k 触发摘要续跑；写外部文件当记忆；子 agent 分工压缩结果给主 agent（Research 系统即如此）。
- Let Claude be Claude：先裸 prompt+裸工具试，看它在哪错再改，别预设它不行。
- 演示：Rivian R1S 能装多少香蕉，约1000 token 研究 prompt，并行搜索+交错思考，估约48000（讲者自认正确约30000，粗估）。
- Agent eval：比分类难（长程、路径不可预测）；效应大则样本可小，先小 eval 甚至手动，别等几百用例全自动；用真实任务别用竞赛题；LLM judge+rubric 处理多样输出；人工看 transcript 不可替代。
- Eval 三例：答案准确性（LLM judge 比字符串匹配 47 鲁棒）、工具使用准确性（程序查 transcript 里工具调用次数/选择）、τ-bench 类最终状态检查（数据库/文件是否真改对）。

## 全部知识点清单（40条）
1. Eval 先行，无评估不改 prompt
2. Eval 三类：control/edge/boundary
3. 行为变化 vs 能力缺口
4. XML 结构分离 role/policy/tone/data
5. 删假身份与爬取垃圾
6. 输出契约+stop sequence
7. Structured outputs 管复杂 schema
8. 防御补丁会反噬，注明原因版本管理
9. 指令不增加能力，计算给工具
10. 权衡写双面成本
11. 硬约束 eval 用代码数违规
12. Prompt/模型/harness 三轴同调
13. Adaptive thinking 全过但3倍成本
14. Generate-evaluate-repair 循环胜单 prompt
15. Evaluator 运行时软约束
16. 极简起步、只为失败加结构
17. Bet factory：多小注、加倍赢家、折叠输家
18. 每天聊用户、每天上线、不预测未来
19. 瓶颈从建造移到决策
20. 原型代 PRD，聊→转录→生成方案
21. Pitch-off 现场原型验证
22. 团队1→3→5，人人做一切
23. Prompt 五要素结构
24. 静态背景进 system prompt 利 caching
25. 分步指令顺序即推理顺序
26. 输出标签便于解析
27. Extended thinking 优缺点与 temperature=1
28. Agent=模型+工具循环
29. 建 agent 四问清单
30. Think like your agent
31. 启发式要明说：停止条件/工具预算
32. 工具选择原则要教、相似工具合并
33. 首 thinking 规划+交错思考反思
34. 指令副作用与回滚
35. Compaction/外部文件/子 agent 管上下文
36. 先裸试再优化
37. 小 eval 起步、真实任务
38. LLM judge+rubric
39. 工具使用准确性程序化检查
40. 最终状态 eval（τ-bench）

## 可复现步骤
- 调试老 prompt：建三类 eval→结构卫生→逐个失败模式定位根因（补丁/能力/单面权衡）→分别用平衡指令/工具/双面成本修→每步跑 eval。
- 建 agent：四问过关→极简 prompt+工具裸试→小 eval→失败加结构→复杂任务拆 generate/evaluate/repair。
- 产品探索：1人周末原型→Slack/用户验证→3人迭代每日上线→赢家扩到5人，输家折叠。

## 注意事项与夸大标注
- **「朋友卖 agent 赚100万/年入120万美元」无任何证据**，英文原帖与中文版数字还不一致（120万美元 vs 100万），是引流模板话术，与视频内容无关。
- **不是一门课程**：四场演讲拼接，跨 2025–2026 两届 Code w/ Claude，主题从提示词到产品管理都有，学完不会「改变与 AI 交流方式」到赚钱。
- 「只用了 Claude 1% 能力/95% 人用错」无测量依据。
- 演示数字（排班全过、香蕉48000、10周3人）是讲者自述的受控演示/内部案例，未独立验证；香蕉数讲者自己都说粗估。
- 模型版本已过时：第三四段是 Claude 4 时代（200k 上下文、temperature=1 等），第一段已是 Sonnet 4.6/Opus 4.7，参数细节以现行官方文档为准。
- 内容本身质量高：eval 先行、工具代指令、双面权衡、generate-evaluate-repair、四问清单都可直接用。

## 转录与来源
- 本地 ASR 尝试后因内存卡死停止（asr.log 仅开头），无完整本地转录，特此说明。
- 公开逐字稿交叉核对：Prompting Playbook 详细记录（the-agent-daily.org）、Designing with Claude 逐字稿（ulisten.ai）、Prompting 101 记录（github zasmail/cca-prep）、Prompting for Agents 逐字稿（lawwu.github.io）。
- 抽帧 frame_*.jpg 与 contact*.jpg 在本目录，可核对拼接边界。
- 状态：本地待同步公开库，未上线。
