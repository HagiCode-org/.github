# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

- Developers who land on github.com/HagiCode-org, usually from a link, a package page or a search, and decide within a minute whether HagiCode is worth installing.
- Developers already using HagiCode or its open-source tools who come to find a repository, an npm package, the docs or the issue tracker.
- Both audiences matter equally on this page (confirmed 2026-12-21).

## Product Purpose

HagiCode is an AI workbench for project development. A chat is one thread; HagiCode is the layer above it: dispatch many sessions on the Agent CLIs you already use, watch them in Command View, answer only the sessions that need you, then accept and commit with Super Commit. Success for this page: a newcomer understands that promise and reaches the installer; a returning developer reaches the repository or package they came for.

## Positioning

- It runs the Agent CLIs and models people already use (Claude Code, Codex, GitHub Copilot, OpenCode and more) inside one workbench; the CLI and the model are chosen separately.
- Multi-agent operation is the story (aligned with the hagicode.com homepage, 2026-12-21): several sessions run in parallel, Command View and the project matrix show them, and only the sessions that need a decision ask.
- Small jobs go straight to an agent. A proposal is an optional gate for large or cross-repository changes, not the main path; OpenSpec and the former Understand / Scope / Execute / Review framing are retired from this page.
- Cadence (triggers that start HagiTasks on a schedule or when quota frees up) and Backlog (stories, tasks and bugs queued for agents) keep work moving without someone watching.
- MonoSpecs manages repository relationships across several repositories; Super Commit groups changes into Conventional Commits in the right repositories.

## Operating Context

Windows, macOS and Linux with the desktop app; on Windows also as a Microsoft Store app. Both need Node.js 24+ and Git on the host. The self-hosted container is no longer an install path: hagicode.com retired its container page and docs.hagicode.com lists only Store and Desktop (2026-12-22), so the profile does not promote it.

## Capabilities and Constraints

- Core features are free. Desktop and Microsoft Store are two ways to get HagiCode, not paid tiers. Paid add-ons: Hagicode Plus, Turbo Engine DLC (Microsoft Store, one-time purchase).
- The Steam main application is retired; its art in `profile/assets/steam/` is not to be used.
- The page is GitHub-rendered Markdown and HTML (no CSS, no JS); visuals are images only (PNG, SVG with internal CSS), light/dark switched by `<picture>` and `prefers-color-scheme`.
- The profile must keep real product screenshots, the full npm package table and the integrated components table (confirmed 2026-12-21). The add-ons section may move to the docs site.
- 10 locales (en, zh-CN, zh-Hant, ja-JP, ko-KR, de-DE, fr-FR, es-ES, pt-BR, ru-RU) share one structure and one set of pictures, with text per locale.

## Brand Commitments

- Name: HagiCode (organization HagiCode-org). Brand colors from the site: light `#0080FF`, dark `#00D4FF`.
- Voice: plain, factual, no hype; the page states what the product does and links to the docs for detail.

## Evidence on Hand

- Product screenshots from the hagicode.com homepage showcase (Command View, project matrix, Git management, Cadence, Backlog, Agents), English and Simplified Chinese, light and dark (`profile/assets/source/`, sources in `profile/assets/asset-map.md`).
- Released version: Desktop Stable v0.8.0 (stable channel of https://index.hagicode.com/desktop/index.json, release https://github.com/HagiCode-org/desktop/releases/tag/v0.8.0; checked 2026-12-22). 14 published npm packages under `@hagicode/`.
- Links: hagicode.com, docs.hagicode.com, Microsoft Store listing 9N3PM0N3SVDW, cost.hagicode.com.
- No testimonials, user counts, star counts, benchmarks or customer logos exist; none may be invented.

## Product Principles

1. Many sessions, one person: the user directs and accepts; agents do the running.
2. Interrupt only when needed: a session asks only when it needs a decision.
3. Bring your own tools: no lock-in to one CLI or model.
4. Accept before commit: results are reviewed, then committed per repository with a trail that stays readable.
