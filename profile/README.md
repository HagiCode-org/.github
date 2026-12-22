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
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a001-en-dark.svg" />
  <img src="./assets/sheet-a001-en-light.svg" alt="Run several agents in parallel. You direct, you accept. HagiCode workflow: dispatch several tasks at once, follow many Agent CLIs in parallel in Command View, answer only the questions that need you, then accept and commit with Super Commit." width="740" />
</picture>

<p><strong>A chat is one thread. HagiCode is the layer above: dispatch many sessions, watch them in Command View, answer only the questions that need you, then accept and commit with Super Commit.</strong></p>

<p>An AI workspace for project development. Keep the Agent CLIs and models you already use, run many sessions in parallel, and answer only the ones that need you.</p>

**1. Pick where it runs.**

<p>
<a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-store-en-dark.svg" />  <img src="./assets/install-store-en-light.svg" alt="Microsoft Store · Windows · Node.js 24+ · Git · Get it" width="260" /></picture></a>
<a href="https://hagicode.com/desktop/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-desktop-en-dark.svg" />  <img src="./assets/install-desktop-en-light.svg" alt="Desktop · Windows · macOS · Linux · Node.js 24+ · Git · Download" width="260" /></picture></a>
<a href="https://hagicode.com/container/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-container-en-dark.svg" />  <img src="./assets/install-container-en-light.svg" alt="Container · Docker Compose · Docker only · Deploy" width="260" /></picture></a>
</p>

<p>
  <a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW">Microsoft Store</a>
  ·
  <a href="https://hagicode.com/desktop/">Desktop</a>
  ·
  <a href="https://hagicode.com/container/">Container</a>
</p>

</div>

