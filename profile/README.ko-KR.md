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
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a001-ko-KR-dark.svg" />
  <img src="./assets/sheet-a001-ko-KR-light.svg" alt="여러 Agent를 동시에 보내고, 당신은 지휘와 검수만 합니다. HagiCode 워크플로: 여러 작업을 동시에 보내고, Command View에서 여러 Agent CLI를 병렬로 추적하고, 내가 답해야 하는 질문에만 답한 뒤, Super Commit으로 검수하고 커밋합니다." width="740" />
</picture>

<p><strong>채팅은 스레드 하나입니다. HagiCode는 그 위의 계층입니다. 여러 세션을 보내고, Command View에서 지켜보고, 내가 필요한 질문에만 답한 뒤, Super Commit으로 검수하고 커밋합니다.</strong></p>

<p>프로젝트 개발을 위한 AI 워크벤치입니다. 이미 쓰는 Agent CLI와 모델을 그대로 연결하고, 여러 세션을 병렬로 실행하며, 판단이 필요한 세션에만 답하면 됩니다.</p>

**1. 실행 환경을 고르세요.**

<p>
<a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-store-ko-KR-dark.svg" />  <img src="./assets/install-store-ko-KR-light.svg" alt="Microsoft Store · Windows · Node.js 24+ · Git · 받기" width="260" /></picture></a>
<a href="https://hagicode.com/desktop/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-desktop-ko-KR-dark.svg" />  <img src="./assets/install-desktop-ko-KR-light.svg" alt="Desktop · Windows · macOS · Linux · Node.js 24+ · Git · 다운로드" width="260" /></picture></a>
<a href="https://hagicode.com/container/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-container-ko-KR-dark.svg" />  <img src="./assets/install-container-ko-KR-light.svg" alt="Container · Docker Compose · Docker만 필요 · 배포" width="260" /></picture></a>
</p>

<p>
  <a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW">Microsoft Store</a>
  ·
  <a href="https://hagicode.com/desktop/">Desktop</a>
  ·
  <a href="https://hagicode.com/container/">Container</a>
</p>

</div>

