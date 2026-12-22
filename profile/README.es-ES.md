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
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a001-es-ES-dark.svg" />
  <img src="./assets/sheet-a001-es-ES-light.svg" alt="Lanza varios agentes en paralelo: tú diriges y das el visto bueno. Flujo de HagiCode: lanzar varias tareas a la vez, seguir varios Agent CLI en paralelo en Command View, responder solo a las preguntas que te necesitan y aceptar y confirmar con Super Commit." width="740" />
</picture>

<p><strong>Un chat es un solo hilo. HagiCode es la capa superior: lanza varias sesiones, síguelas en Command View, responde solo a las preguntas que te necesitan y acepta y confirma con Super Commit.</strong></p>

<p>Un espacio de trabajo con IA para el desarrollo de proyectos. Sigue usando los Agent CLI y los modelos que ya tienes, ejecuta varias sesiones en paralelo y responde solo a las que te necesitan.</p>

**1. Elige dónde se ejecuta.**

<p>
<a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-store-es-ES-dark.svg" />  <img src="./assets/install-store-es-ES-light.svg" alt="Microsoft Store · Windows · Node.js 24+ · Git · Obtener" width="260" /></picture></a>
<a href="https://hagicode.com/desktop/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-desktop-es-ES-dark.svg" />  <img src="./assets/install-desktop-es-ES-light.svg" alt="Desktop · Windows · macOS · Linux · Node.js 24+ · Git · Descargar" width="260" /></picture></a>
<a href="https://hagicode.com/container/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-container-es-ES-dark.svg" />  <img src="./assets/install-container-es-ES-light.svg" alt="Container · Docker Compose · Solo Docker · Desplegar" width="260" /></picture></a>
</p>

<p>
  <a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW">Microsoft Store</a>
  ·
  <a href="https://hagicode.com/desktop/">Desktop</a>
  ·
  <a href="https://hagicode.com/container/">Container</a>
</p>

</div>

