# SpaceX 工程师「20 个 Agent 团队」AI 课 — 详细报告

## 视频信息

- **来源推荐帖**：@huxlab，https://x.com/huxlab/status/2132497692970598434
- **视频时长**：约 56 分钟（3369 秒，本地文件实测）
- **语言**：英文对谈 / 内部分享式课程，带屏幕共享与观众提问（主持人 Colin，ASR 拼写可能有误）
- **主讲人**：Lauren（ASR 作 “Lauren”；她自述与 YC CEO Gary Tan 同姓、无亲属关系，故姓氏应为 Tan，但逐字稿未直接拼出全名，**待核**）。自述：曾在 Meta 工作，约 5 个月前加入 Cursor；原定加入 cloud agents 团队，因 React 经验被调去支援 Cursor 的 agents window（内部代号 Glass）。
- **逐字稿**：`transcript-full.txt`，本地 ASR 转写。前约 25 分钟带时间戳，后半段为无时间戳分段文本；结尾在谈 GrokBot 编排体验处戛然而止，疑似原视频/转写未收尾。
- **ASR 误差提示**：专有名词均可能有误——GrokBot（逐字稿中 Grokbot/GrokBot/rock bot 混杂）、pstack（Pstack/PSAC）、Glass（control glass skill）、Benny（自动复现 bug 的 agent 名）、BugBot、Dune、Pretext（虚拟化库名）、Grok 4.6/4.5、Fable（疑似某模型名，ASR 作 “fable size”）、“potato mode”。引用时请以官方拼写为准。

> ⚠️ **标题与内容的重要出入（先说清）**：推荐帖/任务标题中的「SpaceX 工程师」「20 个 Agent 团队」「Chief of Staff + PM + 20 workers」「contract（契约）」「99% 的人只用了 1% 实力」等说法，**在逐字稿中均未出现**，无法从本视频核实：
> - 主讲人自述身份是 **Cursor 工程师（前 Meta）**，只在结尾提到 “Cursor and SpaceX AI” 共同优化模型性价比；她并未自称 SpaceX 工程师。
> - “20” 在视频里指的是**一夜之间自动合并的约 20 个 PR**，不是 20 个 worker agent；全程没有 Chief of Staff / PM / worker 的组织架构图。
> - “99%” 在视频里指的是**她观察到 99% 的情况下 agent 写的代码注释是无用历史叙述**，不是「99% 的人只用 1% 实力」。
> - “graph” 只出现于 flame graph（火焰图）与 dependency graph（依赖图检查）；“loop” 指人在环中（in the loop）、verification loop 与 Cursor 的 `/loop` 命令；没有讲 loop/graph 编排理论，也没有 contract 一词。
> - 与标题最接近的真实内容是：**coordinator agent + 多个 sub-agent 做 eval、云端 agent（Benny）自动复现 bug、PM/设计师/GTM 被赋能给 GrokBot 提 PR**。下文按视频真实内容梳理，营销话术单独在文末标注。

## 一句话总结

这不是一堂「组建 20 个 Agent 团队」的组织课，而是一位 Cursor 工程师用 5 个月把自己从「盯着每个 agent 输出」爬升到「agent 自动合并 PR、自己只在 main 上事后 review」的**信任曲线**复盘：核心方法只有三件——给 agent **verification（能自己运行并验证产品）**、把失败模式沉淀成 **skills 并用 eval 测 skills**、把代码库改造成 **agent-friendly 的硬约束架构（Dune + CI）**，让最笨的 agent 走最短路径时也走在正确路径上。

## 完整内容梳理（按时间 / 主题）

### 0. 开场白（约 0:00–1:25，另一位发言者，疑似剪辑拼接）

- AI 最好的用法是**结对编程伙伴**，不是替代写代码，更不是外包思考。
- 警惕「AI 焦虑表演」：为了显得跟上 AI 而到处塞 AI、逼自己一周 ship 100 个 PR、自己却 barely understand、vibe code 到百万 ARR。
- 亲身体验：用 AI 省了写代码的时间，却花了**更多时间 review 和纠正** AI 的产出。
- 试过流行做法：先让 AI 写 spec、review spec、再执行（此处被切断，转入正片）。

### 1. 核心问题：如何信任 Agent——信任曲线（约 1:25–6:00）

