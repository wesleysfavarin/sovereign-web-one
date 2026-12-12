# Roteiro para YouTube · do briefing ao Maré

**Duração sugerida de quatro minutos.** Grave o navegador em uma janela limpa, com o terminal aberto apenas na pasta do projeto. Antes de começar, oculte notificações, tokens e dados de clientes.

| Tempo | Mostre na tela | Fala sugerida |
|---|---|---|
| 0–20 s | Abra demo/Mare.html. Clique em Ouvir e mude de cena | “Esse som nasce no navegador. Eu consigo mudar o relevo e a intensidade sem chamar uma API.” |
| 20–50 s | Abra o README e entre em demo/site | “Aqui estão o HTML, o CSS e o código que desenha as ondas. Você pode baixar tudo e experimentar.” |
| 50–100 s | Execute as duas seleções abaixo | “Vou trocar o briefing de uma experiência musical pelo de um painel de estoque. Repara quais módulos saem da lista.” |
| 100–155 s | Mostre o catálogo e a saída de codex plugin list | “Uma instalação reúne cinco projetos. O Web One escolhe o que usar para cada tarefa. Os autores e as licenças estão no repositório.” |
| 155–205 s | Peça ao agente uma mudança em uma cópia do site | “Vou pedir uma cena nova e manter funcionando as setas, o áudio e a pausa.” |
| 205–240 s | Execute os testes e mostre a página em largura de celular | “Os testes ajudam a encontrar problemas. Ainda vale conferir o contraste, o teclado e a experiência em um aparelho real.” |

## Comandos para a gravação

```bash
python3 scripts/suite.py demo/BRIEF.md --compact
python3 scripts/suite.py demo/DASHBOARD.md --compact
codex plugin list
python3 -B -m unittest discover -s tests -v
```

## Pedido de exemplo

> Use @sovereign-web-one para criar uma cópia de demo/site em uma nova pasta chamada aurora. Acrescente a quarta cena Aurora, com relevo suave, sol violeta e um acorde original. Preserve as três cenas existentes, a pausa, o teclado, a seleção de intensidade e a opção de movimento reduzido. Confira em 390 e 1440 pixels. Mostre o que você conseguiu testar.

## Texto para a descrição

Experimente o SOVEREIGN Web One e o site audiovisual Maré. O repositório inclui um plugin com cinco módulos, exemplos, instruções de instalação e créditos dos projetos originais.

https://github.com/wesleysfavarin/sovereign-web-one

A demonstração roda localmente. Usar agentes ou serviços externos pode consumir a franquia da sua conta. Para a gravação, use a própria página interativa se quiser capturar o som. O arquivo MP4 de prévia é silencioso.