Step-by-step instructions are in the [installation guide](https://docs.hagicode.com/en-US/installation/).

**2. Set up.** Finish the [first-run wizard](https://docs.hagicode.com/en-US/quick-start/wizard-setup/) and create at least one project.

**3. Dispatch sessions.** Give each task its own [session](https://docs.hagicode.com/en-US/quick-start/conversation-session/) and start several at once; Command View shows which ones are running and which need you. Small jobs go straight to an agent; a [proposal session](https://docs.hagicode.com/en-US/quick-start/proposal-session/) is an optional gate for large or cross-repository changes.

- **Mainstream Agent CLIs** in one workbench, such as Claude Code, Codex, GitHub Copilot, OpenCode, and more. See the [supported list](https://docs.hagicode.com/en-US/related-software-installation/ai-agent-cli/).
- **Windows, macOS, and Linux**, as a desktop app or a self-hosted container.
- **Free core features.** Desktop, Container, and Microsoft Store are three ways to get HagiCode, not three paid tiers.
- **Parallel sessions.** Run several sessions side by side, on one Agent CLI or several, and answer only the ones that ask.

## Sheet index

- [A-100 · Details](#a-100--details)
- [A-200 · How parallel sessions run](#a-200--how-parallel-sessions-run)
- [A-300 · Integrated components](#a-300--integrated-components)
- [A-310 · npm packages](#a-310--npm-packages)
- [A-320 · Featured Projects](#a-320--featured-projects)
- [A-900 · Revisions and support](#a-900--revisions-and-support)

## A-100 · Details

Each detail is a crop of a real screenshot from a demo project, enlarged so its text reads at about full size on a desktop screen. The small plan marks where the crop sits in the whole window.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-1-en-dark.png" />
  <img src="./assets/detail-1-en-light.png" alt="Command View: the Needs you list on the left, and two tiles waiting for a reply, one asking which invoice rounding rule applies and one asking about dark mode for the settings screen." width="100%" />
</picture>

**1 · Command View.** Every session is a live tile. Running ones keep going; the ones that need a decision wait for your reply, and the Needs you list on the left collects them.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-2-en-dark.png" />
  <img src="./assets/detail-2-en-light.png" alt="Project matrix: rows for billing-api and orbit-mobile, columns for Pending and In Progress, each cell listing its sessions and their status." width="100%" />
</picture>

**2 · Project matrix.** Sessions sorted by project and status, so you can see at a glance which project is waiting on you.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-3-en-dark.png" />
  <img src="./assets/detail-3-en-light.png" alt="Project details, Git tab: the Orbit Web repository with the Super Commit button and six changed files grouped by change type." width="100%" />
</picture>

**3 · Super Commit.** Reads your current changes and groups them into Conventional Commits, each in the right repository.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-4-en-dark.png" />
  <img src="./assets/detail-4-en-light.png" alt="Cadence board: triggers such as Nightly dependency check, Weekday code sweep and Use leftover quota, wired to the HagiTasks they start." width="100%" />
</picture>

**4 · Cadence.** Triggers start HagiTasks on your timetable or when quota frees up, with nobody watching.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-5-en-dark.png" />
  <img src="./assets/detail-5-en-light.png" alt="Backlog board: To do and In progress columns with stories, tasks and bugs, their owners and due dates, and two blocked items." width="100%" />
</picture>

**5 · Backlog.** Queue stories, tasks and bugs for agents to pick up. In the morning Command View shows what finished and what needs you.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-6-en-dark.png" />
  <img src="./assets/detail-6-en-light.png" alt="Agents workspace: agents grouped under OpenCode, Claude Code and Codex, each showing the model it uses." width="100%" />
</picture>

**6 · Agents.** Bring the Agent CLIs you already use. Agents are grouped by Agent CLI, each with its own model, and several run side by side.

## A-200 · How parallel sessions run

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a200-en-dark.svg" />
  <img src="./assets/sheet-a200-en-light.svg" alt="Drawing A-200 follows one afternoon. A fix, a review and a doc are dispatched together. Command View shows six sessions, two of which need you. One question, follow the system theme or add a manual switch, is answered and the session continues. When the work is completed, Super Commit makes one commit in each repository: web, api and docs." width="740" />
</picture>

1. **Dispatch tasks.** Give each task its own session. Several sessions start together, each on the Agent CLI and model you choose.
2. **See it all.** Command View shows every session as a live tile, and the project matrix sorts them by project and status.
3. **Answer questions.** Only the sessions that need you ask; the rest keep running.
4. **Accept and commit.** Review the results, then let Super Commit group the changes into Conventional Commits in the right repositories. Proposal records stay available for later.

Small jobs go straight to an agent. A proposal is an optional gate for large or cross-repository changes.

## A-300 · Integrated components

Tools HagiCode builds on or connects to. Most are optional and can be turned on when you need them. The Settings → Integration tab holds Git, GitHub, TokenMonitor, and Code Server.

| Area | Component | What it does in HagiCode |
| --- | --- | --- |
| **Agents and models** | [Agent CLIs](https://docs.hagicode.com/en-US/related-software-installation/ai-agent-cli/) | Claude Code, Codex, GitHub Copilot, OpenCode, and more run inside the workbench. |
| **Specs and scope** | [MonoSpecs](https://docs.hagicode.com/en-US/guides/monospecs/) | Manages repository relationships and change scope across several repositories. |
| **Code and version control** | [Git](https://docs.hagicode.com/en-US/user-guide/settings/#git) | Git Profiles give AI commits an explicit author. Optional status monitoring for active projects. |
|  | [GitHub](https://docs.hagicode.com/en-US/user-guide/settings/#github) | Reuses your local `gh` session to sync sessions and import GitHub data. The token stays in memory only. |
|  | [code-server](https://docs.hagicode.com/en-US/user-guide/settings/#code-server) | Browser editing entry, so you can finish a change without leaving the workbench. Settings shows its configuration and status, read-only. |
| **Knowledge and extensions** | [Vault](https://docs.hagicode.com/en-US/user-guide/vault/) | Collects reference repositories, folders, and notes for reuse in later work. |
|  | [Skills & HagiTask](https://docs.hagicode.com/en-US/guides/skills/) | Browse the skills gallery and install skills, or install HagiTask presets from the community gallery. |
| **Input and feedback** | [TokenMonitor](https://docs.hagicode.com/en-US/user-guide/settings/#tokenmonitor) | Shows today's token usage and cost from the TokenMonitor desktop app in the status bar. Add a HostHub address and secret for near-real-time updates. |
|  | [Doubao voice input](https://docs.hagicode.com/en-US/guides/voice-recognition/doubao/) | Dictate proposals, comments, and session messages with Doubao (豆包) speech recognition. |

## A-310 · npm packages

| Package | What it does | npm |
| --- | --- | --- |
| [`@hagicode/cli`](https://www.npmjs.com/package/@hagicode/cli) | Manage projects, proposals, vaults, chat, and AutoTask from the terminal. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fcli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript`](https://www.npmjs.com/package/@hagicode/hagiscript) | Hagiscript language tooling and runtime management. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi18n`](https://www.npmjs.com/package/@hagicode/hagi18n) | Audit, sync, and manage locale resources. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi18n?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/skillsbase`](https://www.npmjs.com/package/@hagicode/skillsbase) | Bootstrap and maintain managed agent skills repositories. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fskillsbase?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagitask`](https://www.npmjs.com/package/@hagicode/hagitask) | Offline HagiTask package schemas, validation API, and CLI. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagitask?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript-sdk`](https://www.npmjs.com/package/@hagicode/hagiscript-sdk) | SDK for Hagiscript runtime and server management APIs. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript-sdk?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks.js`](https://www.npmjs.com/package/@hagicode/steamworks.js) | Node.js and Electron bindings for the Steamworks SDK: Workshop, achievements, stats, cloud, overlay, networking. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks.js?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks-js-cli`](https://www.npmjs.com/package/@hagicode/steamworks-js-cli) | Publish, update, and inspect Steam Workshop items from the terminal through the running Steam client. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks-js-cli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi-release-drafter`](https://www.npmjs.com/package/@hagicode/hagi-release-drafter) | Composite GitHub Action that drafts the next stable release from Conventional Commits; never publishes. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi-release-drafter?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight`](https://www.npmjs.com/package/@hagicode/hagilight) | Astro integrations and components for HagiCode sites. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-core`](https://www.npmjs.com/package/@hagicode/hagilight-core) | Shared TypeScript utilities, components, and assets for HagiCode Astro and Starlight sites. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-core?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-starlight`](https://www.npmjs.com/package/@hagicode/hagilight-starlight) | Starlight plugin and components for HagiCode documentation. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-starlight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-docusaurus`](https://www.npmjs.com/package/@hagicode/hagilight-docusaurus) | Docusaurus plugin for HagiCode site features: footer, analytics, SEO, sitemap, and RSS. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-docusaurus?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-mermaid`](https://www.npmjs.com/package/@hagicode/hagilight-mermaid) | Framework-agnostic Mermaid rendering with the HagiCode look for Astro, Starlight, and Docusaurus sites. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-mermaid?logo=npm&color=cb3837&label=npm) |

## A-320 · Featured Projects

| Repository | What it is |
| --- | --- |
| [site](https://github.com/HagiCode-org/site) | Official marketing site and public GitHub landing repository |
| [desktop](https://github.com/HagiCode-org/desktop) | Desktop client for local-first HagiCode workflows |
| [cli](https://github.com/HagiCode-org/cli) | The `hagi` command for projects, proposals, vaults, chat and AutoTask from the terminal |
| [docs](https://github.com/HagiCode-org/docs) | Documentation site with the canonical product overview and guides |

## A-900 · Revisions and support

Current revision: Desktop Stable v0.1.91, sheets issued 2026-12-21.

- [Website](https://hagicode.com/)
- [Product Overview](https://docs.hagicode.com/en-US/product-overview/)
- [Documentation](https://docs.hagicode.com/en-US/)
- [Blog](https://docs.hagicode.com/en-US/blog/)
- [GitHub Organization](https://github.com/HagiCode-org)
- [Issues](https://github.com/HagiCode-org/site/issues)
- [AI Replacement Calculator](https://cost.hagicode.com)

**Add-ons**: Plus and DLC details live on the docs site. The Steam main application has been retired; see the [Steam status FAQ](https://docs.hagicode.com/faq/steam-distribution-status/). [Hagicode Plus](https://docs.hagicode.com/bundles/hagicode-plus/) · [Turbo Engine DLC](https://docs.hagicode.com/dlc/turbo-engine-dlc/)

**Ready to run several agents at once?** Install HagiCode, bring the Agent CLI you already use, and dispatch your first sessions: [hagicode.com](https://hagicode.com/).
