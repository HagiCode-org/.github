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
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a001-ja-JP-dark.svg" />
  <img src="./assets/sheet-a001-ja-JP-light.svg" alt="複数の Agent を同時に走らせ、あなたは指揮と検収に集中。HagiCode のワークフロー：複数のタスクを同時に送り出し、Command View で複数の Agent CLI を並列に追跡し、自分が答える必要のある質問だけに回答し、最後に Super Commit で検収してコミットします。" width="740" />
</picture>

<p><strong>チャットはひとつのスレッドです。HagiCode はその上の層です。複数のセッションを送り出し、Command View で見渡し、判断が必要な質問にだけ答え、Super Commit で検収してコミットします。</strong></p>

<p>プロジェクト開発のための AI ワークベンチ。使い慣れた Agent CLI とモデルをそのまま使い、複数のセッションを並列で動かし、判断が必要なものだけに答えます。</p>

**1. 実行環境を選ぶ。**

<p>
<a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-store-ja-JP-dark.svg" />  <img src="./assets/install-store-ja-JP-light.svg" alt="Microsoft Store · Windows · Node.js 24+ · Git · 入手する" width="260" /></picture></a>
<a href="https://hagicode.com/desktop/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-desktop-ja-JP-dark.svg" />  <img src="./assets/install-desktop-ja-JP-light.svg" alt="Desktop · Windows · macOS · Linux · Node.js 24+ · Git · ダウンロード" width="260" /></picture></a>
<a href="https://hagicode.com/container/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-container-ja-JP-dark.svg" />  <img src="./assets/install-container-ja-JP-light.svg" alt="Container · Docker Compose · Docker のみ · デプロイ" width="260" /></picture></a>
</p>

<p>
  <a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW">Microsoft Store</a>
  ·
  <a href="https://hagicode.com/desktop/">Desktop</a>
  ·
  <a href="https://hagicode.com/container/">Container</a>
</p>

</div>