- 主题句：用 agent 写代码最大的问题是 **how do you trust it（如何信任它）**。老工程师有大量工程品味与教训，看到 agent 瞎猜、幻觉、第一百次自信宣称「找到 smoking gun」却不是真问题，信任就崩了；没有信任，就用不出 agent 的上限。
- **管理类比**：不信任下属的工程经理只能 micromanage（微观管理）——盯着每个人的肩膀看、怕他们把 bug 发到生产。对 agent 同理。
- 她画了一张「不科学」的**信任曲线图**，描述自己一年的旅程：
  - 起点（约一年前）：深度 in the loop，盯着一两个 agent 的每一条输出、坐在那儿 prompt，**无法并行**——连一个 agent 的输出都不信任，更不可能 spawn 一百个。
  - 过去 5 个月：逐步爬升信任曲线。
  - 现在：agent **自动合并 PR（auto-merging PRs）**。她自嘲这听起来像 slop artist（产出垃圾的人），但强调不是；今天早上醒来已有约 **20 个 PR 落地**，她在 main 上事后 review，质量过关。
- 贡献量曲线与信任曲线「反向对应」：加入 Cursor 第一个月学代码库、产出低；信任上来后产能陡增——**上个月 ship 了 1000 个 PR，本月到 12 号已近 800 个**。她主动承认听众会质疑质量，称设得好可以达到类似水平，今天就讲怎么设。

### 2. 第一技能：Verification（验证）——闭环的关键（约 6:00–14:00）

- **最重要的技能是 verification**：agent 能真正运行代码——跑 CPU trace、heap snapshot、开 iOS 模拟器——以用户接触产品的方式亲自运行、测试、验证。这才叫**闭环（closes the loop）**。
- Verification 不保证代码写得「好」，但保证代码写得**对（correct）**，这是信任的一大步。
- **反面案例（她入职第一周）**：Cursor agents window 一周后要发布，她被拉去救火性能问题。自己开 Chrome DevTools 看 flame graph，看不懂（代码库全新）；agent 也看不懂——她截图、下载 trace 发给 agent，agent 自信指认元凶，修完发现不是。过程极慢。
- **没有 verification skill 时，你就是 verifier，你就是瓶颈**：agent 写完代码 → 你开本地 dev build → 发现不对 → 复制截图/console 报错贴回去 → agent 慢慢理解再修。人在环中当瓶颈，**无法并行**。
- 于是她做了最早的 skill 之一 **control-glass**（Glass 是 agents window 内部代号）：教 agent 用 Chrome DevTools Protocol（CDP）控制 Electron/Web 应用；同理 iOS 可用 Apple 工具跑模拟器、取 trace、程序化控制。代码本身不难，「你的 agent 很容易能帮你做一个」。
- **Feature Map（功能地图）——本节最关键的发明**：
  - 光能运行还不够：agent 不知道 agents window 是什么。有人报「左侧栏卡」「右侧 PR tab 坏了」，agent 只能 flailing（乱扑腾）——花大量时间查代码找功能在哪、UI 怎么到达，基本没用。
  - Feature map 教 agent **如何到达每一个功能**：从用户视角描述功能与子功能、到达路径、键盘快捷键、乃至 CDP 选取元素用的 DOM 属性/选择器。
  - 价值在**模糊报告的映射**：Cursor 内部 Slack 反馈渠道常收到极低质量报告——一张截图加「？？？这是什么」。没有 feature map，agent 一脸懵；有了它，agent 能定位到具体功能并导航过去复现。
- pstack 插件里有 **create-verification-skill**：自动探索代码库、生成初始 feature map；另有 **maintain-verification-skill** 保持其更新。

### 3. pstack：从观察失败模式长出来的 Skills 集（约 14:00–17:30）

- **命名梗**：pstack 的 P 是 potato（potato stack），戏仿 YC CEO Gary Tan 的插件 gstack（Gary-stack）；两人同姓无亲属，她把自己的工程实践做成对应版本。搜 “pstack cursor” 可找到（**未在本报告中核实其公开地址与内容**）。
- **她从未打算做 pstack**：它始于一堆 skills——先是 control-glass，后是名为 **how** 的 skill，全部源于**观察 agent 的失败模式**：
  - 早期她深度 in the loop、极端 nitpick agent；报 bug 问「为什么坏了」，agent 总自信断言「一定是这个」；她查 tool calls 发现 agent **根本没读她认为相关的代码**——纯幻觉，信任崩塌。
  - 很容易陷入不信任与无力感；**管理类比**再次救场：想象团队里有个代码很强但零业务上下文、入职五秒的新工程师——你怎么教他？靠 **skill**：本质是 Markdown，编码信息与指令。
  - 引用 Twitter 上的说法：skill 能把 agent「拉到不同的 latent space」——LLM 是下一个 token 预测，给它高质量的起始 token，它就能在「更聪明」的模式空间里 pattern match。
- **增量式构建法**：每观察到一种失败模式，就做成一个 skill——「别幻觉、先去查代码、多用 sub-agent、别猜」。pstack 就是这样一块块攒出来的。

### 4. 如何维护 Skills、如何信任 Verification：Evals（约 17:30–24:00）

观众问两件事：产品天天变，skills 怎么维护？verification 怎么知道够好、可以信任输出？

