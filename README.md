# Armadillo.ts

**Shape it. Trust it.** Um curso de TypeScript e React em forma de jogo, grátis, em português e inglês.

Jogar: https://yucavalcante.com/armadillo-ts/ · Ementa: [/ementa/](https://yucavalcante.com/armadillo-ts/ementa/) · Aulas abertas: [/aulas/](https://yucavalcante.com/armadillo-ts/aulas/)

A catedral de vitrais perdeu peças das janelas. Com o tatu-bola Armadillo, a aprendiz Rosa e a Madre Lúmen, você molda cada peça com o tipo certo e só encaixa o que cumpre o contrato. O jogo faz parte da [Code Fauna](https://yucavalcante.com/code-fauna/) e continua de onde o [Silk.web](https://yucavalcante.com/silk-web/) parou.

## O que se aprende

Dez mundos, 40 lições, 10 missões e 167 exercícios:

1. **Casco**: inferência, `any` e `unknown`, o que some quando o programa roda.
2. **Formas**: interfaces, tuplas, `Record` e `Map`, tipos derivados.
3. **Encaixe**: assinaturas, funções que recebem funções, testes com Vitest, promessas.
4. **Escolhas**: uniões discriminadas, ausência, `never`, predicados de tipo.
5. **Moldes**: genéricos, tipos mapeados e condicionais, e quando não usar nada disso.
6. **Painéis**: componentes, props que não se contradizem, composição, render puro.
7. **Luz**: estado, regras dos hooks, `useReducer`.
8. **Molduras**: `key`, formulários acessíveis, foco, ações do React 19, Testing Library.
9. **Janela**: estados da busca, validação do que vem de fora, corrida e cancelamento, hooks próprios, barreira de erro.
10. **Catedral**: camadas, contexto, desempenho, estratégia de testes, publicação, e o projeto final.

O projeto final, *A janela viva*, é uma encomenda real em seis etapas. No fim, o jogo entrega um `.zip` com Vite, TypeScript estrito, ESLint, Vitest e a conferência automática do GitHub, pronto para rodar. O certificado pede as 50 missões e pelo menos 75% na rubrica do projeto.

## Como funciona

- **Oficina no navegador.** O compilador do TypeScript roda num worker (`js/ts/trabalhador.js`); o programa roda em outro worker (`js/ts/executor.js`) ou, quando há tela, num iframe isolado (`previa.html`) com React, Testing Library e axe. Nada sai do computador de quem joga.
- **Testes postos à prova.** Quando a pessoa escreve testes, eles rodam contra versões com defeito de propósito: teste que não pega o defeito não passa.
- **Sem servidor e sem etapa de build**: HTML, CSS e JavaScript servidos como arquivos. As bibliotecas ficam em `js/vendor/`, montadas por `ferramentas/vendor/`.
- **Conta opcional**, a mesma dos outros jogos da coleção; sem ela, o progresso fica no navegador.

## Rodar e testar

```bash
python3 -m http.server 8765              # na raiz do repositório
npm install --no-save playwright@1.66.0 axe-core@4 && npx playwright install chromium
node testes/oficina.mjs                  # compila e roda todas as respostas, em português e inglês
node testes/jogo.mjs                     # joga as 50 lições e missões até o fim
node testes/e2e.js                       # ementa, aulas e 404
node testes/conta.mjs                    # conta, com o servidor simulado
node testes/acessibilidade.mjs           # axe (WCAG 2.2 AA) em três larguras
```

O conteúdo é gerado por scripts em Python, sem dependências: `gerar_conteudo.py`, `gerar_pagina.py`, `gerar_ementa.py` e `gerar_aulas.py`, em `ferramentas/`. Não edite `index.html`, `ementa/index.html`, `aulas/` nem `conteudo/jogo/` à mão. Veja [CONTRIBUTING.md](CONTRIBUTING.md) e [ferramentas/AUTORIA.md](ferramentas/AUTORIA.md).

## Licenças

Código sob AGPL-3.0 (`LICENSE`); conteúdo educacional e arte sob CC BY-NC-SA 4.0 (`LICENSE-CONTEUDO`). As bibliotecas em `js/vendor/` e as fontes em `fontes/` seguem as próprias licenças. Nome e logo seguem a política de marca da Code Fauna.
