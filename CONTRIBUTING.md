# Como contribuir

1. Abra uma issue contando o que quer mudar (erro de conteúdo, tradução, acessibilidade, ideia de lição).
2. Faça um fork, crie uma branch com nome descritivo e mande um pull request para a `main`.
3. Onde fica cada coisa:
   - regras de autoria (história, pedagogia, formato dos exercícios): `ferramentas/AUTORIA.md`;
   - lições e missões: `ferramentas/mundos/m01.py` a `m10.py` (rode `python3 ferramentas/gerar_conteudo.py` para regravar `conteudo/jogo/`);
   - respostas e provas: `node testes/oficina.mjs http://localhost:8765/ 03` confere um mundo só, nas duas línguas;
   - ementa: textos em `ementa/fonte/` e `python3 ferramentas/gerar_ementa.py`;
   - aulas abertas: `python3 ferramentas/gerar_aulas.py` (títulos de busca em `ferramentas/aulas_seo.py`);
   - página do jogo e 404: `python3 ferramentas/gerar_pagina.py`; arte: `python3 ferramentas/arte/renderizar.py` (com `--png` para os ícones e a imagem de compartilhamento);
   - o jogo: `js/jogo/`, `js/ts/` e `css/jogo.css`.
4. Sirva a pasta (`python3 -m http.server 8765`), instale `npm i --no-save playwright axe-core` e rode os testes do README. O check `conteudo` do CI precisa passar.

Regras de conteúdo: todo texto em português e inglês; todo código de exemplo compila e roda; mensagem do compilador citada é a de verdade; `any` e conversão forçada nunca são a resposta certa sem justificativa; toda tela em React passa no axe; três pistas por exercício (pergunta, onde olhar, exemplo resolvido); cor nunca como único sinal; tudo jogável só com teclado. O currículo segue o GDD do Armadillo.ts no hub da Code Fauna: mudanças de currículo começam lá.

Ao contribuir, você concorda em licenciar o código sob AGPL-3.0 e o conteúdo sob CC BY-NC-SA 4.0.