Las instrucciones paso a paso están en la [guía de instalación](https://docs.hagicode.com/es-ES/installation/).

**2. Configura.** Completa el [asistente de primer inicio](https://docs.hagicode.com/es-ES/quick-start/wizard-setup/) y crea al menos un proyecto.

**3. Lanza sesiones.** Da a cada tarea su propia [sesión](https://docs.hagicode.com/es-ES/quick-start/conversation-session/) y arranca varias a la vez; Command View muestra cuáles están en curso y cuáles te necesitan. Las tareas pequeñas van directas a un agente; una [sesión de propuesta](https://docs.hagicode.com/es-ES/quick-start/proposal-session/) es una puerta opcional para cambios grandes o que afectan a varios repositorios.

- **Los principales Agent CLI** en un único espacio de trabajo, como Claude Code, Codex, GitHub Copilot, OpenCode y más. Consulta la [lista de compatibles](https://docs.hagicode.com/es-ES/related-software-installation/ai-agent-cli/).
- **Windows, macOS y Linux**, como aplicación de escritorio o como contenedor autoalojado.
- **Funciones básicas gratuitas.** Desktop, Container y Microsoft Store son tres formas de obtener HagiCode, no tres planes de pago.
- **Sesiones en paralelo.** Ejecuta varias sesiones a la vez, con uno o varios Agent CLI, y responde solo a las que preguntan.

## Índice de planos

- [A-100 · Detalles](#a-100--detalles)
- [A-200 · Cómo avanzan las sesiones en paralelo](#a-200--cómo-avanzan-las-sesiones-en-paralelo)
- [A-300 · Componentes integrados](#a-300--componentes-integrados)
- [A-310 · Paquetes npm](#a-310--paquetes-npm)
- [A-320 · Proyectos destacados](#a-320--proyectos-destacados)
- [A-900 · Revisiones y soporte](#a-900--revisiones-y-soporte)

## A-100 · Detalles

Cada detalle es un recorte de una captura real de un proyecto de demostración y se ve casi a tamaño original en una pantalla de escritorio. El pequeño plano marca dónde está el recorte en la ventana completa.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-1-en-dark.png" />
  <img src="./assets/detail-1-en-light.png" alt="Command View: la lista Needs you a la izquierda y dos tarjetas esperando respuesta, una sobre la regla de redondeo de facturas y otra sobre el modo oscuro de la pantalla de ajustes." width="100%" />
</picture>

**1 · Command View.** Cada sesión es una tarjeta en vivo. Las que corren siguen; las que necesitan una decisión esperan tu respuesta, y la lista Needs you de la izquierda las reúne.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-2-en-dark.png" />
  <img src="./assets/detail-2-en-light.png" alt="Matriz de proyectos: filas para billing-api y orbit-mobile, columnas Pending e In Progress, y en cada celda sus sesiones y su estado." width="100%" />
</picture>

**2 · Matriz de proyectos.** Sesiones ordenadas por proyecto y estado, para ver de un vistazo qué proyecto te está esperando.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-3-en-dark.png" />
  <img src="./assets/detail-3-en-light.png" alt="Detalles del proyecto, pestaña Git: el repositorio Orbit Web con el botón Super Commit y seis archivos cambiados agrupados por tipo de cambio." width="100%" />
</picture>

**3 · Super Commit.** Lee tus cambios actuales y los agrupa en Conventional Commits, cada uno en el repositorio correcto.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-4-en-dark.png" />
  <img src="./assets/detail-4-en-light.png" alt="Tablero de Cadence: disparadores como Nightly dependency check, Weekday code sweep y Use leftover quota, conectados a las HagiTasks que inician." width="100%" />
</picture>

**4 · Cadence.** Los disparadores inician HagiTasks según tu calendario o cuando se libera cuota, sin nadie mirando.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-5-en-dark.png" />
  <img src="./assets/detail-5-en-light.png" alt="Tablero del Backlog: columnas To do e In progress con historias, tareas y errores, sus responsables y fechas límite, y dos elementos bloqueados." width="100%" />
</picture>

**5 · Backlog.** Deja historias, tareas y errores en cola para que los agentes los tomen. Por la mañana, Command View muestra qué terminó y qué te necesita.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-6-en-dark.png" />
  <img src="./assets/detail-6-en-light.png" alt="Espacio de agentes: agentes agrupados en OpenCode, Claude Code y Codex, cada uno con su modelo." width="100%" />
</picture>

**6 · Agentes.** Trae los Agent CLI que ya usas. Los agentes se agrupan por Agent CLI, cada uno con su modelo, y varios se ejecutan en paralelo.

## A-200 · Cómo avanzan las sesiones en paralelo

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a200-es-ES-dark.svg" />
  <img src="./assets/sheet-a200-es-ES-light.svg" alt="El plano A-200 sigue una tarde. Se lanzan juntas una corrección, una revisión y un documento. Command View muestra seis sesiones, dos de las cuales te necesitan. Se responde una pregunta, seguir el tema del sistema o añadir un interruptor manual, y la sesión continúa. Cuando el trabajo se completa, Super Commit crea un commit en cada repositorio: web, api y docs." width="740" />
</picture>

1. **Lanzar tareas.** Cada tarea tiene su propia sesión. Varias sesiones arrancan a la vez, cada una con el Agent CLI y el modelo que elijas.
2. **Verlo todo de un vistazo.** Command View muestra cada sesión como una tarjeta en vivo, y la matriz de proyectos las ordena por proyecto y estado.
3. **Responder preguntas.** Solo preguntan las sesiones que te necesitan; el resto sigue en marcha.
4. **Aceptar y confirmar.** Revisa los resultados y deja que Super Commit agrupe los cambios en Conventional Commits en los repositorios correctos. El registro de propuestas queda disponible para después.

Las tareas pequeñas van directas a un agente. Una propuesta es una puerta opcional para cambios grandes o que afectan a varios repositorios.

## A-300 · Componentes integrados

Las herramientas en las que HagiCode se apoya o con las que se conecta. La mayoría son opcionales y se activan cuando las necesitas. La pestaña Ajustes → Integración reúne Git, GitHub, TokenMonitor y Code Server.

| Área | Componente | Qué hace en HagiCode |
| --- | --- | --- |
| **Agentes y modelos** | [Agent CLI](https://docs.hagicode.com/es-ES/related-software-installation/ai-agent-cli/) | Claude Code, Codex, GitHub Copilot, OpenCode y más se ejecutan dentro del espacio de trabajo. |
| **Especificaciones y alcance** | [MonoSpecs](https://docs.hagicode.com/es-ES/guides/monospecs/) | Gestiona las relaciones entre repositorios y el alcance de los cambios en varios repositorios. |
| **Código y control de versiones** | [Git](https://docs.hagicode.com/es-ES/user-guide/settings/#git) | Los perfiles de Git dan un autor explícito a los commits con IA. Supervisión opcional del estado de los proyectos activos. |
|  | [GitHub](https://docs.hagicode.com/es-ES/user-guide/settings/#github) | Reutiliza tu sesión local de `gh` para sincronizar sesiones e importar datos de GitHub. El token solo se conserva en memoria. |
|  | [code-server](https://docs.hagicode.com/es-ES/user-guide/settings/#code-server) | Punto de entrada para editar en el navegador, para terminar un cambio sin salir del espacio de trabajo. Los ajustes muestran su configuración y estado, solo en lectura. |
| **Conocimiento y extensiones** | [Vault](https://docs.hagicode.com/es-ES/user-guide/vault/) | Reúne repositorios de referencia, carpetas y notas para reutilizarlos en trabajos posteriores. |
|  | [Skills y HagiTask](https://docs.hagicode.com/es-ES/guides/skills/) | Explora la galería de skills e instala skills, o instala ajustes preestablecidos de HagiTask desde la galería de la comunidad. |
| **Entrada y retroalimentación** | [TokenMonitor](https://docs.hagicode.com/es-ES/user-guide/settings/#tokenmonitor) | Muestra en la barra de estado el uso de tokens y el coste de hoy según la aplicación de escritorio TokenMonitor. Añade la dirección y el secreto de HostHub para actualizaciones casi en tiempo real. |
|  | [Entrada de voz Doubao](https://docs.hagicode.com/es-ES/guides/voice-recognition/doubao/) | Dicta propuestas, comentarios y mensajes de sesión con el reconocimiento de voz de Doubao (豆包). |

## A-310 · Paquetes npm

| Paquete | Qué hace | npm |
| --- | --- | --- |
| [`@hagicode/cli`](https://www.npmjs.com/package/@hagicode/cli) | Gestiona proyectos, propuestas, vaults, chat y AutoTask desde la terminal. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fcli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript`](https://www.npmjs.com/package/@hagicode/hagiscript) | Herramientas del lenguaje Hagiscript y gestión del entorno de ejecución. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi18n`](https://www.npmjs.com/package/@hagicode/hagi18n) | Audita, sincroniza y gestiona recursos de idioma. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi18n?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/skillsbase`](https://www.npmjs.com/package/@hagicode/skillsbase) | Inicializa y mantiene repositorios de skills de agente gestionados. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fskillsbase?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagitask`](https://www.npmjs.com/package/@hagicode/hagitask) | Esquemas sin conexión de paquetes HagiTask, API de validación y CLI. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagitask?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript-sdk`](https://www.npmjs.com/package/@hagicode/hagiscript-sdk) | SDK para las API de runtime y gestión de servidores de Hagiscript. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript-sdk?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks.js`](https://www.npmjs.com/package/@hagicode/steamworks.js) | Bindings de Node.js y Electron para el SDK de Steamworks: Workshop, logros, estadísticas, nube, overlay y red. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks.js?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks-js-cli`](https://www.npmjs.com/package/@hagicode/steamworks-js-cli) | Publica, actualiza e inspecciona elementos de Steam Workshop desde la terminal a través del cliente de Steam en ejecución. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks-js-cli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi-release-drafter`](https://www.npmjs.com/package/@hagicode/hagi-release-drafter) | Acción compuesta de GitHub que redacta la siguiente versión estable a partir de Conventional Commits; nunca publica. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi-release-drafter?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight`](https://www.npmjs.com/package/@hagicode/hagilight) | Integraciones y componentes de Astro para sitios de HagiCode. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-core`](https://www.npmjs.com/package/@hagicode/hagilight-core) | Utilidades TypeScript, componentes y recursos compartidos para los sitios Astro y Starlight de HagiCode. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-core?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-starlight`](https://www.npmjs.com/package/@hagicode/hagilight-starlight) | Plugin y componentes de Starlight para la documentación de HagiCode. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-starlight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-docusaurus`](https://www.npmjs.com/package/@hagicode/hagilight-docusaurus) | Plugin de Docusaurus para las funciones de sitio de HagiCode: pie de página, analítica, SEO, mapa del sitio, RSS. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-docusaurus?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-mermaid`](https://www.npmjs.com/package/@hagicode/hagilight-mermaid) | Renderizado de Mermaid independiente del framework, con el estilo de HagiCode, para sitios Astro, Starlight y Docusaurus. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-mermaid?logo=npm&color=cb3837&label=npm) |

## A-320 · Proyectos destacados

| Repositorio | Qué es |
| --- | --- |
| [site](https://github.com/HagiCode-org/site) | Sitio de marketing oficial y repositorio público de entrada en GitHub |
| [desktop](https://github.com/HagiCode-org/desktop) | Cliente de escritorio para los flujos de HagiCode con prioridad local |
| [cli](https://github.com/HagiCode-org/cli) | El comando `hagi`: proyectos, propuestas, vaults, chat y AutoTask desde la terminal |
| [docs](https://github.com/HagiCode-org/docs) | Sitio de documentación con el resumen de producto de referencia y las guías |

## A-900 · Revisiones y soporte

Revisión actual: Desktop Stable v0.1.91, planos emitidos el 2026-12-21.

- [Sitio web](https://hagicode.com/)
- [Resumen del producto](https://docs.hagicode.com/es-ES/product-overview/)
- [Documentación](https://docs.hagicode.com/es-ES/)
- [Blog](https://docs.hagicode.com/es-ES/blog/)
- [Organización de GitHub](https://github.com/HagiCode-org)
- [Issues](https://github.com/HagiCode-org/site/issues)
- [Calculadora de reemplazo por IA](https://cost.hagicode.com)

**Complementos**: Los detalles de Plus y los DLC están en el sitio de documentación. La aplicación principal de Steam se ha retirado; consulta las [preguntas frecuentes sobre el estado de Steam](https://docs.hagicode.com/faq/steam-distribution-status/). [Hagicode Plus](https://docs.hagicode.com/bundles/hagicode-plus/) · [Turbo Engine DLC](https://docs.hagicode.com/dlc/turbo-engine-dlc/)

**¿Listo para ejecutar varios agentes a la vez?** Instala HagiCode, trae el Agent CLI que ya usas y lanza tus primeras sesiones: [hagicode.com](https://hagicode.com/).
