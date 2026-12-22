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
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a001-zh-Hant-dark.svg" />
  <img src="./assets/sheet-a001-zh-Hant-light.svg" alt="同時派出多個 Agent，你只負責指揮與驗收。HagiCode 工作流程：同時派出多個任務，在指揮檢視裡並行追蹤多個 Agent CLI，只回答需要你回答的提問，最後用超級提交（Super Commit）驗收並提交。" width="740" />
</picture>

<p><strong>聊天只有一條執行緒。HagiCode 是它之上的一層：派出多個工作階段，在指揮檢視裡查看，只回答需要你的問題，再用超級提交（Super Commit）驗收並提交。</strong></p>

<p>面向專案開發的 AI 工作台：沿用你已有的 Agent CLI 與模型，多個工作階段並行執行，只回答真正需要你的那幾個。</p>

**1. 選擇執行方式。**

<p>
<a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-store-zh-Hant-dark.svg" />  <img src="./assets/install-store-zh-Hant-light.svg" alt="Microsoft Store · Windows · Node.js 24+ · Git · 前往取得" width="260" /></picture></a>
<a href="https://hagicode.com/desktop/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-desktop-zh-Hant-dark.svg" />  <img src="./assets/install-desktop-zh-Hant-light.svg" alt="桌面版 · Windows · macOS · Linux · Node.js 24+ · Git · 下載" width="260" /></picture></a>
<a href="https://hagicode.com/container/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-container-zh-Hant-dark.svg" />  <img src="./assets/install-container-zh-Hant-light.svg" alt="容器版 · Docker Compose · 只需 Docker · 部署" width="260" /></picture></a>
</p>

<p>
  <a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW">Microsoft Store</a>
  ·
  <a href="https://hagicode.com/desktop/">桌面版</a>
  ·
  <a href="https://hagicode.com/container/">容器版</a>
</p>

</div>

