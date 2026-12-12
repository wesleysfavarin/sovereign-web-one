# SOVEREIGN Web One

**Um plugin, cinco módulos de design e um único pedido.** Descreva o que deseja criar ou revisar. O Web One escolhe os guias e as ferramentas que combinam com a tarefa. Um painel de estoque sem animação usa dois módulos. A experiência sonora Maré usa os cinco.

[Copiar o prompt](#prompt-premium) · [ChatGPT Work](docs/INSTALACAO.md#chatgpt-work) · [Claude](docs/INSTALACAO.md#claude) · [Claude Code](docs/INSTALACAO.md#claude-code) · [Codex](docs/INSTALACAO.md#codex) · [Tutorial para vídeo](docs/TUTORIAL.md) · [Créditos](THIRD_PARTY.md)

[![Maré, experiência sonora interativa com linhas topográficas e sol laranja](docs/images/dunas.jpg)](demo/Mare-previa.mp4)

## Comece aqui

**Compatibilidade** — Instalação local testada no Codex CLI. Work e Claude aguardam confirmação nos aplicativos. A verificação de segurança do Work recusou o salvamento pessoal automático. Veja [os resultados e limites](docs/QUALIDADE.md).

- **Claude web ou Desktop** — Em Personalizar → Plugins → Adicionar → Adicionar marketplace, escolha repositório e informe `wesleysfavarin/sovereign-web-one`. Adicione o plugin do catálogo `sovereign-one`.
- **ChatGPT Work no desktop** — [Baixe e extraia o projeto](https://github.com/wesleysfavarin/sovereign-web-one/archive/refs/heads/main.zip). No cliente com suporte a projetos locais, abra a pasta que contém `plugins` e `demo`. Siga o [passo a passo](docs/INSTALACAO.md#chatgpt-work) para selecionar a fonte e instalar.
- **Só quero experimentar** — Extraia o mesmo ZIP e abra [demo/Mare.html](demo/Mare.html) no navegador. Clique em **Ouvir**, use as setas e ajuste a intensidade. O som e as paisagens são gerados localmente. O HTML aberto no GitHub mostra o código.

Após instalar, abra uma conversa e selecione Web One. Experimente este pedido.

> Crie uma página para um estúdio de música independente. Use um pôster interativo com três ambientes sonoros, áudio só após o clique e uma opção de pausar o movimento. Teste o teclado e o celular. Entregue os arquivos locais, sem publicar.

| Bruma | Maré alta |
|---|---|
| ![Montanhas em tons de violeta](docs/images/bruma.jpg) | ![Ondas em tons de verde](docs/images/mare-alta.jpg) |

[Vídeo de 9 segundos](demo/Mare-previa.mp4) · [Código editável](demo/site/) · [Briefing do Maré](demo/BRIEF.md) · [Testes e limites](docs/QUALIDADE.md)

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

## Autoria

Integração e demonstração por [Wesley Favarin](https://github.com/wesleysfavarin). O código de integração usa [MIT](LICENSE). A autoria, as licenças e as restrições dos módulos e das mídias estão em [THIRD_PARTY.md](THIRD_PARTY.md). Projeto independente, sem endosso oficial das plataformas ou dos autores originais.
