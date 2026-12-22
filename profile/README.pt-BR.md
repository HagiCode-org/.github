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
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a001-pt-BR-dark.svg" />
  <img src="./assets/sheet-a001-pt-BR-light.svg" alt="Dispare vários agentes em paralelo: você dirige e aprova. Fluxo do HagiCode: disparar várias tarefas ao mesmo tempo, acompanhar vários Agent CLIs em paralelo no Command View, responder só às perguntas que precisam de você e aceitar e fazer o commit com Super Commit." width="740" />
</picture>

<p><strong>Um chat é uma única conversa. O HagiCode é a camada acima: dispare várias sessões, acompanhe tudo no Command View, responda só às perguntas que precisam de você e aprove e faça commit com o Super Commit.</strong></p>

<p>Um espaço de trabalho com IA para desenvolvimento de projetos. Continue usando os Agent CLIs e modelos que você já tem, rode várias sessões em paralelo e responda apenas às que precisam de você.</p>

**1. Escolha onde executar.**

<p>
<a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-store-pt-BR-dark.svg" />  <img src="./assets/install-store-pt-BR-light.svg" alt="Microsoft Store · Windows · Node.js 24+ · Git · Obter" width="260" /></picture></a>
<a href="https://hagicode.com/desktop/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-desktop-pt-BR-dark.svg" />  <img src="./assets/install-desktop-pt-BR-light.svg" alt="Desktop · Windows · macOS · Linux · Node.js 24+ · Git · Baixar" width="260" /></picture></a>
<a href="https://hagicode.com/container/"><picture>  <source media="(prefers-color-scheme: dark)" srcset="./assets/install-container-pt-BR-dark.svg" />  <img src="./assets/install-container-pt-BR-light.svg" alt="Container · Docker Compose · Apenas Docker · Implantar" width="260" /></picture></a>
</p>

<p>
  <a href="https://apps.microsoft.com/detail/9N3PM0N3SVDW">Microsoft Store</a>
  ·
  <a href="https://hagicode.com/desktop/">Desktop</a>
  ·
  <a href="https://hagicode.com/container/">Container</a>
</p>

</div>

