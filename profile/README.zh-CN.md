<div align="center">

<p>
  <a href="./README.md">English</a> ·
  <a href="./README.zh-CN.md">简体中文</a> ·
  <a href="./README.zh-Hant.md">繁體中文</a> ·
  <a href="./README.ja-JP.md">日本語</a> ·
  <a href="./README.ko-KR.md">한국어</a> ·
  <a href="./README.de-DE.md">Deutsch</a> ·
  <a href="./README.fr-FR.md">Français</a> ·
  <a href="./README.es-ES.md">Español</a> ·
  <a href="./README.pt-BR.md">Português (Brasil)</a> ·
  <a href="./README.ru-RU.md">Русский</a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a001-zh-CN-dark.svg" />
  <img src="./assets/sheet-a001-zh-CN-light.svg" alt="同时派出多个 Agent，你只负责指挥和验收。HagiCode 工作流：同时派出多个任务，在指挥视图里并行跟踪多个 Agent CLI，只回答需要你回答的提问，最后用超级提交（Super Commit）验收并提交。" width="740" />
</picture>

<p><strong>聊天只有一条线程。HagiCode 是它之上的一层：派出多个会话，在指挥视图里查看，只回答需要你的问题，再用超级提交（Super Commit）验收并提交。</strong></p>

<p>面向项目开发的 AI 工作台：沿用你已有的 Agent CLI 和模型，多个会话并行运行，只回答真正需要你的那几个。</p>

**1. 选择运行方式。**

<p>
<a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-store-zh-CN-dark.svg" />  <img src="./assets/install-store-zh-CN-light.svg" alt="Microsoft Store · Windows · Node.js 24+ · Git · 前往获取" width="260" /></picture></a>
<a href="https://hagicode.com/desktop/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-desktop-zh-CN-dark.svg" />  <img src="./assets/install-desktop-zh-CN-light.svg" alt="桌面版 · Windows · macOS · Linux · Node.js 24+ · Git · 下载" width="260" /></picture></a>
<a href="https://hagicode.com/container/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-container-zh-CN-dark.svg" />  <img src="./assets/install-container-zh-CN-light.svg" alt="容器版 · Docker Compose · 只需 Docker · 部署" width="260" /></picture></a>
</p>

<p>
  <a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW">Microsoft Store</a>
  ·
  <a href="https://hagicode.com/desktop/">桌面版</a>
  ·
  <a href="https://hagicode.com/container/">容器版</a>
</p>

</div>

