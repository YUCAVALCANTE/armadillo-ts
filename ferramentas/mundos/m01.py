"""Mundo 01 · Shell: anotação e inferência, literais, any contra unknown, e o que sobra quando o programa roda."""
from base import P, T, banca, classificar, codigo, encaixe, escolha, glossario, ideia, licao, linha, op

glossario({"moldura": "frame", "lua": "moon", "roxo": "purple", "somaFrete": "addShipping", "frete": "shipping", "area": "area", "precoCentavos": "priceInCents", "bruto": "raw", "lerPreco": "readPrice", "rotulo": "caption", "espessura": "thickness",
           "resposta": "response", "tamanho": "size", "paleta": "palette", "corDaJanela": "windowColor", "pintar": "paint", "pronta": "ready", "medida": "measure", "lerMedida": "readMeasure", "montarEtiqueta": "makeLabel",
           "emReais": "inReais", "lote": "batch", "descrever": "describe", "conteudo": "content", "desconto": "discount", "comDesconto": "withDiscount", "corPadrao": "defaultColor", "fundo": "background", "borda": "border", "tema": "theme", "entrada": "input", "outra": "other", "fixo": "fixed", "escolhida": "chosen", "corredor": "hallway", "dobro": "double", "soma": "sum", "grandes": "tall", "dado": "incoming", "Tamanho": "Size"})

MUNDO = {"numero": "01", "nome": "Shell", "lugar": "m01",
         "titulo": P("Casco", "Shell"),
         "abertura": P("O tipo é o casco do valor: protege antes de alguém se machucar. Aqui você aprende a ler o compilador, e a não calá-lo.", "A type is the shell of a value: it protects before anyone gets hurt. Here you learn to read the compiler, and not to silence it."),
         "competencia": P("Anotar e deixar inferir, trocar any por unknown e saber o que o tipo não garante quando o programa roda", "Annotate and let inference work, trade any for unknown and know what types do not guarantee at run time")}