- **Eval = agent 的单元测试**。不需要特殊框架，自己就能做，严谨程度自定。pstack 在 “potato mode” 下有 **eval playbook**，做得相当严谨。
- 她的 eval 做法：
  1. 主 **coordinator agent** 先为「希望 skill 做到的事」制定 **rubric（评分标准）**；
  2. spawn 大量 sub-agent，在各自独立目录里执行；
  3. 目录名**故意起得不让 sub-agent 看出自己在被评估**——agent 能察觉被测，察觉后行为会变（这是很实在的细节）；
  4. 借 Cursor 支持多模型，可**跨模型矩阵 eval 同一个 skill**，看它在你实际用的模型上表现如何。
- 每次改 skill，她都跑 eval playbook 确认效果符合预期。
- **维护 skills 很难，需要 taste（品味）与观察**：要做「backseat driver（后座司机）」——像结对编程时看同事写代码、不断发问「为什么不这样做」。初期不要被动旁观，要坐在驾驶座：打开所有 tool calls、读代码、读 agent 行为与 thinking blocks，看它们**在哪里犯蠢**，再针对性地做 skill。
- **信任 verification 的方法同理**：她用同样流程「验证 verification skill 本身」。
  - Eval 能产出分数，可 **hill climb（爬山优化）**：用 Cursor 的 `/loop` 命令让它反复跑 eval，直到全部 10/10。
  - 可引入**不同模型的 judge agent**交叉核对，防止评分模型偏袒。
  - control skill 就是这样「很 hands-off」地迭代出来的；开头并不顺滑，需要大量迭代。
- **主厨类比**：工程师现在像餐厅 head chef——不再亲自做每道菜，而是有 line cooks、sous chef、各站点；你的工作是**设计厨房（环境）**、分派任务。

### 5. 从本地到云端：Benny 与自动化（约 24:00–29:00）

观众问实操：eval/skill 自我改进是在 worktree 隔离里跑、还是云端？想搭 verification 系统从哪开始？

- **从本地开始**：能亲眼观察 agent 如何启动应用、如何调用交互 API。先在本地建立信任。
- 她个人已基本 **all in cloud agents**：花时间设好环境后，control/verification skills 的收益不只惠及个人，而是**惠及整个团队乃至公司**，因为可以做自动化。
- **Benny**：Cursor 内部一个自动处理 bug 报告的 agent——在云端打开自己的桌面、运行 Cursor，用同一套 control skills 交互应用、尝试复现用户报告。
  - 例子：Benny 复现了 bug，但确认它**在 main 上已经修好了**，只需再发一个 build。这一条信息省了她亲自坐下和 agent 排查一小时。
  - 全团队、全公司都受益。
- **警告**：不要跳级。若还在信任曲线低处就 spawn 一百/一千个云端 agent，只会烧 token、极其昂贵。先信任，再规模化。
- 主持人小结（她确认）：本地 verification → 信任后上云、让 agent 自行拾取信号（如 bug 报告）产出 PR → 最后一步 auto-merge、在 main 上 review。她补充：**没有捷径**，这关乎个人对 agent 的信任标准；pstack 能加速，但「不要盲目信任我」——可以 fork pstack、改成自己的；每个人的工程标准不同，把标准编码进 skills 并验证 agent 真的照做，才能爬曲线、搞自动化。

### 6. 重构与重写：为 Agent 而建的代码库（约 29:00–36:00）

- **争议话题：该不该重写应用？** 工程师（尤其新入职）看到代码库就想重写，行业惯例是劝阻；她要为「考虑重写」辩护一案。
- **Brownfield（存量应用）其实处境不错**，尤其已经设得好的：
  - 观察：**大厂的问题成了所有人的问题**。她在 Meta 时巨型 monorepo、数万工程师，代码质量其实不怎么样——「AI slop 之前，我们有 human slop」。
  - 大厂基建是为「团队里能力最弱的工程师」设计的：框架、约定、护栏、限制凭证，防实习生删生产库。**有这套基建，agent 已经能干得不错**，护栏现成，还可再加。
- **Greenfield（全新应用）风险最大、机会也最大**：
  - 例：**GrokBot**（视频录制前一天刚发布的新应用：创建各有身份的 agent 并编排它们）就是快速 vibe code 出来的原型，人类根本没读代码。
  - 她发过推讲 **organic architecture（有机架构）**：完全 vibe code 的应用**没有任何护栏**，agent 用最方便的方法解题，久而久之代码库失控——你不懂它，agent 造的是为捷径优化的东西，你会吃苦头。
  - 结论：代码库一开始就要有**很强的约束（strong strings，ASR 疑为 strong constraints）**。
