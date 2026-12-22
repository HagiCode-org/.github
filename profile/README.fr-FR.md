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
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a001-fr-FR-dark.svg" />
  <img src="./assets/sheet-a001-fr-FR-light.svg" alt="Lancer plusieurs agents en parallèle : vous dirigez et vous validez. Parcours HagiCode : lancer plusieurs tâches à la fois, suivre plusieurs CLI d'agents en parallèle dans Command View, ne répondre qu'aux questions qui vous concernent, puis valider et commiter avec Super Commit." width="740" />
</picture>

<p><strong>Un chat est un seul fil. HagiCode est la couche au-dessus : lancer plusieurs sessions, les suivre dans Command View, ne répondre qu'aux questions qui vous concernent, puis valider et commiter avec Super Commit.</strong></p>

<p>Un espace de travail IA pour le développement de projets. Gardez les CLI d'agents et les modèles que vous utilisez déjà, lancez plusieurs sessions en parallèle et ne répondez qu'à celles qui ont besoin de vous.</p>

**1. Choisissez où l'exécuter.**

<p>
<a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-store-fr-FR-dark.svg" />  <img src="./assets/install-store-fr-FR-light.svg" alt="Microsoft Store · Windows · Node.js 24+ · Git · Obtenir" width="260" /></picture></a>
<a href="https://hagicode.com/desktop/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-desktop-fr-FR-dark.svg" />  <img src="./assets/install-desktop-fr-FR-light.svg" alt="Desktop · Windows · macOS · Linux · Node.js 24+ · Git · Télécharger" width="260" /></picture></a>
<a href="https://hagicode.com/container/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-container-fr-FR-dark.svg" />  <img src="./assets/install-container-fr-FR-light.svg" alt="Container · Docker Compose · Docker uniquement · Déployer" width="260" /></picture></a>
</p>

<p>
  <a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW">Microsoft Store</a>
  ·
  <a href="https://hagicode.com/desktop/">Desktop</a>
  ·
  <a href="https://hagicode.com/container/">Container</a>
</p>

</div>

