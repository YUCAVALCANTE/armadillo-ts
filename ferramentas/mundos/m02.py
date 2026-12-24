"""Mundo 02 · Shapes: o contrato de objetos e listas. Forma, opcional, somente leitura, índice, e tipos tirados de outros tipos."""
from base import P, T, banca, classificar, codigo, encaixe, escolha, glossario, ideia, licao, linha, op

glossario({"fina": "thin", "trincada": "cracked", "peso": "weight", "comPeso": "withWeight", "nota": "note", "resumo": "summary", "ficha": "card", "borda": "border", "catalogo": "catalog", "primeira": "first", "ultima": "last", "maisAlta": "tallest", "maior": "biggest", "ordenadas": "sorted", "copia": "copy",
           "ponto": "point", "porCodigo": "byCode", "buscar": "find", "achada": "found", "estoque": "stock", "caixa": "box", "gaveta": "drawer", "moldura": "frame", "base": "base", "redonda": "round", "raio": "radius", "mudanca": "change", "atualizar": "update", "nova": "fresh", "novo": "fresh",
           "chave": "key", "chaves": "keys", "campo": "field", "campos": "fields", "autor": "author", "criadaEm": "createdAt", "tags": "tags", "medidas": "measures", "soma": "sum", "porCor": "byColor", "grupo": "group", "grupos": "groups", "agrupar": "groupBy", "restaurada": "restored", "restauro": "restoration", "data": "date", "ano": "year", "rascunho": "draft", "resumir": "summarize", "contar": "count", "ordenar": "sortByHeight", "unidade": "unit", "folha": "leaf", "lua": "moon", "sol": "sun", "pomba": "dove", "rosa": "rose", "somaAlturas": "sumHeights", "conta": "tally", "alturas": "heights", "comBorda": "withBorder", "semBorda": "noBorder", "posicao": "position", "pecaRedonda": "roundPiece", "comum": "common", "outra": "other", "vinda": "incoming", "quarta": "fourth", "rosacea": "roseWindow", "deposito": "storeroom", "edicao": "edit"})

MUNDO = {"numero": "02", "nome": "Shapes", "lugar": "m02",
         "titulo": P("Formas", "Shapes"),
         "abertura": P("Um contrato descreve a forma de um objeto. Se a forma bate, a peça entra; se mente, o erro aparece longe daqui.", "A contract describes the shape of an object. If the shape matches, the piece goes in; if it lies, the error shows up far from here."),
         "competencia": P("Modelar objetos e listas com campos obrigatórios, opcionais e somente leitura, e derivar um tipo do outro sem repetir", "Model objects and lists with required, optional and read-only fields, and derive one type from another without repeating")}