- 她为此把 GrokBot 全部重构到新架构，**花了 600 多个 PR**（她前一天刚算过），大量 token。如今她**基本不再看代码**——强调这不是为了卖 token，而是花了很大代价才到这一步。收益：所有贡献者受益；**设计师、PM、甚至 GTM 的人都能给 GrokBot 加功能**，她不用半夜担心有人合并了性能回归——CI 里有一堆约束，「在 GrokBot 写代码其实很烦，但 agent 吸收了全部烦恼」。

### 7. PR 规模与 CI：Dune 架构的硬约束（约 36:00–47:00）

- **PR 规模**：无硬上限；从 50 行、几百行到上千行都有（删除文件类自然大）。她鼓励 agent 把工作拆成多个 PR：git history 是丰富的上下文来源；每个 PR 原子化描述一小块改动，便于 revert 与定位 bug——而不是 40,000 行的大 PR 里不知道混进了什么。
- 顺带一提：GrokBot 与 Cursor 的虚拟化由一个叫 **Pretext** 的新库驱动（ASR 拼写待核）。
- **Dune**：为 GrokBot 建的架构的「cheeky code name」，心智模型是**「Electron 应用的 Next.js」**，专为 agent 写代码而设计、为 agent 驱动的应用定制。不是计划开源的框架，而是**一组想法与原则的集合**；她建议观众截图幻灯片、让自己的 agent 照着建一个。
- **CI「很烦」，什么都查**，举例：
  - **禁用 React `useEffect`**（React 最大 footgun 之一）：CI 直接 fail 并骂你。
  - **禁用代码注释**（引发挑眉的一条）：她观察到 99% 情况下 agent 写的注释是与代码无关的历史叙述，甚至把她在某个 PR 里的一句批评（「Lauren 说永远不要这样做」）写成注释——那不是她定的全局规则，只是那个 PR 写得烂；agent 理解不了这种语境、过度假设。干脆全禁：「agent 不擅长的一切，我们都禁」。
  - **进程隔离（Electron）**：renderer 线程渲染 UI，main 线程跑不该阻塞渲染的代码；agents window 这方面做得很差，重计算/IO 代码常被误拉进 renderer，60fps 意味着每帧只有 16ms 预算，长任务直接掉帧卡顿。Dune 把这类 Electron 经验编码成硬失败：目录分 `electron-main` / `electron-renderer`，CI 检查 **dependency graph（依赖图）**，禁止跨目录误 import。
  - 另有 **BugBot**（Cursor 的 CI 代码审查工具）与 AGENTS.md 中的规则。
- **多层防线（本节核心框架）**，从强到弱：
  1. **代码库架构本身（最强）**：极严格的约定式开发。Agent 最爱复制现有模式，所以让模式本身正确。例：Dune 的名词概念——**feature、entry point、transcript card**（聊天里的卡片）都有约定式建法；一个 feature 全部代码在一个目录里共置（co-located），agent 不用满代码库 grep，打开 onboarding feature 目录，80% 工作都封装在里面。「为最笨的 agent 设计：不用思考。」
  2. **核心原则：最短路径即最佳路径（the shortest path is the best path）**。Agent 爱抄近道、找最快解法——那就让最快解法同时是最佳解法。
  3. **静态分析层**：CI 检查、针对已观察到的坏模式的 lint、compiler diagnostics。这些让 CI 变红，是**硬约束**，agent 写不出烂代码（至少写不出那几类）。
  4. **软层**：BugBot 规则、skills、AGENTS.md、style guide。Agent 可能忘记、不总一致执行。可以用，但**不能只靠它们**——「如果只有 rules + BugBot + skills + style guide，代码库迟早变成一堆垃圾」。
- **技术栈选择即约束选择**：Rust 重新流行 partly 因为编译器极严（borrow checker）；只要禁止 agent 写 `unsafe`，代码能编译就大概率能跑、质量不错。这种信任让你不用亲自检查，靠代码与静态分析。
- **最差位置：在 code review 里靠人肉执行约束**。每次你在 PR 里留言「不要这样做」，都应视为 code smell / 反模式，转而问：**怎么把它变成 lint 规则？变成 CI failure？或者从范畴上彻底消灭这个问题？**

### 8. Q&A：Token 成本与 ROI（约 47:00–53:00）

- 问：这套打法对 token 预算正常的人现实吗？
- 她坦承：**她在 AI lab 工作，token 无限**，不能说人人都该照做；但认为不破产也能做到。对工程负责人/创业者，这是 **ROI 问题**：
  - 前期确实烧钱：重构代码库、加约束都要大量 token。
  - 但若未来是 agent 写全部代码，你想保持精简、不想长成 Meta 那样的万人工程组织（规划开销大、也不好玩），agent 的价值是**做以前做不到的事**，不是每个小事都烧 token。
  - 她以前做不到的事：一个人把这种强度的约束强加到代码库上——前 agent 时代要花数年建框架、重构、测试、验证；而她的薪水很高。权衡是：雇人做，还是花 token 把代码库设到**连最 naive/最笨的 agent 都能干好**？
  - 到那一步后，连非旗舰级（ASR 作 “fable size”，待核）模型写代码都出色；且赋能 PM、设计师、不熟 GrokBot 的工程师以可持续方式贡献。