LICOES = [
    licao(("O erro antes do cliente", "The error before the customer"), 8, [
        ideia(("Doze mil e dez", "Twelve thousand and ten"), [
            ("Bem-vindo à oficina. Ontem um morador pediu um vidro de 120 e o frete era 10. O sistema antigo, em JavaScript, cobrou **12010**. Ninguém escreveu nada de errado: o preço veio de um formulário, e campo de formulário é texto.",
             "Welcome to the workshop. Yesterday someone ordered a 120 pane with 10 for shipping. The old JavaScript system charged **12010**. Nobody typed anything wrong: the price came from a form, and form fields are text."),
            ("JavaScript juntou `'120' + 10` e seguiu em frente. O **TypeScript** é o mesmo JavaScript com uma conferência antes: você diz (ou ele deduz) o que cada valor é, e o encaixe errado aparece no editor, não na fatura.",
             "JavaScript joined `'120' + 10` and moved on. **TypeScript** is the same JavaScript with a check beforehand: you say (or it works out) what each value is, and a bad fit shows up in the editor, not on the invoice.")],
            termo=(("Anotação de tipo", "Type annotation"), ("O `: number` depois do nome. É uma promessa sobre o valor, conferida pelo compilador.", "The `: number` after a name. It is a promise about the value, checked by the compiler."))),
        ideia(("O JavaScript que você traz", "The JavaScript you bring"), [
            ("Esta oficina começa onde o básico de JavaScript termina. Se você lê as linhas abaixo sem susto, está pronto. Se alguma for novidade, o [Silk.web](https://yucavalcante.com/silk-web/) ensina do zero, e esta catedral espera.",
             "This workshop starts where basic JavaScript ends. If the lines below hold no surprise, you are ready. If any is new, [Silk.web](https://yucavalcante.com/silk-web/) teaches them from scratch, and this cathedral will wait."),
            ("Seta, desestruturação, espalhamento, ternário e os métodos de lista aparecem em quase todo código React. Volte a este cartão quando precisar: ele é a sua cola.",
             "Arrows, destructuring, spreading, ternaries and list methods show up in nearly all React code. Come back to this card whenever you need it: it is your cheat sheet.")],
            quem="rosa", **T("""
const dobro = (n: number) => n * 2;              // função em seta || arrow function
const vidro = { nome: 'lua', altura: 25 };
const { nome, altura } = vidro;                  // tira os campos para variáveis || takes the fields out into variables
const maior = { ...vidro, altura: 30 };          // cópia com um campo trocado || a copy with one field replaced
const rotulo = altura > 40 ? 'A' : 'B';          // se, senão, numa linha só || if, else, on a single line

const alturas = [30, 25, 45];
const grandes = alturas.filter(a => a > 28).map(dobro);    // [60, 90]
const soma = alturas.reduce((total, a) => total + a, 0);   // 100, começando de 0 || 100, starting from 0
""".replace("alturas", "«alturas|heights»").replace("maior", "«maior|bigger»"))),
        ideia(("Ler o diagnóstico", "Reading the diagnostic"), [
            ("Toda mensagem do compilador tem três partes: **onde** (arquivo e linha), **código** (TS2345) e **o que não encaixa em quê**. Leia sempre nessa ordem: o que você entregou, e depois o que foi pedido.",
             "Every compiler message has three parts: **where** (file and line), **code** (TS2345) and **what does not fit into what**. Always read it in that order: what you gave, then what was asked for."),
            ("Aqui: `Argument of type 'string' is not assignable to parameter of type 'number'`. Entregaram texto, pediram número. A pergunta certa não é “como faço sumir?”, é “qual dos dois está errado?”.",
             "Here: `Argument of type 'string' is not assignable to parameter of type 'number'`. Text was given, a number was asked for. The right question is not “how do I make it go away?”, it is “which of the two is wrong?”.")],
            **T("""
function somaFrete(preco: number, frete: number) {
  return preco + frete;
}

somaFrete('120', 10);
""", erra=[2345])),
    ], [
        linha(("Uma destas linhas o compilador recusa. Qual?", "The compiler refuses one of these lines. Which one?"), """
function area(largura: number, altura: number) {
  return largura * altura;
}

const medida = { largura: 40, altura: '60' };
const total = area(medida.largura, medida.altura);
const etiqueta = '«Área|Area»: ' + total;
""", 6, "Argument of type 'string' is not assignable to parameter of type 'number'.",
              [("Procure o ponto em que um valor entra num lugar que já disse o que aceita.", "Look for the spot where a value enters a place that already said what it accepts."),
               ("Um objeto pode guardar texto e número sem problema. Uma função com `: number` não aceita qualquer coisa.", "An object can hold text and numbers with no trouble. A function with `: number` does not take just anything."),
               ("`medida.altura` é `'60'`, com aspas: texto. A linha 6 entrega esse texto a um parâmetro `number`.", "`measure.height` is `'60'`, in quotes: text. Line 6 passes that text to a `number` parameter.")],
              ("O objeto da linha 5 é válido: ninguém disse que `altura` devia ser número. O erro aparece onde o valor encontra um contrato, na chamada da linha 6. A causa e o aviso nem sempre estão na mesma linha.",
               "The object on line 5 is valid: nobody said `height` had to be a number. The error shows up where the value meets a contract, in the call on line 6. The cause and the warning are not always on the same line."),
              fbs={5: ("Essa linha cria o problema, mas não o viola: sem contrato, um objeto pode ter texto em `altura`. Onde esse texto encontra um parâmetro que pede número?", "This line creates the problem but breaks nothing: with no contract, an object may hold text in `height`. Where does that text meet a parameter that asks for a number?"),
                   2: ("Dentro da função os dois já são `number`. O problema está em quem chama.", "Inside the function both are already `number`. The problem is in the caller."),
                   7: ("Texto + número vira texto, e isso o TypeScript permite. É justamente por isso que o 12010 passava.", "Text + number becomes text, and TypeScript allows that. That is exactly how 12010 slipped through.")}, erra=2345),
        escolha(("Rosa quer que o erro do frete nunca mais passe. O valor vem de `campo.value`, que é sempre texto. O que ela muda em `somaFrete('120', 10)`?", "Rosa wants the shipping error never to slip through again. The value comes from `field.value`, which is always text. What should she change in `addShipping('120', 10)`?"), [
            op("Converter na entrada: `somaFrete(Number(campo.value), 10)`", "Convert on the way in: `addShipping(Number(field.value), 10)`", "Isso. O contrato continua pedindo número, e quem recebe o texto é que converte. A mensagem mostrou o lugar da conversão.", "Yes. The contract still asks for a number, and whoever receives the text converts it. The message pointed at where to convert.", ok=True),
            op("Aceitar os dois: `preco: number | string` no parâmetro da função", "Accept both: `price: number | string` in the function parameter", "Aí `preco + frete` volta a poder juntar texto, e o 12010 volta. Afrouxar o contrato só muda o erro de lugar.", "Then `price + shipping` can join text again, and 12010 is back. Loosening the contract just moves the error."),
            op("Escrever `campo.value as unknown as number` para o compilador aceitar", "Write `field.value as unknown as number` so the compiler accepts it", "`as` não converte nada: o valor continua sendo o texto '120', agora com uma etiqueta falsa.", "`as` converts nothing: the value is still the text '120', now with a false label."),
            op("Trocar a anotação por `preco: any`, já que o valor vem de fora", "Change the annotation to `price: any`, since the value comes from outside", "`any` desliga a conferência justamente onde ela pegaria o problema.", "`any` switches checking off exactly where it would catch the problem.")],
                [("Quem sabe que o valor é texto: a função que soma ou quem lê o campo?", "Who knows the value is text: the function that adds or whoever reads the field?"), ("Um contrato bom é estreito. A conversão mora na borda, onde o dado entra.", "A good contract is narrow. Conversion lives at the edge, where data comes in."), ("`Number('120')` devolve `120`, um número de verdade. `as number` só troca a etiqueta.", "`Number('120')` returns `120`, a real number. `as number` only swaps the label.")],
                ("Converta na borda e mantenha o miolo com contratos estreitos.", "Convert at the edge and keep narrow contracts in the core."), quem="rosa"),
        codigo(("A função de desconto está sem anotação, então ninguém confere quem a chama. **Anote** os parâmetros e o retorno e conserte a chamada errada, sem mudar o valor do vidro.", "The discount function has no annotations, so nobody checks its callers. **Annotate** the parameters and the return, and fix the bad call without changing the pane's price."), """
// preço em reais, desconto em porcentagem (0 a 100) || price in reais, discount as a percentage (0 to 100)
function comDesconto(preco, desconto) {
  return preco - preco * (desconto / 100);
}

const vidro = comDesconto('250', 10);
console.log(vidro.toFixed(2));
""", """
// preço em reais, desconto em porcentagem (0 a 100) || price in reais, discount as a percentage (0 to 100)
function comDesconto(preco: number, desconto: number): number {
  return preco - preco * (desconto / 100);
}

const vidro = comDesconto(250, 10);
console.log(vidro.toFixed(2));
""", [("tipo", "type _a = Vale<Igual<Parameters<typeof comDesconto>, [preco: number, desconto: number]>>;", "Os dois parâmetros precisam ser `number`.", "Both parameters must be `number`."),
      ("tipo", "type _a = Vale<Igual<ReturnType<typeof comDesconto>, number>>;", "A função deve devolver `number`.", "The function must return `number`."),
      ("roda", "comDesconto(200, 25) === 150", "Com 200 e 25% o resultado é 150. A conta da função não precisava mudar.", "With 200 and 25% the result is 150. The function's arithmetic did not need to change."),
      ("roda", "_saida.join().includes('225.00')", "O vidro de 250 com 10% de desconto deve imprimir 225.00.", "The 250 pane with 10% off should print 225.00.")],
               [("O compilador já marcou os dois parâmetros. O que ele está pedindo?", "The compiler already marked both parameters. What is it asking for?"),
                ("O tipo vai depois do nome: `nome: tipo`. O do retorno vai depois dos parênteses.", "The type goes after the name: `name: type`. The return type goes after the parentheses."),
                ("`function comDesconto(preco: number, desconto: number): number`. Depois disso a chamada com `'250'` acusa: tire as aspas.", "`function withDiscount(price: number, discount: number): number`. After that the call with `'250'` is flagged: remove the quotes.")],
               ("Reparou? O `'250'` funcionava em JavaScript, porque `*` e `-` convertem texto sozinhos. Foi sorte: com `+`, `'250' + 10` teria virado `25010`. O contrato tira a sorte da conta.", "Notice? The `'250'` worked in JavaScript, because `*` and `-` convert text on their own. That was luck: with `+`, `'250' + 10` would have become `25010`. The contract takes luck out of it."),
               pecas=["number", "string", ": "]),
    ], ("Leia o diagnóstico na ordem: onde, o que entreguei, o que foi pedido. Depois decida qual dos dois está errado.", "Read a diagnostic in order: where, what I gave, what was asked for. Then decide which of the two is wrong.")),

    licao(("O compilador já sabe", "The compiler already knows"), 9, [
        ideia(("Inferência", "Inference"), [
            ("Não precisa anotar tudo. Em `const altura = 60` o compilador **infere** `number`. Repetir `const altura: number = 60` só dá mais uma coisa para manter.",
             "You do not need to annotate everything. In `const height = 60` the compiler **infers** `number`. Repeating `const height: number = 60` just adds one more thing to maintain."),
            ("Regra da oficina: anote as **fronteiras** (parâmetros, retorno do que é exportado, dados que entram) e deixe o miolo por conta da inferência. No editor, toque num nome para ver o tipo que ele deduziu.",
             "Workshop rule: annotate the **boundaries** (parameters, the return of what you export, incoming data) and leave the inside to inference. In the editor, tap a name to see the type it worked out.")],
            termo=(("Inferência", "Inference"), ("O compilador deduz o tipo a partir do valor e do uso, sem anotação.", "The compiler works out the type from the value and its use, with no annotation."))),
        ideia(("const guarda o detalhe, let alarga", "const keeps the detail, let widens"), [
            ("`const cor = 'azul'` tem o tipo `'azul'`: um **tipo literal**, porque nunca vai mudar. `let cor = 'azul'` vira `string`, porque pode mudar para qualquer texto. Isso se chama alargamento.",
             "`const color = 'blue'` has the type `'blue'`: a **literal type**, because it will never change. `let color = 'blue'` becomes `string`, because it may change to any text. This is called widening."),
            ("Dentro de um objeto, a propriedade também alarga, mesmo com `const` na frente: o objeto é fixo, o conteúdo não. Para fixar tudo **no tipo**, use `as const` (rodando, o objeto continua mudável).",
             "Inside an object the property widens too, even with `const` in front: the object is fixed, its contents are not. To pin everything **in the type**, use `as const` (at run time the object can still change).")],
            quem="rosa", **T("""
const cor = 'azul';            // tipo: 'azul' || type: 'blue'
let outra = 'azul';            // tipo: string || type: string
const vidro = { cor: 'azul' }; // tipo: { cor: string } || type: { color: string }
const fixo = { cor: 'azul' } as const; // tipo: { readonly cor: 'azul' } || type: { readonly color: 'blue' }
""")),
        ideia(("satisfies: conferir sem apagar", "satisfies: check without erasing"), [
            ("Anotar `const paleta: Record<string, string>` confere o objeto, mas **esquece** quais chaves existem: `paleta.xyz` passaria. Não anotar guarda as chaves, mas não confere nada.",
             "Annotating `const palette: Record<string, string>` checks the object but **forgets** which keys exist: `palette.xyz` would pass. Not annotating keeps the keys but checks nothing."),
            ("`satisfies` faz os dois: confere contra o tipo e mantém o que foi inferido. É a escolha comum para configuração, tema e tabela de rotas. No exemplo, `` `#${string}` `` é um tipo também: um texto que **começa com `#`**.",
             "`satisfies` does both: it checks against the type and keeps what was inferred. It is the usual choice for config, themes and route tables. In the example, `` `#${string}` `` is a type too: text that **starts with `#`**.")],
            **T("""
const paleta = {
  azul: '#2f6fb0',
  ambar: '#f0b44a',
} satisfies Record<string, `#${string}`>;

paleta.azul;  // existe || exists
paleta.roxo;  // erro: não existe || error: does not exist
""", erra=[2339])),
    ], [
        escolha(("Qual é o tipo de `janela.cor` depois desta linha?", "What is the type of `window.color` after this line?"), [
            op("`string`", "`string`", "Certo. O `const` prende a variável, não o conteúdo do objeto: alguém ainda pode escrever `janela.cor = 'verde'`.", "Right. `const` pins the variable, not the object's contents: someone can still write `window.color = 'green'`.", ok=True),
            op("`'azul'`", "`'blue'`", "Seria assim numa variável solta. Numa propriedade o tipo alarga, porque ela pode ser reatribuída.", "That would be so for a plain variable. A property widens, because it can be reassigned."),
            op("`readonly 'azul'`", "`readonly 'blue'`", "Só com `as const`. Um `const` na frente do objeto não torna as propriedades somente leitura.", "Only with `as const`. A `const` in front of the object does not make its properties read-only."),
            op("`any`, porque não foi anotado", "`any`, because it was not annotated", "Falta de anotação não é `any` quando há um valor: a inferência resolve.", "No annotation does not mean `any` when there is a value: inference handles it.")],
                [("O que o `const` impede: trocar `janela` ou trocar `janela.cor`?", "What does `const` prevent: replacing `window` or replacing `window.color`?"), ("Se algo pode mudar depois, o tipo precisa caber no que vier.", "If something can change later, its type must fit whatever comes."), ("`janela.cor = 'verde'` é permitido, então o tipo tem de aceitar qualquer texto: `string`.", "`window.color = 'green'` is allowed, so the type must accept any text: `string`.")],
                ("Propriedade de objeto alarga para o tipo geral, a menos que você use `as const`.", "An object property widens to the general type unless you use `as const`."), **T("const janela = { cor: 'azul', altura: 60 };")),
        encaixe(("`type Moldura = ...` dá nome a um tipo: aqui, só três cores (o `|` se lê “ou”). Quais valores cabem?", "`type Frame = ...` names a type: here, only three colors (read `|` as “or”). Which values fit?"), "type Moldura = 'azul' | 'verde' | 'ambar';", [
            ("'verde'", True, "É um dos três literais.", "It is one of the three literals."),
            ("'Azul'", False, "Literal compara letra por letra: `'Azul'` não é `'azul'`.", "Literals compare letter by letter: `'Blue'` is not `'blue'`."),
            ("corPadrao", True, "`corPadrao` é `const`, então o tipo dela é `'ambar'`, e cabe.", "`defaultColor` is a `const`, so its type is `'amber'`, and it fits."),
            ("escolhida", False, "Vale `'azul'` agora, mas foi criada com `let`: o tipo é `string`, e `string` não cabe em três opções.", "It holds `'blue'` now, but it was created with `let`: its type is `string`, and `string` does not fit into three options."),
            ("vidro.cor", False, "A propriedade foi inferida como `string`. O valor de hoje não conta; o tipo conta.", "The property was inferred as `string`. Today's value does not count; the type does."),
            ("fixo.cor", True, "Com `as const`, a propriedade guarda o literal `'verde'`.", "With `as const` the property keeps the literal `'green'`.")],
                [("O compilador não olha o valor de agora: olha o tipo que o nome ganhou ao nascer.", "The compiler does not look at the current value: it looks at the type the name got at birth."), ("Quem nasceu com `let`, ou dentro de um objeto comum, virou `string`.", "Whatever was born with `let`, or inside a plain object, became `string`."), ("Cabem três: `'verde'`, `corPadrao` e `fixo.cor`.", "Three fit: `'green'`, `defaultColor` and `fixed.color`.")],
                ("O que decide é o tipo, não o valor do momento. `const` e `as const` guardam o literal; `let` e propriedade comum alargam.", "What decides is the type, not the current value. `const` and `as const` keep the literal; `let` and plain properties widen."),
                **T("""
const corPadrao = 'ambar';
let escolhida = 'azul';
const vidro = { cor: 'azul' };
const fixo = { cor: 'verde' } as const;
""")),
        codigo(("O tema da catedral tem um erro de digitação que ninguém viu. Faça o compilador conferir que **toda** cor é um código `#...`, sem perder os nomes: `tema.borda` tem de continuar existindo e `tema.xyz` tem de dar erro. Use `satisfies`, sem escrever a lista de nomes à mão. Para ler o código: `type Cor` dá um nome ao tipo, e `keyof typeof tema` quer dizer “um dos nomes de `tema`” (você estuda os dois no mundo 2).", "The cathedral theme has a typo nobody saw. Make the compiler check that **every** color is a `#...` code, without losing the names: `theme.border` must still exist and `theme.xyz` must be an error. Use `satisfies`, without writing the list of names by hand. To read the code: `type Color` names a type, and `keyof typeof theme` means “one of the names in `theme`” (you study both in world 2)."), """
type Cor = `#${string}`;

const tema = {
  fundo: '#14172f',
  borda: 'f0b44a',
  texto: '#f3efe6',
};

export function pintar(nome: keyof typeof tema): Cor {
  return tema[nome];
}

console.log(pintar('borda'));
""", """
type Cor = `#${string}`;

const tema = {
  fundo: '#14172f',
  borda: '#f0b44a',
  texto: '#f3efe6',
} satisfies Record<string, Cor>;

export function pintar(nome: keyof typeof tema): Cor {
  return tema[nome];
}

console.log(pintar('borda'));
""", [("tipo", "type _a = Vale<Igual<keyof typeof tema, 'fundo' | 'borda' | 'texto'>>;", "O tema esqueceu os nomes das cores: uma anotação `Record<string, Cor>` apaga as chaves. Procure a palavra que confere sem apagar.", "The theme forgot its color names: a `Record<string, Color>` annotation erases the keys. Look for the word that checks without erasing."),
      ("texto", "satisfies", "Falta o `satisfies`. Sem conferência, a próxima cor sem `#` só aparece no uso; com a lista de nomes escrita à mão, há dois lugares para manter iguais.", "`satisfies` is missing. With no check, the next color without `#` only shows up where it is used; with the names listed by hand, you have two places to keep in sync."),
      ("roda", "tema.borda === '#f0b44a'", "A borda deve ser `#f0b44a`.", "The border should be `#f0b44a`.")],
               [("Você quer duas coisas ao mesmo tempo: conferir e não esquecer. Qual das três formas do cartão faz isso?", "You want two things at once: check and not forget. Which of the three forms on the card does that?"),
                ("`{ ... } satisfies Tipo` vai depois da chave que fecha o objeto.", "`{ ... } satisfies Type` goes after the brace that closes the object."),
                ("`} satisfies Record<string, Cor>;` e o compilador aponta `borda`: falta o `#`.", "`} satisfies Record<string, Color>;` and the compiler points at `border`: the `#` is missing.")],
               ("O erro agora aparece na linha da cor errada, e não três arquivos depois. Além disso, `keyof typeof tema` continua sabendo os três nomes.", "The error now shows on the line of the wrong color, not three files later. And `keyof typeof theme` still knows all three names."),
               pecas=["satisfies", "as const", "Record<string, Cor>"]),
    ], ("Anote as fronteiras, deixe o miolo inferir. `as const` fixa os literais no tipo; `satisfies` confere sem esquecer.", "Annotate the boundaries, let the inside be inferred. `as const` pins the literals in the type; `satisfies` checks without forgetting.")),

    licao(("any apaga a luz", "any turns off the light"), 9, [
        ideia(("O vidro que aceita tudo", "The pane that accepts anything"), [
            ("`any` não é um tipo qualquer: é a **ausência de conferência**. Com ele você lê propriedade que não existe, chama o que não é função, e nada avisa. Pior: ele se espalha. O que sai de um `any` também é `any`.",
             "`any` is not just another type: it is the **absence of checking**. With it you can read a property that does not exist, call what is not a function, and nothing warns you. Worse: it spreads. Whatever comes out of an `any` is also `any`."),
            ("E ele chega sem ser convidado: `JSON.parse` devolve `any`, `resposta.json()` devolve `Promise<any>`, e bibliotecas antigas também. Um estudo de 2026 com 16 projetos TypeScript mostrou que boa parte das falhas mora nas bordas: ferramentas, configuração e uso errado de API, onde o tipo não alcança ou foi calado.",
             "And it shows up uninvited: `JSON.parse` returns `any`, `response.json()` returns `Promise<any>`, and so do old libraries. A 2026 study of 16 TypeScript projects showed that much of what breaks lives at the edges: tooling, configuration and misused APIs, where types do not reach or were silenced.")],
            **T("""
const vidro = JSON.parse('{"altura": 60}'); // any
vidro.largura.toFixed(2); // compila... e quebra rodando || compiles... and breaks at run time
const area = vidro.altura * 2; // area também é any || area is any too
""")),
        ideia(("unknown pergunta antes", "unknown asks first"), [
            ("`unknown` também aceita qualquer valor, mas **não deixa usar** sem provar o que é. É a caixa fechada: dá para carregar, não dá para abrir sem olhar.",
             "`unknown` also accepts any value, but it **will not let you use it** until you prove what it is. It is the closed box: you can carry it, but not open it without looking."),
            ("Você prova com código comum de JavaScript: `typeof x === 'string'`, `Array.isArray(x)`, `x instanceof Error`. Dentro do `if`, o compilador estreita o tipo sozinho.",
             "You prove it with ordinary JavaScript: `typeof x === 'string'`, `Array.isArray(x)`, `x instanceof Error`. Inside the `if`, the compiler narrows the type by itself.")],
            termo=(("unknown", "unknown"), ("Um valor de tipo ainda não provado. Aceita tudo na entrada e nada no uso, até você testar.", "A value whose type is not proven yet. It takes anything in and allows nothing out until you test it.")),
            quem="lumen", **T("""
const dado: unknown = JSON.parse('"azul"');

if (typeof dado === 'string') {
  dado.toUpperCase(); // aqui dentro é string || in here it is a string
}
""")),
    ], [
        banca(("Rode na cabeça antes de rodar na oficina.", "Run it in your head before the workshop does."), {"tipo": "classificar", "categorias": [{"id": "ed", "texto": P("Avisa no editor", "Warns in the editor")}, {"id": "ro", "texto": P("Só quebra rodando", "Only breaks at run time")}, {"id": "na", "texto": P("Nem avisa nem quebra", "Neither warns nor breaks")}], "itens": [
            {"texto": P("`const a: any = 5;` e depois `a.toUpperCase()`", "`const a: any = 5;` then `a.toUpperCase()`"), "certa": "ro", "fb": P("Com `any` o compilador cala. Número não tem `toUpperCase`, então dá TypeError ao rodar.", "With `any` the compiler stays quiet. Numbers have no `toUpperCase`, so it throws a TypeError at run time.")},
            {"texto": P("`const b: unknown = 5;` e depois `b.toUpperCase()`", "`const b: unknown = 5;` then `b.toUpperCase()`"), "certa": "ed", "fb": P("`unknown` não deixa usar sem provar: TS18046 no editor.", "`unknown` does not allow use without proof: TS18046 in the editor.")},
            {"texto": P("`const c: any = 'azul';` e depois `const n: number = c;` e `n + 1`", "`const c: any = 'blue';` then `const n: number = c;` and `n + 1`"), "certa": "na", "fb": P("O pior caso: `any` entra em `number` sem aviso e a conta vira o texto `azul1`. Ninguém reclama; só o resultado está errado.", "The worst case: `any` slips into `number` with no warning and the sum becomes the text `blue1`. Nobody complains; only the result is wrong.")},
            {"texto": P("`const d = 5;` e depois `d.toUpperCase()`", "`const d = 5;` then `d.toUpperCase()`"), "certa": "ed", "fb": P("Sem anotação, mas inferido como `5`: o compilador sabe que não existe.", "Not annotated, but inferred as `5`: the compiler knows it does not exist.")}]},
              [("Pergunte primeiro: o compilador está olhando para esse valor, ou foi mandado embora?", "Ask first: is the compiler looking at this value, or was it sent away?"), ("Quebrar rodando exige chamar algo que não existe. Somar um texto não quebra, só dá errado.", "Breaking at run time takes calling something that does not exist. Adding text does not break, it just goes wrong."), ("`any` com método inexistente: quebra rodando. `any` copiado para `number` e somado: silêncio total.", "`any` with a missing method: breaks at run time. `any` copied into `number` and added: total silence.")],
              ("O caso mais caro é o que não avisa nem quebra: o número errado segue para o relatório.", "The costliest case is the one that neither warns nor breaks: the wrong number goes on to the report."),
              previsao=(("Um valor `any` é guardado em `const n: number`. O que acontece com a conferência de `n` dali em diante?", "An `any` value is stored in `const n: number`. What happens to the checking of `n` from then on?"),
                        [("`n` passa a ser `any` também", "`n` becomes `any` too"), ("O compilador confia que é número", "The compiler trusts that it is a number"), ("Dá erro na atribuição", "The assignment is an error"), ("O valor é convertido para número", "The value is converted to a number")], 1,
                        ("O compilador acredita na anotação: `n` é `number` para ele, mesmo que dentro haja um texto. O `any` mentiu e saiu de cena.", "The compiler believes the annotation: `n` is a `number` as far as it knows, even with text inside. The `any` lied and left the scene."))),
        codigo(("O leitor de preços usa `any` e devolve lixo quando a etiqueta vem errada. Troque por `unknown` e devolva **sempre** um número de verdade: o próprio número, o texto convertido, ou `0` para qualquer outra coisa. `NaN` e `Infinity` não são preço.", "The price reader uses `any` and returns garbage when a label comes in wrong. Switch to `unknown` and **always** return a real number: the number itself, the converted text, or `0` for anything else. `NaN` and `Infinity` are not prices."), """
export function lerPreco(bruto: any): number {
  return bruto.trim();
}

for (const x of [120, ' 80 ', null, { preco: 5 }]) {
  console.log(lerPreco(x));
}
""", """
export function lerPreco(bruto: unknown): number {
  if (typeof bruto === 'number') return Number.isFinite(bruto) ? bruto : 0;
  if (typeof bruto === 'string') {
    const valor = Number(bruto);
    return Number.isFinite(valor) ? valor : 0;
  }
  return 0;
}

for (const x of [120, ' 80 ', null, { preco: 5 }]) {
  console.log(lerPreco(x));
}
""", [("tipo", "type _a = Vale<Igual<Parameters<typeof lerPreco>[0], unknown>>;", "O parâmetro ainda não é `unknown`.", "The parameter is not `unknown` yet."),
      ("roda", "lerPreco(120) === 120", "Um número já é o preço: devolva como veio.", "A number is already the price: return it as it came."),
      ("roda", "lerPreco(' 80 ') === 80", "O texto `' 80 '` devia virar o número 80. `Number()` já ignora espaços nas pontas.", "The text `' 80 '` should become the number 80. `Number()` already ignores spaces at the ends."),
      ("roda", "[null, undefined, {}, [], true].every(x => lerPreco(x) === 0)", "`null`, objeto, lista e booleano não são preço: devolva 0. Cuidado, `Number(null)` é 0, mas `Number([])` e `Number(true)` também dão números.", "`null`, objects, lists and booleans are not prices: return 0. Careful: `Number(null)` is 0, but `Number([])` and `Number(true)` give numbers too."),
      ("roda", "lerPreco('«caro|pricey»') === 0", "O texto `'caro'` virou `NaN`, e `NaN` é um `number` para o compilador. Confira com `Number.isFinite`.", "The text `'pricey'` became `NaN`, and `NaN` is a `number` to the compiler. Check with `Number.isFinite`."),
      ("roda", "[NaN, Infinity, 'Infinity'].every(x => lerPreco(x) === 0)", "`NaN` e `Infinity` têm tipo `number` e não são preço: devolva 0, venham como número ou como texto. `Number.isFinite` recusa os dois.", "`NaN` and `Infinity` have type `number` and are not prices: return 0, whether they come as a number or as text. `Number.isFinite` rejects both.")],
               [("Quais são as três situações do pedido? Cada uma vira um caminho na função.", "What are the three situations in the request? Each becomes a path in the function."),
                ("`if (typeof bruto === 'number') ...` e o mesmo para `'string'`. O que sobrar é 0.", "`if (typeof raw === 'number') ...` and the same for `'string'`. Whatever is left is 0."),
                ("No caso do texto: `const valor = Number(bruto); return Number.isFinite(valor) ? valor : 0;` O número passa pelo mesmo teste.", "For the text case: `const value = Number(raw); return Number.isFinite(value) ? value : 0;` The number takes the same test.")],
               ("Um `unknown` obrigou você a pensar em cada caso. E ficou uma lição: `NaN` tem tipo `number`. O tipo certo não garante o valor certo.", "One `unknown` made you think about every case. And a lesson remains: `NaN` has type `number`. The right type does not guarantee the right value."),
               pecas=["unknown", "typeof bruto", "=== 'number'", "=== 'string'", "Number.isFinite("]),
        escolha(("Devolver `0` para uma etiqueta ilegível resolve o tipo. No sistema de cobrança, qual é o problema dessa escolha?", "Returning `0` for an unreadable label satisfies the type. In the billing system, what is the problem with that choice?"), [
            op("Falha vira vidro de graça, e ninguém fica sabendo", "Failure becomes a free pane, and nobody finds out", "Isso. O 0 é um preço possível: quem recebe não distingue “grátis” de “não consegui ler”. No mundo 4 você devolve a falha como parte do tipo.", "Yes. 0 is a possible price: the receiver cannot tell “free” from “could not read”. In world 4 you will return failure as part of the type.", ok=True),
            op("`0` não é do tipo `number` em modo estrito", "`0` is not of type `number` in strict mode", "É sim: `0` é um `number` comum.", "It is: `0` is a plain `number`."),
            op("O compilador passa a tratar o retorno como `any`", "The compiler starts treating the return as `any`", "O retorno continua `number`; nada se espalha aqui.", "The return stays `number`; nothing spreads here."),
            op("Fica mais lento, porque testa o tipo a cada chamada", "It gets slower, because it checks the type on every call", "O custo de um `typeof` é desprezível perto de cobrar errado.", "The cost of a `typeof` is negligible next to billing wrong.")],
                [("Pense em quem lê o retorno, longe daqui.", "Think of whoever reads the return value, far from here."), ("Um valor que serve para “deu certo” e para “deu errado” esconde a diferença.", "A value that serves for both “it worked” and “it failed” hides the difference."), ("Existe vidro de cortesia que custa 0 de verdade.", "There are courtesy panes that really cost 0.")],
                ("Compilar não é estar certo. Esconder a falha num valor comum é um dos erros mais frequentes em código tipado.", "Compiling is not being right. Hiding failure inside an ordinary value is one of the most common mistakes in typed code."), quem="lumen"),
    ], ("`any` desliga a conferência e se espalha. O que vem de fora entra como `unknown` e só sai provado.", "`any` switches checking off and spreads. What comes from outside enters as `unknown` and only leaves proven.")),

    licao(("O tipo some quando roda", "Types vanish at run time"), 9, [
        ideia(("Apagado antes de rodar", "Erased before running"), [
            ("O navegador não conhece TypeScript. Antes de rodar, os tipos são **apagados**: `const preco: number = x` vira `const preco = x`. Nenhuma conferência sobra no programa.",
             "The browser does not know TypeScript. Before running, types are **erased**: `const price: number = x` becomes `const price = x`. No check is left in the program."),
            ("Daí saem duas regras. Um: `if (x é Peca)` não existe; só dá para testar valores (`typeof`, `in`, comparação). Dois: anotar um dado externo **não o confere**. Se o servidor mudar o campo, o tipo continua dizendo o que você escreveu.",
             "Two rules follow. One: there is no `if (x is Piece)`; you can only test values (`typeof`, `in`, comparison). Two: annotating external data **does not check it**. If the server changes the field, the type keeps saying what you wrote.")],
            termo=(("Apagamento de tipos", "Type erasure"), ("Os tipos existem só para o compilador e somem do JavaScript gerado.", "Types exist only for the compiler and vanish from the generated JavaScript."))),
        ideia(("Quem confere e quem só apaga", "Who checks and who only erases"), [
            ("Num projeto de hoje são **ferramentas diferentes**. O Vite e o próprio Node apagam os tipos para rodar depressa e **não conferem nada**. Quem confere é o `tsc`. Se ele não roda na esteira de integração, o seu projeto “em TypeScript” vai ao ar com erro de tipo.",
             "In today's projects these are **different tools**. Vite and Node itself erase types to run fast and **check nothing**. The checker is `tsc`. If it does not run in continuous integration, your “TypeScript” project ships with type errors."),
            ("Atenção a um verde falso. Num projeto com **um** `tsconfig`, use `tsc --noEmit`. O molde do Vite tem três: o `tsconfig.json` da raiz só aponta para os outros (`references`). Ali, `tsc --noEmit` termina bem **sem conferir arquivo nenhum**; o certo é `tsc -b`.",
             "Watch out for a false green. In a project with **one** `tsconfig`, use `tsc --noEmit`. The Vite template has three: the root `tsconfig.json` only points at the others (`references`). There, `tsc --noEmit` succeeds **without checking a single file**; use `tsc -b`."),
            ("O rigor mora no `tsconfig.json`. `strict` já vem ligado desde o TypeScript 6 e inclui `strictNullChecks` e `noImplicitAny`. Vale ligar também `noUncheckedIndexedAccess`: ele lembra que `lista[0]` pode não existir.",
             "Strictness lives in `tsconfig.json`. `strict` is on by default since TypeScript 6 and includes `strictNullChecks` and `noImplicitAny`. Also worth turning on: `noUncheckedIndexedAccess`, which reminds you that `list[0]` may not exist.")],
            quem="lumen", **T("""
{
  "compilerOptions": {
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "noEmit": true
  }
}
""", solto=True)),
        ideia(("O que não dá para só apagar", "What cannot simply be erased"), [
            ("Quase tudo do TypeScript some sem deixar rastro. As exceções **geram código**: `enum` vira um objeto, e `constructor(private nome: string)` vira uma atribuição. O Node, que só apaga, recusa os dois. Por isso projeto novo troca `enum` por uma união de literais, e liga `erasableSyntaxOnly` para barrar o resto.",
             "Almost everything in TypeScript vanishes without a trace. The exceptions **generate code**: an `enum` becomes an object, and `constructor(private name: string)` becomes an assignment. Node, which only erases, refuses both. So new projects swap `enum` for a union of literals and turn on `erasableSyntaxOnly` to block the rest."),
            ("Em projeto antigo você vai encontrar `enum`, e não precisa sair apagando: ele funciona. Só saiba que `Cor.Azul` existe rodando, e um `type` não.",
             "In older projects you will meet `enum`, and there is no need to rush and delete it: it works. Just know that `Color.Blue` exists at run time, and a `type` does not.")],
            quem="rosa", **T("""
enum CorAntiga { Azul = 'azul', Rubi = 'rubi' }  // gera um objeto || generates an object
type Cor = 'azul' | 'rubi';                      // some por inteiro || vanishes entirely

const a: CorAntiga = CorAntiga.Azul;
const b: Cor = 'azul';
const c: CorAntiga = 'azul'; // erro: enum de texto só aceita o próprio nome || error: a string enum only takes its own names
""".replace("CorAntiga", "«CorAntiga|OldColor»").replace("Azul", "«Azul|Blue»").replace("Rubi", "«Rubi|Ruby»"), erra=[2322])),
        ideia(("De onde vêm os tipos", "Where types come from"), [
            ("Cada arquivo é um **módulo**: `export` mostra, `import` traz. Quando você traz só um tipo, escreva `import type`: a linha inteira some, e quem apaga não precisa adivinhar se aquilo é tipo ou valor. O molde do Vite cobra isso com `verbatimModuleSyntax`.",
             "Each file is a **module**: `export` shows, `import` brings in. When you bring in only a type, write `import type`: the whole line vanishes, and the eraser does not have to guess whether it is a type or a value. The Vite template demands it with `verbatimModuleSyntax`."),
            ("Biblioteca escrita em JavaScript pode trazer os tipos em arquivos `.d.ts`, que só **declaram**. Se não traz, a comunidade publica à parte: `npm i -D @types/react`. Esse arquivo é uma promessa escrita por alguém: se a versão dele não bate com a da biblioteca, o tipo mente.",
             "A library written in JavaScript may ship its types in `.d.ts` files, which only **declare**. If it does not, the community publishes them separately: `npm i -D @types/react`. That file is a promise someone wrote: if its version does not match the library's, the type lies.")],
            quem="lumen", **T("""
import type { ReactNode } from 'react';   // só o tipo: some ao rodar || only the type: gone at run time
import { useState } from 'react';         // valor: continua no programa || a value: stays in the program

declare const VERSAO: string;             // “existe, confie”: ninguém confere || “it exists, trust me”: nobody checks
""".replace("VERSAO", "«VERSAO|VERSION»"), react=True)),
    ], [
        classificar(("O programa foi montado e vai rodar no navegador. O que ainda existe lá?", "The program was built and is about to run in the browser. What is still there?"),
                    [("some", "Some inteiro", "Vanishes entirely"), ("fica", "Deixa código", "Leaves code")], [
            ("`type Cor = 'azul' | 'rubi'`", "`type Color = 'blue' | 'ruby'`", "some", "Apelido de tipo não tem valor nenhum por trás.", "A type alias has no value behind it."),
            ("`const CORES = ['azul', 'rubi'] as const`", "`const COLORS = ['blue', 'ruby'] as const`", "fica", "A lista é um valor e continua. Só o `as const` some, e por isso ela **não** fica congelada rodando.", "The list is a value and stays. Only `as const` vanishes, which is why it is **not** frozen at run time."),
            ("`enum Cor { Azul, Rubi }`", "`enum Color { Blue, Ruby }`", "fica", "`enum` gera um objeto. É a exceção que as ferramentas que só apagam recusam.", "An `enum` generates an object. It is the exception that erase-only tools refuse."),
            ("`import type { ReactNode } from 'react'`", "`import type { ReactNode } from 'react'`", "some", "Com `type`, a importação inteira é apagada.", "With `type`, the whole import is erased."),
            ("`valor as number`", "`value as number`", "some", "Sobra só `valor`, sem conversão nenhuma. Quem converte é `Number(valor)`.", "Only `value` is left, with no conversion at all. `Number(value)` is what converts.")],
                    [("Pergunte: isto é um valor, que dá para imprimir, ou só uma afirmação sobre ele?", "Ask: is this a value you could print, or only a statement about one?"), ("`as const` e `as number` são afirmações. A lista não é.", "`as const` and `as number` are statements. The list is not."), ("Deixam código só a lista `CORES` e o `enum`.", "Only the `COLORS` list and the `enum` leave code.")],
                    ("Se some, não protege rodando e não pode ser percorrido num laço. Se fica, pesa no pacote e existe de verdade.", "If it vanishes, it does not protect at run time and cannot be looped over. If it stays, it weighs on the bundle and really exists.")),
        classificar(("Quem pega cada problema: o `tsc`, ou só um teste (ou o cliente) com o programa rodando?", "Who catches each problem: `tsc`, or only a test (or the customer) with the program running?"),
                    [("tsc", "O `tsc`", "`tsc`"), ("roda", "Só rodando", "Only at run time")], [
            ("Chamar `pintar('azull')` num parâmetro `'azul' | 'verde'`", "Calling `paint('bluee')` on a `'blue' | 'green'` parameter", "tsc", "Literal errado é erro de tipo.", "A wrong literal is a type error."),
            ("A API passou a mandar `preco` como texto", "The API started sending `price` as text", "roda", "O tipo descreve o que você escreveu, não o que chegou. Só uma validação rodando percebe.", "The type describes what you wrote, not what arrived. Only a running check notices."),
            ("Desconto de 10% calculado como 10 reais", "A 10% discount computed as 10 reais", "roda", "`number` menos `number` é `number`. O compilador não sabe a sua regra de negócio.", "`number` minus `number` is `number`. The compiler does not know your business rule."),
            ("Esquecer de devolver valor numa função `: number`", "Forgetting to return a value in a `: number` function", "tsc", "TS2355 ou TS2366: falta retorno em algum caminho.", "TS2355 or TS2366: some path has no return."),
            ("`lista[10]` numa lista de 3 itens, só com `strict`", "`list[10]` on a 3-item list, with only `strict`", "roda", "`strict` sozinho não cobre índice. Com `noUncheckedIndexedAccess` o tipo vira `T | undefined` e o `tsc` avisa.", "`strict` alone does not cover indexing. With `noUncheckedIndexedAccess` the type becomes `T | undefined` and `tsc` warns.")],
                    [("O compilador lê o código, nunca os dados.", "The compiler reads code, never data."), ("Regra de negócio errada com tipos certos compila sem um pio.", "A wrong business rule with the right types compiles without a peep."), ("O `tsc` pega: `'azull'` e o retorno esquecido. O resto só aparece rodando.", "`tsc` catches `'bluee'` and the forgotten return. The rest only shows at run time.")],
                    ("Tipo confere forma. Conteúdo, regra e dado externo pedem teste e validação.", "Types check shape. Content, rules and external data need tests and validation.")),
        escolha(("O projeto da Rosa usa Vite. `npm run build` passou, o site foi ao ar, e a página de pedidos quebra com um erro que o editor dela mostrava em vermelho. O que faltou?", "Rosa's project uses Vite. `npm run build` passed, the site went live, and the orders page breaks with an error her editor was showing in red. What was missing?"), [
            op("Rodar o `tsc` antes do build, na esteira", "Running `tsc` before the build, in CI", "Exato. O Vite só apaga os tipos. No projeto criado pelo Vite o script é `\"build\": \"tsc -b && vite build\"`, e a esteira barra o merge se falhar. Alguém tirou o `tsc -b` daqui.", "Exactly. Vite only erases types. In a project created by Vite the script is `\"build\": \"tsc -b && vite build\"`, and CI blocks the merge if it fails. Someone removed the `tsc -b` here.", ok=True),
            op("Ligar `strict: true` no tsconfig, que o Vite então obedeceria", "Turning on `strict: true` in tsconfig, which Vite would then obey", "O Vite não confere tipos com nenhuma opção de rigor. E o editor já mostrava o erro.", "Vite does not check types at any strictness. And the editor was already showing the error."),
            op("Instalar as definições `@types/react` como dependência de produção", "Installing `@types/react` as a production dependency", "Definições de tipo só servem ao compilador; não mudam o que roda.", "Type definitions only serve the compiler; they do not change what runs."),
            op("Publicar os arquivos `.ts` junto, para o navegador conferir", "Publishing the `.ts` files too, so the browser can check", "Navegador nenhum confere tipos.", "No browser checks types.")],
                [("O build passou mesmo com o erro. O que o Vite faz com os tipos?", "The build passed despite the error. What does Vite do with types?"), ("Apagar e conferir são trabalhos separados.", "Erasing and checking are separate jobs."), ("O `tsc` confere e termina com falha se houver erro. Quem precisa chamá-lo é o script.", "`tsc` checks and exits with a failure if there are errors. The script has to call it.")],
                ("Bundler apaga, `tsc` confere. Sem os dois na esteira, o vermelho do editor é só um conselho.", "The bundler erases, `tsc` checks. Without both in CI, the red in the editor is just advice."), quem="rosa"),
        codigo(("Este programa compila e quebra. O tipo promete que toda peça tem `medida`, mas o lote chegou de fora com uma peça sem. Conserte o **contrato** para dizer a verdade e deixe a função tratar a falta com o texto `sem medida`.", "This program compiles and breaks. The type promises every piece has a `measure`, but the batch came from outside with one missing. Fix the **contract** so it tells the truth, and let the function handle the gap with the text `no measure`."), """
type Peca = { nome: string; medida: { altura: number } };

// chegou de fora: o compilador acredita na anotação || came from outside: the compiler believes the annotation
const lote: Peca[] = JSON.parse('[{"nome":"«folha|leaf»","medida":{"altura":30}},{"nome":"«lua|moon»"}]');

export function descrever(peca: Peca): string {
  return `${peca.nome}: ${peca.medida.altura} cm`;
}

for (const p of lote) console.log(descrever(p));
""", """
type Peca = { nome: string; medida?: { altura: number } };

// chegou de fora: o compilador acredita na anotação || came from outside: the compiler believes the annotation
const lote: Peca[] = JSON.parse('[{"nome":"«folha|leaf»","medida":{"altura":30}},{"nome":"«lua|moon»"}]');

export function descrever(peca: Peca): string {
  if (!peca.medida) return `${peca.nome}: «sem medida|no measure»`;
  return `${peca.nome}: ${peca.medida.altura} cm`;
}

for (const p of lote) console.log(descrever(p));
""", [("tipo", "const _p: Peca = { nome: 'x' };", "O contrato ainda jura que `medida` sempre vem. Marque como opcional com `?`.", "The contract still swears `measure` is always there. Mark it optional with `?`."),
      ("roda", "descrever({ nome: '«lua|moon»' }) === '«lua: sem medida|moon: no measure»'", "Sem medida, a descrição deve ser `lua: sem medida`.", "With no measure, the description should be `moon: no measure`."),
      ("roda", "descrever({ nome: '«folha|leaf»', medida: { altura: 30 } }) === '«folha|leaf»: 30 cm'", "Com medida, continua `folha: 30 cm`.", "With a measure, it stays `leaf: 30 cm`."),
      ("roda", "descrever({ nome: 'x', medida: { altura: 0 } }) === 'x: 0 cm'", "Altura 0 é uma medida, não é falta. Teste `medida`, não `altura`.", "Height 0 is a measure, not a gap. Test `measure`, not `height`.")],
               [("Quem está mentindo: a função ou o tipo?", "Who is lying: the function or the type?"),
                ("`medida?: { altura: number }` diz que ela pode faltar. Depois disso o compilador mostra onde a falta dói.", "`measure?: { height: number }` says it may be missing. After that the compiler shows where the gap hurts."),
                ("Na função: `` if (!peca.medida) return `${peca.nome}: sem medida`; `` antes do retorno normal.", "In the function: `` if (!piece.measure) return `${piece.name}: no measure`; `` before the normal return.")],
               ("Assim que o contrato parou de mentir, o compilador passou a ajudar. O `JSON.parse` continua sem conferir nada: isso você resolve de vez no mundo 9.", "As soon as the contract stopped lying, the compiler started helping. `JSON.parse` still checks nothing: you will solve that for good in world 9."),
               pecas=["?", "if (!peca.medida)", "return"]),
    ], ("O tipo é apagado antes de rodar. O `tsc` confere forma; regra e dado externo pedem teste e validação.", "Types are erased before running. `tsc` checks shape; rules and external data need tests and validation."), quem="lumen"),
]

