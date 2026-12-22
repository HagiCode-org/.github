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
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a001-de-DE-dark.svg" />
  <img src="./assets/sheet-a001-de-DE-light.svg" alt="Mehrere Agents parallel losschicken, du steuerst und nimmst ab. HagiCode-Ablauf: mehrere Aufgaben gleichzeitig losschicken, viele Agent-CLIs parallel in der Command View verfolgen, nur die Fragen beantworten, die dich brauchen, und das Ergebnis mit Super Commit abnehmen und committen." width="740" />
</picture>

<p><strong>Ein Chat ist ein einzelner Strang. HagiCode ist die Ebene darüber: viele Sitzungen losschicken, in der Command View beobachten, nur die nötigen Fragen beantworten und mit Super Commit abnehmen und committen.</strong></p>

<p>Ein KI-Arbeitsplatz für die Projektentwicklung. Nutze deine vorhandenen Agent-CLIs und Modelle weiter, lass viele Sitzungen parallel laufen und beantworte nur die, die dich wirklich brauchen.</p>

**1. Wähle, wo HagiCode läuft.**

<p>
<a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-store-de-DE-dark.svg" />  <img src="./assets/install-store-de-DE-light.svg" alt="Microsoft Store · Windows · Node.js 24+ · Git · Herunterladen" width="260" /></picture></a>
<a href="https://hagicode.com/desktop/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-desktop-de-DE-dark.svg" />  <img src="./assets/install-desktop-de-DE-light.svg" alt="Desktop · Windows · macOS · Linux · Node.js 24+ · Git · Herunterladen" width="260" /></picture></a>
<a href="https://hagicode.com/container/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-container-de-DE-dark.svg" />  <img src="./assets/install-container-de-DE-light.svg" alt="Container · Docker Compose · Nur Docker · Bereitstellen" width="260" /></picture></a>
</p>

<p>
  <a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW">Microsoft Store</a>
  ·
  <a href="https://hagicode.com/desktop/">Desktop</a>
  ·
  <a href="https://hagicode.com/container/">Container</a>
</p>

</div>