- 顺带发布消息（**营销/未核实，见文末**）：当天宣布 **Grok 4.6**，称很聪明、benchmark 好、每 token 成本与 4.5 相同（她自己加了「希望没说错」）；Cursor 与 SpaceX AI 优化的是**成本 vs 智能的 Pareto 前沿**——不做最大的模型（推理太贵），找甜点：够聪明、推理不贵。
- 结论：自己算一笔账，ROI 大概率为正；想象一支像她这样每天 ship 大量改进与修复的「工程师大军」。

### 9. Q&A：产品团队如何跟上——GrokBot 的定位（约 53:00–56:00，结尾截断）

- 问：工程师 ship 这么快，产品等职能怎么跟上？他们也在用 AI 吗？
- 答：GrokBot 在这方面「异常强大」。此前 Cursor 只有 agents window、CLI、IDE，都是**为开发者设计的 power-user 工具**；能在里面做知识工作，但 UI 不是为此优化的，GTM/产品的人用起来不愉悦。
- GrokBot 是**「非技术人群的 Cursor 时刻」**：界面像 iMessage，熟悉、舒服、有趣；可以给 agent 起好玩的名字；以很自然的方式做编排。（逐字稿在此结束。）

## 全部知识点逐条（详细版）

### A. 信任与工作方式

1. **信任是并行化的前置条件**：不信任一个 agent 的输出，就不可能 spawn 一百个。并行度上限由信任决定，不由工具决定。
2. **管理类比**：对 agent 的微观管理 = 对下属的微观管理；解法相同——不是盯得更紧，而是把标准、上下文、护栏给到位。
3. **主厨类比**：工程师从亲自下厨转为设计厨房（环境）、分工、定标准。
4. **信任曲线没有捷径**：每个人的工程标准不同，爬升靠 taste 与 judgment；现成插件（pstack）只能加速，不能替代你自己的标准。不要盲目信任作者，可 fork 改造。
5. **不要跳级**：信任未建立就大规模上云端 agent = 烧 token。顺序：本地可观察 → 建立信任 → 云端自动化 → auto-merge + main 上事后 review。
6. **AI 是结对伙伴，不是思考外包**（开场白）；省下的编码时间常被 review/纠正吃回去，净收益要诚实计算。
7. **Auto-merge 的前提**是前面所有投资（verification + skills + 硬约束架构 + CI），不是一个开关。她的原话语境：醒来 20 个 PR 已合并、在 main 上 review 且质量好。

### B. Verification（验证）

8. **Verification 是第一技能**：agent 能以用户的方式真正运行产品——启动应用、CDP 控制 Electron/Web、iOS 模拟器、CPU trace、heap snapshot、看 stack trace 与真实行为。
9. **正确 ≠ 好**：verification 保证 correct（功能对），不保证 good（设计好）；但 correct 是信任的必要台阶。
10. **没有 verification，你就是瓶颈**：人肉开 build、截图、贴报错的循环无法并行。
11. **Feature Map**：为 agent 写的「功能导航图」——功能/子功能清单（用户视角）、到达路径、快捷键、DOM 选择器属性。解决「能运行但不知道东西在哪」的 flailing 问题。
12. **模糊报告映射**：feature map 让截图 +「？？？」级别的低质量反馈也能被 agent 定位、导航、复现。
13. **Create + Maintain 双 skill**：create-verification-skill 自动探索代码库生成初始 feature map；maintain-verification-skill 随产品演进保持更新。Verification 资产本身需要维护机制。
14. **验证 verification 本身**：用 eval + hill climbing 把 verification skill 迭代到可靠，而不是凭感觉信任它。
15. **Control skill 不难做**：CDP / Apple 模拟器工具等现成通道即可，「你的 agent 能帮你做一个」；难的是 feature map 与持续维护。

### C. Skills 与 pstack

16. **Skill = Markdown 编码的入职培训**：给「代码强、零业务上下文」的新工程师（agent）的信息与指令包。
17. **Latent space 说法**：高质量起始 token 把 LLM 拉到更聪明的模式空间（她转述 Twitter 观点，非她原创理论，**属比喻而非实证**）。
18. **从失败模式长 skill**：观察 agent 具体怎么失败（幻觉断言、没读代码就下结论），每种失败做一个 skill（如 how：先查代码、多用 sub-agent、别猜）。
19. **pstack 的由来**：potato stack，戏仿 Gary Tan 的 gstack；非预先规划，是 skills 攒成的插件；含 create/maintain verification、eval playbook（potato mode）等。
20. **Backseat driver 式观察**：初期打开 tool calls、thinking blocks，读 agent 行为，找它犯蠢的点；被动旁观学不到东西。
21. **维护 skills 靠 taste**：产品变化快，skills 维护是持续投入，不是写完就完。