LICOES = [
    licao(("A forma é o que conta", "Shape is what counts"), 10, [
        ideia(("Um contrato para o objeto", "A contract for the object"), [
            ("`type Peca = { nome: string; altura: number }` descreve a **forma** que um valor precisa ter. O TypeScript não pergunta de onde o objeto veio nem como se chama a classe dele: se tem os campos, com os tipos certos, serve. Isso é **tipagem estrutural**.",
             "`type Piece = { name: string; height: number }` describes the **shape** a value must have. TypeScript does not ask where the object came from or what its class is called: if it has the fields, with the right types, it fits. This is **structural typing**."),
            ("Quem vem de Java ou C# estranha: lá, `Cliente` e `Fornecedor` com os mesmos campos são incompatíveis. Aqui são intercambiáveis, e isso também é um risco: no mundo 3 você aprende a fechá-lo com um tipo de marca.",
             "People coming from Java or C# find it odd: there, `Customer` and `Supplier` with the same fields are incompatible. Here they are interchangeable, and that is also a risk: in world 3 you learn to close it with a branded type.")],
            termo=(("Tipagem estrutural", "Structural typing"), ("Dois tipos são compatíveis quando a forma é compatível, não quando o nome é igual.", "Two types are compatible when their shapes are, not when their names match."))),
        ideia(("O campo a mais", "The extra field"), [
            ("Um objeto com campos **a mais** ainda tem a forma pedida, então cabe. Só que há uma exceção de propósito: num objeto escrito **ali na hora**, campo sobrando é erro, porque quase sempre é digitação errada.",
             "An object with **extra** fields still has the requested shape, so it fits. But there is a deliberate exception: in an object written **right there**, an extra field is an error, because it is almost always a typo."),
            ("Repare no segundo erro: `borde` em vez de `borda`. Sem essa checagem, o campo opcional ficaria vazio em silêncio.",
             "Look at the second one: `bordr` instead of `border`. Without this check, the optional field would silently stay empty.")],
            quem="rosa", **T("""
type Peca = { nome: string; borda?: string };

const vinda = { nome: 'folha', peso: 2 };
const a: Peca = vinda;                           // cabe: sobra um campo || fits: one field to spare
const b: Peca = { nome: 'folha', «borde|bordr»: 'fina' }; // erro: digitação || error: typo
""", erra=[2561])),
        ideia(("Opcional e somente leitura", "Optional and read-only"), [
            ("`borda?: string` diz que o campo **pode não existir**; quem lê recebe `string | undefined` e precisa tratar. Marque como opcional só o que falta de verdade: tudo opcional é um contrato que não promete nada.",
             "`border?: string` says the field **may not exist**; whoever reads it gets `string | undefined` and must handle it. Only mark what is really missing sometimes: all-optional is a contract that promises nothing."),
            ("`readonly codigo: string` impede a reatribuição **no compilador**. É raso e some quando roda: `readonly itens: string[]` ainda aceita `itens.push()`. Para fechar a lista, `readonly string[]`.",
             "`readonly code: string` blocks reassignment **in the compiler**. It is shallow and gone at run time: `readonly items: string[]` still accepts `items.push()`. To close the list, use `readonly string[]`.")]),
    ], [
        encaixe(("Quais destes valores cabem na moldura `Peca`?", "Which of these values fit the `Piece` frame?"), "type Peca = { nome: string; altura: number };", [
            ("{ nome: 'folha', altura: 30 }", True, "Os dois campos, com os tipos certos.", "Both fields, with the right types."),
            ("{ nome: 'folha' }", False, "Falta `altura`, que é obrigatória.", "`height` is missing, and it is required."),
            ("comPeso", True, "Tem os dois campos e um a mais. Vindo de uma variável, o campo a mais não incomoda.", "It has both fields plus one more. Coming from a variable, the extra field is no trouble."),
            ("{ nome: 'folha', altura: 30, peso: 2 }", False, "Objeto escrito na hora com campo sobrando: o compilador trata como engano.", "An object written on the spot with a spare field: the compiler treats it as a mistake."),
            ("new Vidro()", True, "A classe nunca citou `Peca`, mas a instância tem a mesma forma.", "The class never mentioned `Piece`, but the instance has the same shape."),
            ("{ nome: 'folha', altura: '30' }", False, "A forma parece igual, mas `altura` é texto.", "The shape looks the same, but `height` is text.")],
                [("Compare campo por campo: existe? O tipo bate?", "Compare field by field: does it exist? Does the type match?"), ("O campo a mais só é erro num objeto escrito ali mesmo.", "An extra field is only an error in an object written right there."), ("Cabem três: o objeto exato, `comPeso` e `new Vidro()`.", "Three fit: the exact object, `withWeight` and `new Glass()`.")],
                ("Forma decide. A checagem de campo sobrando é um detector de digitação, não uma garantia de que o objeto só tem aqueles campos.", "Shape decides. The spare-field check is a typo detector, not a guarantee that the object has only those fields."),
                **T("""
const comPeso = { nome: 'folha', altura: 30, peso: 2 };

class Vidro {
  nome = 'lua';
  altura = 25;
}
""")),
        linha(("O contrato protege o código da peça. Qual linha o compilador recusa?", "The contract protects the piece's code. Which line does the compiler refuse?"), """
type Peca = {
  readonly codigo: string;
  readonly cores: string[];
  nota?: string;
};

const peca: Peca = { codigo: 'V-01', cores: ['azul'] };

peca.cores.push('verde');
peca.nota = 'trincada';
peca.codigo = 'V-02';
""", 11, "Cannot assign to 'codigo' because it is a read-only property.",
              [("Três linhas mexem no objeto. Qual delas troca o valor de um campo `readonly`?", "Three lines touch the object. Which one replaces the value of a `readonly` field?"), ("`push` não troca a lista: muda o conteúdo dela.", "`push` does not replace the list: it changes what is inside."), ("`codigo` é `readonly` e recebe outro valor na linha 11.", "`code` is `readonly` and gets another value on line 11.")],
              ("`readonly` é raso: a linha 9 altera a lista e passa. Para valer também dentro, o tipo seria `readonly cores: readonly string[]`.", "`readonly` is shallow: line 9 changes the list and gets away with it. To hold inside too, the type would be `readonly colors: readonly string[]`."),
              fbs={9: ("Passa! `readonly cores` impede `peca.cores = outra`, não `push`. Quem quer fechar a lista escreve `readonly string[]`.", "It passes! `readonly colors` prevents `piece.colors = other`, not `push`. To close the list, write `readonly string[]`."), 10: ("`nota` é opcional, não somente leitura: pode ganhar valor depois.", "`note` is optional, not read-only: it can get a value later."), 7: ("O objeto está completo: `nota` pode faltar.", "The object is complete: `note` may be missing.")}, erra=2540),
        codigo(("A ficha do catálogo aceita qualquer coisa. Escreva o tipo `Ficha`: `codigo` (somente leitura) e `nome` são textos, `altura` é número, e `nota` **pode faltar**. Depois faça `resumo` devolver `folha (30 cm)` ou, com nota, `folha (30 cm): trincada`.",
                "The catalog card accepts anything. Write the `Card` type: `code` (read-only) and `name` are text, `height` is a number, and `note` **may be missing**. Then make `summary` return `leaf (30 cm)` or, with a note, `leaf (30 cm): cracked`."), """
type Ficha = {};

export function resumo(ficha: Ficha): string {
  return '';
}

console.log(resumo({ codigo: 'V-01', nome: 'folha', altura: 30 }));
console.log(resumo({ codigo: 'V-02', nome: 'lua', altura: 25, nota: '«trincada|cracked»' }));
""", """
type Ficha = {
  readonly codigo: string;
  nome: string;
  altura: number;
  nota?: string;
};

export function resumo(ficha: Ficha): string {
  const base = `${ficha.nome} (${ficha.altura} cm)`;
  return ficha.nota ? `${base}: ${ficha.nota}` : base;
}

console.log(resumo({ codigo: 'V-01', nome: 'folha', altura: 30 }));
console.log(resumo({ codigo: 'V-02', nome: 'lua', altura: 25, nota: '«trincada|cracked»' }));
""", [("tipo", "type _a = Vale<Igual<Ficha['altura'], number>>; type _b = Vale<Igual<Ficha['nome'], string>>;", "`nome` é `string` e `altura` é `number`.", "`name` is a `string` and `height` is a `number`."),
      ("tipo", "const _f: Ficha = { codigo: 'x', nome: 'y', altura: 1 };", "`nota` pode faltar: use `nota?: string`.", "`note` may be missing: use `note?: string`."),
      ("tipo", "// @ts-expect-error\nconst _f: Ficha = { codigo: 'x', nome: 'y' };", "`altura` é obrigatória: sem ela não dá para montar a peça.", "`height` is required: without it the piece cannot be mounted."),
      ("tipo", "declare const _f: Ficha;\n// @ts-expect-error\n_f.codigo = 'z';", "O código não pode ser trocado depois: marque com `readonly`.", "The code cannot be changed later: mark it `readonly`."),
      ("roda", "resumo({ codigo: 'a', nome: 'sol', altura: 45 }) === 'sol (45 cm)'", "Sem nota, a ficha termina em `cm)`. Cuidado para não imprimir `undefined`.", "Without a note, the card ends in `cm)`. Be careful not to print `undefined`."),
      ("roda", "resumo({ codigo: 'a', nome: 'sol', altura: 45, nota: 'ok' }) === 'sol (45 cm): ok'", "Com nota, acrescente dois-pontos e o texto dela.", "With a note, add a colon and its text.")],
               [("Quais campos existem em toda ficha, e qual só em algumas?", "Which fields exist on every card, and which only on some?"), ("Um `?` depois do nome marca o que pode faltar; `readonly` vai antes do nome.", "A `?` after the name marks what may be missing; `readonly` goes before the name."), ("`readonly codigo: string; nome: string; altura: number; nota?: string;` e, na função, `ficha.nota ? ... : ...`.", "`readonly code: string; name: string; height: number; note?: string;` and, in the function, `card.note ? ... : ...`.")],
               ("O contrato diz o que falta e o que não muda, e a função foi obrigada a tratar a falta.", "The contract says what may be missing and what does not change, and the function had to handle the gap."),
               pecas=["readonly", "?", "string", "number"]),
    ], ("Forma decide, não o nome. Opcional é só o que falta de verdade, e `readonly` é raso.", "Shape decides, not the name. Optional is only for what is really missing, and `readonly` is shallow.")),

    licao(("A lista e o buraco nela", "The list and the hole in it"), 11, [
        ideia(("Lista e tupla", "List and tuple"), [
            ("`Peca[]` é uma lista de qualquer tamanho com um tipo só. `[number, number]` é uma **tupla**: tamanho fixo e um tipo por posição. É o que `useState` devolve no React, e por isso você escreve `const [cor, setCor] = ...`.",
             "`Piece[]` is a list of any length with a single type. `[number, number]` is a **tuple**: fixed length and one type per position. That is what `useState` returns in React, which is why you write `const [color, setColor] = ...`."),
            ("Sem anotação, `[30, 45]` é inferido como `number[]`, não como tupla: o compilador supõe que a lista pode crescer.",
             "With no annotation, `[30, 45]` is inferred as `number[]`, not a tuple: the compiler assumes the list may grow.")],
            termo=(("Tupla", "Tuple"), ("Uma lista de tamanho fixo em que cada posição tem o seu tipo.", "A fixed-length list where each position has its own type."))),
        ideia(("O índice que mente", "The index that lies"), [
            ("`pecas[10]` numa lista de três itens devolve `undefined`, mas o tipo diz `Peca`. É um buraco conhecido do TypeScript, mantido por praticidade. A opção `noUncheckedIndexedAccess` fecha: o tipo vira `Peca | undefined`.",
             "`pieces[10]` on a three-item list returns `undefined`, yet the type says `Piece`. It is a known hole in TypeScript, kept for convenience. The `noUncheckedIndexedAccess` option closes it: the type becomes `Piece | undefined`."),
            ("Projetos novos ligam essa opção. Ela incomoda em laços com índice, e o remédio é bom: use `for...of`, `map`, `find` e `at`, que já dizem a verdade.",
             "New projects turn it on. It nags in index loops, and the cure is good: use `for...of`, `map`, `find` and `at`, which already tell the truth.")],
            quem="lumen", **T("""
const pecas = ['folha', 'lua', 'sol'];

const quarta = pecas[3];        // string | undefined || string | undefined
quarta.toUpperCase();           // erro: pode não existir || error: may not exist
for (const p of pecas) p.toUpperCase(); // aqui existe sempre || always exists here
""", erra=[18048], opcoes={"noUncheckedIndexedAccess": True})),
        ideia(("Quem mexe na lista do outro", "Who touches someone else's list"), [
            ("`sort`, `reverse`, `push` e `splice` **mudam a lista original**. Uma função que ordena o que recebeu estraga a lista de quem chamou, e no React isso faz a tela não atualizar.",
             "`sort`, `reverse`, `push` and `splice` **change the original list**. A function that sorts what it was given ruins its caller's list, and in React it makes the screen fail to update."),
            ("Peça `readonly Peca[]` no parâmetro: o compilador proíbe os métodos que mudam. Para ordenar, `toSorted` devolve uma lista nova.",
             "Ask for `readonly Piece[]` in the parameter: the compiler forbids the mutating methods. To sort, `toSorted` returns a new list.")]),
    ], [
        classificar(("O que cada linha faz com a lista `pecas`?", "What does each line do to the `pieces` list?"),
                    [("muda", "Muda a original", "Changes the original"), ("nova", "Devolve outra", "Returns another")], [
            ("`pecas.sort((a, b) => a.altura - b.altura)`", "`pieces.sort((a, b) => a.height - b.height)`", "muda", "`sort` ordena no lugar e devolve a mesma lista.", "`sort` sorts in place and returns the same list."),
            ("`pecas.toSorted((a, b) => a.altura - b.altura)`", "`pieces.toSorted((a, b) => a.height - b.height)`", "nova", "A versão de 2023 devolve uma cópia ordenada.", "The 2023 version returns a sorted copy."),
            ("`pecas.filter(p => p.altura > 30)`", "`pieces.filter(p => p.height > 30)`", "nova", "`filter` sempre cria uma lista nova.", "`filter` always creates a new list."),
            ("`pecas.splice(0, 1)`", "`pieces.splice(0, 1)`", "muda", "`splice` arranca itens da própria lista. A versão que copia é `toSpliced`.", "`splice` rips items out of the list itself. The copying version is `toSpliced`."),
            ("`[...pecas, nova]`", "`[...pieces, fresh]`", "nova", "O espalhamento monta outra lista; `push` mudaria a mesma.", "Spreading builds another list; `push` would change the same one.")],
                    [("Se você imprimir `pecas` na linha seguinte, ela está diferente?", "If you print `pieces` on the next line, is it different?"), ("Os métodos `to...` nasceram justamente para não mudar a original.", "The `to...` methods were born precisely to leave the original alone."), ("Mudam: `sort` e `splice`. Os outros três devolvem outra lista.", "They change it: `sort` and `splice`. The other three return another list.")],
                    ("O tipo de retorno de `sort` e `toSorted` é igual, então o compilador não avisa da diferença. `readonly` no parâmetro é o que protege.", "`sort` and `toSorted` have the same return type, so the compiler does not flag the difference. `readonly` on the parameter is what protects you.")),
        escolha(("Com `noUncheckedIndexedAccess` ligado, Rosa resolveu o aviso em `pecas[0]` com `pecas[0]!`. A lista vem de um filtro da busca. O que você diz na revisão do código?", "With `noUncheckedIndexedAccess` on, Rosa silenced the warning on `pieces[0]` with `pieces[0]!`. The list comes from a search filter. What do you say in code review?"), [
            op("Trate a busca vazia: o `!` só cala o aviso", "Handle the empty search: `!` only hides the warning", "Isso. Uma busca pode não achar nada, e aí `pecas[0]!.nome` quebra na frente do cliente. O aviso apontava um caso real.", "Yes. A search may find nothing, and then `pieces[0]!.name` breaks in front of the customer. The warning pointed at a real case.", ok=True),
            op("Está certo: o `!` confere em tempo de execução", "It is right: `!` checks at run time", "O `!` some junto com os tipos. Ele não confere nada; só promete.", "`!` vanishes along with the types. It checks nothing; it only promises."),
            op("Desligue a opção, que só atrapalha com listas filtradas", "Turn the option off, it only gets in the way with filtered lists", "Lista filtrada é justamente onde o índice mais falha.", "A filtered list is exactly where indexing fails most."),
            op("Troque por `pecas.at(0)`, que garante que o item existe", "Use `pieces.at(0)` instead, which guarantees the item exists", "`at` também devolve `T | undefined`. Diz a verdade, mas o caso vazio continua por tratar.", "`at` also returns `T | undefined`. It tells the truth, but the empty case still needs handling.")],
                [("O que acontece quando ninguém digita um nome que existe?", "What happens when nobody types a name that exists?"), ("Qual das respostas muda o que o programa faz, e não só o que o editor mostra?", "Which answer changes what the program does, not just what the editor shows?"), ("`const primeira = pecas[0]; if (!primeira) return ...` trata o caso de verdade.", "`const first = pieces[0]; if (!first) return ...` handles the case for real.")],
                ("O `!` é uma promessa sua, sem conferência. Só vale quando você consegue provar o que o compilador não vê, e com um comentário dizendo por quê.", "`!` is your promise, with no check. It is only worth it when you can prove what the compiler cannot see, with a comment saying why."), quem="lumen"),
        codigo(("A função devia dizer qual é a peça mais alta, mas **estraga a ordem** do catálogo e quebra com a lista vazia. Proteja o parâmetro com `readonly`, não mude a lista e devolva `undefined` quando não houver peça.",
                "The function should say which piece is tallest, but it **ruins the order** of the catalog and breaks on an empty list. Protect the parameter with `readonly`, leave the list alone and return `undefined` when there is no piece."), """
type Peca = { nome: string; altura: number };

export function maisAlta(pecas: Peca[]): Peca {
  pecas.sort((a, b) => b.altura - a.altura);
  return pecas[0];
}

const catalogo: Peca[] = [
  { nome: 'folha', altura: 30 },
  { nome: 'sol', altura: 45 },
  { nome: 'lua', altura: 25 },
];
console.log(maisAlta(catalogo));
console.log(catalogo.map(p => p.nome));
""", """
type Peca = { nome: string; altura: number };

export function maisAlta(pecas: readonly Peca[]): Peca | undefined {
  let maior = pecas[0];
  for (const p of pecas) {
    if (!maior || p.altura > maior.altura) maior = p;
  }
  return maior;
}

const catalogo: Peca[] = [
  { nome: 'folha', altura: 30 },
  { nome: 'sol', altura: 45 },
  { nome: 'lua', altura: 25 },
];
console.log(maisAlta(catalogo));
console.log(catalogo.map(p => p.nome));
""", [("tipo", "type _a = Vale<Igual<ReturnType<typeof maisAlta>, Peca | undefined>>;", "O retorno precisa admitir que pode não haver peça: `Peca | undefined`.", "The return must admit there may be no piece: `Piece | undefined`."),
      ("tipo", "type _a = Vale<Igual<Parameters<typeof maisAlta>[0], readonly Peca[]>>;", "O parâmetro ainda permite mudar a lista de quem chama: use `readonly Peca[]`.", "The parameter still allows changing the caller's list: use `readonly Piece[]`."),
      ("roda", "maisAlta([]) === undefined", "Com a lista vazia, devolva `undefined`.", "With an empty list, return `undefined`."),
      ("roda", "maisAlta([{ nome: 'a', altura: 1 }, { nome: 'b', altura: 9 }, { nome: 'c', altura: 4 }])?.nome === 'b'", "Entre 1, 9 e 4, a mais alta é a de 9.", "Between 1, 9 and 4, the tallest is 9."),
      ("roda", "catalogo.map(p => p.nome).join() === 'folha,sol,lua'", "O catálogo mudou de ordem. A função ainda mexe na lista original.", "The catalog changed order. The function still touches the original list."),
      ("roda", "maisAlta([{ nome: 'a', altura: -5 }, { nome: 'b', altura: -9 }])?.nome === 'a'", "Não suponha que toda altura é maior que 0 (um rebaixo tem altura negativa). Compare com a primeira peça, não com 0.", "Do not assume every height is above 0 (a recess has a negative height). Compare with the first piece, not with 0.")],
               [("Duas coisas estão erradas: o que a função muda e o que ela promete devolver. Onde está cada uma?", "Two things are wrong: what the function changes and what it promises to return. Where is each?"),
                ("Com `readonly`, `sort` deixa de existir. Use `toSorted`, `reduce` ou um laço que guarda a maior.", "With `readonly`, `sort` is no longer there. Use `toSorted`, `reduce` or a loop that keeps the biggest."),
                ("`return pecas.toSorted((a, b) => b.altura - a.altura)[0];` com o parâmetro `readonly Peca[]` e o retorno `Peca | undefined`.", "`return pieces.toSorted((a, b) => b.height - a.height)[0];` with a `readonly Piece[]` parameter and a `Piece | undefined` return.")],
               ("Agora o contrato conta as duas verdades: eu não mexo na sua lista, e pode não haver resposta.", "Now the contract tells both truths: I do not touch your list, and there may be no answer."),
               pecas=["readonly", "| undefined", "toSorted("], opcoes={"noUncheckedIndexedAccess": True}),
    ], ("`readonly T[]` no parâmetro protege quem chama. Ligue `noUncheckedIndexedAccess`: índice pode falhar.", "`readonly T[]` in a parameter protects the caller. Turn on `noUncheckedIndexedAccess`: indexing can fail."), quem="rosa"),

    licao(("Contratos que se somam", "Contracts that add up"), 10, [
        ideia(("interface ou type?", "interface or type?"), [
            ("Para descrever um objeto, os dois servem. `interface` **estende** outra com `extends` e o compilador avisa na hora se os campos brigarem. `type` dá nome a **qualquer** coisa: união, tupla, função, combinação com `&`.",
             "To describe an object, both work. An `interface` **extends** another with `extends`, and the compiler warns right away if fields clash. A `type` names **anything**: a union, a tuple, a function, a combination with `&`."),
            ("Uma diferença surpreende: duas `interface` com o mesmo nome se **fundem**. É assim que uma biblioteca deixa você acrescentar campos ao tema dela, e é assim que um nome repetido por acidente vira um contrato que ninguém escreveu. Escolha um padrão no time e siga.",
             "One difference surprises people: two `interface`s with the same name **merge**. That is how a library lets you add fields to its theme, and how a name repeated by accident becomes a contract nobody wrote. Pick a convention with your team and follow it.")],
            **T("""
interface Peca { codigo: string; altura: number }
interface PecaRedonda extends Peca { raio: number }

const rosacea: PecaRedonda = { codigo: 'R-1', altura: 90, raio: 45 };
""")),
        ideia(("Dicionários", "Dictionaries"), [
            ("Quando as chaves são **dados** (códigos, nomes de cor), use `Record<string, Peca>`. Quando são um conjunto **conhecido**, `Record<Cor, number>` obriga a ter todas: esquecer uma é erro.",
             "When keys are **data** (codes, color names), use `Record<string, Piece>`. When they are a **known** set, `Record<Color, number>` requires all of them: forgetting one is an error."),
            ("O mesmo buraco do índice mora aqui: `porCodigo['X-99']` tem tipo `Peca` mesmo sem existir, a menos que a opção esteja ligada. Um `Map` diz a verdade sozinho: `mapa.get(chave)` já devolve `Peca | undefined`.",
             "The index hole lives here too: `byCode['X-99']` has type `Piece` even if missing, unless the option is on. A `Map` tells the truth by itself: `map.get(key)` already returns `Piece | undefined`.")],
            quem="lumen", **T("""
type Cor = 'azul' | 'ambar' | 'verde';

const estoque: Record<Cor, number> = { azul: 4, ambar: 0 }; // erro: falta verde || error: green is missing
""", erra=[2741])),
    ], [
        linha(("A rosácea estende a peça comum. Qual linha quebra o contrato?", "The rose window extends the plain piece. Which line breaks the contract?"), """
interface Peca {
  codigo: string;
  altura: number;
}

interface PecaRedonda extends Peca {
  raio: number;
}

const redonda: PecaRedonda = { codigo: 'R-1', altura: 90, raio: 45 };
const comum: Peca = redonda;
const outra: PecaRedonda = comum;
""", 12, "Property 'raio' is missing in type 'Peca' but required in type 'PecaRedonda'.",
              [("Toda rosácea é uma peça. Toda peça é uma rosácea?", "Every rose window is a piece. Is every piece a rose window?"), ("Guardar em `Peca` faz o compilador esquecer os campos a mais.", "Storing it as `Piece` makes the compiler forget the extra fields."), ("Na linha 12, `comum` só promete `codigo` e `altura`; falta `raio`.", "On line 12, `common` only promises `code` and `height`; `radius` is missing.")],
              ("O objeto é o mesmo e tem `raio`, mas o tipo `Peca` esqueceu disso. O compilador segue o que está escrito no tipo, não o que sobrou na memória.", "The object is the same and does have `radius`, but the type `Piece` forgot that. The compiler follows what the type says, not what remains in memory."),
              fbs={11: ("Do mais específico para o mais geral sempre cabe: `redonda` tem tudo que `Peca` pede.", "Specific to general always fits: `round` has everything `Piece` asks for."), 10: ("Os três campos estão aí, com os tipos certos.", "All three fields are there, with the right types.")}, erra=2741),
        escolha(("O depósito guarda peças por código, vindas de um arquivo que muda toda semana. O projeto **não** liga `noUncheckedIndexedAccess`. Qual contrato conta a verdade sobre a busca `porCodigo[codigo]`?", "The storeroom keeps pieces by code, from a file that changes weekly. The project does **not** turn on `noUncheckedIndexedAccess`. Which contract tells the truth about the lookup `byCode[code]`?"), [
            op("`Record<string, Peca | undefined>`", "`Record<string, Piece | undefined>`", "Isso. Um código pode não existir, e agora quem busca é obrigado a tratar. Um `Map`, ou ligar `noUncheckedIndexedAccess`, daria o mesmo efeito.", "Yes. A code may not exist, and now whoever looks it up must handle that. A `Map`, or turning on `noUncheckedIndexedAccess`, would give the same effect.", ok=True),
            op("`Record<string, Peca>`, porque todo valor guardado é uma `Peca`", "`Record<string, Piece>`, because every stored value is a `Piece`", "Todo valor guardado é, mas a busca pode cair fora: um código velho devolve `undefined` com tipo `Peca`.", "Every stored value is, but the lookup may miss: an old code returns `undefined` typed as `Piece`."),
            op("`{ [codigo: string]: any }`, já que o arquivo muda toda semana", "`{ [code: string]: any }`, since the file changes every week", "Os códigos mudam, a forma da peça não. `any` joga fora a parte estável.", "The codes change, the shape of a piece does not. `any` throws away the stable part."),
            op("Uma `interface` com um campo opcional para cada código do arquivo", "An `interface` with one optional field for each code in the file", "Você reescreveria o tipo toda semana. Chave que é dado não vira campo.", "You would rewrite the type every week. A key that is data should not become a field.")],
                [("As chaves são conhecidas ao escrever o código, ou são dados?", "Are the keys known when writing the code, or are they data?"), ("O que a busca devolve para um código que saiu do arquivo ontem?", "What does the lookup return for a code that left the file yesterday?"), ("Devolve `undefined`. O contrato precisa dizer isso para alguém tratar.", "It returns `undefined`. The contract must say so for someone to handle it.")],
                ("Chave que é dado pede dicionário, e dicionário pede um “pode não existir”.", "Keys that are data call for a dictionary, and a dictionary calls for a “may not exist”.")),
        codigo(("Monte o índice do depósito. `indexar` recebe as peças e devolve um `Map` por código; se dois códigos se repetem, vale a **última** peça. `buscar` devolve o nome, ou `desconhecida` quando o código não existe.",
                "Build the storeroom index. `indexPieces` takes the pieces and returns a `Map` by code; if a code repeats, the **last** piece wins. `find` returns the name, or `unknown` when the code does not exist."), """
interface Peca { codigo: string; nome: string; altura: number }

export function «indexar|indexPieces»(pecas: readonly Peca[]) {
  return {};
}

export function buscar(«indice|index»: {}, codigo: string): string {
  return '';
}

const deposito = «indexar|indexPieces»([
  { codigo: 'V-1', nome: 'folha', altura: 30 },
  { codigo: 'V-2', nome: 'lua', altura: 25 },
]);
console.log(buscar(deposito, 'V-2'), buscar(deposito, 'V-9'));
""", """
interface Peca { codigo: string; nome: string; altura: number }

export function «indexar|indexPieces»(pecas: readonly Peca[]): Map<string, Peca> {
  return new Map(pecas.map(p => [p.codigo, p]));
}

export function buscar(«indice|index»: ReadonlyMap<string, Peca>, codigo: string): string {
  return «indice|index».get(codigo)?.nome ?? '«desconhecida|unknown»';
}

const deposito = «indexar|indexPieces»([
  { codigo: 'V-1', nome: 'folha', altura: 30 },
  { codigo: 'V-2', nome: 'lua', altura: 25 },
]);
console.log(buscar(deposito, 'V-2'), buscar(deposito, 'V-9'));
""", [("tipo", "type _a = Vale<Igual<ReturnType<typeof «indexar|indexPieces»>, Map<string, Peca>>>;", "`indexar` deve devolver `Map<string, Peca>`.", "`indexPieces` must return `Map<string, Piece>`."),
      ("roda", "deposito.get('V-1')?.nome === 'folha' && deposito.size === 2", "O índice precisa achar cada peça pelo código dela.", "The index must find each piece by its code."),
      ("roda", "«indexar|indexPieces»([{ codigo: 'a', nome: 'x', altura: 1 }, { codigo: 'a', nome: 'y', altura: 2 }]).get('a')?.nome === 'y'", "Código repetido: fica a última peça.", "Repeated code: the last piece stays."),
      ("tipo", "// @ts-expect-error\nbuscar(123, 'V-1');", "`buscar` aceita qualquer coisa como índice, até um número. Diga que ele é um `ReadonlyMap<string, Peca>`.", "`find` accepts anything as the index, even a number. Say it is a `ReadonlyMap<string, Piece>`."),
      ("roda", "buscar(deposito, 'V-2') === 'lua'", "O código V-2 é a lua.", "Code V-2 is the moon."),
      ("roda", "buscar(deposito, 'V-9') === '«desconhecida|unknown»'", "Código que não existe devolve `desconhecida`, sem quebrar.", "A code that does not exist returns `unknown`, without breaking.")],
               [("Que estrutura guarda um valor por chave e admite que a chave pode faltar?", "Which structure keeps a value per key and admits the key may be missing?"), ("`new Map(lista de pares)`: cada par é `[chave, valor]`. O `get` já devolve `Peca | undefined`.", "`new Map(list of pairs)`: each pair is `[key, value]`. `get` already returns `Piece | undefined`."), ("`return new Map(pecas.map(p => [p.codigo, p]));` e `return indice.get(codigo)?.nome ?? 'desconhecida';`", "`return new Map(pieces.map(p => [p.code, p]));` and `return index.get(code)?.name ?? 'unknown';`")],
               ("Um índice transforma busca em lista inteira por busca direta, e o `Map` lembrou você de tratar a falta.", "An index turns a full-list search into a direct lookup, and the `Map` reminded you to handle the gap."),
               pecas=["Map<string, Peca>", "new Map(", ".get(", "?.nome", "??"]),
    ], ("Chave conhecida pede `Record<Cor, T>`, que cobra todas. Chave que é dado pede `Map`, que admite a falta.", "Known keys call for `Record<Color, T>`, which demands them all. Keys that are data call for a `Map`, which admits gaps.")),

    licao(("Um tipo sai do outro", "One type comes from another"), 12, [
        ideia(("Não copie o contrato", "Do not copy the contract"), [
            ("O formulário de edição tem quase os mesmos campos da peça. Copiar o tipo cria dois contratos que vão se separar no primeiro mês. **Derive**: `Partial<Peca>` deixa tudo opcional, `Pick<Peca, 'nome'>` escolhe, `Omit<Peca, 'codigo'>` tira.",
             "The edit form has nearly the same fields as the piece. Copying the type creates two contracts that will drift apart within a month. **Derive** it: `Partial<Piece>` makes everything optional, `Pick<Piece, 'name'>` picks, `Omit<Piece, 'code'>` removes."),
            ("Quando a peça ganhar um campo, os derivados acompanham, e o compilador mostra cada lugar que precisa mudar.",
             "When the piece gains a field, the derived types follow, and the compiler shows every place that needs to change.")],
            termo=(("Tipo utilitário", "Utility type"), ("Um tipo pronto que transforma outro: `Partial`, `Pick`, `Omit`, `Required`, `Readonly`, `Record`.", "A ready-made type that transforms another: `Partial`, `Pick`, `Omit`, `Required`, `Readonly`, `Record`."))),
        ideia(("keyof, typeof e o colchete", "keyof, typeof and the bracket"), [
            ("`keyof Peca` é a união dos nomes dos campos. `Peca['altura']` é o tipo de um campo. `typeof paleta`, num tipo, pega o tipo de um **valor** que já existe: a lista de cores fica num lugar só, e o tipo sai dela.",
             "`keyof Piece` is the union of field names. `Piece['height']` is the type of a field. `typeof palette`, inside a type, takes the type of a **value** that already exists: the list of colors lives in one place and the type comes from it."),
            ("O par `as const` + `(typeof CORES)[number]` é um dos mais usados em projeto de verdade: a lista serve para o menu na tela e para o tipo.",
             "The pair `as const` + `(typeof COLORS)[number]` is one of the most used in real projects: the list feeds both the on-screen menu and the type.")],
            quem="rosa", **T("""
const CORES = ['azul', 'ambar', 'verde'] as const;
type Cor = (typeof CORES)[number];      // 'azul' | 'ambar' | 'verde' || 'blue' | 'amber' | 'green'

type Peca = { codigo: string; cor: Cor; altura: number };
type Campo = keyof Peca;                // 'codigo' | 'cor' | 'altura' || 'code' | 'color' | 'height'
type Edicao = Partial<Omit<Peca, 'codigo'>>; // cor? e altura? || color? and height?
""")),
        ideia(("Object.keys não promete", "Object.keys does not promise"), [
            ("`Object.keys(peca)` devolve `string[]`, e não `(keyof Peca)[]`. Parece preguiça, mas é a tipagem estrutural sendo honesta: o objeto pode ter **campos a mais** que o tipo não conhece, como você viu na primeira lição.",
             "`Object.keys(piece)` returns `string[]`, not `(keyof Piece)[]`. It looks like laziness, but it is structural typing being honest: the object may have **extra fields** the type does not know about, as you saw in the first lesson."),
            ("A saída não é um `as`: é percorrer a lista que você controla. Se `CORES` existe com `as const`, o laço sobre ela já entrega `Cor`, na ordem que você escolheu.",
             "The way out is not an `as`: it is to loop over the list you control. If `COLORS` exists with `as const`, looping over it already hands you a `Color`, in the order you chose.")],
            quem="lumen", **T("""
const CORES = ['azul', 'ambar', 'verde'] as const;
type Cor = (typeof CORES)[number];
const estoque: Record<Cor, number> = { azul: 4, ambar: 0, verde: 7 };

for (const cor of Object.keys(estoque)) estoque[cor]; // erro: cor é string || error: color is a string
for (const cor of CORES) estoque[cor];                // number
""", erra=[7053])),
    ], [
        encaixe(("O formulário envia só o que mudou. Quais valores cabem em `Mudanca`?", "The form sends only what changed. Which values fit `Change`?"), """
type Peca = { codigo: string; nome: string; altura: number };
type Mudanca = Partial<Omit<Peca, 'codigo'>>;""", [
            ("{ altura: 40 }", True, "Só um dos campos: com `Partial` todos podem faltar.", "Just one field: with `Partial` all may be missing."),
            ("{}", True, "Nada mudou também é uma mudança válida para este tipo. Se isso não serve, quem confere é o código.", "Nothing changed is also valid for this type. If that is not acceptable, the code has to check."),
            ("{ codigo: 'V-9' }", False, "`Omit` tirou `codigo`: o código da peça não se edita.", "`Omit` removed `code`: a piece's code is not editable."),
            ("{ nome: 'lua', altura: 25 }", True, "Os dois campos editáveis juntos.", "Both editable fields together."),
            ("{ altura: null }", False, "Opcional aceita faltar, não aceita `null`: são ausências diferentes.", "Optional accepts missing, not `null`: they are different absences."),
            ("{ altura: '40' }", False, "O tipo do campo continua `number`; o texto do formulário precisa ser convertido.", "The field's type is still `number`; the form's text must be converted.")],
                [("Escreva o tipo por extenso: tire `codigo` e ponha `?` no resto.", "Write the type out in full: remove `code` and put `?` on the rest."), ("`{ nome?: string; altura?: number }`. Opcional não é o mesmo que `null`.", "`{ name?: string; height?: number }`. Optional is not the same as `null`."), ("Cabem três: `{ altura: 40 }`, `{}` e `{ nome: 'lua', altura: 25 }`.", "Three fit: `{ height: 40 }`, `{}` and `{ name: 'moon', height: 25 }`.")],
                ("`Partial<Omit<...>>` descreve bem o corpo de uma atualização. O `{}` vazio passa: o tipo confere forma, não intenção.", "`Partial<Omit<...>>` describes an update body well. The empty `{}` passes: the type checks shape, not intent.")),
        escolha(("O menu de cores na tela e o tipo `Cor` precisam andar juntos. Alguém vai acrescentar `'rubi'` amanhã. Qual desenho exige mudar **um** lugar só?", "The on-screen color menu and the `Color` type must stay together. Someone will add `'ruby'` tomorrow. Which design needs changing in **one** place only?"), [
            op("Lista com `as const`, e o tipo tirado dela com `typeof`", "A list with `as const`, and the type taken from it with `typeof`", "Exato: o valor existe quando o programa roda, então o tipo sai dele. O contrário é impossível, porque o tipo some.", "Exactly: the value exists at run time, so the type comes from it. The reverse is impossible, because the type vanishes.", ok=True),
            op("O tipo escrito à mão, e o menu gerado percorrendo o tipo com um laço", "A hand-written type, and a menu generated by looping over the type", "Tipo não existe quando roda. Não dá para percorrer.", "Types do not exist at run time. You cannot loop over one."),
            op("Uma lista `string[]` no menu e `type Cor = string` no contrato", "A `string[]` list in the menu and `type Color = string` in the contract", "Muda um lugar só porque o contrato não protege mais nada: `'azull'` passa.", "It changes one place only because the contract protects nothing anymore: `'bluee'` passes."),
            op("O tipo num arquivo, a lista em outro e um comentário pedindo para manter iguais", "The type in one file, the list in another and a comment asking to keep them equal", "Comentário não quebra o build. Em três meses os dois divergem.", "Comments do not break the build. Within three months they diverge.")],
                [("Qual dos dois sobrevive quando o programa roda: a lista ou o tipo?", "Which survives at run time: the list or the type?"), ("Se só um sobrevive, é dele que o outro tem de sair.", "If only one survives, the other must come from it."), ("`const CORES = [...] as const; type Cor = (typeof CORES)[number];`", "`const COLORS = [...] as const; type Color = (typeof COLORS)[number];`")],
                ("A fonte da verdade é o valor; o tipo é derivado. Com esquema de validação (mundo 9) a ideia é a mesma. Projetos antigos usam `enum` para isso; a lista com `as const` faz o mesmo trabalho sem gerar nada além da própria lista.", "The value is the source of truth; the type is derived. With a validation schema (world 9) the idea is the same. Older projects use an `enum` for this; the `as const` list does the same job and generates nothing beyond the list itself.")),
        codigo(("Escreva `atualizar`: recebe uma peça e uma `Mudanca` e devolve uma peça **nova**, sem tocar na original. O tipo `Mudanca` deve sair de `Peca`: tudo opcional, menos `codigo`, que nem aparece. E um campo que veio `undefined` **não apaga** o valor antigo.",
                "Write `update`: it takes a piece and a `Change` and returns a **new** piece, leaving the original alone. The `Change` type must come from `Piece`: everything optional, except `code`, which is not there at all. And a field that came as `undefined` must **not erase** the old value."), """
type Peca = { codigo: string; nome: string; altura: number; nota?: string };
type Mudanca = Peca;

export function atualizar(peca: Peca, mudanca: Mudanca): Peca {
  return peca;
}

const folha: Peca = { codigo: 'V-1', nome: 'folha', altura: 30 };
console.log(atualizar(folha, { altura: 32 }), folha);
""", """
type Peca = { codigo: string; nome: string; altura: number; nota?: string };
type Mudanca = Partial<Omit<Peca, 'codigo'>>;

export function atualizar(peca: Peca, mudanca: Mudanca): Peca {
  return {
    ...peca,
    nome: mudanca.nome ?? peca.nome,
    altura: mudanca.altura ?? peca.altura,
    nota: mudanca.nota ?? peca.nota,
  };
}

const folha: Peca = { codigo: 'V-1', nome: 'folha', altura: 30 };
console.log(atualizar(folha, { altura: 32 }), folha);
""", [("tipo", "type _a = Vale<Igual<Required<Mudanca>, { nome: string; altura: number; nota: string }>>; const _v: Mudanca = {};", "`Mudanca` deve ter `nome`, `altura` e `nota`, todos opcionais, e não ter `codigo`.", "`Change` must have `name`, `height` and `note`, all optional, and no `code`."),
      ("texto", r"type\s+(?:Mudanca|Change)\s*=[^;]*\b(?:Peca|Piece)\b", "O tipo precisa sair de `Peca`. Copiado à mão, ele envelhece no primeiro campo novo.", "The type must come from `Piece`. Copied by hand, it goes stale at the first new field."),
      ("roda", "atualizar(folha, { altura: 32 }).altura === 32 && atualizar(folha, { altura: 32 }).nome === 'folha'", "A altura muda e o nome fica.", "The height changes and the name stays."),
      ("roda", "atualizar(folha, { altura: 99 }) !== folha && folha.altura === 30", "A peça original mudou. Devolva um objeto novo, com `...peca`.", "The original piece changed. Return a new object, with `...piece`."),
      ("roda", "atualizar(folha, { nome: undefined }).nome === 'folha'", "`{ nome: undefined }` cabe em `Partial`, e o `...mudanca` direto apagaria o nome. Use `??` campo a campo.", "`{ name: undefined }` fits `Partial`, and a plain `...change` would erase the name. Use `??` field by field."),
      ("roda", "atualizar(folha, { altura: 0 }).altura === 0", "Altura 0 é um valor. `||` trocaria por 30; `??` só troca `null` e `undefined`.", "Height 0 is a value. `||` would swap it for 30; `??` only swaps `null` and `undefined`.")],
               [("O que muda, o que fica e o que nunca pode mudar?", "What changes, what stays and what can never change?"), ("`Partial<Omit<Peca, 'codigo'>>` para o tipo. Para o valor, espalhe a peça e decida campo a campo.", "`Partial<Omit<Piece, 'code'>>` for the type. For the value, spread the piece and decide field by field."), ("`return { ...peca, nome: mudanca.nome ?? peca.nome, altura: mudanca.altura ?? peca.altura, nota: mudanca.nota ?? peca.nota };`", "`return { ...piece, name: change.name ?? piece.name, height: change.height ?? piece.height, note: change.note ?? piece.note };`")],
               ("Você achou um buraco famoso: `Partial` aceita `undefined` escrito de propósito. A opção `exactOptionalPropertyTypes` fecha isso no compilador; com ela ligada, o próprio `nota: ... ?? peca.nota` precisa mudar, porque pode dar `undefined`. E um limite desta função: um campo novo em `Peca` entra sozinho em `Mudanca`, mas aqui ninguém o copia, e o compilador não avisa. Quem segura isso é um teste.", "You found a famous hole: `Partial` accepts an explicit `undefined`. The `exactOptionalPropertyTypes` option closes it in the compiler; with it on, `note: ... ?? piece.note` itself must change, because it may give `undefined`. And one limit of this function: a new field in `Piece` enters `Change` by itself, but nobody copies it here, and the compiler stays quiet. A test is what catches that."),
               pecas=["Partial<", "Omit<", "...peca", "??"]),
    ], ("Derive, não copie: `Partial`, `Pick`, `Omit`, `keyof`, `typeof`. A fonte da verdade fica num lugar só.", "Derive, do not copy: `Partial`, `Pick`, `Omit`, `keyof`, `typeof`. The source of truth lives in one place."), quem="rosa"),
]

