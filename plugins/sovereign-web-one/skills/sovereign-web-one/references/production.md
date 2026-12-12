# Decisões de produção

## Plataforma
Preserve framework, gerenciador, lock e padrões locais. Em Next.js mantenha SEO e conteúdo no servidor. Isole WebGL, áudio e Motion em ilhas client com cleanup. Em React/Vite tipar propriedades e eventos em TypeScript. Use tokens CSS semânticos ligados ao tema Tailwind ou shadcn/ui quando já existirem. Num SaaS valide navegação, foco de diálogos, densidade, filtros, carregamento, vazio, erro e recuperação. Não use vídeo bloqueante no fluxo principal.

## Movimento
Planeje intervalos, entrada, gesto, repouso, fallback e descarte. Prefira CSS para estados, Motion para layout em React, GSAP ScrollTrigger para timeline complexa, Three.js para geometria real. Lenis é opcional e requer rolagem nativa alternativa. Não combine controladores concorrentes. Limite DPR, pause fora da tela, descarte geometrias, texturas, listeners e RAF. Reserve dimensões e forneça poster, botão de pausa e alternativa sem movimento. Use Liquid Glass só com fundo opaco de reserva e contraste aferido.

## Direitos e segurança
Priorize originais. Se o pedido precisar de banco, pesquise por palavras genéricas em Wikimedia Commons, Pexels ou Unsplash. Confira a página individual, licença, atribuição, restrições comerciais e de marca e permissão de pessoas identificáveis. Não redistribua acervo nem use APIs sem autorização. Registre em media.json um objeto por caminho relativo com source, author, license, sha256 e approved booleano. Grave créditos publicados separadamente. Audite scripts e lock, fixe versões e integridade, desative hooks de instalação e telemetria. Nunca abra URL privada em serviço de teste externo.

## Testes e entrega
Revise capturas 360, 390, 768 e 1440, teclado e foco, contraste, zoom, texto longo, layout sem JS, redução de movimento, estado sem rede e erros de console. Verifique lang, title, meta description, H1, semântica, links, canonical real quando houver domínio e alt. Execute Lighthouse local com --no-enable-error-reporting, registre versão, dispositivo e métricas de laboratório. Confira LCP, CLS e TBT. Não infira INP de campo. Separe axe automático de avaliação humana. Empacote arquivos rastreados e revisados, nunca .env, chaves, caches ou node_modules. Para GitHub e Vercel documente raiz, versão de Node, build e pasta de saída. Não faça push ou deploy sem pedido.