### D. Evals 与 Loop

22. **Eval = agent 的单元测试**：自建即可，无需特殊框架；严谨度自定。
23. **Eval 流程**：coordinator agent 定 rubric → 多个 sub-agent 在独立目录执行 → 评分。目录命名要**对被测 agent 隐瞒评估意图**，因为 agent 察觉被测会改变行为。
24. **跨模型 eval 矩阵**：同一 skill 在多个模型上测，尤其测你实际用的模型。
25. **Judge agent 交叉核对**：用不同模型当裁判，防评分偏袒。
26. **Hill climbing + `/loop`**：eval 产出分数后，用 Cursor `/loop` 反复迭代 skill 直到满分（如 10/10）。这是视频里唯一具体的「loop」用法——**针对 eval 的优化循环**，不是 agent 团队编排理论。
27. **改 skill 必跑 eval**：每次修改都验证效果符合预期，如同改代码跑测试。

### E. 云端 Agent 与自动化

28. **本地先行**：搭 verification 时在本地观察 agent 如何启动/操作应用。
29. **云端放大收益**：环境设好后，verification/control skills 惠及全队全公司，支撑自动化（agent 自行拾取 bug 报告等信号、产出 PR）。
30. **Benny 模式**：常驻云端 agent 自动复现 bug 报告；即使结论是「main 上已修复、只需发版」，信息本身就省大量人力排查。
31. **成本警告**：未建立信任就规模化 = 极贵。Token 预算是真实约束（见 H）。

### F. Agent-Friendly 架构（Dune）与重构

32. **Brownfield 优势**：大厂式护栏（框架/约定/凭证限制）本为防「最弱工程师」而设，恰好也是 agent 的护栏；存量代码库若设得好，agent 已能干得不错。
33. **Human slop 先于 AI slop**：大厂代码质量本就不高；问题不是 AI 独有，是规模与约束问题。
34. **Greenfield 风险**：vibe code 原型零护栏，agent 按最方便路径解题，架构「有机生长」失控，人不懂、agent 为捷径优化，后期吃苦头。
35. **重写可以考虑**：在 agent 时代，重构/重写的成本结构变了；她用 600+ PR 把 GrokBot 重构到新架构。**但这是她在无限 token 下的个案，不是普适建议**（见注意事项）。
36. **Dune 心智模型**：「Electron 的 Next.js」，为 agent 写代码而设计；是原则集合而非开源框架，可截图让自己的 agent 照建。
37. **最短路径 = 最佳路径**：顺应 agent 抄近道的天性，把近道设计成正道。
38. **为最笨的 agent 设计**：约定式名词（feature / entry point / transcript card）、feature 代码单目录共置、80% 工作封装在目录内、不用思考不用 grep。
39. **Agent 爱复制模式**：所以让现有模式本身正确，是最强的隐性教学。
40. **赋能非工程师贡献**：约束足够强时，PM/设计师/GTM 也能安全提 PR，不怕性能回归——「写代码很烦，但烦恼被 agent 吸收」。

### G. CI 与硬约束（Contract 的实际对应物）

> 视频没有 “contract” 一词；与「契约」最接近的是这一整套**可机器执行的硬约束**——不是写给人看的约定，而是 CI 直接 fail 的规则。

41. **多层防线、强弱分明**：架构约定（最强）> 静态分析/CI/lint/编译器诊断（硬）> BugBot 规则/skills/AGENTS.md/style guide（软）。只靠软层，代码库必烂。
42. **禁用 useEffect**：把已知 footgun 从范畴上消灭，CI fail。
43. **禁用代码注释**：agent 注释多为无关历史叙述、会把 PR 批评误记为全局规则；干脆全禁。（她称 99% 情况下如此——**个人观察，非统计**。）
44. **依赖图检查**：`electron-main` / `electron-renderer` 目录隔离，CI 校验 import 依赖图，防重代码误入 renderer 造成掉帧（60fps = 16ms/帧预算）。
45. **「agent 不擅长的一切都禁」**：把观察到的坏模式逐个变成禁令/lint。
46. **Code review 里的重复留言 = 反模式**：每条「不要这样做」都应升级为 lint / CI failure / 范畴消灭，而不是靠人肉把关。
47. **技术栈即约束**：Rust 编译器严格（borrow checker）+ 禁 `unsafe` ⇒ 能编译 ≈ 大概率正确；选栈时把「对 agent 的约束力」算进去。
48. **PR 原子化**：无硬性行数上限（50–1000+ 行都见），但鼓励拆分；git history 是上下文资产，原子 PR 便于 revert 与定位问题。
49. **BugBot + AGENTS.md**：作为软层补充存在于 CI/仓库中，但不作为唯一防线。

