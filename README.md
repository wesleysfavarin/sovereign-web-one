<h1 align="center"><img src="docs/images/sovereign-web-one.jpg" width="100%" alt="SOVEREIGN Web One"></h1>

<p align="center"><strong>Um plugin para criar, animar e revisar interfaces web.</strong><br>
Cinco módulos integrados, do primeiro briefing ao teste no navegador.</p>

<p align="center">
  <a href="#maré">Ver a demo</a> &nbsp;·&nbsp;
  <a href="#instalação">Instalar</a> &nbsp;·&nbsp;
  <a href="#prompt-premium">Copiar o prompt</a> &nbsp;·&nbsp;
  <a href="docs/QUALIDADE.md">Testes</a> &nbsp;·&nbsp;
  <a href="THIRD_PARTY.md">Licenças</a>
</p>

## Maré

**Um instrumento musical que você toca no navegador.** Troque de paisagem, ajuste a intensidade e ouça como o relevo muda de som. A imagem e o áudio são gerados no seu dispositivo. A experiência funciona offline.

<a href="demo/Mare-previa.mp4"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/images/dunas.jpg">
  <img src="docs/images/mare-preview.webp" width="100%" alt="Prévia do Maré. O sol muda de cor sobre três paisagens sonoras. Abrir vídeo de nove segundos.">
</picture></a>

<p align="center">
  <a href="demo/Mare-previa.mp4"><strong>Assistir ao vídeo</strong></a> &nbsp;·&nbsp;
  <a href="https://github.com/wesleysfavarin/sovereign-web-one/raw/refs/heads/main/demo/Mare.html"><strong>Baixar o site interativo</strong></a> &nbsp;·&nbsp;
  <a href="demo/site/"><strong>Explorar o código</strong></a>
</p>

