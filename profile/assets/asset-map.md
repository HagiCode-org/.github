# Profile Asset Map

This directory stores the assets of `repos/org-github/profile/README*.md`: the drawing sheets and zoomed details built by `scripts/build-sheets.py`, the screenshots they are cut from (`source/`, copied from the `repos/site` homepage showcase), and the Steam artwork copied from `repos/index`. The Steam artwork is no longer referenced by the READMEs (the Steam main application is retired).

Generated assets are rebuilt, never edited by hand: change `scripts/build-sheets.py` or `scripts/sheet_strings.py` and run the generator (see the repository `README.md`). Every locale and both themes share one layout.

## Generated drawing sheets

### sheet-a001-{locale}-{light,dark}.svg
- Theme: Hero sheet A-001: "HagiCode", the subtitle, the Agent CLI inlets (Claude Code, Codex, GitHub Copilot, OpenCode), the four stages as a dimension string (Dispatch, Watch, Answer, Accept) with one note per stage, the title block (HagiCode-org, Desktop Stable v0.8.0, issue date) and the ISSUED FOR USE stamp.
- Source: `scripts/build-sheets.py` (`hero()`), strings from `scripts/sheet_strings.py`. 740x502 viewBox.
- Notes: The stamp presses in once (CSS scale, no opacity change), disabled under `prefers-reduced-motion`. Lettering is outlined to paths, so there is no live text.

### install-{store,desktop}-{locale}-{light,dark}.svg
- Theme: Install tabs under the hero: name, platform, what the host needs, call to action.
- Source: `scripts/build-sheets.py` (`install_tab()`). 360x184 viewBox, transparent outside the tab. Shown at `width="260"` inside a link; the READMEs repeat the two links as text. The Container tab was removed on 2026-12-22 (install path retired on the site and docs).

### sheet-a200-{locale}-{light,dark}.svg
- Theme: Flow sheet A-200. One afternoon of parallel sessions ("a fix, a review and a doc"): three tasks dispatched together, a Command View wall of six sessions with two needing you, one question answered (follow the system theme or add a manual switch), then Completed (AS-BUILT) and Super Commit with one commit per repository (web, api, docs).
- Source: `scripts/build-sheets.py` (`flow()`). Replaces the former `session-statuses-*` and `super-commit-*` diagrams. `web`, `api` and `docs` are neutral placeholder names.

### detail-{1..6}-{en,zh}-{light,dark}.png
- Theme: Sheet A-100 details. Each PNG has a 320x180 key plan of the whole screenshot with the cropped region marked, and the crop scaled to 1120 px wide so its text reads near 1:1 in the README column (GitHub has no lightbox). `zh` is used by `README.zh-CN.md`; every other locale uses `en`.
- Source: `scripts/build-sheets.py` (`details()`, crop boxes in `DETAILS`), cut from `source/<key>-<lang>-<theme>.avif`. Saved as 256-colour PNGs (median cut, no dither). Each PNG records its source and crop in a `Source` text chunk.

| Detail | Source key | Crop box (x0, y0, x1, y1) |
| --- | --- | --- |
| 1 · Command View | `command-wall` | 45, 85, 870, 430 |
| 2 · Project matrix | `project-matrix` | 55, 80, 890, 470 |
| 3 · Super Commit | `git-management` | 1010, 105, 1895, 660 |
| 4 · Cadence | `cadence` | 630, 235, 1335, 660 |
| 5 · Backlog | `backlog` | 335, 130, 1105, 700 |
| 6 · Agents | `agent-roster` | 500, 280, 1200, 665 |

## Screenshots (crop sources)

### source/{key}-{en,zh}-{light,dark}.avif
- Theme: The hagicode.com homepage showcase captures of a demo project: Command View wall, project matrix, Git management (Super Commit), Cadence, Backlog and the Agents roster, in English and Simplified Chinese, light and dark (24 files).
- Source: `repos/site/src/assets/img/home/showcase/<same name>`, copied unchanged at site commit 2f260955 (2026-12-20). Not shown in the READMEs directly.

## Kept, not referenced

### workspace-overview.png
- Theme: Workbench overview: session board, quick actions and repository status (refreshed 2026-11-27). Removed from the README in the drawing-set redesign: at full width its text is unreadable.
- Source: `repos/docs/src/content/docs/img/user-guide/workbench/01-workbench-overview.avif`, converted to PNG (1920x1080)

### gamified-feedback.png
- Theme: Achievements and long-running workflow feedback (refreshed 2026-11-27)
- Source: `repos/docs/src/content/docs/img/screenshots/product/achievements/original.avif`, converted to PNG (1920x1080)

### skills-gallery.png
- Theme: Searchable, installable Skills (Gallery tab, refreshed 2026-11-27)
- Source: `repos/docs/src/content/docs/img/screenshots/product/skills-gallery/original.avif`, converted to PNG (1920x1080)

### tour-vault-browser.png
- Theme: Vault browser with registered vaults, a folder tree and a Markdown note
- Source: `repos/docs/src/content/docs/img/screenshots/product/vault-browser/original.avif`, converted to PNG (1920x1080)

### omniroute-routing.png
- Theme: Retired integration settings screenshot. The integration is no longer a supported HagiCode component. Kept as a historical asset.
- Source: `repos/site/src/assets/img/readme-sync/omniroute-routing.png`

### steam/hagicode-wide-capsule.png
- Theme: Steam lineup preview banner
- Source: `repos/index/src/assets/steam/hagicode/1232x706.png`

### steam/hagicode-store-capsule.png
- Theme: HagiCode compact Steam lineup row
- Source: `repos/index/src/assets/steam/hagicode/462x174.png`

### steam/hagicode-plus-store-capsule.png
- Theme: Hagicode Plus compact Steam lineup row
- Source: `repos/index/src/assets/steam/hagicode-plus/hagicode-plus-462x174.png`

### steam/turbo-engine-store-capsule.png
- Theme: Turbo Engine compact Steam lineup row
- Source: `repos/index/src/assets/steam/turboEngine/hagicode-turbo-engine-promo-462x174.png`

## Removed in the drawing-set redesign (2026-12-21)

`hero-flow-*`, `session-statuses-*` and `super-commit-*` SVGs (replaced by the A-001 and A-200 sheets), the Codex banners `art-repos-workbench.png` and `art-agent-hub.png`, and the first build's single-language `detail-{1..6}-{light,dark}.png` (never committed). The first build's crop sources `create-proposal.png`, `proposal-workflow.png`, `tour-session-board.png`, `tour-conversation-session.png`, `tour-monospecs-git.png` and `tour-agents-workspace.png` (proposal-first story, copied from `repos/docs`) were deleted when the details moved to the site showcase. They remain in git history.