### H. 成本、ROI 与产品面

50. **无限 token 的坦承**：她在 AI lab、token 无限，打法不能原样复制；普通预算下要算 ROI。
51. **前期投入换长期精简**：重构与约束建设烧 token，但换来不扩编、保持 nimble；权衡是「雇人 vs 花 token 把代码库设到笨 agent 也能干好」。
52. **Agent 的价值定义**：做以前做不到的事（如一人强加全库约束），而非事事烧 token。
53. **约束降低模型门槛**：代码库设好后，非旗舰模型也能写出好代码（她以此论证 ROI）。
54. **Pareto 前沿**：Cursor/SpaceX AI 优化成本 vs 智能，不追求最大模型（**公司口径，见营销标注**）。
55. **GrokBot 定位**：给非技术人群的 agent 编排界面（iMessage 式、给 agent 起名、自然编排）；Cursor 本体（agents window/CLI/IDE）是开发者 power-user 工具，知识工作体验不佳。
56. **组织含义（与标题最接近的真实版本）**：没有 Chief of Staff/PM/20 workers 架构；真实图景是——1 名工程师 + coordinator/sub-agents（eval 场景）+ 云端常驻 agent（Benny）+ 被赋能的 PM/设计师/GTM 贡献者，靠 verification、skills、硬约束 CI 维持信任与质量。

## 可复现步骤（按视频方法提炼，适合个人/小团队的缩小版）

> 前提：她的方法在无限 token、Cursor 内部环境下验证。以下按她的顺序缩小到可执行规模；每步先小后大。

1. **选一个真实应用，本地起步**：不要一上来 spawn 一堆云端 agent。先在本地能亲眼观察 agent 操作。
2. **做 control skill**：让 agent 帮你写一个能启动并操作你应用的 skill——Web/Electron 用 CDP，iOS 用模拟器工具，CLI 就直接跑命令。目标：agent 能以用户方式运行产品、取 trace/截图/日志。
3. **建 feature map**：列出全部功能（用户视角）、子功能、到达路径、快捷键、关键 DOM 选择器；可让 agent 先探索代码库生成初稿，你人工校对。放进 verification skill，并约定产品变更时同步更新（maintain 机制）。
4. **用模糊报告验收**：拿一条真实的低质量反馈（截图 + 一句话）喂给 agent，看它能否靠 feature map 定位、导航、复现。不能就补 map。
5. **观察失败模式 → 长 skills**：打开 tool calls 与 thinking，记录 agent 具体怎么犯蠢（没读代码就断言、乱猜根因等），每种失败写一个小 skill（如「先读相关代码、多派 sub-agent 查证、禁止无证据断言」）。不要预先规划大而全的 skill 库。
6. **给每个 skill 配 eval**：coordinator 定 rubric，派多个 sub-agent 在独立目录（目录名不暴露评估意图）执行，跨你实际用的模型测；改 skill 必重跑；可用不同模型当 judge；用 loop 式迭代把分数爬到目标。
7. **把 review 留言变成硬规则**：盘点你最近在 PR 里反复说的话，逐条升级为 lint / CI 检查 / 目录与依赖图约束 / 直接禁用某 API（如 useEffect、注释——按你的代码库实际坏模式选，别盲抄）。
8. **整理架构约定**：feature 单目录共置、约定式入口、让「最短路径 = 最佳路径」；新功能照现有正确模式复制即可。存量项目优先加护栏，不必推倒重写；全新项目从第一天就上约束，别等 vibe code 失控。
9. **PR 原子化**：要求 agent 拆分 PR、每个 PR 只做一小块、描述写清；git history 当上下文资产维护。
10. **信任达标后再上云与自动化**：本地 verification 稳定后，再把「拾取 bug 报告 → 复现 → 出 PR」这类常驻任务放到云端 agent（Benny 模式）；auto-merge 放到最后，且保留在 main 上事后 review 与快速 revert 的能力。
11. **算 token 账**：记录前期投入（重构/约束/eval）与节省的人力；预算有限时优先投 verification 与最高频坏模式的硬约束，而不是全库重构。

## 注意事项