详细步骤见[安装指南](https://docs.hagicode.com/installation/)。

**2. 初始化。** 完成[首次启动向导](https://docs.hagicode.com/quick-start/wizard-setup/)，并创建至少一个项目。

**3. 派出会话。** 每个任务开一个[会话](https://docs.hagicode.com/quick-start/conversation-session/)，可以同时开好几个；指挥视图会标出哪些在运行、哪些需要你。小任务直接交给 Agent；[提案会话](https://docs.hagicode.com/quick-start/proposal-session/)只是大型或跨仓库改动时可选的把关环节。

- **主流 Agent CLI**，同一个工作台，如 Claude Code、Codex、GitHub Copilot、OpenCode 等，完整列表见[支持范围](https://docs.hagicode.com/related-software-installation/ai-agent-cli/)。
- **Windows、macOS、Linux 均可使用**，可选桌面版或自托管容器。
- **基础功能免费。** Desktop、Container、Microsoft Store 是三种获取方式，不是三档付费版本。
- **会话并行。** 多个会话并排运行，可以都用同一个 Agent CLI，也可以混用几个，只回答主动提问的那些。

## 图纸目录

- [A-100 · 局部详图](#a-100--局部详图)
- [A-200 · 多个会话如何并行](#a-200--多个会话如何并行)
- [A-300 · 集成组件](#a-300--集成组件)
- [A-310 · npm 包](#a-310--npm-包)
- [A-320 · 精选项目](#a-320--精选项目)
- [A-900 · 版本与支持](#a-900--版本与支持)

## A-100 · 局部详图

每张详图都截自演示项目的真实截图，在桌面屏幕上接近原尺寸显示；小图标出了它在整个窗口中的位置。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-1-zh-dark.png" />
  <img src="./assets/detail-1-zh-light.png" alt="指挥视图：左侧是“需要你处理”列表，右侧两块磁贴在等待回复，一块问发票该用哪条舍入规则，一块问设置页的深色模式。" width="100%" />
</picture>

**1 · 指挥视图。** 每个会话是一块实时磁贴。在跑的继续跑，需要你拿主意的停下来等你回复，左侧的“需要你处理”列表把它们集中在一起。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-2-zh-dark.png" />
  <img src="./assets/detail-2-zh-light.png" alt="项目矩阵：billing-api 与 orbit-mobile 两行，待处理与进行中两列，每格列出会话及其状态。" width="100%" />
</picture>

**2 · 项目矩阵。** 按项目和状态排列会话，一眼看出哪个项目在等你。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-3-zh-dark.png" />
  <img src="./assets/detail-3-zh-light.png" alt="项目详情的 Git 标签页：Orbit Web 仓库，右上是超级提交按钮，下方六个变更文件按变更类型分组。" width="100%" />
</picture>

**3 · 超级提交。** 读取当前改动，按 Conventional Commits 分组，并提交到各自正确的仓库。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-4-zh-dark.png" />
  <img src="./assets/detail-4-zh-light.png" alt="节律看板：夜间依赖检查、工作日代码巡检、用掉剩余额度等触发器，连线到它们启动的 HagiTask。" width="100%" />
</picture>

**4 · 节律。** 触发器按你的时间表或在额度空出来时启动 HagiTask，无需有人盯着。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-5-zh-dark.png" />
  <img src="./assets/detail-5-zh-light.png" alt="Backlog 看板：待办与进行中两列，列出故事、任务和缺陷及其负责人、截止日期，其中两项受阻。" width="100%" />
</picture>

**5 · Backlog。** 把故事、任务和缺陷排进队列，交给 Agent 去领。第二天早上，指挥视图告诉你哪些完成了、哪些需要你。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-6-zh-dark.png" />
  <img src="./assets/detail-6-zh-light.png" alt="Agents 工作区：Agent 按 OpenCode、Claude Code、Codex 分组，每个都标出所用模型。" width="100%" />
</picture>

**6 · Agent。** 沿用你已有的 Agent CLI。Agent 按 Agent CLI 分组，各自配有模型，可以多个并排运行。

## A-200 · 多个会话如何并行

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a200-zh-CN-dark.svg" />
  <img src="./assets/sheet-a200-zh-CN-light.svg" alt="图纸 A-200 跟着一个下午走完全程：修复、评审、文档三项任务同时派出；指挥视图里有六个会话，其中两个需要你；回答一个问题（跟随系统主题，还是加一个手动开关）后，会话继续执行；工作完成后，超级提交为 web、api、docs 三个仓库各生成一次提交。" width="740" />
</picture>

1. **派出任务。** 每个任务一个会话，多个会话同时开工，各自使用你选的 Agent CLI 和模型。
2. **一眼看全局。** 指挥视图把每个会话显示为一块实时磁贴，项目矩阵按项目和状态排列它们。
3. **回答提问。** 只有需要你的会话才会提问，其余的继续运行。
4. **验收并提交。** 检查结果，再让超级提交把改动按 Conventional Commits 分组，提交到正确的仓库。提案记录会保留下来，便于以后查阅。

小任务直接交给 Agent。提案只是大型或跨仓库改动时可选的把关环节。

## A-300 · 集成组件

HagiCode 所依托或接入的工具。大多数是可选的，需要时再开启。设置里的“集成”标签页集中放了 Git、GitHub、TokenMonitor 和 Code Server。

| 领域 | 组件 | 在 HagiCode 里做什么 |
| --- | --- | --- |
| **Agent 与模型** | [Agent CLI](https://docs.hagicode.com/zh-CN/related-software-installation/ai-agent-cli/) | Claude Code、Codex、GitHub Copilot、OpenCode 等直接在工作台里运行。 |
| **规范与范围** | [MonoSpecs](https://docs.hagicode.com/zh-CN/guides/monospecs/) | 管理多个仓库之间的关系与变更范围。 |
| **代码与版本控制** | [Git](https://docs.hagicode.com/zh-CN/user-guide/settings/#git) | Git Profile 为 AI 提交指定明确的作者；可选地监控活跃项目的 Git 状态。 |
|  | [GitHub](https://docs.hagicode.com/zh-CN/user-guide/settings/#github) | 复用本机的 `gh` 登录会话来同步会话、导入 GitHub 数据；令牌只保留在内存中。 |
|  | [code-server](https://docs.hagicode.com/zh-CN/user-guide/settings/#code-server) | 浏览器中的编辑入口，不离开工作台就能完成修改。设置页以只读方式显示它的配置和运行状态。 |
| **知识与扩展** | [Vault](https://docs.hagicode.com/zh-CN/user-guide/vault/) | 汇集参考仓库、文件夹和笔记，供后续工作复用。 |
|  | [Skills 与 HagiTask](https://docs.hagicode.com/zh-CN/guides/skills/) | 浏览技能画廊并安装技能，或从社区画廊安装 HagiTask 预设。 |
| **输入与反馈** | [TokenMonitor](https://docs.hagicode.com/zh-CN/user-guide/settings/#tokenmonitor) | 在状态栏显示 TokenMonitor 桌面应用统计的今日 token 用量和费用；填写 HostHub 地址和密钥可获得近实时更新。 |
|  | [豆包语音输入](https://docs.hagicode.com/zh-CN/guides/voice-recognition/doubao/) | 通过豆包语音识别，用语音输入提案、批注和会话消息。 |

## A-310 · npm 包

| 软件包 | 用途 | npm |
| --- | --- | --- |
| [`@hagicode/cli`](https://www.npmjs.com/package/@hagicode/cli) | 在终端管理项目、提案、Vault、对话与 AutoTask。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fcli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript`](https://www.npmjs.com/package/@hagicode/hagiscript) | Hagiscript 语言工具与运行时管理。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi18n`](https://www.npmjs.com/package/@hagicode/hagi18n) | 审计、同步和管理多语言资源。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi18n?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/skillsbase`](https://www.npmjs.com/package/@hagicode/skillsbase) | 初始化并维护受管理的 Agent 技能仓库。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fskillsbase?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagitask`](https://www.npmjs.com/package/@hagicode/hagitask) | 离线的 HagiTask 包结构、校验 API 与 CLI。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagitask?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript-sdk`](https://www.npmjs.com/package/@hagicode/hagiscript-sdk) | Hagiscript 运行时与服务器管理 API 的 SDK。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript-sdk?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks.js`](https://www.npmjs.com/package/@hagicode/steamworks.js) | Steamworks SDK 的 Node.js 与 Electron 绑定:创意工坊、成就、统计、云存储、覆盖层、网络。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks.js?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks-js-cli`](https://www.npmjs.com/package/@hagicode/steamworks-js-cli) | 通过正在运行的 Steam 客户端,在终端发布、更新和查看创意工坊项目。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks-js-cli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi-release-drafter`](https://www.npmjs.com/package/@hagicode/hagi-release-drafter) | 复合 GitHub Action,根据 Conventional Commits 起草下一个稳定版发布;从不自动发布。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi-release-drafter?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight`](https://www.npmjs.com/package/@hagicode/hagilight) | 用于 HagiCode 站点的 Astro 集成与组件。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-core`](https://www.npmjs.com/package/@hagicode/hagilight-core) | 供 HagiCode 的 Astro 与 Starlight 站点共用的 TypeScript 工具、组件与资源。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-core?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-starlight`](https://www.npmjs.com/package/@hagicode/hagilight-starlight) | 用于 HagiCode 文档的 Starlight 插件与组件。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-starlight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-docusaurus`](https://www.npmjs.com/package/@hagicode/hagilight-docusaurus) | HagiCode 站点功能的 Docusaurus 插件:页脚、统计、SEO、站点地图、RSS。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-docusaurus?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-mermaid`](https://www.npmjs.com/package/@hagicode/hagilight-mermaid) | 与框架无关的 Mermaid 渲染,带 HagiCode 风格,适用于 Astro、Starlight 与 Docusaurus 站点。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-mermaid?logo=npm&color=cb3837&label=npm) |

## A-320 · 精选项目

| 仓库 | 说明 |
| --- | --- |
| [site](https://github.com/HagiCode-org/site) | 官方营销网站与公开 GitHub 落地仓库 |
| [desktop](https://github.com/HagiCode-org/desktop) | 面向本地优先 HagiCode 工作流的桌面客户端 |
| [cli](https://github.com/HagiCode-org/cli) | `hagi` 命令行，在终端管理项目、提案、Vault、会话和 AutoTask |
| [docs](https://github.com/HagiCode-org/docs) | 提供规范产品概览与指南的文档站点 |

## A-900 · 版本与支持

当前版本：Desktop Stable v0.1.91，图纸签发于 2026-12-21。

- [官网](https://hagicode.com/)
- [产品概览](https://docs.hagicode.com/product-overview/)
- [文档](https://docs.hagicode.com/)
- [博客](https://docs.hagicode.com/blog/)
- [GitHub 组织](https://github.com/HagiCode-org)
- [问题反馈](https://github.com/HagiCode-org/site/issues)
- [AI 替代率计算器](https://cost.hagicode.com)

**增强内容**：Plus 与 DLC 的详情在文档站。Steam 主应用已退役，详见 [Steam 分发状态](https://docs.hagicode.com/faq/steam-distribution-status/)。[Hagicode Plus](https://docs.hagicode.com/bundles/hagicode-plus/) · [Turbo Engine DLC](https://docs.hagicode.com/dlc/turbo-engine-dlc/)

**准备好同时跑多个 Agent 了吗？** 安装 HagiCode，沿用你已有的 Agent CLI，派出第一批会话：[hagicode.com](https://hagicode.com/)。