O vídeo tem 9 segundos e é silencioso. Para ouvir a demo, abra o arquivo **Mare.html** no navegador e clique em **Ouvir**. Use **←** e **→** para trocar de cena. Se o navegador exibir o código, [baixe o ZIP](https://github.com/wesleysfavarin/sovereign-web-one/archive/refs/heads/main.zip), extraia e abra `demo/Mare.html`.

| [Dunas](docs/images/dunas.jpg) | [Bruma](docs/images/bruma.jpg) | [Maré alta](docs/images/mare-alta.jpg) |
|:---:|:---:|:---:|
| ![Sol laranja sobre dunas](docs/images/dunas.jpg) | ![Montanhas e sol violeta](docs/images/bruma.jpg) | ![Ondas e sol verde](docs/images/mare-alta.jpg) |

Explore o [briefing original](demo/BRIEF.md), a [direção de arte](demo/DESIGN.md) e o [roteiro para gravar um tutorial](docs/TUTORIAL.md).

## Instalação

Escolha o seu ambiente. O catálogo `sovereign-one` oferece uma única instalação com os cinco módulos.

| Ambiente | Como começar | Validação |
|---|---|---|
| [Codex CLI](docs/INSTALACAO.md#codex) | Registre o catálogo e instale o plugin com os comandos abaixo | Instalação local testada |
| [ChatGPT Work](docs/INSTALACAO.md#chatgpt-work) | Abra o projeto local no desktop e confira a fonte em Plugins | Catálogo local pendente de validação no app |
| [Claude](docs/INSTALACAO.md#claude) | Em Personalizar → Plugins, adicione o marketplace `wesleysfavarin/sovereign-web-one` | Pendente de validação no app |
| [Claude Code](docs/INSTALACAO.md#claude-code) | Adicione o marketplace pelo terminal e instale o Web One | Pendente de validação na CLI |

```bash
codex plugin marketplace add wesleysfavarin/sovereign-web-one
codex plugin add sovereign-web-one-mcp@sovereign-one
codex plugin list
```

> **ChatGPT Work** — A verificação de segurança recusou o salvamento pessoal automático. Confira [as limitações e os requisitos de instalação](docs/INSTALACAO.md#chatgpt-work) antes de começar.

## Prompt premium

Depois de instalar, abra uma conversa, selecione **SOVEREIGN Web One** e copie o bloco inteiro. O exemplo pede um site cinematográfico para um estúdio fictício e já está pronto para testar.

Para usar com sua marca, troque **Projeto**, **Público** e **Objetivo** e adapte a cena de abertura ao que você vende. Anexe sua identidade visual e as mídias que tiver autorização para usar.

```text
Use o SOVEREIGN Web One e combine seus cinco módulos para criar e testar
um site premium, completo e cinematográfico em português do Brasil.
Implemente o site agora e entregue o código-fonte pronto para rodar.

Projeto — Órbita, estúdio fictício de design sonoro para cinema e jogos.
Público — diretores e produtoras que precisam de uma trilha original.
Objetivo — ouvir uma amostra, conhecer o trabalho e pedir um orçamento.

Abra com a frase “Como soa uma tempestade em outro planeta?” e um botão
“Ouvir a cena”. Crie uma paisagem original de partículas que se organiza
em ondas quando o visitante ativa o som. Ao rolar, aproxime a câmera do
relevo e transforme as ondas na linha do tempo do primeiro projeto.
Preserve a rolagem natural. O som começa após um gesto e pode ser pausado.

Construa a navegação, a abertura, três projetos com amostras e detalhes,
serviços, processo de criação, perguntas frequentes, contato e rodapé.
Escreva textos finais e identifique os projetos fictícios como conceitos.
Faça o formulário validar os campos e gerar um briefing que a pessoa possa
copiar. Sem integração real, deixe claro que nada foi enviado.

Use MotionSites AI para a composição editorial e UI/UX Pro Max para definir
tipografia, cores, espaçamento e estados dos controles. Use AI UI/UX Motion
Engine para planejar as cenas e Brief2Motion para implementar as transições
e interações. Com Impeccable, revise a hierarquia e a acessibilidade, corrija
os problemas encontrados e repita os testes afetados.

Respeite a tecnologia do projeto. Se começar do zero, prefira HTML, CSS e
JavaScript. Use WebGL ou Three.js quando o efeito exigir. Garanta uma
versão leve e estática para dispositivos sem WebGL ou com movimento reduzido.
Use mídia original, gerada por código ou licenciada, e registre os créditos.
Não use APIs pagas, não publique e não envie dados a terceiros.

Confira a navegação e o fluxo de orçamento em 390 e 1440 px, incluindo
teclado, foco visível, contraste, áudio, links e erros de console. Otimize
o carregamento e inclua título, descrição e HTML semântico. Se disponíveis,
use Playwright e Lighthouse. Entregue os arquivos, um guia curto para rodar
e personalizar o site e um resumo dos testes executados e dos pendentes.
```

## Por dentro do plugin

| Módulo incorporado | O que acrescenta |
|---|---|
| UI/UX Pro Max | Busca local de tipografia, cores, padrões e componentes |
| MotionSites AI | Direção de arte, composição de páginas e capturas responsivas |
| AI UI/UX Motion Engine | Planejamento de cenas, vídeo e validação de movimento |
| Brief2Motion | Padrões de interação, WebGL, animação e testes com navegador |
| Impeccable | Revisão visual, hierarquia e diagnóstico de interfaces |

O plugin contém os cinco módulos e o coordenador. Não é preciso instalar a [edição modular](https://github.com/wesleysfavarin/sovereign-premium-web-design-suite-plugin). As integrações externas, os motores nativos e as ferramentas de navegador têm [requisitos próprios](docs/INSTALACAO.md#recursos-opcionais).

## Economize contexto

Para uma correção pequena, especifique o trecho e o critério de aceite.

> Audite apenas contraste e foco do formulário. Corrija os problemas que encontrar e mostre o que mudou. Preserve o restante da página.

Para ver a seleção antes de usar uma IA, execute com Python 3.10+ na raiz do projeto. Esses comandos funcionam sem rede, chaves ou créditos de modelo.

```bash
python3 scripts/suite.py demo/DASHBOARD.md --compact
python3 scripts/suite.py demo/BRIEF.md --compact
python3 -B -m unittest discover -s tests -v
```

O roteador sugere um plano por palavras-chave. O agente interpreta a intenção, implementa o site e decide quais verificações executar. O uso do ChatGPT ou Claude continua sujeito aos limites do seu plano.

## Qualidade e reprodução

Na versão 1.0.0, o Web One passou nos **8 testes locais** do catálogo. A demo passou nas **28 verificações do Brief2Motion** no Chromium 158. Consulte [o passo a passo para repetir os testes](docs/QUALIDADE.md) e os critérios que ainda exigem avaliação humana.

## MCP remoto

O repositório inclui um servidor MCP anônimo e somente leitura em `server/`. Ele oferece planejamento estruturado, auditoria estática de HTML/CSS e revisão de especificações de movimento sem banco de dados ou chamadas a IA paga. Consulte a [página do produto](https://wesleysfavarin.github.io/sovereign-web-one/), a [política de privacidade](https://wesleysfavarin.github.io/sovereign-web-one/privacy.html), os [termos](https://wesleysfavarin.github.io/sovereign-web-one/terms.html) e o [suporte](https://wesleysfavarin.github.io/sovereign-web-one/support.html).

## Autoria

Integração e demonstração por [Wesley S. Favarin](https://github.com/wesleysfavarin). O código de integração usa [MIT](LICENSE). A autoria, as licenças e as restrições dos módulos e das mídias estão em [THIRD_PARTY.md](THIRD_PARTY.md). Projeto independente, sem endosso oficial das plataformas ou dos autores originais.