- **身份与标题落差**：主讲人是 Cursor 工程师（前 Meta），不是逐字稿能证实的「SpaceX 工程师」；「20 个 Agent 团队 / Chief of Staff + PM + 20 workers / contract / 99% 只用 1% 实力」均未在视频中出现，疑为推荐帖的营销式概括，**不要按标题预期找组织架构图**。
- **无限 token 前提**：1000 PR/月、600+ PR 重构、eval 跨模型矩阵、/loop 爬满分，都建立在 AI lab 无限 token 上。她本人明确提醒普通预算不能原样复制，要算 ROI。
- **PR 数量 ≠ 价值**：1000/800/20 等数字是她自述，未经第三方核实；她也承认质量质疑合理。PR 大小 50–1000+ 行不等，数量本身说明不了产出价值。
- **Auto-merge 风险**：她的前提是 verification + 硬约束 CI + 事后 review + 可 revert；缺任何一环就自动合并，等于把未验证代码直推生产。视频未谈安全/权限/数据类变更的特殊门禁，落地时需自行补。
- **禁用注释/useEffect 是其代码库的特定选择**：理由（agent 误记语境、React footgun）在她的场景成立，但注释对人类维护者、合规、复杂算法仍有价值；盲抄到所有项目可能有害。原则可借鉴（把坏模式变硬禁令），清单要按自己代码库的观察定。
- **重写建议有条件**：她为重写辩护的语境是 greenfield vibe-code 失控 + 无限 token + 强约束目标架构已想清；存量 brownfield 她反而说处境不错。不要把「考虑重写」读成「都该重写」。
- **Skills 维护成本**：feature map、skills、evals 都随产品演进腐烂，需要 maintain 机制与持续 taste 投入；这是长期税，不是 一次性工程。
- **Eval 的局限**：rubric 由 coordinator agent 定、judge 也是模型，存在自评偏袒与「为分数优化」的风险；她用跨模型 judge 缓解，但视频未给出 eval 与真实生产质量的相关性数据。
- **ASR 与画面缺失**：本报告基于逐字稿，幻灯片内容（信任曲线图、Dune 架构图、多层防线图）只能从口述还原，细节可能遗漏；专有名词拼写待核（见视频信息）。
- **结尾截断**：产品团队如何跟上的回答未讲完，GrokBot 编排细节（如何给 agent 分工、权限、记忆等）视频内没有展开，不要脑补。

## 未核实 / 营销性说法标注

| 说法 | 出处 | 状态 |
|---|---|---|
| 「SpaceX 工程师」「20 个 Agent 团队」「Chief of Staff + PM + 20 workers」「99% 只用 1% 实力」 | 推荐帖/任务标题 | ❌ 逐字稿中不存在；20 指一夜合并的 PR 数，99% 指 agent 注释无用比例（个人观察） |
| 上月 1000 个 PR、本月 12 号前近 800 个、醒来 20 个 PR 已自动合并 | 主讲人自述 | ⚠️ 未核实；无第三方数据，PR 规模口径不一 |
| GrokBot 重构花了 600+ PR、如今基本不看代码 | 主讲人自述 | ⚠️ 未核实；且为无限 token 环境 |
| pstack 搜 “pstack cursor” 可得、含 create/maintain verification 与 eval playbook | 主讲人自述 | ⚠️ 本报告未联网核实其公开地址、内容与可用性 |
| GrokBot 录制前一天发布、可创建有身份的 agent 并编排 | 主讲人自述 | ⚠️ 产品宣传语境，未核实功能边界 |
| Grok 4.6 当天发布、benchmark 很好、每 token 成本与 4.5 相同 | 主讲人自述（自加「希望没说错」） | ⚠️ 发布消息 + 营销口径，未核实 benchmark 与定价 |
| Cursor/SpaceX AI 优化成本-智能 Pareto 前沿、不做最大模型 | 主讲人自述 | ⚠️ 公司口径，无数据支撑 |
| Skill 把 agent 拉到「不同的 latent space」、更聪明 | 转述 Twitter 说法 | ⚠️ 比喻性说法，非实证结论 |
| 99% 情况下 agent 注释是无关历史叙述 | 主讲人观察 | ⚠️ 个人经验估计，非统计 |
| feature 目录封装 80% 工作、非旗舰模型也能写好代码 | 主讲人估计 | ⚠️ 经验判断，无测量数据 |
| Pretext 驱动 GrokBot/Cursor 虚拟化 | 主讲人顺带一提 | ⚠️ 名称拼写与细节待核 |
| Benny 自动复现 bug、确认已修复只需发版 | 主讲人举例 | ⚠️ 内部工具个案，未核实覆盖率/误报率 |

## 结论

这堂课真正值钱的不是标题里的「20 个 Agent 团队」，而是一条可迁移的工程顺序：**先让 agent 能验证自己（verification + feature map），再把失败模式沉淀为可测的 skills（eval + loop 爬山），最后把代码库改造成硬约束的 agent-friendly 架构（Dune 式约定 + CI 禁令 + 依赖图检查），信任随之爬升，并行与自动化才成立**。对预算有限的个人/小团队，最该抄的是前两步和「把 review 留言升级为 CI 规则」这一条；全库重构、auto-merge、跨模型 eval 矩阵都应等信任与账算清楚后再上。
