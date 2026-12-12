# Instale uma vez, escolha a tarefa a cada conversa

Escolha só o cliente que você usa. O catálogo `sovereign-one` oferece um plugin, `sovereign-web-one`, com uma única entrada. Os guias, dados e scripts dos cinco módulos já estão incluídos. As instruções são para a versão 1.0.0.

## ChatGPT Work

> **Estado da validação** — O catálogo funcionou no Codex CLI. A gravação pessoal automática no Work foi recusada pela verificação de segurança. A instalação pelo catálogo local do Work e os fluxos do Claude seguem a documentação oficial e aguardam confirmação nos aplicativos. [Detalhes dos testes](QUALIDADE.md).

**Caminho local no aplicativo desktop** com suporte a pastas de projeto e catálogos locais.

1. [Baixe o ZIP do repositório](https://github.com/wesleysfavarin/sovereign-web-one/archive/refs/heads/main.zip) e extraia para uma pasta permanente. Preserve a pasta oculta `.agents`.
2. Abra a raiz extraída como projeto local no aplicativo. Ela contém `demo`, `plugins` e o [catálogo](../.agents/plugins/marketplace.json). Feche e abra novamente o aplicativo para atualizar as fontes.
3. Em **Plugins**, abra o diretório e procure a fonte **SOVEREIGN Web One**. Instale o único item dessa fonte. Verifique se aparece como habilitado.
4. Abra uma conversa nova em **Work** nesse projeto. Digite `@`, escolha a entrada do Web One se aparecer e envie o pedido abaixo. Em contas com a habilidade pessoal já instalada, selecione-a diretamente.
5. Peça **“Use o Web One para planejar um painel de estoque sem animações. Liste só os módulos selecionados.”** A resposta esperada usa UI/UX Pro Max e Impeccable. Para checar a execução, peça também a saída de `python3 scripts/suite.py demo/DASHBOARD.md --compact` na raiz do catálogo.

**Se a fonte não aparecer**, confira se a sessão é local, se a pasta aberta é a raiz e se sua organização permite fontes externas. Em um workspace gerenciado, um administrador pode importar o catálogo do GitHub em **Admin → Plugins** se a opção estiver habilitada. O catálogo local tem escopo de projeto. A instalação não garante acesso em outras pastas, no celular ou na nuvem. O projeto não foi submetido à loja pública.

**Alternativa para uma conversa com acesso a arquivos.** Anexe o ZIP, se permitido, e peça “Extraia este projeto em uma pasta temporária. Leia plugins/sovereign-web-one/skills/sovereign-web-one/SKILL.md e use os recursos locais para criar meu site. Antes de executar, revise os scripts escolhidos. Não publique.” Isso vale apenas para aquela conversa. Se o cliente não puder extrair arquivos ou executar scripts, prefira o caminho desktop.

[Documentação OpenAI sobre catálogos locais](https://developers.openai.com/plugins/build/plugins) · [Plugins no ChatGPT](https://learn.chatgpt.com/docs/plugins)

## Claude

1. Abra [Personalizar](https://claude.ai/customize) no Claude web ou Desktop e escolha **Plugins**.
2. Clique em **Adicionar → Adicionar marketplace → Adicionar de um repositório**.
3. Cole `wesleysfavarin/sovereign-web-one`. Confira o proprietário e adicione a fonte.
4. No catálogo `sovereign-one`, adicione **sovereign-web-one** e confirme que está ativo.
5. Em uma conversa nova, selecione o plugin e peça “Use SOVEREIGN Web One para criar uma página de portfólio responsiva com transições suaves. Entregue HTML, CSS e JS e relate os testes realizados.”

Se a opção de adicionar marketplace estiver ausente, verifique o plano e as permissões da organização. O chat pode trabalhar com os guias mesmo quando não oferece navegador ou execução de todas as ferramentas locais. Não envie o ZIP completo do repositório como plugin avulso. Ele inclui a demonstração, testes e o catálogo.

[Guia oficial do Claude em português](https://support.claude.com/pt/articles/13837440-usar-plugins-no-claude)

## Claude Code

No terminal com Claude Code instalado, execute uma vez.

```bash
claude plugin marketplace add wesleysfavarin/sovereign-web-one
claude plugin install sovereign-web-one-mcp@sovereign-one
claude plugin list
```

Abra uma nova sessão e procure Web One no menu de barra. Experimente `/sovereign-web-one:sovereign-web-one Revise apenas a navegação por teclado deste projeto.` Caso o nome apareça abreviado, selecione o mostrado pelo cliente.

Para validar o formato em uma cópia extraída, use `claude plugin validate .` e `claude plugin validate ./plugins/sovereign-web-one`. [Documentação do Claude Code](https://code.claude.com/docs/en/plugins/create-marketplace).

## Codex

Use uma versão que ofereça `codex plugin`. No terminal, registre a fonte Git e instale uma vez.

```bash
codex plugin marketplace add wesleysfavarin/sovereign-web-one
codex plugin add sovereign-web-one-mcp@sovereign-one
codex plugin list
```

Se já extraiu o projeto, substitua o primeiro comando por `codex plugin marketplace add "$PWD"` na raiz extraída. No PowerShell use `codex plugin marketplace add (Get-Location).Path`. Abra uma nova sessão e peça `Use $sovereign-web-one para criar uma página responsiva para uma cafeteria. Preserve navegação por teclado.`

## Recursos opcionais

A seleção local usa Python 3.10+ e a biblioteca padrão. No Windows, substitua `python3` por `py -3` se necessário. Para os comandos abaixo, entre na raiz do repositório extraído. Em um cliente sem terminal, peça ao agente apenas os testes disponíveis.

| Recurso | Requisito |
|---|---|
| Busca de design e verificação de arquivos | Python 3.10+ |
| Roteamento de animações e validação de cenas | Node.js 22+ |
| Capturas | Python, Playwright e Chromium |
| Auditoria nativa do Impeccable | Motor oficial verificado pelo adaptador |
| Preparação de vídeo | Bash, FFmpeg e ffprobe |
| Testes completos do site | [Dependências e comandos](QUALIDADE.md) |

Para pesquisar padrões e planejar movimento, use `python3 scripts/suite.py demo/BRIEF.md --run`. Para executar a análise visual, revise antes os scripts e use um ambiente isolado. A preparação abaixo usa rede para instalar ferramentas e baixar o motor. O exemplo pressupõe Bash, Python e Node disponíveis.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install playwright==1.62.0
python3 -m playwright install chromium
python3 plugins/sovereign-web-one/skills/sovereign-web-one/modules/impeccable/scripts/engine.py --fetch
python3 scripts/suite.py demo/BRIEF.md --run --site demo/site --cinema demo/cinema.json --visual --compact
```

Sem `--compact`, a saída JSON inclui diagnósticos. `verified` indica que os recursos conferem com o inventário local. `changed` e `missing` exigem revisão ou uma nova cópia confiável. O código 0 de um script indica execução concluída. Leia o diagnóstico antes de concluir que o site passou. Só abra sites de confiança em `--visual`. As capturas ficam em uma pasta visual-* ao lado do briefing.

O roteador não chama modelos pagos. Assinaturas, limites de uso, hospedagem e eventuais serviços de terceiros dependem do fornecedor. O modo compacto reduz o texto exibido e não controla a cobrança da plataforma.