Schritt-für-Schritt-Anleitungen findest du im [Installationsleitfaden](https://docs.hagicode.com/de-DE/installation/).

**2. Einrichten.** Schließe den [Einrichtungsassistenten](https://docs.hagicode.com/de-DE/quick-start/wizard-setup/) beim ersten Start ab und lege mindestens ein Projekt an.

**3. Sitzungen losschicken.** Gib jeder Aufgabe eine eigene [Sitzung](https://docs.hagicode.com/de-DE/quick-start/conversation-session/) und starte mehrere auf einmal; die Command View zeigt, welche laufen und welche dich brauchen. Kleine Aufgaben gehen direkt an einen Agent; eine [Vorschlagssitzung](https://docs.hagicode.com/de-DE/quick-start/proposal-session/) ist eine optionale Schranke für große oder Repository-übergreifende Änderungen.

- **Gängige Agent-CLIs** in einer Workbench, etwa Claude Code, Codex, GitHub Copilot, OpenCode und weitere. Die ganze Liste steht unter [unterstützte Tools](https://docs.hagicode.com/de-DE/related-software-installation/ai-agent-cli/).
- **Windows, macOS und Linux**, als Desktop-App oder als selbst gehosteter Container.
- **Kostenlose Kernfunktionen.** Desktop, Container und Microsoft Store sind drei Wege, HagiCode zu bekommen, keine drei Bezahlstufen.
- **Parallele Sitzungen.** Lass mehrere Sitzungen nebeneinander laufen, mit einem Agent-CLI oder mehreren, und beantworte nur die, die fragen.

## Blattverzeichnis

- [A-100 · Details](#a-100--details)
- [A-200 · So laufen parallele Sitzungen](#a-200--so-laufen-parallele-sitzungen)
- [A-300 · Integrierte Komponenten](#a-300--integrierte-komponenten)
- [A-310 · npm-Pakete](#a-310--npm-pakete)
- [A-320 · Ausgewählte Projekte](#a-320--ausgewählte-projekte)
- [A-900 · Revisionen und Support](#a-900--revisionen-und-support)

## A-100 · Details

Jedes Detail ist ein Ausschnitt aus einem echten Screenshot eines Demo-Projekts und erscheint auf einem Desktop-Bildschirm in nahezu Originalgröße. Der kleine Übersichtsplan zeigt, wo der Ausschnitt im ganzen Fenster liegt.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-1-en-dark.png" />
  <img src="./assets/detail-1-en-light.png" alt="Command View: links die Liste Needs you, rechts zwei Kacheln, die auf eine Antwort warten: eine fragt nach der Rundungsregel für Rechnungen, eine nach dem Dark Mode für die Einstellungsseite." width="100%" />
</picture>

**1 · Command View.** Jede Sitzung ist eine Live-Kachel. Laufende arbeiten weiter, was eine Entscheidung braucht, wartet auf deine Antwort, und die Liste Needs you links sammelt sie.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-2-en-dark.png" />
  <img src="./assets/detail-2-en-light.png" alt="Projektmatrix: Zeilen für billing-api und orbit-mobile, Spalten Pending und In Progress, jede Zelle mit ihren Sitzungen und deren Status." width="100%" />
</picture>

**2 · Projektmatrix.** Sitzungen nach Projekt und Status sortiert, sodass du auf einen Blick siehst, welches Projekt auf dich wartet.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-3-en-dark.png" />
  <img src="./assets/detail-3-en-light.png" alt="Projektdetails, Tab Git: das Repository Orbit Web mit der Schaltfläche Super Commit und sechs geänderten Dateien, nach Änderungsart gruppiert." width="100%" />
</picture>

**3 · Super Commit.** Liest deine aktuellen Änderungen und gruppiert sie zu Conventional Commits, jeweils im richtigen Repository.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-4-en-dark.png" />
  <img src="./assets/detail-4-en-light.png" alt="Cadence-Board: Auslöser wie Nightly dependency check, Weekday code sweep und Use leftover quota, verbunden mit den HagiTasks, die sie starten." width="100%" />
</picture>

**4 · Cadence.** Auslöser starten HagiTasks nach deinem Zeitplan oder bei freiem Kontingent, ohne dass jemand zusieht.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-5-en-dark.png" />
  <img src="./assets/detail-5-en-light.png" alt="Backlog-Board: Spalten To do und In progress mit Storys, Aufgaben und Bugs, ihren Verantwortlichen und Fälligkeiten, darunter zwei blockierte Einträge." width="100%" />
</picture>

**5 · Backlog.** Leg Storys, Aufgaben und Bugs ab, damit Agents sie übernehmen. Am Morgen zeigt die Command View, was fertig ist und was dich braucht.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-6-en-dark.png" />
  <img src="./assets/detail-6-en-light.png" alt="Agents-Arbeitsbereich: Agents gruppiert nach OpenCode, Claude Code und Codex, jeder mit seinem Modell." width="100%" />
</picture>

**6 · Agents.** Bring die Agent-CLIs mit, die du schon nutzt. Agents sind nach Agent-CLI gruppiert, jeder hat sein eigenes Modell, und mehrere laufen nebeneinander.

## A-200 · So laufen parallele Sitzungen

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a200-de-DE-dark.svg" />
  <img src="./assets/sheet-a200-de-DE-light.svg" alt="Blatt A-200 folgt einem Nachmittag. Ein Fix, ein Review und ein Dokument werden gemeinsam losgeschickt. Die Command View zeigt sechs Sitzungen, zwei davon brauchen dich. Eine Frage, dem Systemdesign folgen oder einen manuellen Schalter anbieten, wird beantwortet, und die Sitzung läuft weiter. Ist die Arbeit abgeschlossen, erstellt Super Commit in jedem Repository einen Commit: web, api und docs." width="740" />
</picture>

1. **Aufgaben losschicken.** Jede Aufgabe bekommt eine eigene Sitzung. Mehrere Sitzungen starten zugleich, jede mit dem Agent-CLI und Modell deiner Wahl.
2. **Alles im Blick.** Die Command View zeigt jede Sitzung als Live-Kachel, die Projektmatrix sortiert sie nach Projekt und Status.
3. **Fragen beantworten.** Nur die Sitzungen, die dich brauchen, fragen nach; der Rest läuft weiter.
4. **Abnehmen und committen.** Prüfe die Ergebnisse und lass Super Commit die Änderungen zu Conventional Commits in den richtigen Repositories gruppieren. Die Vorschlagsprotokolle bleiben für später erhalten.

Kleine Aufgaben gehen direkt an einen Agent. Ein Vorschlag ist eine optionale Schranke für große oder Repository-übergreifende Änderungen.

## A-300 · Integrierte Komponenten

Werkzeuge, auf denen HagiCode aufbaut oder mit denen es sich verbindet. Die meisten sind optional und lassen sich bei Bedarf einschalten. Im Tab Einstellungen → Integration findest du Git, GitHub, TokenMonitor und Code Server.

| Bereich | Komponente | Aufgabe in HagiCode |
| --- | --- | --- |
| **Agenten und Modelle** | [Agent-CLIs](https://docs.hagicode.com/de-DE/related-software-installation/ai-agent-cli/) | Claude Code, Codex, GitHub Copilot, OpenCode und weitere laufen direkt in der Workbench. |
| **Spezifikation und Umfang** | [MonoSpecs](https://docs.hagicode.com/de-DE/guides/monospecs/) | Verwaltet Beziehungen zwischen Repositories und den Änderungsumfang über mehrere Repositories hinweg. |
| **Code und Versionskontrolle** | [Git](https://docs.hagicode.com/de-DE/user-guide/settings/#git) | Git-Profile geben KI-Commits einen eindeutigen Autor. Optionale Statusüberwachung aktiver Projekte. |
|  | [GitHub](https://docs.hagicode.com/de-DE/user-guide/settings/#github) | Nutzt deine lokale `gh`-Sitzung, um Sitzungen zu synchronisieren und GitHub-Daten zu importieren. Das Token bleibt nur im Arbeitsspeicher. |
|  | [code-server](https://docs.hagicode.com/de-DE/user-guide/settings/#code-server) | Einstieg zum Bearbeiten im Browser, damit du eine Änderung abschließen kannst, ohne die Workbench zu verlassen. Die Einstellungen zeigen Konfiguration und Status schreibgeschützt an. |
| **Wissen und Erweiterungen** | [Vault](https://docs.hagicode.com/de-DE/user-guide/vault/) | Sammelt Referenz-Repositories, Ordner und Notizen zur Wiederverwendung in späteren Aufgaben. |
|  | [Skills & HagiTask](https://docs.hagicode.com/de-DE/guides/skills/) | Die Skills-Galerie durchsuchen und Skills installieren oder HagiTask-Presets aus der Community-Galerie einrichten. |
| **Eingabe und Feedback** | [TokenMonitor](https://docs.hagicode.com/de-DE/user-guide/settings/#tokenmonitor) | Zeigt in der Statusleiste den heutigen Token-Verbrauch und die Kosten aus der TokenMonitor-Desktop-App. Mit HostHub-Adresse und -Geheimnis wird fast in Echtzeit aktualisiert. |
|  | [Doubao-Spracheingabe](https://docs.hagicode.com/de-DE/guides/voice-recognition/doubao/) | Vorschläge, Kommentare und Sitzungsnachrichten per Doubao-Spracherkennung (豆包) diktieren. |

## A-310 · npm-Pakete

| Paket | Wofür | npm |
| --- | --- | --- |
| [`@hagicode/cli`](https://www.npmjs.com/package/@hagicode/cli) | Projekte, Vorschläge, Vaults, Chat und AutoTask im Terminal verwalten. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fcli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript`](https://www.npmjs.com/package/@hagicode/hagiscript) | Hagiscript-Sprachwerkzeuge und Laufzeitverwaltung. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi18n`](https://www.npmjs.com/package/@hagicode/hagi18n) | Locale-Ressourcen prüfen, synchronisieren und verwalten. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi18n?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/skillsbase`](https://www.npmjs.com/package/@hagicode/skillsbase) | Verwaltete Agent-Skills-Repositories anlegen und pflegen. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fskillsbase?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagitask`](https://www.npmjs.com/package/@hagicode/hagitask) | Offline-Schemas für HagiTask-Pakete, Validierungs-API und CLI. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagitask?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript-sdk`](https://www.npmjs.com/package/@hagicode/hagiscript-sdk) | SDK für die Runtime- und Server-Verwaltungs-APIs von Hagiscript. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript-sdk?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks.js`](https://www.npmjs.com/package/@hagicode/steamworks.js) | Node.js- und Electron-Bindings für das Steamworks SDK: Workshop, Erfolge, Statistiken, Cloud, Overlay, Netzwerk. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks.js?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks-js-cli`](https://www.npmjs.com/package/@hagicode/steamworks-js-cli) | Steam-Workshop-Einträge über den laufenden Steam-Client im Terminal veröffentlichen, aktualisieren und prüfen. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks-js-cli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi-release-drafter`](https://www.npmjs.com/package/@hagicode/hagi-release-drafter) | Composite-GitHub-Action, die aus Conventional Commits den nächsten stabilen Release entwirft; veröffentlicht nie selbst. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi-release-drafter?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight`](https://www.npmjs.com/package/@hagicode/hagilight) | Astro-Integrationen und Komponenten für HagiCode-Websites. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-core`](https://www.npmjs.com/package/@hagicode/hagilight-core) | Gemeinsame TypeScript-Hilfsfunktionen, Komponenten und Assets für Astro- und Starlight-Websites von HagiCode. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-core?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-starlight`](https://www.npmjs.com/package/@hagicode/hagilight-starlight) | Starlight-Plugin und Komponenten für die HagiCode-Dokumentation. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-starlight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-docusaurus`](https://www.npmjs.com/package/@hagicode/hagilight-docusaurus) | Docusaurus-Plugin für HagiCode-Website-Funktionen: Footer, Analytics, SEO, Sitemap, RSS. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-docusaurus?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-mermaid`](https://www.npmjs.com/package/@hagicode/hagilight-mermaid) | Framework-unabhängiges Mermaid-Rendering im HagiCode-Look für Astro-, Starlight- und Docusaurus-Websites. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-mermaid?logo=npm&color=cb3837&label=npm) |

## A-320 · Ausgewählte Projekte

| Repository | Inhalt |
| --- | --- |
| [site](https://github.com/HagiCode-org/site) | Offizielle Marketingseite und öffentliches GitHub-Landing-Repository |
| [desktop](https://github.com/HagiCode-org/desktop) | Desktop-Client für lokale HagiCode-Workflows |
| [cli](https://github.com/HagiCode-org/cli) | Der Befehl `hagi`: Projekte, Vorschläge, Vaults, Chat und AutoTask im Terminal verwalten |
| [docs](https://github.com/HagiCode-org/docs) | Dokumentationsseite mit dem maßgeblichen Produktüberblick und den Anleitungen |

## A-900 · Revisionen und Support

Aktuelle Revision: Desktop Stable v0.1.91, Blätter ausgegeben am 2026-12-21.

- [Website](https://hagicode.com/)
- [Produktüberblick](https://docs.hagicode.com/de-DE/product-overview/)
- [Dokumentation](https://docs.hagicode.com/de-DE/)
- [Blog](https://docs.hagicode.com/de-DE/blog/)
- [GitHub-Organisation](https://github.com/HagiCode-org)
- [Issues](https://github.com/HagiCode-org/site/issues)
- [KI-Ersatzrechner](https://cost.hagicode.com)

**Erweiterungen**: Details zu Plus und DLC findest du auf der Dokumentationsseite. Die Steam-Hauptanwendung wurde eingestellt; siehe die [FAQ zum Steam-Status](https://docs.hagicode.com/faq/steam-distribution-status/). [Hagicode Plus](https://docs.hagicode.com/bundles/hagicode-plus/) · [Turbo Engine DLC](https://docs.hagicode.com/dlc/turbo-engine-dlc/)

**Bereit, mehrere Agents gleichzeitig laufen zu lassen?** Installiere HagiCode, bring dein vorhandenes Agent-CLI mit und schick die ersten Sitzungen los: [hagicode.com](https://hagicode.com/).