자세한 절차는 [설치 가이드](https://docs.hagicode.com/ko-KR/installation/)를 참고하세요.

**2. 설정.** [첫 실행 마법사](https://docs.hagicode.com/ko-KR/quick-start/wizard-setup/)를 마치고 프로젝트를 하나 이상 만드세요.

**3. 세션 보내기.** 작업마다 [세션](https://docs.hagicode.com/ko-KR/quick-start/conversation-session/)을 하나씩 만들고 여러 개를 동시에 시작하세요. Command View에서 실행 중인 세션과 답변이 필요한 세션을 구분해 보여 줍니다. 작은 작업은 Agent에게 바로 맡기고, [제안 세션](https://docs.hagicode.com/ko-KR/quick-start/proposal-session/)은 큰 변경이나 여러 저장소에 걸친 변경을 위한 선택적 검토 단계로 씁니다.

- **주요 Agent CLI**를 하나의 워크벤치에서 사용합니다. Claude Code, Codex, GitHub Copilot, OpenCode 등을 지원하며, 전체 목록은 [지원 범위](https://docs.hagicode.com/ko-KR/related-software-installation/ai-agent-cli/)에서 확인하세요.
- **Windows, macOS, Linux**를 지원하며, 데스크톱 앱이나 자체 호스팅 컨테이너로 사용할 수 있습니다.
- **핵심 기능은 무료입니다.** Desktop, Container, Microsoft Store는 받는 방법이 세 가지일 뿐, 유료 요금제가 세 가지가 아닙니다.
- **병렬 세션.** Agent CLI 하나로든 여러 개로든 세션을 나란히 실행하고, 질문하는 세션에만 답합니다.

## 도면 목록

- [A-100 · 상세도](#a-100--상세도)
- [A-200 · 병렬 세션이 진행되는 방식](#a-200--병렬-세션이-진행되는-방식)
- [A-300 · 통합 구성 요소](#a-300--통합-구성-요소)
- [A-310 · npm 패키지](#a-310--npm-패키지)
- [A-320 · 주요 프로젝트](#a-320--주요-프로젝트)
- [A-900 · 개정 및 지원](#a-900--개정-및-지원)

## A-100 · 상세도

각 상세도는 데모 프로젝트의 실제 스크린샷에서 잘라 낸 것으로, 데스크톱 화면에서는 거의 원래 크기로 보입니다. 작은 배치도가 그 부분이 전체 창의 어디인지 표시합니다.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-1-en-dark.png" />
  <img src="./assets/detail-1-en-light.png" alt="Command View: 왼쪽에 Needs you 목록, 오른쪽에 답변을 기다리는 타일 두 개. 하나는 송장 반올림 규칙을, 하나는 설정 화면의 다크 모드를 묻습니다." width="100%" />
</picture>

**1 · Command View.** 세션마다 실시간 타일이 하나씩 있습니다. 실행 중인 세션은 계속 진행하고, 결정이 필요한 세션은 답변을 기다리며, 왼쪽 Needs you 목록이 그 세션들을 모아 줍니다.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-2-en-dark.png" />
  <img src="./assets/detail-2-en-light.png" alt="프로젝트 매트릭스: billing-api와 orbit-mobile 행, Pending과 In Progress 열. 칸마다 세션과 상태가 표시됩니다." width="100%" />
</picture>

**2 · 프로젝트 매트릭스.** 세션을 프로젝트와 상태별로 정리해, 어느 프로젝트가 나를 기다리는지 한눈에 보입니다.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-3-en-dark.png" />
  <img src="./assets/detail-3-en-light.png" alt="프로젝트 상세의 Git 탭: Orbit Web 저장소와 Super Commit 버튼, 변경 유형별로 묶인 변경 파일 여섯 개." width="100%" />
</picture>

**3 · Super Commit.** 현재 변경을 읽어 Conventional Commits로 묶고, 각각 올바른 저장소에 커밋합니다.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-4-en-dark.png" />
  <img src="./assets/detail-4-en-light.png" alt="Cadence 보드: Nightly dependency check, Weekday code sweep, Use leftover quota 같은 트리거가 실행할 HagiTask와 선으로 연결되어 있습니다." width="100%" />
</picture>

**4 · Cadence.** 트리거가 일정에 맞춰, 또는 할당량이 비면 HagiTask를 실행합니다. 지켜볼 필요가 없습니다.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-5-en-dark.png" />
  <img src="./assets/detail-5-en-light.png" alt="Backlog 보드: To do와 In progress 열에 스토리, 작업, 버그와 담당자, 마감일이 있고, 두 항목이 막혀 있습니다." width="100%" />
</picture>

**5 · Backlog.** 스토리, 작업, 버그를 쌓아 두면 Agent가 가져갑니다. 아침에는 Command View가 끝난 것과 내가 필요한 것을 보여 줍니다.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-6-en-dark.png" />
  <img src="./assets/detail-6-en-light.png" alt="Agents 워크스페이스: Agent가 OpenCode, Claude Code, Codex별로 묶여 있고, 각각 사용하는 모델이 표시됩니다." width="100%" />
</picture>

**6 · Agent.** 이미 쓰는 Agent CLI를 그대로 가져오세요. Agent는 Agent CLI별로 묶이고 각자 모델을 가지며, 여러 개를 나란히 실행할 수 있습니다.

## A-200 · 병렬 세션이 진행되는 방식

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a200-ko-KR-dark.svg" />
  <img src="./assets/sheet-a200-ko-KR-light.svg" alt="도면 A-200은 어느 오후를 따라갑니다. 수정, 리뷰, 문서 작업을 함께 보냅니다. Command View에는 세션 여섯 개가 있고 그중 두 개가 답변을 기다립니다. 시스템 테마를 따를지 수동 스위치를 추가할지 묻는 질문에 답하면 세션이 계속 진행됩니다. 작업이 완료되면 Super Commit이 web, api, docs 저장소마다 커밋을 하나씩 만듭니다." width="740" />
</picture>

1. **작업 보내기.** 작업마다 세션을 하나씩 만듭니다. 여러 세션이 함께 시작하고, 각자 고른 Agent CLI와 모델로 실행됩니다.
2. **한눈에 보기.** Command View는 모든 세션을 실시간 타일로 보여 주고, 프로젝트 매트릭스는 프로젝트와 상태별로 정리합니다.
3. **질문에 답하기.** 내가 필요한 세션만 질문하고, 나머지는 계속 실행됩니다.
4. **검수하고 커밋.** 결과를 검토한 뒤 Super Commit이 변경을 Conventional Commits로 묶어 올바른 저장소에 커밋하게 합니다. 제안 기록은 나중에도 볼 수 있습니다.

작은 작업은 Agent에게 바로 맡깁니다. 제안은 큰 변경이나 여러 저장소에 걸친 변경을 위한 선택적 검토 단계입니다.

## A-300 · 통합 구성 요소

HagiCode가 기반으로 삼거나 연결하는 도구입니다. 대부분 선택 사항이며 필요할 때 켤 수 있습니다. 설정의 「통합」 탭에 Git, GitHub, TokenMonitor, Code Server가 모여 있습니다.

| 영역 | 구성 요소 | HagiCode에서 하는 일 |
| --- | --- | --- |
| **에이전트와 모델** | [Agent CLI](https://docs.hagicode.com/ko-KR/related-software-installation/ai-agent-cli/) | Claude Code, Codex, GitHub Copilot, OpenCode 등을 워크벤치 안에서 실행합니다. |
| **사양과 범위** | [MonoSpecs](https://docs.hagicode.com/ko-KR/guides/monospecs/) | 여러 저장소 사이의 관계와 변경 범위를 관리합니다. |
| **코드와 버전 관리** | [Git](https://docs.hagicode.com/ko-KR/user-guide/settings/#git) | Git Profile로 AI 커밋의 작성자를 명확히 지정합니다. 활성 프로젝트의 상태 모니터링은 선택 사항입니다. |
|  | [GitHub](https://docs.hagicode.com/ko-KR/user-guide/settings/#github) | 로컬 `gh` 세션을 재사용해 세션을 동기화하고 GitHub 데이터를 가져옵니다. 토큰은 메모리에만 보관됩니다. |
|  | [code-server](https://docs.hagicode.com/ko-KR/user-guide/settings/#code-server) | 브라우저에서 편집하는 진입점으로, 워크벤치를 떠나지 않고 변경을 마무리할 수 있습니다. 설정 화면에서 구성과 상태를 읽기 전용으로 보여 줍니다. |
| **지식과 확장** | [Vault](https://docs.hagicode.com/ko-KR/user-guide/vault/) | 참조 저장소, 폴더, 노트를 모아 이후 작업에서 재사용합니다. |
|  | [Skills 및 HagiTask](https://docs.hagicode.com/ko-KR/guides/skills/) | 스킬 갤러리에서 스킬을 찾아 설치하거나, 커뮤니티 갤러리에서 HagiTask 프리셋을 설치합니다. |
| **입력과 피드백** | [TokenMonitor](https://docs.hagicode.com/ko-KR/user-guide/settings/#tokenmonitor) | TokenMonitor 데스크톱 앱이 집계한 오늘의 토큰 사용량과 비용을 상태 표시줄에 보여 줍니다. HostHub 주소와 시크릿을 입력하면 거의 실시간으로 갱신됩니다. |
|  | [Doubao 음성 입력](https://docs.hagicode.com/ko-KR/guides/voice-recognition/doubao/) | Doubao(豆包) 음성 인식으로 제안, 댓글, 세션 메시지를 음성으로 입력합니다. |

## A-310 · npm 패키지

| 패키지 | 용도 | npm |
| --- | --- | --- |
| [`@hagicode/cli`](https://www.npmjs.com/package/@hagicode/cli) | 터미널에서 프로젝트, 제안, Vault, 채팅, AutoTask를 관리합니다. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fcli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript`](https://www.npmjs.com/package/@hagicode/hagiscript) | Hagiscript 언어 도구와 런타임 관리. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi18n`](https://www.npmjs.com/package/@hagicode/hagi18n) | 로캘 리소스를 감사, 동기화, 관리합니다. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi18n?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/skillsbase`](https://www.npmjs.com/package/@hagicode/skillsbase) | 관리형 에이전트 스킬 저장소를 초기화하고 유지합니다. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fskillsbase?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagitask`](https://www.npmjs.com/package/@hagicode/hagitask) | 오프라인 HagiTask 패키지 스키마, 검증 API, CLI. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagitask?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript-sdk`](https://www.npmjs.com/package/@hagicode/hagiscript-sdk) | Hagiscript 런타임 및 서버 관리 API용 SDK. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript-sdk?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks.js`](https://www.npmjs.com/package/@hagicode/steamworks.js) | Steamworks SDK용 Node.js 및 Electron 바인딩: Workshop, 업적, 통계, 클라우드, 오버레이, 네트워킹. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks.js?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks-js-cli`](https://www.npmjs.com/package/@hagicode/steamworks-js-cli) | 실행 중인 Steam 클라이언트를 통해 터미널에서 Steam Workshop 항목을 게시, 업데이트, 조회합니다. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks-js-cli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi-release-drafter`](https://www.npmjs.com/package/@hagicode/hagi-release-drafter) | Conventional Commits로 다음 안정 릴리스 초안을 작성하는 복합 GitHub Action. 절대 게시하지 않습니다. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi-release-drafter?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight`](https://www.npmjs.com/package/@hagicode/hagilight) | HagiCode 사이트용 Astro 통합 및 컴포넌트. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-core`](https://www.npmjs.com/package/@hagicode/hagilight-core) | HagiCode의 Astro 및 Starlight 사이트를 위한 공용 TypeScript 유틸리티, 컴포넌트, 에셋. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-core?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-starlight`](https://www.npmjs.com/package/@hagicode/hagilight-starlight) | HagiCode 문서용 Starlight 플러그인과 컴포넌트. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-starlight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-docusaurus`](https://www.npmjs.com/package/@hagicode/hagilight-docusaurus) | HagiCode 사이트 기능용 Docusaurus 플러그인: 푸터, 분석, SEO, 사이트맵, RSS. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-docusaurus?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-mermaid`](https://www.npmjs.com/package/@hagicode/hagilight-mermaid) | HagiCode 스타일의 프레임워크 독립 Mermaid 렌더링. Astro, Starlight, Docusaurus 사이트용. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-mermaid?logo=npm&color=cb3837&label=npm) |

## A-320 · 주요 프로젝트

| 저장소 | 설명 |
| --- | --- |
| [site](https://github.com/HagiCode-org/site) | 공식 마케팅 사이트이자 공개 GitHub 랜딩 저장소 |
| [desktop](https://github.com/HagiCode-org/desktop) | 로컬 우선 HagiCode 워크플로를 위한 데스크톱 클라이언트 |
| [cli](https://github.com/HagiCode-org/cli) | `hagi` 명령. 터미널에서 프로젝트, 제안, Vault, 채팅, AutoTask를 관리 |
| [docs](https://github.com/HagiCode-org/docs) | 제품 개요와 가이드의 기준이 되는 문서 사이트 |

## A-900 · 개정 및 지원

현재 버전: Desktop Stable v0.1.91, 도면 발행 2026-12-21

- [공식 웹사이트](https://hagicode.com/)
- [제품 개요](https://docs.hagicode.com/ko-KR/product-overview/)
- [문서](https://docs.hagicode.com/ko-KR/)
- [블로그](https://docs.hagicode.com/ko-KR/blog/)
- [GitHub 조직](https://github.com/HagiCode-org)
- [이슈](https://github.com/HagiCode-org/site/issues)
- [AI 대체율 계산기](https://cost.hagicode.com)

**부가 콘텐츠**: Plus와 DLC의 자세한 내용은 문서 사이트에 있습니다. Steam 메인 애플리케이션은 종료되었습니다. 자세한 내용은 [Steam 배포 상태 FAQ](https://docs.hagicode.com/faq/steam-distribution-status/)를 참고하세요. [Hagicode Plus](https://docs.hagicode.com/bundles/hagicode-plus/) · [Turbo Engine DLC](https://docs.hagicode.com/dlc/turbo-engine-dlc/)

**여러 에이전트를 동시에 돌려볼 준비가 되셨나요?** HagiCode를 설치하고, 쓰던 Agent CLI를 그대로 연결해 첫 세션을 보내세요: [hagicode.com](https://hagicode.com/)