DESAFIO = licao(("As etiquetas trocadas", "The mixed-up labels"), 12, [], [
    linha(("Encomenda da Madre Lúmen: as etiquetas do depósito se misturaram. Comece pelo diagnóstico. Qual linha o compilador recusa?", "An order from Mother Lúmen: the storeroom labels got mixed up. Start with the diagnostic. Which line does the compiler refuse?"), """
type Cor = 'azul' | 'rubi' | 'ambar';

function rotulo(cor: Cor, altura: number) {
  return `${cor} · ${altura} cm`;
}

const etiqueta = { cor: 'rubi', altura: 40 };
const corDaJanela = 'azul';

rotulo(corDaJanela, 30);
rotulo(etiqueta.cor, etiqueta.altura);
""", 11, "Argument of type 'string' is not assignable to parameter of type 'Cor'.",
          [("As duas chamadas passam textos que existem na lista. Então o problema não é o valor.", "Both calls pass text that is on the list. So the problem is not the value."), ("Compare como nasceram `corDaJanela` e `etiqueta.cor`.", "Compare how `windowColor` and `label.color` were born."), ("Propriedade de objeto alarga para `string`; `const` solta guarda o literal.", "An object property widens to `string`; a plain `const` keeps the literal.")],
          ("`etiqueta.cor` vale `'rubi'`, mas o tipo dela é `string`. O conserto é na origem: `as const`, ou anotar `etiqueta` com um contrato.", "`label.color` holds `'ruby'`, but its type is `string`. The fix is at the source: `as const`, or annotating `label` with a contract."),
          fbs={10: ("`corDaJanela` é `const`: o tipo é o literal `'azul'`, que cabe em `Cor`.", "`windowColor` is a `const`: its type is the literal `'blue'`, which fits `Color`."), 7: ("O objeto em si é válido. O que acontece com o tipo de `cor` dentro dele?", "The object itself is valid. What happens to the type of `color` inside it?")}, erra=2345, quem="lumen"),
    codigo(("Agora conserte o depósito. São **quatro** etiquetas com valor e tipo incompatíveis. Corrija os dados, não o contrato: `Etiqueta` está certo. Nada de `any`, `as` ou `!`.", "Now fix the storeroom. There are **four** labels whose value and type do not match. Correct the data, not the contract: `Label` is right. No `any`, `as` or `!`."), """
type Cor = 'azul' | 'rubi' | 'ambar' | 'verde';
type Etiqueta = { nome: string; cor: Cor; altura: number; pronta: boolean };

const etiquetas: Etiqueta[] = [
  { nome: '«folha|leaf»', cor: 'verde', altura: 30, pronta: true },
  { nome: '«sol|sun»', cor: 'ambar', altura: '45', pronta: true },
  { nome: '«lua|moon»', cor: '«Azul|Blue»', altura: 25, pronta: false },
  { nome: 7, cor: 'rubi', altura: 60, pronta: true },
  { nome: '«pomba|dove»', cor: 'azul', altura: 35, pronta: '«não|no»' },
];

const total = etiquetas.reduce((soma, e) => soma + e.altura, 0);
console.log(total);
""", """
type Cor = 'azul' | 'rubi' | 'ambar' | 'verde';
type Etiqueta = { nome: string; cor: Cor; altura: number; pronta: boolean };

const etiquetas: Etiqueta[] = [
  { nome: '«folha|leaf»', cor: 'verde', altura: 30, pronta: true },
  { nome: '«sol|sun»', cor: 'ambar', altura: 45, pronta: true },
  { nome: '«lua|moon»', cor: 'azul', altura: 25, pronta: false },
  { nome: '7', cor: 'rubi', altura: 60, pronta: true },
  { nome: '«pomba|dove»', cor: 'azul', altura: 35, pronta: false },
];

const total = etiquetas.reduce((soma, e) => soma + e.altura, 0);
console.log(total);
""", [("tipo", "type _a = Vale<Igual<Etiqueta, { nome: string; cor: Cor; altura: number; pronta: boolean }>>; type _b = Vale<Igual<Cor, 'azul' | 'rubi' | 'ambar' | 'verde'>>;", "O contrato mudou. Aqui quem está errado são os dados.", "The contract changed. Here the data is what is wrong."),
      ("roda", "etiquetas.length === 5", "Nenhuma etiqueta pode sumir: são cinco peças no depósito.", "No label may vanish: there are five pieces in the storeroom."),
      ("roda", "total === 195", "A soma das alturas deve dar 195. Confira se você manteve as medidas originais.", "The heights should add up to 195. Check that you kept the original measures."),
      ("roda", "etiquetas[4]?.pronta === false", "A pomba veio com `'não'`: ela não está pronta. Um texto não vazio seria verdadeiro num `if`.", "The dove came with `'no'`: it is not ready. A non-empty string would be truthy in an `if`."),
      ("roda", "etiquetas[2]?.cor === 'azul'", "A lua é azul, escrita como o contrato pede.", "The moon is blue, spelled the way the contract asks."),
      ("roda", "etiquetas.every(e => typeof e.nome === 'string')", "Um nome continua sendo número, com o aviso calado. Escreva-o entre aspas: `'7'`.", "One name is still a number, with the warning silenced. Write it in quotes: `'7'`."),
      ("!texto", r"\bas\b|\bany\b|!\s*[,;})\]]", "Sem `any`, `as` ou `!`: eles calam o aviso e deixam o dado errado no depósito.", "No `any`, `as` or `!`: they silence the warning and leave the bad data in the storeroom.")],
           [("O compilador marcou quatro linhas. Vá uma por uma: o que veio e o que foi pedido?", "The compiler marked four lines. Go one by one: what came and what was asked for?"),
            ("Aspas em número, maiúscula em literal, número em nome, texto em booleano.", "Quotes on a number, a capital in a literal, a number as a name, text in a boolean."),
            ("`altura: 45`, `cor: 'azul'`, `nome: '7'`, `pronta: false`.", "`height: 45`, `color: 'blue'`, `name: '7'`, `ready: false`.")],
           ("As cinco etiquetas encaixam, e a soma saiu 195. Com o `'45'` em texto, a soma teria virado `3045256035`.", "All five labels fit, and the sum came out as 195. With `'45'` as text, it would have become `3045256035`."), quem="lumen"),
    codigo(("Última peça: a máquina de etiquetas recebe **qualquer coisa** do leitor do depósito. Complete `montarEtiqueta`: se `entrada` for um texto não vazio, devolva-o sem espaços nas pontas e em maiúsculas; se for um número finito, devolva `Nº 7`; para o resto, `null`.", "Last piece: the label machine receives **anything** from the storeroom reader. Complete `makeLabel`: if `input` is non-empty text, return it trimmed and in upper case; if it is a finite number, return `No. 7`; for the rest, `null`."), """
export function montarEtiqueta(entrada: unknown): string | null {
  // seu código aqui || your code here
  return null;
}

for (const x of [' «folha|leaf» ', 7, '', NaN, [1], null]) console.log(montarEtiqueta(x));
""", """
export function montarEtiqueta(entrada: unknown): string | null {
  if (typeof entrada === 'string') {
    const texto = entrada.trim();
    return texto === '' ? null : texto.toUpperCase();
  }
  if (typeof entrada === 'number' && Number.isFinite(entrada)) return `«Nº|No.» ${entrada}`;
  return null;
}

for (const x of [' «folha|leaf» ', 7, '', NaN, [1], null]) console.log(montarEtiqueta(x));
""", [("tipo", "type _a = Vale<Igual<typeof montarEtiqueta, (entrada: unknown) => string | null>>;", "A assinatura precisa continuar `(entrada: unknown) => string | null`.", "The signature must stay `(input: unknown) => string | null`."),
      ("roda", "montarEtiqueta(' «lua|moon» ') === '«LUA|MOON»'", "O texto `' lua '` deve virar `LUA`.", "The text `' moon '` should become `MOON`."),
      ("roda", "montarEtiqueta(7) === '«Nº 7|No. 7»' && montarEtiqueta(0) === '«Nº 0|No. 0»'", "Número vira `Nº 7`. E o 0 também é um número: não o trate como falta.", "A number becomes `No. 7`. And 0 is a number too: do not treat it as missing."),
      ("roda", "montarEtiqueta('') === null && montarEtiqueta('   ') === null", "Texto vazio, ou só com espaços, não é etiqueta: devolva `null`.", "Empty text, or just spaces, is not a label: return `null`."),
      ("roda", "montarEtiqueta(NaN) === null && montarEtiqueta(Infinity) === null", "`NaN` e `Infinity` passam no `typeof x === 'number'`. Use `Number.isFinite`.", "`NaN` and `Infinity` pass `typeof x === 'number'`. Use `Number.isFinite`."),
      ("roda", "[null, undefined, [1], {}, true].every(x => montarEtiqueta(x) === null)", "Lista, objeto, booleano e ausência devolvem `null`.", "Lists, objects, booleans and absence return `null`.")],
           [("Quantos caminhos a função tem? Escreva um `if` para cada um que dá certo.", "How many paths does the function have? Write an `if` for each one that succeeds."),
            ("Limpe o texto antes de testar se está vazio: `'   '.trim()` é `''`.", "Trim the text before testing for emptiness: `'   '.trim()` is `''`."),
            ("`` if (typeof entrada === 'number' && Number.isFinite(entrada)) return `Nº ${entrada}`; ``", "`` if (typeof input === 'number' && Number.isFinite(input)) return `No. ${input}`; ``")],
           ("Uma entrada `unknown`, três saídas pensadas e nenhuma mentira para o compilador. A primeira janela está inteira.", "One `unknown` input, three considered outcomes and not a single lie to the compiler. The first window is whole."), quem="lumen"),
], ("Erro de tipo se resolve na causa: ou o dado está errado, ou o contrato está. Nunca no aviso.", "A type error is solved at its cause: either the data is wrong or the contract is. Never at the warning."), quem="lumen")
