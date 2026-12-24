# Como escrever um mundo do Armadillo.ts

Cada mundo é um arquivo `ferramentas/mundos/mNN.py`. O modelo é `m01.py`; a linguagem está em `ferramentas/base.py`.
`python3 ferramentas/gerar_conteudo.py --so NN` gera só o seu mundo, e `node testes/oficina.mjs http://localhost:8765/ NN`
compila e roda todas as respostas dele, em português e inglês.

## A história

- **A catedral**: um atelier de vitrais restaura as janelas. Vidro é dado, moldura é tipo, encaixe é função, luz é estado.
- **Armadillo**: tatu-bola, artesão e guia. Prático, mostra o contrato e deixa a pessoa decidir.
- **Rosa**: rolinha-roxa, aprendiz. Comete os erros comuns (`any`, `as`, copiar o tipo) e aprende com eles.
- **Madre Lúmen**: suindara, guardiã da torre. Faz a pergunta difícil: e se vier vazio? quem usa teclado consegue? tem teste?

## Fronteira

HTML, CSS e JavaScript básicos são do Silk.web. Servidor e API são do Ant.api. Aqui a pessoa já sabe JavaScript.

## Pedagogia

- Ler, modelar, diagnosticar, testar, encaixar. Primeiro prever o que o compilador diz; depois escrever.
- Cada lição tem de um a quatro cartões curtos, um exercício de previsão, um de código e uma pergunta de decisão.
- **Tipo não é validação.** O jogo nunca diz que o tipo garante o que vem de fora.
- Mostre o preço das coisas: quando um genérico, um contexto ou um teste de ponta a ponta não compensa.
- `any`, `as` e `!` não são resposta certa sem uma justificativa escrita na lição.
- Nada de fato sem conferir: versão, código de erro e comportamento saem do compilador e da documentação, não da memória.

## Código nas duas línguas

O código é escrito em português e traduzido pelo glossário do mundo: chame `glossario({...})` **uma vez só** por arquivo.
Texto dentro do código usa `«português|English»`; comentário usa `// português || English`.

## Exercícios

- `T(codigo, erra=[...])` afirma quais erros o compilador dá; as provas são `tipo`, `roda`, `teste`, `texto` e `!texto`.
- Exatamente três pistas, em degraus: uma pergunta, onde olhar, um exemplo parecido.
- Pergunta de escolha tem quatro opções do mesmo tamanho. O gerador recusa um conjunto em que a certa seja sempre a mais longa.
- Se uma prova deixa uma promessa pendente numa ação do React, resolva-a no fim: ela atrasa as provas seguintes.
- Quem escreve testes é posto à prova por versões com defeito (`mutantes`). Todo mutante precisa ser pego pela resposta de exemplo.

Texto em português do Brasil, frases curtas, sem travessão no meio da frase. O inglês é natural, não palavra por palavra.