As instruções passo a passo estão no [guia de instalação](https://docs.hagicode.com/pt-BR/installation/).

**2. Configure.** Conclua o [assistente de primeira execução](https://docs.hagicode.com/pt-BR/quick-start/wizard-setup/) e crie pelo menos um projeto.

**3. Dispare sessões.** Dê a cada tarefa a sua própria [sessão](https://docs.hagicode.com/pt-BR/quick-start/conversation-session/) e inicie várias de uma vez; o Command View mostra quais estão rodando e quais precisam de você. Tarefas pequenas vão direto para um agente; uma [sessão de proposta](https://docs.hagicode.com/pt-BR/quick-start/proposal-session/) é uma etapa opcional para mudanças grandes ou entre vários repositórios.

- **Os principais Agent CLIs** em um só workbench, como Claude Code, Codex, GitHub Copilot, OpenCode e outros. Veja a [lista de compatíveis](https://docs.hagicode.com/pt-BR/related-software-installation/ai-agent-cli/).
- **Windows, macOS e Linux**, como aplicativo desktop ou contêiner auto-hospedado.
- **Recursos principais gratuitos.** Desktop, Container e Microsoft Store são três formas de obter o HagiCode, não três planos pagos.
- **Sessões em paralelo.** Rode várias sessões lado a lado, com um ou vários Agent CLIs, e responda só às que perguntam.

## Índice de folhas

- [A-100 · Detalhes](#a-100--detalhes)
- [A-200 · Como as sessões rodam em paralelo](#a-200--como-as-sessões-rodam-em-paralelo)
- [A-300 · Componentes integrados](#a-300--componentes-integrados)
- [A-310 · Pacotes npm](#a-310--pacotes-npm)
- [A-320 · Projetos em destaque](#a-320--projetos-em-destaque)
- [A-900 · Revisões e suporte](#a-900--revisões-e-suporte)

## A-100 · Detalhes

Cada detalhe é um recorte de uma captura de tela real de um projeto de demonstração e aparece quase em tamanho original numa tela de computador. A pequena planta marca onde o recorte fica na janela inteira.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-1-en-dark.png" />
  <img src="./assets/detail-1-en-light.png" alt="Command View: a lista Needs you à esquerda e dois cartões aguardando resposta, um sobre a regra de arredondamento das faturas e outro sobre o modo escuro da tela de configurações." width="100%" />
</picture>

**1 · Command View.** Cada sessão é um cartão ao vivo. As que estão rodando seguem; as que precisam de uma decisão aguardam sua resposta, e a lista Needs you à esquerda reúne todas elas.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-2-en-dark.png" />
  <img src="./assets/detail-2-en-light.png" alt="Matriz de projetos: linhas para billing-api e orbit-mobile, colunas Pending e In Progress, cada célula listando suas sessões e o status de cada uma." width="100%" />
</picture>

**2 · Matriz de projetos.** Sessões organizadas por projeto e status, para ver de relance qual projeto está esperando por você.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-3-en-dark.png" />
  <img src="./assets/detail-3-en-light.png" alt="Detalhes do projeto, aba Git: o repositório Orbit Web com o botão Super Commit e seis arquivos alterados agrupados por tipo de mudança." width="100%" />
</picture>

**3 · Super Commit.** Lê suas mudanças atuais e as agrupa em Conventional Commits, cada um no repositório certo.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-4-en-dark.png" />
  <img src="./assets/detail-4-en-light.png" alt="Quadro do Cadence: gatilhos como Nightly dependency check, Weekday code sweep e Use leftover quota, ligados às HagiTasks que eles iniciam." width="100%" />
</picture>

**4 · Cadence.** Os gatilhos iniciam HagiTasks no seu horário ou quando sobra cota, sem ninguém olhando.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-5-en-dark.png" />
  <img src="./assets/detail-5-en-light.png" alt="Quadro do Backlog: colunas To do e In progress com histórias, tarefas e bugs, seus responsáveis e prazos, e dois itens bloqueados." width="100%" />
</picture>

**5 · Backlog.** Coloque histórias, tarefas e bugs na fila para os agentes pegarem. De manhã, o Command View mostra o que terminou e o que precisa de você.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/detail-6-en-dark.png" />
  <img src="./assets/detail-6-en-light.png" alt="Espaço de agentes: agentes agrupados em OpenCode, Claude Code e Codex, cada um mostrando o modelo que usa." width="100%" />
</picture>

**6 · Agentes.** Traga os Agent CLIs que você já usa. Os agentes são agrupados por Agent CLI, cada um com seu modelo, e vários rodam lado a lado.

## A-200 · Como as sessões rodam em paralelo

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sheet-a200-pt-BR-dark.svg" />
  <img src="./assets/sheet-a200-pt-BR-light.svg" alt="A folha A-200 acompanha uma tarde. Uma correção, uma revisão e um documento são disparados juntos. O Command View mostra seis sessões, duas delas precisando de você. Uma pergunta, seguir o tema do sistema ou adicionar um botão manual, é respondida e a sessão segue. Quando o trabalho é concluído, o Super Commit cria um commit em cada repositório: web, api e docs." width="740" />
</picture>

1. **Disparar tarefas.** Cada tarefa ganha a sua sessão. Várias sessões começam juntas, cada uma com o Agent CLI e o modelo que você escolher.
2. **Tudo de relance.** O Command View mostra cada sessão como um cartão ao vivo, e a matriz de projetos as organiza por projeto e status.
3. **Responder perguntas.** Só perguntam as sessões que precisam de você; o resto continua rodando.
4. **Aprovar e commitar.** Revise os resultados e deixe o Super Commit agrupar as mudanças em Conventional Commits nos repositórios certos. O registro das propostas fica disponível para depois.

Tarefas pequenas vão direto para um agente. A proposta é uma etapa opcional para mudanças grandes ou entre vários repositórios.

## A-300 · Componentes integrados

Ferramentas em que o HagiCode se apoia ou às quais se conecta. A maioria é opcional e pode ser ativada quando você precisar. A aba Configurações → Integração reúne Git, GitHub, TokenMonitor e Code Server.

| Área | Componente | O que faz no HagiCode |
| --- | --- | --- |
| **Agentes e modelos** | [Agent CLIs](https://docs.hagicode.com/pt-BR/related-software-installation/ai-agent-cli/) | Claude Code, Codex, GitHub Copilot, OpenCode e outros rodam dentro do workbench. |
| **Especificações e escopo** | [MonoSpecs](https://docs.hagicode.com/pt-BR/guides/monospecs/) | Gerencia as relações entre repositórios e o escopo das mudanças em vários repositórios. |
| **Código e controle de versão** | [Git](https://docs.hagicode.com/pt-BR/user-guide/settings/#git) | Os perfis do Git dão um autor explícito aos commits com IA. Monitoramento opcional do status dos projetos ativos. |
|  | [GitHub](https://docs.hagicode.com/pt-BR/user-guide/settings/#github) | Reutiliza sua sessão local do `gh` para sincronizar sessões e importar dados do GitHub. O token fica apenas na memória. |
|  | [code-server](https://docs.hagicode.com/pt-BR/user-guide/settings/#code-server) | Ponto de entrada para editar no navegador, para concluir uma mudança sem sair do workbench. As configurações mostram a configuração e o estado, somente leitura. |
| **Conhecimento e extensões** | [Vault](https://docs.hagicode.com/pt-BR/user-guide/vault/) | Reúne repositórios de referência, pastas e notas para reutilizar em trabalhos futuros. |
|  | [Skills e HagiTask](https://docs.hagicode.com/pt-BR/guides/skills/) | Explore a galeria de skills e instale skills, ou instale presets do HagiTask a partir da galeria da comunidade. |
| **Entrada e feedback** | [TokenMonitor](https://docs.hagicode.com/pt-BR/user-guide/settings/#tokenmonitor) | Mostra na barra de status o uso de tokens e o custo de hoje, vindos do aplicativo desktop TokenMonitor. Informe o endereço e o segredo do HostHub para atualizações quase em tempo real. |
|  | [Entrada de voz Doubao](https://docs.hagicode.com/pt-BR/guides/voice-recognition/doubao/) | Dite propostas, comentários e mensagens de sessão com o reconhecimento de voz do Doubao (豆包). |

## A-310 · Pacotes npm

| Pacote | O que faz | npm |
| --- | --- | --- |
| [`@hagicode/cli`](https://www.npmjs.com/package/@hagicode/cli) | Gerencie projetos, propostas, vaults, chat e AutoTask pelo terminal. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fcli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript`](https://www.npmjs.com/package/@hagicode/hagiscript) | Ferramentas da linguagem Hagiscript e gerenciamento do runtime. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi18n`](https://www.npmjs.com/package/@hagicode/hagi18n) | Audite, sincronize e gerencie recursos de idioma. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi18n?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/skillsbase`](https://www.npmjs.com/package/@hagicode/skillsbase) | Inicialize e mantenha repositórios de skills de agente gerenciados. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fskillsbase?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagitask`](https://www.npmjs.com/package/@hagicode/hagitask) | Esquemas offline de pacotes HagiTask, API de validação e CLI. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagitask?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagiscript-sdk`](https://www.npmjs.com/package/@hagicode/hagiscript-sdk) | SDK para as APIs de runtime e gerenciamento de servidor do Hagiscript. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagiscript-sdk?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks.js`](https://www.npmjs.com/package/@hagicode/steamworks.js) | Bindings de Node.js e Electron para o SDK do Steamworks: Workshop, conquistas, estatísticas, nuvem, overlay e rede. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks.js?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/steamworks-js-cli`](https://www.npmjs.com/package/@hagicode/steamworks-js-cli) | Publique, atualize e inspecione itens do Steam Workshop pelo terminal, através do cliente Steam em execução. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fsteamworks-js-cli?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagi-release-drafter`](https://www.npmjs.com/package/@hagicode/hagi-release-drafter) | Action composta do GitHub que redige a próxima versão estável a partir de Conventional Commits; nunca publica. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagi-release-drafter?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight`](https://www.npmjs.com/package/@hagicode/hagilight) | Integrações e componentes Astro para sites do HagiCode. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-core`](https://www.npmjs.com/package/@hagicode/hagilight-core) | Utilitários TypeScript, componentes e recursos compartilhados para os sites Astro e Starlight do HagiCode. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-core?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-starlight`](https://www.npmjs.com/package/@hagicode/hagilight-starlight) | Plugin e componentes Starlight para a documentação do HagiCode. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-starlight?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-docusaurus`](https://www.npmjs.com/package/@hagicode/hagilight-docusaurus) | Plugin Docusaurus para recursos de site do HagiCode: rodapé, analytics, SEO, sitemap, RSS. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-docusaurus?logo=npm&color=cb3837&label=npm) |
| [`@hagicode/hagilight-mermaid`](https://www.npmjs.com/package/@hagicode/hagilight-mermaid) | Renderização de Mermaid independente de framework, com o visual do HagiCode, para sites Astro, Starlight e Docusaurus. | ![npm version](https://img.shields.io/npm/v/%40hagicode%2Fhagilight-mermaid?logo=npm&color=cb3837&label=npm) |

## A-320 · Projetos em destaque

| Repositório | O que é |
| --- | --- |
| [site](https://github.com/HagiCode-org/site) | Site oficial de marketing e repositório público de entrada no GitHub |
| [desktop](https://github.com/HagiCode-org/desktop) | Cliente desktop para os fluxos do HagiCode com prioridade local |
| [cli](https://github.com/HagiCode-org/cli) | O comando `hagi`: projetos, propostas, vaults, chat e AutoTask pelo terminal |
| [docs](https://github.com/HagiCode-org/docs) | Site de documentação com a visão geral de referência do produto e os guias |

## A-900 · Revisões e suporte

Revisão atual: Desktop Stable v0.1.91, folhas emitidas em 2026-12-21.

- [Site](https://hagicode.com/)
- [Visão geral do produto](https://docs.hagicode.com/pt-BR/product-overview/)
- [Documentação](https://docs.hagicode.com/pt-BR/)
- [Blog](https://docs.hagicode.com/pt-BR/blog/)
- [Organização no GitHub](https://github.com/HagiCode-org)
- [Issues](https://github.com/HagiCode-org/site/issues)
- [Calculadora de substituição por IA](https://cost.hagicode.com)

**Complementos**: Os detalhes de Plus e DLC ficam no site de documentação. O aplicativo principal da Steam foi descontinuado; veja o [FAQ sobre o status da Steam](https://docs.hagicode.com/faq/steam-distribution-status/). [Hagicode Plus](https://docs.hagicode.com/bundles/hagicode-plus/) · [Turbo Engine DLC](https://docs.hagicode.com/dlc/turbo-engine-dlc/)

**Pronto para executar vários agentes ao mesmo tempo?** Instale o HagiCode, traga o Agent CLI que você já usa e dispare suas primeiras sessões: [hagicode.com](https://hagicode.com/).