詳細步驟見[安裝指南](https://docs.hagicode.com/zh-Hant/installation/)。

**2. 初始化。** 完成[首次啟動精靈](https://docs.hagicode.com/zh-Hant/quick-start/wizard-setup/)，並建立至少一個專案。

**3. 派出工作階段。** 每個任務開一個[工作階段](https://docs.hagicode.com/zh-Hant/quick-start/conversation-session/)，可以同時開好幾個；指揮檢視會標出哪些在執行、哪些需要你。小任務直接交給 Agent；[提案工作階段](https://docs.hagicode.com/zh-Hant/quick-start/proposal-session/)只是大型或跨儲存庫變更時可選的把關環節。

- **主流 Agent CLI**，同一個工作台，如 Claude Code、Codex、GitHub Copilot、OpenCode 等，完整清單見[支援範圍](https://docs.hagicode.com/zh-Hant/related-software-installation/ai-agent-cli/)。
- **Windows、macOS、Linux 皆可使用**，可選桌面版或自行託管的容器。
- **基礎功能免費。** Desktop、Container、Microsoft Store 是三種取得方式，不是三檔付費版本。
- **工作階段並行。** 多個工作階段並排執行，可以都用同一個 Agent CLI，也可以混用幾個，只回答主動提問的那些。

## 圖紙目錄

- [A-100 · 局部詳圖](#a-100--局部詳圖)
- [A-200 · 多個工作階段如何並行](#a-200--多個工作階段如何並行)
- [A-300 · 整合元件](#a-300--整合元件)
- [A-310 · npm 套件](#a-310--npm-套件)
- [A-320 · 精選專案](#a-320--精選專案)
- [A-900 · 版本與支援](#a-900--版本與支援)

## A-100 · 局部詳圖

每張詳圖都截自示範專案的真實截圖，在桌面螢幕上接近原尺寸顯示；小圖標出了它在整個視窗中的位置。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-1-en-dark.png" />
  <img src="./assets/detail-1-en-light.png" alt="指揮檢視：左側是「Needs you」清單，右側兩塊磁貼在等待回覆，一塊問發票該用哪條捨入規則，一塊問設定頁的深色模式。" width="100%" />
</picture>

**1 · 指揮檢視。** 每個工作階段是一塊即時磁貼。執行中的繼續跑，需要你拿主意的停下來等你回覆，左側的「Needs you」清單把它們集中在一起。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-2-en-dark.png" />
  <img src="./assets/detail-2-en-light.png" alt="專案矩陣：billing-api 與 orbit-mobile 兩列，Pending 與 In Progress 兩欄，每格列出工作階段及其狀態。" width="100%" />
</picture>

**2 · 專案矩陣。** 依專案與狀態排列工作階段，一眼看出哪個專案在等你。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-3-en-dark.png" />
  <img src="./assets/detail-3-en-light.png" alt="專案詳情的 Git 分頁：Orbit Web 儲存庫，右上是 Super Commit 按鈕，下方六個變更檔案依變更類型分組。" width="100%" />
</picture>

**3 · 超級提交。** 讀取目前的變更，依 Conventional Commits 分組，並提交到各自正確的儲存庫。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-4-en-dark.png" />
  <img src="./assets/detail-4-en-light.png" alt="節律看板：Nightly dependency check、Weekday code sweep、Use leftover quota 等觸發器，連線到它們啟動的 HagiTask。" width="100%" />
</picture>

**4 · 節律。** 觸發器依你的時間表或在額度空出來時啟動 HagiTask，不需要有人盯著。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-5-en-dark.png" />
  <img src="./assets/detail-5-en-light.png" alt="Backlog 看板：To do 與 In progress 兩欄，列出故事、任務和缺陷及其負責人、截止日期，其中兩項受阻。" width="100%" />
</picture>

**5 · Backlog。** 把故事、任務和缺陷排進佇列，交給 Agent 去領。隔天早上，指揮檢視告訴你哪些完成了、哪些需要你。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-6-en-dark.png" />
  <img src="./assets/detail-6-en-light.png" alt="Agents 工作區：Agent 依 OpenCode、Claude Code、Codex 分組，每個都標出所用模型。" width="100%" />
</picture>

**6 · Agent。** 沿用你已有的 Agent CLI。Agent 依 Agent CLI 分組，各自配有模型，可以多個並排執行。

## A-200 · 多個工作階段如何並行

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a200-zh-Hant-dark.svg" />
  <img src="./assets/sheet-a200-zh-Hant-light.svg" alt="圖紙 A-200 跟著一個下午走完全程：修復、審查、文件三項任務同時派出；指揮檢視裡有六個工作階段，其中兩個需要你；回答一個問題（跟隨系統主題，還是加一個手動開關）後，工作階段繼續執行；工作完成後，超級提交為 web、api、docs 三個儲存庫各產生一次提交。" width="740" />
</picture>

1. **派出任務。** 每個任務一個工作階段，多個工作階段同時開工，各自使用你選的 Agent CLI 與模型。
2. **一眼看全局。** 指揮檢視把每個工作階段顯示為一塊即時磁貼，專案矩陣依專案與狀態排列它們。
3. **回答提問。** 只有需要你的工作階段才會提問，其餘的繼續執行。
4. **驗收並提交。** 檢查結果，再讓超級提交把變更依 Conventional Commits 分組，提交到正確的儲存庫。提案紀錄會保留下來，方便日後查閱。

小任務直接交給 Agent。提案只是大型或跨儲存庫變更時可選的把關環節。

## A-300 · 整合元件

HagiCode 所依託或接入的工具。大多數是選用的，需要時再開啟。設定裡的「整合」分頁集中放了 Git、GitHub、TokenMonitor 和 Code Server。

| 領域 | 元件 | 在 HagiCode 裡做什麼 |
| --- | --- | --- |
| **Agent 與模型** | [Agent CLI](https://docs.hagicode.com/zh-Hant/related-software-installation/ai-agent-cli/) | Claude Code、Codex、GitHub Copilot、OpenCode 等直接在工作台裡執行。 |
| **規格與範圍** | [MonoSpecs](https://docs.hagicode.com/zh-Hant/guides/monospecs/) | 管理多個儲存庫之間的關係與變更範圍。 |
| **程式碼與版本控制** | [Git](https://docs.hagicode.com/zh-Hant/user-guide/settings/#git) | Git Profile 為 AI 提交指定明確的作者；可選擇性地監控活躍專案的 Git 狀態。 |
|  | [GitHub](https://docs.hagicode.com/zh-Hant/user-guide/settings/#github) | 重複使用本機的 `gh` 登入工作階段來同步工作階段、匯入 GitHub 資料；權杖只保留在記憶體中。 |
|  | [code-server](https://docs.hagicode.com/zh-Hant/user-guide/settings/#code-server) | 瀏覽器中的編輯入口，不離開工作台就能完成修改。設定頁以唯讀方式顯示它的設定和執行狀態。 |
| **知識與擴充** | [Vault](https://docs.hagicode.com/zh-Hant/user-guide/vault/) | 匯集參考儲存庫、資料夾和筆記，供後續工作重複使用。 |
|  | [Skills 與 HagiTask](https://docs.hagicode.com/zh-Hant/guides/skills/) | 瀏覽技能圖庫並安裝技能，或從社群圖庫安裝 HagiTask 預設。 |
| **輸入與回饋** | [TokenMonitor](https://docs.hagicode.com/zh-Hant/user-guide/settings/#tokenmonitor) | 在狀態列顯示 TokenMonitor 桌面應用程式統計的今日 token 用量和費用；填寫 HostHub 位址和密鑰可獲得近即時更新。 |
|  | [豆包語音輸入](https://docs.hagicode.com/zh-Hant/guides/voice-recognition/doubao/) | 透過豆包語音辨識，用語音輸入提案、註解和工作階段訊息。 |

## A-310 · npm 套件

| 套件 | 用途 | npm |
| --- | --- | --- |
| [`@hagicode/cli`](https://www.npmjs.com/package/@hagicode/cli) | 在終端機管理專案、提案、Vault、對話與 AutoTask。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fcli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript`](https://www.npmjs.com/package/@hagicode/hagiscript) | Hagiscript 語言工具與執行環境管理。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi18n`](https://www.npmjs.com/package/@hagicode/hagi18n) | 稽核、同步和管理多語系資源。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi18n?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/skillsbase`](https://www.npmjs.com/package/@hagicode/skillsbase) | 初始化並維護受管理的 Agent 技能儲存庫。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fskillsbase?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagitask`](https://www.npmjs.com/package/@hagicode/hagitask) | 離線的 HagiTask 套件結構、驗證 API 與 CLI。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagitask?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript-sdk`](https://www.npmjs.com/package/@hagicode/hagiscript-sdk) | Hagiscript 執行環境與伺服器管理 API 的 SDK。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript-sdk?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks.js`](https://www.npmjs.com/package/@hagicode/steamworks.js) | Steamworks SDK 的 Node.js 與 Electron 綁定:創意工坊、成就、統計、雲端、覆蓋層、網路。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks.js?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks-js-cli`](https://www.npmjs.com/package/@hagicode/steamworks-js-cli) | 透過執行中的 Steam 用戶端,在終端機發布、更新與檢視創意工坊項目。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks-js-cli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi-release-drafter`](https://www.npmjs.com/package/@hagicode/hagi-release-drafter) | 複合 GitHub Action,依 Conventional Commits 草擬下一個穩定版發布;從不自動發布。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi-release-drafter?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight`](https://www.npmjs.com/package/@hagicode/hagilight) | 用於 HagiCode 網站的 Astro 整合與元件。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-core`](https://www.npmjs.com/package/@hagicode/hagilight-core) | 供 HagiCode 的 Astro 與 Starlight 網站共用的 TypeScript 工具、元件與資源。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-core?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-starlight`](https://www.npmjs.com/package/@hagicode/hagilight-starlight) | 用於 HagiCode 文件的 Starlight 外掛與元件。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-starlight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-docusaurus`](https://www.npmjs.com/package/@hagicode/hagilight-docusaurus) | HagiCode 網站功能的 Docusaurus 外掛:頁尾、分析、SEO、網站地圖、RSS。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-docusaurus?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-mermaid`](https://www.npmjs.com/package/@hagicode/hagilight-mermaid) | 與框架無關的 Mermaid 渲染,帶 HagiCode 風格,適用於 Astro、Starlight 與 Docusaurus 網站。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-mermaid?logo=npm&color=cb3837&label=npm) |

## A-320 · 精選專案

| 儲存庫 | 說明 |
| --- | --- |
| [site](https://github.com/HagiCode-org/site) | 官方行銷網站與公開 GitHub 落地儲存庫 |
| [desktop](https://github.com/HagiCode-org/desktop) | 面向本地優先 HagiCode 工作流程的桌面用戶端 |
| [cli](https://github.com/HagiCode-org/cli) | `hagi` 命令列，在終端機管理專案、提案、Vault、會話與 AutoTask |
| [docs](https://github.com/HagiCode-org/docs) | 提供規範產品概覽與指南的文件站點 |

## A-900 · 版本與支援

目前版本：Desktop Stable v0.1.91，圖紙簽發於 2026-12-21。

- [官網](https://hagicode.com/)
- [產品概覽](https://docs.hagicode.com/zh-Hant/product-overview/)
- [文件](https://docs.hagicode.com/zh-Hant/)
- [部落格](https://docs.hagicode.com/zh-Hant/blog/)
- [GitHub 組織](https://github.com/HagiCode-org)
- [問題回報](https://github.com/HagiCode-org/site/issues)
- [AI 替代率計算機](https://cost.hagicode.com)

**加值內容**：Plus 與 DLC 的詳情在文件站。Steam 主應用程式已退役，詳見 [Steam 發行狀態](https://docs.hagicode.com/faq/steam-distribution-status/)。[Hagicode Plus](https://docs.hagicode.com/bundles/hagicode-plus/) · [Turbo Engine DLC](https://docs.hagicode.com/dlc/turbo-engine-dlc/)

**準備好同時跑多個 Agent 了嗎？** 安裝 HagiCode，沿用你已有的 Agent CLI，派出第一批工作階段：[hagicode.com](https://hagicode.com/)。
