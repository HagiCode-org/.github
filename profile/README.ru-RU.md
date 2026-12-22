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
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a001-ru-RU-dark.svg" />
  <img src="./assets/sheet-a001-ru-RU-light.svg" alt="Несколько агентов параллельно: вы руководите и принимаете. Процесс HagiCode: сразу запустить несколько задач, параллельно следить за несколькими Agent CLI в Command View, отвечать только на вопросы, которые ждут вас, затем принять результат и закоммитить через Super Commit." width="740" />
</picture>

<p><strong>Чат — это одна ветка. HagiCode — слой над ней: запускайте много сессий, следите за ними в Command View, отвечайте только на нужные вопросы, затем принимайте результат и коммитьте через Super Commit.</strong></p>

<p>ИИ-рабочее место для разработки проектов. Оставайтесь с привычными Agent CLI и моделями, запускайте много сессий параллельно и отвечайте только на те, где нужны вы.</p>

**1. Выберите, где запускать.**

<p>
<a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-store-ru-RU-dark.svg" />  <img src="./assets/install-store-ru-RU-light.svg" alt="Microsoft Store · Windows · Node.js 24+ · Git · Получить" width="260" /></picture></a>
<a href="https://hagicode.com/desktop/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-desktop-ru-RU-dark.svg" />  <img src="./assets/install-desktop-ru-RU-light.svg" alt="Desktop · Windows · macOS · Linux · Node.js 24+ · Git · Скачать" width="260" /></picture></a>
<a href="https://hagicode.com/container/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-container-ru-RU-dark.svg" />  <img src="./assets/install-container-ru-RU-light.svg" alt="Container · Docker Compose · Только Docker · Развернуть" width="260" /></picture></a>
</p>

<p>
  <a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW">Microsoft Store</a>
  ·
  <a href="https://hagicode.com/desktop/">Desktop</a>
  ·
  <a href="https://hagicode.com/container/">Container</a>
</p>

</div>