詳しい手順は[インストールガイド](https://docs.hagicode.com/ja-JP/installation/)をご覧ください。

**2. セットアップ。** [初回起動ウィザード](https://docs.hagicode.com/ja-JP/quick-start/wizard-setup/)を完了し、プロジェクトを 1 つ以上作成します。

**3. セッションを送り出す。** タスクごとに[セッション](https://docs.hagicode.com/ja-JP/quick-start/conversation-session/)を作り、いくつも同時に開始できます。Command View で、実行中のものと回答待ちのものが分かります。小さな作業は Agent に直接任せます。[提案セッション](https://docs.hagicode.com/ja-JP/quick-start/proposal-session/)は、大きな変更やリポジトリをまたぐ変更のための任意の確認ステップです。

- **主要な Agent CLI** を 1 つのワークベンチで利用できます。Claude Code、Codex、GitHub Copilot、OpenCode などに対応しています。一覧は[対応範囲](https://docs.hagicode.com/ja-JP/related-software-installation/ai-agent-cli/)をご覧ください。
- **Windows、macOS、Linux** に対応。デスクトップアプリでも、セルフホストのコンテナでも使えます。
- **コア機能は無料。** Desktop、Container、Microsoft Store は入手方法の違いで、有料プランが 3 つあるわけではありません。
- **並列セッション。** 一つの Agent CLI でも複数の Agent CLI でも、セッションを並べて動かし、質問してきたものにだけ答えます。

## 図面リスト

- [A-100 · 詳細図](#a-100--詳細図)
- [A-200 · 並列セッションの流れ](#a-200--並列セッションの流れ)
- [A-300 · 統合コンポーネント](#a-300--統合コンポーネント)
- [A-310 · npm パッケージ](#a-310--npm-パッケージ)
- [A-320 · 注目プロジェクト](#a-320--注目プロジェクト)
- [A-900 · 改訂とサポート](#a-900--改訂とサポート)

## A-100 · 詳細図

各詳細図はデモプロジェクトの実際のスクリーンショットから切り出したもので、デスクトップ画面ではほぼ原寸で表示されます。小さな配置図が、その部分がウィンドウ全体のどこにあるかを示します。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-1-en-dark.png" />
  <img src="./assets/detail-1-en-light.png" alt="Command View：左に Needs you の一覧、右に返信待ちのタイルが二つ。一つは請求書の端数処理のルール、もう一つは設定画面のダークモードについて尋ねています。" width="100%" />
</picture>

**1 · Command View。** 各セッションがライブタイルになります。実行中のものは進み続け、判断が要るものは返信を待ちます。左の Needs you の一覧がそれらをまとめます。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-2-en-dark.png" />
  <img src="./assets/detail-2-en-light.png" alt="プロジェクトマトリクス：billing-api と orbit-mobile の行、Pending と In Progress の列。各セルにセッションとその状態が並びます。" width="100%" />
</picture>

**2 · プロジェクトマトリクス。** セッションをプロジェクトと状態で並べるので、どのプロジェクトが自分を待っているか一目で分かります。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-3-en-dark.png" />
  <img src="./assets/detail-3-en-light.png" alt="プロジェクト詳細の Git タブ：Orbit Web リポジトリと Super Commit ボタン、変更の種類ごとにまとめた六つの変更ファイル。" width="100%" />
</picture>

**3 · Super Commit。** 現在の変更を読み取り、Conventional Commits に分けて、それぞれ正しいリポジトリにコミットします。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-4-en-dark.png" />
  <img src="./assets/detail-4-en-light.png" alt="Cadence ボード：Nightly dependency check、Weekday code sweep、Use leftover quota などのトリガーが、起動する HagiTask と線で結ばれています。" width="100%" />
</picture>

**4 · Cadence。** トリガーがスケジュールどおり、またはクォータが空いたときに HagiTask を起動します。見張りは不要です。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-5-en-dark.png" />
  <img src="./assets/detail-5-en-light.png" alt="Backlog ボード：To do と In progress の列に、ストーリー、タスク、バグとその担当者や期限が並び、二件がブロックされています。" width="100%" />
</picture>

**5 · Backlog。** ストーリー、タスク、バグを積んでおけば Agent が拾います。翌朝、Command View が完了したものと対応が必要なものを示します。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-6-en-dark.png" />
  <img src="./assets/detail-6-en-light.png" alt="Agents ワークスペース：Agent が OpenCode、Claude Code、Codex ごとにまとめられ、それぞれ使うモデルが表示されています。" width="100%" />
</picture>

**6 · Agent。** 使い慣れた Agent CLI をそのまま使えます。Agent は Agent CLI ごとにまとまり、それぞれにモデルがあり、複数を並べて動かせます。

## A-200 · 並列セッションの流れ

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a200-ja-JP-dark.svg" />
  <img src="./assets/sheet-a200-ja-JP-light.svg" alt="図面 A-200 はある午後を追います。修正、レビュー、ドキュメントの三つを同時に送り出します。Command View には六つのセッションがあり、そのうち二つが回答待ちです。システムのテーマに従うか手動スイッチを追加するかという質問に答えると、セッションは続行します。作業が完了すると、Super Commit が web、api、docs の各リポジトリに一つずつコミットを作ります。" width="740" />
</picture>

1. **タスクを送り出す。** タスクごとにセッションを作ります。複数のセッションが同時に始まり、それぞれ選んだ Agent CLI とモデルで動きます。
2. **全体を一目で。** Command View はすべてのセッションをライブタイルで示し、プロジェクトマトリクスはプロジェクトと状態で並べます。
3. **質問に答える。** 自分が必要なセッションだけが質問し、ほかは動き続けます。
4. **検収してコミット。** 結果を確認し、Super Commit に変更を Conventional Commits へまとめさせ、正しいリポジトリにコミットします。提案の記録は後から参照できます。

小さな作業は Agent に直接任せます。提案は、大きな変更やリポジトリをまたぐ変更のための任意の確認ステップです。

## A-300 · 統合コンポーネント

HagiCode が土台にしている、または接続しているツールです。多くは任意で、必要になったときに有効にできます。設定の「統合」タブに Git、GitHub、TokenMonitor、Code Server がまとまっています。

| 分野 | コンポーネント | HagiCode での役割 |
| --- | --- | --- |
| **エージェントとモデル** | [Agent CLI](https://docs.hagicode.com/ja-JP/related-software-installation/ai-agent-cli/) | Claude Code、Codex、GitHub Copilot、OpenCode などをワークベンチ内で実行します。 |
| **仕様と範囲** | [MonoSpecs](https://docs.hagicode.com/ja-JP/guides/monospecs/) | 複数リポジトリにまたがるリポジトリ間の関係と変更範囲を管理します。 |
| **コードとバージョン管理** | [Git](https://docs.hagicode.com/ja-JP/user-guide/settings/#git) | Git Profile で AI コミットの作成者を明示できます。アクティブなプロジェクトの状態監視は任意です。 |
|  | [GitHub](https://docs.hagicode.com/ja-JP/user-guide/settings/#github) | ローカルの `gh` セッションを使って、セッションの同期と GitHub データのインポートを行います。トークンはメモリ内にのみ保持されます。 |
|  | [code-server](https://docs.hagicode.com/ja-JP/user-guide/settings/#code-server) | ブラウザーで編集する入口。ワークベンチを離れずに変更を仕上げられます。設定画面では構成と状態を読み取り専用で表示します。 |
| **知識と拡張** | [Vault](https://docs.hagicode.com/ja-JP/user-guide/vault/) | 参照リポジトリ、フォルダー、メモを集め、後の作業で再利用できます。 |
|  | [Skills と HagiTask](https://docs.hagicode.com/ja-JP/guides/skills/) | スキルギャラリーを閲覧してスキルをインストールするほか、コミュニティギャラリーから HagiTask プリセットを導入できます。 |
| **入力とフィードバック** | [TokenMonitor](https://docs.hagicode.com/ja-JP/user-guide/settings/#tokenmonitor) | TokenMonitor デスクトップアプリが集計した今日のトークン使用量と費用をステータスバーに表示します。HostHub のアドレスとシークレットを入力すると、ほぼリアルタイムで更新されます。 |
|  | [Doubao 音声入力](https://docs.hagicode.com/ja-JP/guides/voice-recognition/doubao/) | Doubao（豆包）の音声認識で、提案、コメント、セッションメッセージを音声で入力できます。 |

## A-310 · npm パッケージ

| パッケージ | 用途 | npm |
| --- | --- | --- |
| [`@hagicode/cli`](https://www.npmjs.com/package/@hagicode/cli) | ターミナルからプロジェクト、提案、Vault、チャット、AutoTask を管理。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fcli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript`](https://www.npmjs.com/package/@hagicode/hagiscript) | Hagiscript の言語ツールとランタイム管理。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi18n`](https://www.npmjs.com/package/@hagicode/hagi18n) | ロケールリソースの監査、同期、管理。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi18n?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/skillsbase`](https://www.npmjs.com/package/@hagicode/skillsbase) | 管理対象のエージェントスキルリポジトリの初期化と保守。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fskillsbase?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagitask`](https://www.npmjs.com/package/@hagicode/hagitask) | オフラインの HagiTask パッケージスキーマ、検証 API、CLI。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagitask?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript-sdk`](https://www.npmjs.com/package/@hagicode/hagiscript-sdk) | Hagiscript ランタイムとサーバー管理 API の SDK。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript-sdk?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks.js`](https://www.npmjs.com/package/@hagicode/steamworks.js) | Steamworks SDK の Node.js / Electron バインディング: Workshop、実績、統計、クラウド、オーバーレイ、ネットワーク。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks.js?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks-js-cli`](https://www.npmjs.com/package/@hagicode/steamworks-js-cli) | 起動中の Steam クライアント経由で、Steam Workshop のアイテムをターミナルから公開・更新・確認。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks-js-cli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi-release-drafter`](https://www.npmjs.com/package/@hagicode/hagi-release-drafter) | Conventional Commits から次の安定版リリースの下書きを作る複合 GitHub Action。公開はしません。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi-release-drafter?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight`](https://www.npmjs.com/package/@hagicode/hagilight) | HagiCode サイト向けの Astro インテグレーションとコンポーネント。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-core`](https://www.npmjs.com/package/@hagicode/hagilight-core) | HagiCode の Astro・Starlight サイト向けの共有 TypeScript ユーティリティ、コンポーネント、アセット。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-core?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-starlight`](https://www.npmjs.com/package/@hagicode/hagilight-starlight) | HagiCode ドキュメント向けの Starlight プラグインとコンポーネント。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-starlight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-docusaurus`](https://www.npmjs.com/package/@hagicode/hagilight-docusaurus) | HagiCode サイト機能のための Docusaurus プラグイン: フッター、アナリティクス、SEO、サイトマップ、RSS。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-docusaurus?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-mermaid`](https://www.npmjs.com/package/@hagicode/hagilight-mermaid) | HagiCode の見た目で Mermaid を描画するフレームワーク非依存のパッケージ。Astro、Starlight、Docusaurus サイトに対応。 | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-mermaid?logo=npm&color=cb3837&label=npm) |

## A-320 · 注目プロジェクト

| リポジトリ | 内容 |
| --- | --- |
| [site](https://github.com/HagiCode-org/site) | 公式マーケティングサイトと、公開 GitHub のランディングリポジトリ |
| [desktop](https://github.com/HagiCode-org/desktop) | ローカルファーストの HagiCode ワークフロー向けデスクトップクライアント |
| [cli](https://github.com/HagiCode-org/cli) | `hagi` コマンド。ターミナルからプロジェクト、提案、Vault、チャット、AutoTask を管理 |
| [docs](https://github.com/HagiCode-org/docs) | 製品概要とガイドの正本となるドキュメントサイト |

## A-900 · 改訂とサポート

現行版：Desktop Stable v0.1.91（図面発行 2026-12-21）

- [公式サイト](https://hagicode.com/)
- [製品概要](https://docs.hagicode.com/ja-JP/product-overview/)
- [ドキュメント](https://docs.hagicode.com/ja-JP/)
- [ブログ](https://docs.hagicode.com/ja-JP/blog/)
- [GitHub 組織](https://github.com/HagiCode-org)
- [Issues](https://github.com/HagiCode-org/site/issues)
- [AI 代替率計算ツール](https://cost.hagicode.com)

**アドオン**：Plus と DLC の詳細はドキュメントサイトにあります。Steam のメインアプリケーションは終了しています。詳しくは [Steam の提供状況 FAQ](https://docs.hagicode.com/faq/steam-distribution-status/) をご覧ください。[Hagicode Plus](https://docs.hagicode.com/bundles/hagicode-plus/) · [Turbo Engine DLC](https://docs.hagicode.com/dlc/turbo-engine-dlc/)

**複数のエージェントを同時に動かしてみませんか？** HagiCode をインストールし、いつもの Agent CLI をそのまま使って、最初のセッションを送り出しましょう：[hagicode.com](https://hagicode.com/)
