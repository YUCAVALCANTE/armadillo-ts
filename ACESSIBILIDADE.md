# Acessibilidade do Armadillo.ts

Meta: WCAG 2.2 nível AA, no jogo, na ementa e nas aulas.

## O que o jogo faz

- **Tudo com teclado.** Nenhum exercício pede arrastar: encaixar, ordenar, marcar e escolher são botões e campos nativos. No editor, a tecla Tab segue para o próximo controle, e o recuo tem um botão próprio: ninguém fica preso.
- **Leitor de tela.** Cada bancada diz o que mudou numa região viva. Os erros do compilador são uma lista de texto com arquivo e linha, e cada item leva à linha no editor; o sublinhado colorido é só um reforço.
- **Nunca só cor.** Certo e errado têm ícone e palavra; o que está travado tem cadeado e texto.
- **Movimento.** Respeita "reduzir movimento" do sistema e tem um ajuste próprio. Na ementa há um botão de pausar.
- **Leitura.** Ajuste de texto maior, linhas curtas, fontes locais, três pistas por pergunta e nenhum limite de tempo.
- **Sem JavaScript**, a ementa e as 40 aulas continuam completas.
- **O assunto também é aula**: o mundo 8 ensina rótulo, erro ligado ao campo e foco, e as telas que a pessoa escreve passam pelo axe.

## Como conferimos

`testes/acessibilidade.mjs` roda em todo pull request: axe-core com as regras WCAG 2.0, 2.1 e 2.2 A/AA e boas práticas, no computador (1280 px), num celular e em 320 px, passando pelo mapa, lições, cada bancada, editor, erros, prévia, revisão, caderno, certificado, conta, ementa, aulas e 404. Também confere rolagem lateral, alvos de toque de pelo menos 24 px e foco escondido atrás da faixa de baixo.

## O que ainda falta

Teste automático não prova conformidade. Ainda não houve teste com pessoas que usam leitor de tela, ampliação ou controle por voz. Encontrou uma barreira? Abra uma issue contando a tela e a tecnologia que você usa.
