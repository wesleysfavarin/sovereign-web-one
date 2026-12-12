# SOVEREIGN Web One

**Um plugin, cinco módulos de design e um único pedido.** Descreva o que deseja criar ou revisar. O Web One escolhe os guias e as ferramentas que combinam com a tarefa. Um painel de estoque sem animação usa dois módulos. A experiência sonora Maré usa os cinco.

[ChatGPT Work](docs/INSTALACAO.md#chatgpt-work) · [Claude](docs/INSTALACAO.md#claude) · [Claude Code](docs/INSTALACAO.md#claude-code) · [Codex](docs/INSTALACAO.md#codex) · [Tutorial para vídeo](docs/TUTORIAL.md) · [Créditos](THIRD_PARTY.md)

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