Les instructions détaillées se trouvent dans le [guide d'installation](https://docs.hagicode.com/fr-FR/installation/).

**2. Configurer.** Terminez l'[assistant de premier lancement](https://docs.hagicode.com/fr-FR/quick-start/wizard-setup/) et créez au moins un projet.

**3. Lancer des sessions.** Donnez à chaque tâche sa propre [session](https://docs.hagicode.com/fr-FR/quick-start/conversation-session/) et lancez-en plusieurs à la fois ; Command View montre celles qui tournent et celles qui ont besoin de vous. Les petites tâches vont directement à un agent ; une [session de proposition](https://docs.hagicode.com/fr-FR/quick-start/proposal-session/) est un garde-fou facultatif pour les changements importants ou multi-dépôts.

- **Les principaux Agent CLI** dans un seul atelier : Claude Code, Codex, GitHub Copilot, OpenCode, et d'autres. Voir la [liste des outils pris en charge](https://docs.hagicode.com/fr-FR/related-software-installation/ai-agent-cli/).
- **Windows, macOS et Linux**, en application de bureau ou en conteneur auto-hébergé.
- **Fonctions principales gratuites.** Desktop, Container et Microsoft Store sont trois façons d'obtenir HagiCode, pas trois offres payantes.
- **Sessions en parallèle.** Faites tourner plusieurs sessions côte à côte, sur un ou plusieurs Agent CLI, et ne répondez qu'à celles qui posent une question.

## Liste des planches

- [A-100 · Détails](#a-100--détails)
- [A-200 · Comment tournent les sessions en parallèle](#a-200--comment-tournent-les-sessions-en-parallèle)
- [A-300 · Composants intégrés](#a-300--composants-intégrés)
- [A-310 · Paquets npm](#a-310--paquets-npm)
- [A-320 · Projets en vedette](#a-320--projets-en-vedette)
- [A-900 · Révisions et support](#a-900--révisions-et-support)

## A-100 · Détails

Chaque détail est un recadrage d'une vraie capture d'écran d'un projet de démonstration, affiché presque en taille réelle sur un écran d'ordinateur. Le petit plan indique où se trouve la zone dans la fenêtre entière.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-1-en-dark.png" />
  <img src="./assets/detail-1-en-light.png" alt="Command View : la liste Needs you à gauche, et deux tuiles en attente de réponse, l'une sur la règle d'arrondi des factures, l'autre sur le mode sombre de l'écran des réglages." width="100%" />
</picture>

**1 · Command View.** Chaque session est une tuile en direct. Celles qui tournent continuent ; celles qui ont besoin d'une décision attendent votre réponse, et la liste Needs you à gauche les rassemble.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-2-en-dark.png" />
  <img src="./assets/detail-2-en-light.png" alt="Matrice des projets : lignes billing-api et orbit-mobile, colonnes Pending et In Progress, chaque case listant ses sessions et leur état." width="100%" />
</picture>

**2 · Matrice des projets.** Les sessions sont rangées par projet et par état : vous voyez d'un coup d'œil quel projet vous attend.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-3-en-dark.png" />
  <img src="./assets/detail-3-en-light.png" alt="Détails du projet, onglet Git : le dépôt Orbit Web avec le bouton Super Commit et six fichiers modifiés regroupés par type de changement." width="100%" />
</picture>

**3 · Super Commit.** Lit vos changements en cours et les regroupe en Conventional Commits, chacun dans le bon dépôt.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-4-en-dark.png" />
  <img src="./assets/detail-4-en-light.png" alt="Tableau Cadence : des déclencheurs comme Nightly dependency check, Weekday code sweep et Use leftover quota, reliés aux HagiTasks qu'ils lancent." width="100%" />
</picture>

**4 · Cadence.** Les déclencheurs lancent les HagiTasks selon votre calendrier ou quand du quota se libère, sans surveillance.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-5-en-dark.png" />
  <img src="./assets/detail-5-en-light.png" alt="Tableau Backlog : colonnes To do et In progress avec des stories, des tâches et des bugs, leurs responsables et échéances, dont deux éléments bloqués." width="100%" />
</picture>

**5 · Backlog.** Déposez stories, tâches et bugs pour que les agents s'en chargent. Le matin, Command View montre ce qui est terminé et ce qui a besoin de vous.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-6-en-dark.png" />
  <img src="./assets/detail-6-en-light.png" alt="Espace Agents : les agents regroupés sous OpenCode, Claude Code et Codex, chacun avec son modèle." width="100%" />
</picture>

**6 · Agents.** Gardez les Agent CLI que vous utilisez déjà. Les agents sont regroupés par Agent CLI, chacun avec son modèle, et plusieurs tournent côte à côte.

## A-200 · Comment tournent les sessions en parallèle

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a200-fr-FR-dark.svg" />
  <img src="./assets/sheet-a200-fr-FR-light.svg" alt="La planche A-200 suit un après-midi. Un correctif, une revue et une doc sont lancés ensemble. Command View affiche six sessions, dont deux ont besoin de vous. Une question, suivre le thème du système ou ajouter un interrupteur manuel, reçoit sa réponse et la session reprend. Une fois le travail terminé, Super Commit crée un commit dans chaque dépôt : web, api et docs." width="740" />
</picture>

1. **Lancer les tâches.** Chaque tâche a sa session. Plusieurs sessions démarrent ensemble, chacune avec l'Agent CLI et le modèle de votre choix.
2. **Tout voir d'un coup.** Command View affiche chaque session comme une tuile en direct, et la matrice des projets les range par projet et par état.
3. **Répondre aux questions.** Seules les sessions qui ont besoin de vous posent une question ; les autres continuent.
4. **Valider et commiter.** Vérifiez les résultats, puis laissez Super Commit regrouper les changements en Conventional Commits dans les bons dépôts. Les traces des propositions restent disponibles.

Les petites tâches vont directement à un agent. Une proposition est un garde-fou facultatif pour les changements importants ou multi-dépôts.

## A-300 · Composants intégrés

Les outils sur lesquels HagiCode s'appuie ou auxquels il se connecte. La plupart sont facultatifs et s'activent au besoin. L'onglet Paramètres → Intégration regroupe Git, GitHub, TokenMonitor et Code Server.

| Domaine | Composant | Rôle dans HagiCode |
| --- | --- | --- |
| **Agents et modèles** | [Agent CLI](https://docs.hagicode.com/fr-FR/related-software-installation/ai-agent-cli/) | Claude Code, Codex, GitHub Copilot, OpenCode et d'autres s'exécutent dans l'atelier. |
| **Spécifications et périmètre** | [MonoSpecs](https://docs.hagicode.com/fr-FR/guides/monospecs/) | Gère les relations entre dépôts et le périmètre des changements sur plusieurs dépôts. |
| **Code et gestion de versions** | [Git](https://docs.hagicode.com/fr-FR/user-guide/settings/#git) | Les profils Git donnent un auteur explicite aux commits IA. Surveillance de l'état des projets actifs en option. |
|  | [GitHub](https://docs.hagicode.com/fr-FR/user-guide/settings/#github) | Réutilise votre session `gh` locale pour synchroniser les sessions et importer des données GitHub. Le jeton reste uniquement en mémoire. |
|  | [code-server](https://docs.hagicode.com/fr-FR/user-guide/settings/#code-server) | Point d'entrée d'édition dans le navigateur, pour terminer une modification sans quitter l'atelier. Les paramètres affichent sa configuration et son état, en lecture seule. |
| **Connaissances et extensions** | [Vault](https://docs.hagicode.com/fr-FR/user-guide/vault/) | Rassemble dépôts de référence, dossiers et notes pour les réutiliser dans les travaux suivants. |
|  | [Skills et HagiTask](https://docs.hagicode.com/fr-FR/guides/skills/) | Parcourez la galerie de skills et installez-en, ou installez des préréglages HagiTask depuis la galerie communautaire. |
| **Saisie et retours** | [TokenMonitor](https://docs.hagicode.com/fr-FR/user-guide/settings/#tokenmonitor) | Affiche dans la barre d'état la consommation de tokens et le coût du jour issus de l'application de bureau TokenMonitor. Ajoutez l'adresse et le secret HostHub pour une mise à jour quasi temps réel. |
|  | [Saisie vocale Doubao](https://docs.hagicode.com/fr-FR/guides/voice-recognition/doubao/) | Dictez propositions, commentaires et messages de session grâce à la reconnaissance vocale Doubao (豆包). |

## A-310 · Paquets npm

| Paquet | Rôle | npm |
| --- | --- | --- |
| [`@hagicode/cli`](https://www.npmjs.com/package/@hagicode/cli) | Gérer projets, propositions, vaults, chat et AutoTask depuis le terminal. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fcli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript`](https://www.npmjs.com/package/@hagicode/hagiscript) | Outils du langage Hagiscript et gestion du runtime. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi18n`](https://www.npmjs.com/package/@hagicode/hagi18n) | Auditer, synchroniser et gérer les ressources de langue. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi18n?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/skillsbase`](https://www.npmjs.com/package/@hagicode/skillsbase) | Initialiser et maintenir des dépôts de skills d'agent gérés. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fskillsbase?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagitask`](https://www.npmjs.com/package/@hagicode/hagitask) | Schémas hors ligne des paquets HagiTask, API de validation et CLI. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagitask?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript-sdk`](https://www.npmjs.com/package/@hagicode/hagiscript-sdk) | SDK pour les API d'exécution et de gestion de serveur Hagiscript. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript-sdk?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks.js`](https://www.npmjs.com/package/@hagicode/steamworks.js) | Liaisons Node.js et Electron pour le SDK Steamworks : Workshop, succès, statistiques, cloud, overlay, réseau. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks.js?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks-js-cli`](https://www.npmjs.com/package/@hagicode/steamworks-js-cli) | Publier, mettre à jour et inspecter les éléments du Steam Workshop depuis le terminal, via le client Steam en cours d'exécution. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks-js-cli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi-release-drafter`](https://www.npmjs.com/package/@hagicode/hagi-release-drafter) | Action GitHub composite qui rédige la prochaine version stable à partir des Conventional Commits ; ne publie jamais. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi-release-drafter?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight`](https://www.npmjs.com/package/@hagicode/hagilight) | Intégrations et composants Astro pour les sites HagiCode. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-core`](https://www.npmjs.com/package/@hagicode/hagilight-core) | Utilitaires TypeScript, composants et ressources partagés pour les sites Astro et Starlight de HagiCode. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-core?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-starlight`](https://www.npmjs.com/package/@hagicode/hagilight-starlight) | Extension et composants Starlight pour la documentation HagiCode. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-starlight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-docusaurus`](https://www.npmjs.com/package/@hagicode/hagilight-docusaurus) | Extension Docusaurus pour les fonctions de site HagiCode : pied de page, analytics, SEO, plan du site, RSS. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-docusaurus?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-mermaid`](https://www.npmjs.com/package/@hagicode/hagilight-mermaid) | Rendu Mermaid indépendant du framework, au style HagiCode, pour les sites Astro, Starlight et Docusaurus. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-mermaid?logo=npm&color=cb3837&label=npm) |

## A-320 · Projets en vedette

| Dépôt | Rôle |
| --- | --- |
| [site](https://github.com/HagiCode-org/site) | Site marketing officiel et dépôt GitHub public d'accueil |
| [desktop](https://github.com/HagiCode-org/desktop) | Client de bureau pour les workflows HagiCode local-first |
| [cli](https://github.com/HagiCode-org/cli) | La commande `hagi` : projets, propositions, vaults, chat et AutoTask depuis le terminal |
| [docs](https://github.com/HagiCode-org/docs) | Site de documentation avec la présentation de référence du produit et les guides |

## A-900 · Révisions et support

Révision actuelle : Desktop Stable v0.1.91, planches émises le 2026-12-21.

- [Site web](https://hagicode.com/)
- [Présentation du produit](https://docs.hagicode.com/fr-FR/product-overview/)
- [Documentation](https://docs.hagicode.com/fr-FR/)
- [Blog](https://docs.hagicode.com/fr-FR/blog/)
- [Organisation GitHub](https://github.com/HagiCode-org)
- [Issues](https://github.com/HagiCode-org/site/issues)
- [Calculateur de remplacement par l'IA](https://cost.hagicode.com)

**Extensions** : Les détails de Plus et des DLC sont sur le site de documentation. L'application principale Steam a été retirée ; voir la [FAQ sur l'état de Steam](https://docs.hagicode.com/faq/steam-distribution-status/). [Hagicode Plus](https://docs.hagicode.com/bundles/hagicode-plus/) · [Turbo Engine DLC](https://docs.hagicode.com/dlc/turbo-engine-dlc/)

**Prêt à lancer plusieurs agents à la fois ?** Installez HagiCode, gardez l'Agent CLI que vous utilisez déjà et lancez vos premières sessions : [hagicode.com](https://hagicode.com/).