DESAFIO = licao(("O catálogo do depósito", "The storeroom catalog"), 16, [], [
    codigo(("Encomenda: modelar o catálogo a partir dos registros de verdade. Leia os quatro registros e escreva `Peca` para que **todos** entrem. Regras: `cor` só pode ser uma das cores de `CORES` (e o tipo sai da lista); `restauro` nem sempre existe, mas quando existe tem `ano` e `autor`; `medidas` é sempre largura e altura, nessa ordem.",
            "The order: model the catalog from the real records. Read the four records and write `Piece` so that **all** of them fit. Rules: `color` can only be one of `COLORS` (and the type comes from the list); `restoration` is not always there, but when it is it has `year` and `author`; `measures` is always width and height, in that order."), """
const CORES = ['azul', 'ambar', 'verde', 'rubi'];

type Cor = string;
type Peca = { codigo: string };

const catalogo: Peca[] = [
  { codigo: 'V-1', nome: 'folha', cor: 'verde', medidas: [30, 12], tags: ['«nave|nave»'] },
  { codigo: 'V-2', nome: 'sol', cor: 'ambar', medidas: [45, 45], tags: [], restauro: { ano: 1998, autor: 'Lúmen' } },
  { codigo: 'V-3', nome: 'lua', cor: 'azul', medidas: [25, 25], tags: ['«coro|choir»', '«norte|north»'] },
  { codigo: 'V-4', nome: 'rosa', cor: 'rubi', medidas: [90, 90], tags: ['«coro|choir»'], restauro: { ano: 2021, autor: 'Rosa' } },
];
console.log(catalogo.length);
""", """
const CORES = ['azul', 'ambar', 'verde', 'rubi'] as const;

type Cor = (typeof CORES)[number];
type Peca = {
  codigo: string;
  nome: string;
  cor: Cor;
  medidas: [number, number];
  tags: string[];
  restauro?: { ano: number; autor: string };
};

const catalogo: Peca[] = [
  { codigo: 'V-1', nome: 'folha', cor: 'verde', medidas: [30, 12], tags: ['«nave|nave»'] },
  { codigo: 'V-2', nome: 'sol', cor: 'ambar', medidas: [45, 45], tags: [], restauro: { ano: 1998, autor: 'Lúmen' } },
  { codigo: 'V-3', nome: 'lua', cor: 'azul', medidas: [25, 25], tags: ['«coro|choir»', '«norte|north»'] },
  { codigo: 'V-4', nome: 'rosa', cor: 'rubi', medidas: [90, 90], tags: ['«coro|choir»'], restauro: { ano: 2021, autor: 'Rosa' } },
];
console.log(catalogo.length);
""", [("tipo", "type _a = Vale<Igual<Cor, 'azul' | 'ambar' | 'verde' | 'rubi'>>;", "`Cor` ainda não é a união das quatro cores. Use `as const` na lista e `(typeof CORES)[number]`.", "`Color` is not the union of the four colors yet. Use `as const` on the list and `(typeof COLORS)[number]`."),
      ("tipo", "type _a = Vale<Igual<Peca['cor'], Cor>>;", "O campo `cor` deve usar o tipo `Cor`.", "The `color` field must use the `Color` type."),
      ("tipo", "declare const _p: Peca;\nconst [_l, _a]: [number, number] = [_p.medidas[0], _p.medidas[1]];\n// @ts-expect-error\n_p.medidas[2];", "`medidas` tem sempre duas posições, largura e altura: é uma tupla, não uma lista.", "`measures` always has two positions, width and height: it is a tuple, not a list."),
      ("tipo", "declare const _p: Peca;\n// @ts-expect-error\n_p.restauro.ano;\ntype _a = Vale<Igual<NonNullable<Peca['restauro']>, { ano: number; autor: string }>>;", "`restauro` pode faltar e, quando existe, tem `ano: number` e `autor: string`, os dois obrigatórios.", "`restoration` may be missing and, when present, has `year: number` and `author: string`, both required."),
      ("tipo", "type _a = Vale<Igual<Peca['nome'], string>>; type _b = Vale<Igual<Peca['codigo'], string>>;", "`codigo` e `nome` são textos, e aparecem em todos os registros.", "`code` and `name` are text, and appear in every record."),
      ("tipo", "type _a = Vale<Igual<Peca['tags'][number], string>>; declare const _p: Peca; const _t: readonly string[] = _p.tags;", "`tags` é uma lista de textos que pode estar vazia. Vazia não é o mesmo que faltar.", "`tags` is a list of text that may be empty. Empty is not the same as missing.")],
           [("Para cada campo: aparece nos quatro registros? Sempre com o mesmo formato?", "For each field: is it in all four records? Always in the same format?"), ("`tags` está sempre lá, às vezes vazia: obrigatória. `restauro` falta em dois: opcional.", "`tags` is always there, sometimes empty: required. `restoration` is missing in two: optional."), ("`medidas: [number, number]; tags: string[]; restauro?: { ano: number; autor: string };`", "`measures: [number, number]; tags: string[]; restoration?: { year: number; author: string };`")],
           ("O contrato saiu dos dados, e já distingue vazio de ausente e par de lista. Metade dos bugs de modelagem está nessas duas diferenças.", "The contract came from the data, and it already tells empty from missing and pair from list. Half of all modelling bugs live in those two differences."), quem="lumen"),
    codigo(("O coro quer saber quanta coisa existe de cada cor. Escreva `porCor`: devolve um `Record<Cor, string[]>` com os **nomes** de cada cor, na ordem do catálogo. Cor sem peça aparece com lista vazia, e o catálogo não muda.",
            "The choir wants to know what exists in each color. Write `byColor`: it returns a `Record<Color, string[]>` with the **names** in each color, in catalog order. A color with no pieces shows up with an empty list, and the catalog does not change."), """
const CORES = ['azul', 'ambar', 'verde', 'rubi'] as const;
type Cor = (typeof CORES)[number];
type Peca = { nome: string; cor: Cor; medidas: [number, number] };

export function porCor(pecas: readonly Peca[]) {
  // seu código aqui || your code here
}

console.log(porCor([
  { nome: 'folha', cor: 'verde', medidas: [30, 12] },
  { nome: 'lua', cor: 'azul', medidas: [25, 25] },
  { nome: 'sol', cor: 'azul', medidas: [45, 45] },
]));
""", """
const CORES = ['azul', 'ambar', 'verde', 'rubi'] as const;
type Cor = (typeof CORES)[number];
type Peca = { nome: string; cor: Cor; medidas: [number, number] };

export function porCor(pecas: readonly Peca[]): Record<Cor, string[]> {
  const grupos: Record<Cor, string[]> = { azul: [], ambar: [], verde: [], rubi: [] };
  for (const p of pecas) grupos[p.cor].push(p.nome);
  return grupos;
}

console.log(porCor([
  { nome: 'folha', cor: 'verde', medidas: [30, 12] },
  { nome: 'lua', cor: 'azul', medidas: [25, 25] },
  { nome: 'sol', cor: 'azul', medidas: [45, 45] },
]));
""", [("tipo", "type _a = Vale<Igual<ReturnType<typeof porCor>, Record<Cor, string[]>>>;", "O retorno deve ser `Record<Cor, string[]>`: todas as cores, sempre.", "The return must be `Record<Color, string[]>`: every color, always."),
      ("roda", "porCor([{ nome: 'a', cor: 'azul', medidas: [1, 1] }, { nome: 'b', cor: 'azul', medidas: [1, 1] }]).azul.join() === 'a,b'", "Duas peças azuis: a lista azul deve ter as duas, na ordem.", "Two blue pieces: the blue list must have both, in order."),
      ("roda", "Object.keys(porCor([])).length === 4 && porCor([]).rubi.length === 0", "Com o catálogo vazio, as quatro cores aparecem com listas vazias.", "With an empty catalog, all four colors show up with empty lists."),
      ("teste", "const _r = porCor([{ nome: 'x', cor: 'verde', medidas: [1, 1] }]); _r.verde.push('y'); expect(_r.azul).toEqual([]); expect(porCor([]).verde).toEqual([]);", "As listas estão compartilhadas: mexer numa cor mexe em outra, ou na próxima chamada. Cada cor precisa da própria lista `[]`, criada dentro da função.", "The lists are shared: touching one color touches another, or the next call. Each color needs its own `[]`, created inside the function.")],
           [("Comece pelo resultado vazio: que forma ele tem quando não há peça nenhuma?", "Start with the empty result: what shape does it have when there are no pieces?"), ("Um objeto com as quatro cores e listas vazias; depois um laço que põe cada nome na sua lista.", "An object with the four colors and empty lists; then a loop that puts each name into its list."), ("`const grupos: Record<Cor, string[]> = { azul: [], ambar: [], verde: [], rubi: [] }; for (const p of pecas) grupos[p.cor].push(p.nome);`", "`const groups: Record<Color, string[]> = { blue: [], amber: [], green: [], ruby: [] }; for (const p of pieces) groups[p.color].push(p.name);`")],
           ("Se amanhã `CORES` ganhar `'violeta'`, o compilador acusa este objeto na hora. O `Record` com chaves conhecidas é um lembrete que não se esquece.", "If tomorrow `COLORS` gains `'violet'`, the compiler flags this object right away. A `Record` with known keys is a reminder that never forgets."), quem="rosa"),
    escolha(("Um sistema parceiro manda `restauro: null` quando a peça nunca foi restaurada; o seu contrato diz `restauro?: ...`. O que você faz?", "A partner system sends `restoration: null` when a piece was never restored; your contract says `restoration?: ...`. What do you do?"), [
        op("Converte `null` em ausência na entrada, e o miolo só conhece uma forma", "Turn `null` into absence on the way in, so the core knows a single form", "Isso. Uma só ideia de “não tem” dentro do sistema. A borda traduz as manias de cada parceiro.", "Yes. A single idea of “none” inside the system. The edge translates each partner's quirks.", ok=True),
        op("Muda o contrato para `restauro?: Restauro | null | undefined` e cada tela trata os três", "Change the contract to `restoration?: Restoration | null | undefined` and each screen handles all three", "Funciona, mas espalha três formas de dizer a mesma coisa por todo o código. Alguém vai esquecer uma.", "It works, but spreads three ways of saying the same thing across the code. Someone will forget one."),
        op("Nada: `null` já cabe em campo opcional quando `strict` está ligado", "Nothing: `null` already fits an optional field when `strict` is on", "Não cabe. Opcional admite `undefined`, e com `strict` os dois são tipos diferentes.", "It does not. Optional admits `undefined`, and under `strict` the two are different types."),
        op("Usa `restauro!` nas telas, porque `null` também conta como valor preenchido", "Use `restoration!` in the screens, because `null` also counts as a filled value", "O `!` esconde o aviso e a tela quebra ao ler `null.ano`.", "`!` hides the warning and the screen breaks reading `null.year`.")],
            [("Quantas maneiras de dizer “não tem” você quer dentro do seu código?", "How many ways of saying “none” do you want inside your code?"), ("Onde é mais barato resolver a diferença: numa função de entrada ou em cada tela?", "Where is it cheaper to settle the difference: in one input function or in every screen?"), ("`restauro: bruto.restauro ?? undefined` na função que recebe os dados.", "`restoration: raw.restoration ?? undefined` in the function that receives the data.")],
            ("Traduza na borda. O modelo de dentro é seu, não do parceiro.", "Translate at the edge. The model inside is yours, not the partner's."), quem="lumen"),
], ("O contrato nasce dos dados: o que falta, o que fica vazio, o que é par e o que é lista.", "The contract is born from the data: what is missing, what is empty, what is a pair and what is a list."), quem="lumen")
