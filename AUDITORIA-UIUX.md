# Auditoria de arte, interface e conteúdo

O jogo passou por revisões independentes antes de ir ao ar. Quem revisou a arte viu só as imagens (computador e celular) e a direção de arte do documento de design; quem revisou o conteúdo leu as lições como especialista em TypeScript e React. Tudo o que foi apontado foi corrigido e conferido de novo, inclusive o que veio como opcional.

## Arte e interface: jogo montado

| Rodada | Resultado | O que mudou |
|---|---|---|
| 1 | Reprovado, 35 pontos | Ementa redesenhada com as peças do jogo; vãos do encaixe neutros e iguais; cena da lição no celular; retorno sem sobreposição; selos em vidro; estado de carregando e de vazio na prévia; algarismos alinhados |
| 2 | Reprovado, 14 pontos | A peça pendurada tem o contorno do vão que falta; parede contínua; prateleiras no lugar da bancada sem chão; nomes da rosácea acima dos contornos; trecho de código quebra a linha em vez de sumir |
| 3 | Reprovado, 10 pontos | Trinca com ponto de impacto; código longo das opções em bloco próprio; anéis dos vitrais com um só chumbo; botões iguais no jogo, na ementa e nas aulas |
| 4 | Reprovado, 13 pontos | Respiro nas respostas do celular; enquadramento dos selos; janelas 02, 06 e 09; Rosa maior no mapa; moldura de vidro na coleção e no caderno |
| 5 | Reprovado, 6 pontos | Lampião preso pela haste; cena da ementa inteira no celular; piso nos retratos; molduras separadas na prévia |
| 6 | **Aprovado** | Sem pontos obrigatórios. Os 6 retoques opcionais também foram feitos: brilho nos vidros de exemplo, selos 04 e 05, pergunta centrada, linhas órfãs no celular, seta do editor, barra do topo |
| 7 e 8 | Reprovado, 3 pontos | Barra do topo idêntica no jogo, na ementa e nas aulas, inclusive na posição da seta e do emblema no celular; brilho cortado nos vidros de exemplo |
| 9 | **Aprovado**, com o tablet incluído | A lista "Como funciona uma missão" passava da largura entre 561 e 880 px e virou lista vertical; o filete azul entre fileiras do vitral foi coberto com chumbo |

## Conteúdo

Duas revisões de especialista cobriram os 10 mundos: precisão técnica (TypeScript 6 e React 19), profundidade, enunciados e provas automáticas. Os exercícios de código têm solução conferida pelo compilador e pelos testes, e as provas são postas contra versões com defeito para garantir que pegam o erro.

## O que os testes conferem a cada mudança

- as soluções compilam e passam; as versões com defeito são recusadas (`testes/oficina.mjs`);
- o jogo inteiro é jogado até o certificado (`testes/jogo.mjs`);
- WCAG 2.2 AA com o axe em três larguras, sem rolagem lateral em 320 px (`testes/acessibilidade.mjs`);
- conta, sincronização e certificado (`testes/conta.mjs`) e páginas públicas (`testes/e2e.js`).