Пошаговые инструкции — в [руководстве по установке](https://docs.hagicode.com/ru-RU/installation/).

**2. Настройка.** Пройдите [мастер первого запуска](https://docs.hagicode.com/ru-RU/quick-start/wizard-setup/) и создайте хотя бы один проект.

**3. Запустите сессии.** Дайте каждой задаче свою [сессию](https://docs.hagicode.com/ru-RU/quick-start/conversation-session/) и запускайте несколько сразу; Command View показывает, какие работают, а каким нужен ваш ответ. Небольшие задачи сразу уходят агенту; [сессия предложения](https://docs.hagicode.com/ru-RU/quick-start/proposal-session/) — необязательная проверка для крупных изменений и изменений в нескольких репозиториях.

- **Основные Agent CLI** в одной рабочей среде: Claude Code, Codex, GitHub Copilot, OpenCode и другие. Полный перечень — в [списке поддерживаемых](https://docs.hagicode.com/ru-RU/related-software-installation/ai-agent-cli/).
- **Windows, macOS и Linux** — как настольное приложение или как контейнер на вашем сервере.
- **Основные функции бесплатны.** Desktop, Container и Microsoft Store — это три способа получить HagiCode, а не три платных тарифа.
- **Параллельные сессии.** Запускайте несколько сессий рядом, на одном Agent CLI или на нескольких, и отвечайте только тем, кто спрашивает.

## Перечень листов

- [A-100 · Фрагменты](#a-100--фрагменты)
- [A-200 · Как идут параллельные сессии](#a-200--как-идут-параллельные-сессии)
- [A-300 · Интегрированные компоненты](#a-300--интегрированные-компоненты)
- [A-310 · Пакеты npm](#a-310--пакеты-npm)
- [A-320 · Избранные проекты](#a-320--избранные-проекты)
- [A-900 · Версии и поддержка](#a-900--версии-и-поддержка)

## A-100 · Фрагменты

Каждый фрагмент вырезан из настоящего снимка экрана демонстрационного проекта и на экране компьютера показан почти в натуральную величину. Маленькая схема отмечает, где этот участок находится в окне.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-1-en-dark.png" />
  <img src="./assets/detail-1-en-light.png" alt="Command View: слева список Needs you, справа две плитки ждут ответа: одна спрашивает о правиле округления в счетах, другая о темной теме для экрана настроек." width="100%" />
</picture>

**1 · Command View.** Каждая сессия — живая плитка. Работающие идут дальше; те, кому нужно решение, ждут вашего ответа, а список Needs you слева собирает их вместе.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-2-en-dark.png" />
  <img src="./assets/detail-2-en-light.png" alt="Матрица проектов: строки billing-api и orbit-mobile, столбцы Pending и In Progress, в каждой ячейке сессии и их состояние." width="100%" />
</picture>

**2 · Матрица проектов.** Сессии разложены по проектам и состояниям, и сразу видно, какой проект ждет вас.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-3-en-dark.png" />
  <img src="./assets/detail-3-en-light.png" alt="Сведения о проекте, вкладка Git: репозиторий Orbit Web с кнопкой Super Commit и шесть измененных файлов, сгруппированных по типу изменения." width="100%" />
</picture>

**3 · Super Commit.** Читает текущие изменения и группирует их в Conventional Commits, каждый в нужном репозитории.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-4-en-dark.png" />
  <img src="./assets/detail-4-en-light.png" alt="Доска Cadence: триггеры Nightly dependency check, Weekday code sweep, Use leftover quota и другие, связанные с HagiTask, которые они запускают." width="100%" />
</picture>

**4 · Cadence.** Триггеры запускают HagiTask по вашему расписанию или когда освобождается квота, без присмотра.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-5-en-dark.png" />
  <img src="./assets/detail-5-en-light.png" alt="Доска Backlog: столбцы To do и In progress с историями, задачами и багами, их ответственными и сроками; два пункта заблокированы." width="100%" />
</picture>

**5 · Backlog.** Складывайте истории, задачи и баги в очередь, а агенты их подхватят. Утром Command View покажет, что готово, а что ждет вас.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-6-en-dark.png" />
  <img src="./assets/detail-6-en-light.png" alt="Рабочее пространство агентов: агенты сгруппированы по OpenCode, Claude Code и Codex, у каждого указана модель." width="100%" />
</picture>

**6 · Агенты.** Используйте те Agent CLI, что у вас уже есть. Агенты сгруппированы по Agent CLI, у каждого своя модель, и несколько работают рядом.

## A-200 · Как идут параллельные сессии

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a200-ru-RU-dark.svg" />
  <img src="./assets/sheet-a200-ru-RU-light.svg" alt="Лист A-200 прослеживает один день. Исправление, ревью и документ запускаются вместе. В Command View шесть сессий, двум из них нужен ваш ответ. На вопрос «следовать теме системы или добавить ручной переключатель» дан ответ, и сессия продолжает работу. Когда работа завершена, Super Commit делает по одному коммиту в каждом репозитории: web, api и docs." width="740" />
</picture>

1. **Запустить задачи.** У каждой задачи своя сессия. Несколько сессий стартуют вместе, каждая на выбранном вами Agent CLI и модели.
2. **Всё как на ладони.** Command View показывает каждую сессию живой плиткой, а матрица проектов раскладывает их по проектам и состояниям.
3. **Отвечать на вопросы.** Спрашивают только сессии, которым нужны вы; остальные продолжают работу.
4. **Принять и закоммитить.** Проверьте результат, и Super Commit сгруппирует изменения в Conventional Commits в нужных репозиториях. Записи предложений сохраняются на будущее.

Небольшие задачи сразу уходят агенту. Предложение — необязательная проверка для крупных изменений и изменений в нескольких репозиториях.

## A-300 · Интегрированные компоненты

Инструменты, на которых построен HagiCode или к которым он подключается. Большинство из них необязательны и включаются по мере необходимости. На вкладке «Настройки → Интеграция» собраны Git, GitHub, TokenMonitor и Code Server.

| Область | Компонент | Что делает в HagiCode |
| --- | --- | --- |
| **Агенты и модели** | [Agent CLI](https://docs.hagicode.com/ru-RU/related-software-installation/ai-agent-cli/) | Claude Code, Codex, GitHub Copilot, OpenCode и другие работают прямо в рабочей среде. |
| **Спецификации и границы работы** | [MonoSpecs](https://docs.hagicode.com/ru-RU/guides/monospecs/) | Управляет связями между репозиториями и границами изменений в нескольких репозиториях. |
| **Код и контроль версий** | [Git](https://docs.hagicode.com/ru-RU/user-guide/settings/#git) | Профили Git задают явного автора для AI-коммитов. Мониторинг состояния активных проектов — по желанию. |
|  | [GitHub](https://docs.hagicode.com/ru-RU/user-guide/settings/#github) | Использует вашу локальную сессию `gh` для синхронизации сессий и импорта данных GitHub. Токен хранится только в памяти. |
|  | [code-server](https://docs.hagicode.com/ru-RU/user-guide/settings/#code-server) | Точка входа для правки в браузере: можно закончить изменение, не покидая рабочую среду. В настройках его конфигурация и состояние показаны только для чтения. |
| **Знания и расширения** | [Vault](https://docs.hagicode.com/ru-RU/user-guide/vault/) | Собирает справочные репозитории, папки и заметки для повторного использования в дальнейшей работе. |
|  | [Skills и HagiTask](https://docs.hagicode.com/ru-RU/guides/skills/) | Просматривайте галерею навыков и устанавливайте навыки, а также устанавливайте пресеты HagiTask из галереи сообщества. |
| **Ввод и обратная связь** | [TokenMonitor](https://docs.hagicode.com/ru-RU/user-guide/settings/#tokenmonitor) | Показывает в строке состояния сегодняшний расход токенов и стоимость из настольного приложения TokenMonitor. Укажите адрес и секрет HostHub, чтобы обновления приходили почти в реальном времени. |
|  | [Голосовой ввод Doubao](https://docs.hagicode.com/ru-RU/guides/voice-recognition/doubao/) | Диктуйте предложения, комментарии и сообщения сессии с помощью распознавания речи Doubao (豆包). |

## A-310 · Пакеты npm

| Пакет | Назначение | npm |
| --- | --- | --- |
| [`@hagicode/cli`](https://www.npmjs.com/package/@hagicode/cli) | Управление проектами, предложениями, хранилищами Vault, чатом и AutoTask из терминала. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fcli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript`](https://www.npmjs.com/package/@hagicode/hagiscript) | Инструменты языка Hagiscript и управление средой выполнения. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi18n`](https://www.npmjs.com/package/@hagicode/hagi18n) | Аудит, синхронизация и управление ресурсами локализации. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi18n?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/skillsbase`](https://www.npmjs.com/package/@hagicode/skillsbase) | Создание и сопровождение управляемых репозиториев навыков агента. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fskillsbase?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagitask`](https://www.npmjs.com/package/@hagicode/hagitask) | Офлайн-схемы пакетов HagiTask, API валидации и CLI. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagitask?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript-sdk`](https://www.npmjs.com/package/@hagicode/hagiscript-sdk) | SDK для API среды выполнения и управления серверами Hagiscript. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript-sdk?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks.js`](https://www.npmjs.com/package/@hagicode/steamworks.js) | Привязки Node.js и Electron к Steamworks SDK: Workshop, достижения, статистика, облако, оверлей, сеть. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks.js?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks-js-cli`](https://www.npmjs.com/package/@hagicode/steamworks-js-cli) | Публикация, обновление и просмотр элементов Steam Workshop из терминала через запущенный клиент Steam. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks-js-cli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi-release-drafter`](https://www.npmjs.com/package/@hagicode/hagi-release-drafter) | Составное действие GitHub, которое формирует черновик следующего стабильного релиза по Conventional Commits; никогда не публикует. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi-release-drafter?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight`](https://www.npmjs.com/package/@hagicode/hagilight) | Интеграции и компоненты Astro для сайтов HagiCode. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-core`](https://www.npmjs.com/package/@hagicode/hagilight-core) | Общие утилиты TypeScript, компоненты и ресурсы для сайтов HagiCode на Astro и Starlight. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-core?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-starlight`](https://www.npmjs.com/package/@hagicode/hagilight-starlight) | Плагин и компоненты Starlight для документации HagiCode. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-starlight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-docusaurus`](https://www.npmjs.com/package/@hagicode/hagilight-docusaurus) | Плагин Docusaurus для функций сайта HagiCode: подвал, аналитика, SEO, карта сайта, RSS. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-docusaurus?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-mermaid`](https://www.npmjs.com/package/@hagicode/hagilight-mermaid) | Не зависящий от фреймворка рендеринг Mermaid в стиле HagiCode для сайтов Astro, Starlight и Docusaurus. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-mermaid?logo=npm&color=cb3837&label=npm) |

## A-320 · Избранные проекты

| Репозиторий | Что это |
| --- | --- |
| [site](https://github.com/HagiCode-org/site) | Официальный маркетинговый сайт и публичный стартовый репозиторий на GitHub |
| [desktop](https://github.com/HagiCode-org/desktop) | Настольный клиент для локальных сценариев HagiCode |
| [container](https://github.com/HagiCode-org/container) | Развёртывание на собственных серверах для команд и серверных сред |
| [docs](https://github.com/HagiCode-org/docs) | Сайт документации с эталонным обзором продукта и руководствами |

## A-900 · Версии и поддержка

Текущая версия: Desktop Stable v0.1.91, листы выпущены 2026-12-21.

- [Сайт](https://hagicode.com/)
- [Обзор продукта](https://docs.hagicode.com/ru-RU/product-overview/)
- [Документация](https://docs.hagicode.com/ru-RU/)
- [Блог](https://docs.hagicode.com/ru-RU/blog/)
- [Организация на GitHub](https://github.com/HagiCode-org)
- [Issues](https://github.com/HagiCode-org/site/issues)
- [Калькулятор замены ИИ](https://cost.hagicode.com)

**Дополнения**: Подробности о Plus и DLC — на сайте документации. Основное приложение в Steam снято с публикации; см. [FAQ о статусе Steam](https://docs.hagicode.com/faq/steam-distribution-status/). [Hagicode Plus](https://docs.hagicode.com/bundles/hagicode-plus/) · [Turbo Engine DLC](https://docs.hagicode.com/dlc/turbo-engine-dlc/)

**Готовы запускать несколько агентов одновременно?** Установите HagiCode, подключите уже используемый Agent CLI и запустите первые сессии: [hagicode.com](https://hagicode.com/).
