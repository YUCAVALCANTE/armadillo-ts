"""Mundo 05 · Molds: genéricos, restrições, tipos derivados e a hora de não usar nada disso. Um molde serve a muitas peças."""
from base import P, T, classificar, codigo, encaixe, escolha, glossario, ideia, licao, linha, op, ordenar

glossario({"mar": "sea", "lua": "moon", "sol": "sun", "telefone": "phone", "altra": "heigth", "primeiro": "first", "ultimo": "last", "molde": "mold", "caixa": "box", "embrulhar": "wrap", "conteudo": "content", "agrupar": "groupBy", "chave": "key", "chaves": "keys", "ordenarPor": "sortBy", "grupos": "groups", "grupo": "group", "indexar": "indexById", "id": "id",
           "resultado": "result", "certo": "ok", "motivo": "reason", "mapear": "mapResult", "ambos": "both", "fn": "fn", "encadear": "chain", "copia": "copy", "sorteada": "sorted", "ordem": "order", "campo": "field", "campos": "fields", "rascunho": "draft", "atualizar": "update",
           "mudancas": "changes", "alterar": "change", "evento": "event", "eventos": "events", "ouvir": "listen", "carga": "payload", "tratar": "handle", "rotulos": "tags", "entrada": "input", "saida": "output", "artesao": "artisan", "encomenda": "job", "encomendas": "jobs", "prazo": "deadline",
           "elemento": "element", "extrair": "extract", "configuracao": "config", "tabela": "table", "linhaTabela": "row", "coluna": "column", "colunas": "columns", "pagina": "page", "paginar": "paginate", "tamanho": "size", "numero": "number", "paginas": "pages", "dividir": "split", "sim": "yes", "nao": "no", "par": "pair", "cheio": "full", "separar": "partition", "buscar": "find", "criterio": "criterion", "trocar": "swap",
           "maior": "tallest", "medir": "measure", "nova": "added", "quebrada": "broken", "trincas": "cracks", "avisar": "notify", "ouvintes": "listeners", "criarCanal": "createChannel",
           "indice": "index", "criarIndice": "createIndex", "achar": "lookup", "todos": "all", "mapa": "map", "formatar": "format", "carregar": "load", "situacao": "stage", "emObra": "inProgress", "entregue": "delivered", "desde": "since", "carregada": "loaded", "montarTabela": "buildTable", "celula": "cell", "leitura": "reading"})

MUNDO = {"numero": "05", "nome": "Molds", "lugar": "m05",
         "titulo": P("Moldes", "Molds"),
         "abertura": P("Copiar a mesma função para cada tipo de vidro cansa e desalinha. Um bom molde serve a todos sem esquecer de quem veio.", "Copying the same function for every kind of glass is tiring and drifts apart. A good mold fits them all without forgetting where each came from."),
         "competencia": P("Escrever funções e tipos genéricos que preservam a informação, restringi-los com `keyof` e `extends` e reconhecer quando um tipo simples basta", "Write generic functions and types that preserve information, constrain them with `keyof` and `extends`, and recognise when a plain type is enough")}

LICOES = [
    licao(("O molde que não esquece", "The mold that does not forget"), 10, [
        ideia(("Um lugar para o tipo", "A place for the type"), [
            ("Uma função `primeiro(lista)` serve a qualquer lista. Com `unknown[]` ela aceita tudo, mas devolve `unknown`: a informação entrou e se perdeu. Com `any`, some até o aviso.",
             "A function `first(list)` works for any list. With `unknown[]` it accepts everything, but returns `unknown`: the information went in and got lost. With `any`, even the warning is gone."),
            ("Um **parâmetro de tipo** guarda essa informação. `function primeiro<T>(lista: T[]): T | undefined` diz: seja qual for o tipo que entrar, é o mesmo que sai. Quem escolhe o `T` é cada chamada, e quase sempre o compilador deduz sozinho.",
             "A **type parameter** keeps that information. `function first<T>(list: T[]): T | undefined` says: whatever type goes in, the same comes out. Each call picks the `T`, and the compiler almost always infers it.")],
            termo=(("Genérico", "Generic"), ("Função ou tipo com parâmetros de tipo: a forma é fixa, o tipo entra em cada uso.", "A function or type with type parameters: the shape is fixed, the type comes in at each use."))),
        ideia(("Um T que aparece uma vez só", "A T that shows up only once"), [
            ("Genérico serve para **ligar** duas coisas: entrada com saída, um parâmetro com outro. Se `T` aparece num lugar só, ele não liga nada.",
             "A generic exists to **link** two things: input to output, one parameter to another. If `T` appears in a single place, it links nothing."),
            ("O pior caso é `function buscar<T>(url: string): T`. Quem chama escolhe o tipo e ninguém confere. É um `as` escondido atrás de um `<T>`, e aparece em muito código de verdade.",
             "The worst case is `function find<T>(url: string): T`. The caller picks the type and nobody checks. It is an `as` hidden behind a `<T>`, and it shows up in plenty of real code.")],
            quem="lumen", **T("""
function contar<T>(lista: T[]): number { return lista.length; } // T não liga nada || T links nothing
function contarSimples(lista: readonly unknown[]): number { return lista.length; } // diz o mesmo || says the same
""".replace("contarSimples", "«contarSimples|countSimple»").replace("contar<T>", "«contar|count»<T>"))),
    ], [
        classificar(("O `T` de cada assinatura está ligando alguma coisa?", "Is the `T` in each signature linking anything?"),
                    [("liga", "Liga dois lugares", "Links two places"), ("solto", "Está solto", "Is loose")], [
            ("`ultimo<T>(lista: T[]): T | undefined`", "`last<T>(list: T[]): T | undefined`", "liga", "A lista que entra diz o que sai.", "The list going in says what comes out."),
            ("`lerJson<T>(texto: string): T`", "`readJson<T>(text: string): T`", "solto", "Só na saída: é uma conversão forçada disfarçada. Devolva `unknown`.", "Only in the output: a forced cast in disguise. Return `unknown`."),
            ("`imprimir<T>(valor: T): void`", "`print<T>(value: T): void`", "solto", "Só na entrada. `valor: unknown` diz o mesmo.", "Only in the input. `value: unknown` says the same."),
            ("`trocar<A, B>(par: [A, B]): [B, A]`", "`swap<A, B>(pair: [A, B]): [B, A]`", "liga", "Cada letra aparece na entrada e na saída.", "Each letter appears in the input and in the output."),
            ("`contem<T>(lista: T[], item: T): boolean`", "`contains<T>(list: T[], item: T): boolean`", "liga", "Liga os dois parâmetros: o item tem de ser do tipo da lista.", "It links the two parameters: the item must match the list's type.")],
                    [("Conte quantas vezes cada letra aparece depois do `<...>`.", "Count how many times each letter appears after the `<...>`."), ("Uma vez só: o que ela garante a mais que `unknown`?", "Only once: what does it guarantee beyond `unknown`?"), ("Estão soltos `lerJson` e `imprimir`.", "`readJson` and `print` are loose.")],
                    ("A regra prática do manual do TypeScript: se o parâmetro de tipo aparece uma vez só, reconsidere se precisa dele.", "The TypeScript handbook's rule of thumb: if a type parameter appears only once, reconsider whether you need it.")),
        codigo(("Estas duas funções aceitam qualquer coisa e devolvem `unknown`. Faça `ultimo` devolver o tipo do item (ou `undefined` na lista vazia) e `separar` devolver um par de listas: as que passam no teste e as que não passam.",
                "These two functions accept anything and return `unknown`. Make `last` return the item's type (or `undefined` for an empty list) and `partition` return a pair of lists: those that pass the test and those that do not."), """
export function ultimo(lista: unknown[]): unknown {
  return lista[lista.length - 1];
}

export function separar(lista: unknown[], passa: (item: unknown) => boolean): unknown {
  return [lista, []];
}

console.log(ultimo(['azul', 'rubi']));
console.log(separar([25, 80, 40], (n) => n > 30));
""".replace("passa", "«passa|passes»").replace("(n) => n > 30", "() => true"), """
export function ultimo<T>(lista: readonly T[]): T | undefined {
  return lista[lista.length - 1];
}

export function separar<T>(lista: readonly T[], passa: (item: T) => boolean): [T[], T[]] {
  const sim: T[] = [];
  const nao: T[] = [];
  for (const item of lista) (passa(item) ? sim : nao).push(item);
  return [sim, nao];
}

console.log(ultimo(['azul', 'rubi']));
console.log(separar([25, 80, 40], () => true));
""".replace("passa", "«passa|passes»"), [("tipo", "const _u = ultimo([1, 2]);\ntype _a = Vale<Igual<typeof _u, number | undefined>>;", "`ultimo([1, 2])` precisa ter tipo `number | undefined`. Ligue a entrada à saída com um `T`.", "`last([1, 2])` must have type `number | undefined`. Link input to output with a `T`."),
      ("tipo", "const [_s, _n] = separar([{ nome: 'a', altura: 1 }], (p) => p.altura > 0);\ntype _a = Vale<Igual<typeof _s, { nome: string; altura: number }[]>>;\ntype _b = Vale<Igual<typeof _n, { nome: string; altura: number }[]>>;", "Dentro do teste, `p` precisa ser do tipo do item, e as duas listas também: `[T[], T[]]`.", "Inside the test, `p` must be the item's type, and so must both lists: `[T[], T[]]`."),
      ("roda", "ultimo([]) === undefined && ultimo([4, 0]) === 0", "Lista vazia devolve `undefined`; `[4, 0]` devolve 0.", "An empty list returns `undefined`; `[4, 0]` returns 0."),
      ("teste", "expect(separar([25, 80, 40], n => n > 30)).toEqual([[80, 40], [25]]);", "`separar([25, 80, 40], n => n > 30)` deve dar `[[80, 40], [25]]`, na ordem original.", "`partition([25, 80, 40], n => n > 30)` should give `[[80, 40], [25]]`, in the original order.")],
               [("Que tipo sai de `ultimo` quando entra `number[]`? E `string[]`?", "Which type comes out of `last` when `number[]` goes in? And `string[]`?"), ("Declare o parâmetro antes dos parênteses: `function ultimo<T>(lista: T[])`.", "Declare the parameter before the brackets: `function last<T>(list: T[])`."), ("`function separar<T>(lista: T[], passa: (item: T) => boolean): [T[], T[]]`, com duas listas e um `for...of`.", "`function partition<T>(list: T[], passes: (item: T) => boolean): [T[], T[]]`, with two lists and a `for...of`.")],
               ("Uma função, qualquer lista, e o tipo atravessa intacto, até dentro da função que você passa.", "One function, any list, and the type goes through intact, even inside the function you pass."), pecas=["<T>", "T[]", "T | undefined", "[T[], T[]]"]),
        escolha(("O projeto tem `async function api<T>(url: string): Promise<T> { return (await fetch(url)).json(); }`. Todos chamam `api<Peca[]>('/pecas')`. O servidor mudou `altura` para texto. O que acontece?", "The project has `async function api<T>(url: string): Promise<T> { return (await fetch(url)).json(); }`. Everyone calls `api<Piece[]>('/pieces')`. The server changed `height` to text. What happens?"), [
            op("Compila, e o defeito aparece mais adiante, onde alguém usa `altura`", "It compiles, and the defect shows up further on, where someone uses `height`", "Isso. O `T` da chamada é um desejo, não uma conferência. O mundo 9 resolve com `unknown` e uma prova na entrada.", "Yes. The call's `T` is a wish, not a check. World 9 solves it with `unknown` and a proof at the entrance.", ok=True),
            op("O compilador percebe na próxima vez que o projeto for montado", "The compiler notices the next time the project is built", "O compilador nunca fala com o servidor. Ele só tem a sua palavra.", "The compiler never talks to the server. All it has is your word."),
            op("`json()` lança um erro, porque o texto não combina com `Peca[]`", "`json()` throws, because the text does not match `Piece[]`", "`json()` nem sabe que `Peca[]` existe: tipos somem antes de rodar.", "`json()` does not even know `Piece[]` exists: types are gone before it runs."),
            op("O genérico converte `altura` para número ao montar a resposta", "The generic converts `height` to a number while building the response", "Genéricos não geram código. Nada é convertido.", "Generics produce no code. Nothing is converted.")],
                [("Quantas vezes `T` aparece na assinatura de `api`, fora do `<T>`?", "How many times does `T` appear in the signature of `api`, outside `<T>`?"), ("Uma, na saída. Quem confere?", "Once, in the output. Who checks it?"), ("Ninguém: `altura.toFixed(1)` quebra, e `altura + 1` dá um texto errado sem avisar.", "Nobody: `height.toFixed(1)` breaks, and `height + 1` silently gives the wrong text.")],
                ("Devolva `Promise<unknown>` e obrigue quem chama a provar. É mais trabalho uma vez, e menos mistério sempre.", "Return `Promise<unknown>` and make the caller prove it. It is more work once, and less mystery forever."), quem="rosa"),
    ], ("Um genérico liga dois lugares. Se a letra aparece uma vez só, provavelmente é `unknown` que você quer.", "A generic links two places. If the letter shows up only once, you probably want `unknown`.")),

    licao(("O que o molde exige", "What the mold demands"), 12, [
        ideia(("extends: o mínimo", "extends: the minimum"), [
            ("Dentro da função, `T` pode ser qualquer coisa, então o compilador não deixa ler campo nenhum. Uma **restrição** diz o mínimo: `<T extends { altura: number }>` aceita tudo que tenha altura, e devolve o tipo inteiro, com os outros campos.",
             "Inside the function `T` could be anything, so the compiler will not let you read any field. A **constraint** states the minimum: `<T extends { height: number }>` accepts anything with a height, and gives back the whole type, other fields included.")],
            **T("""
function maior<T extends { altura: number }>(a: T, b: T): T {
  return a.altura >= b.altura ? a : b;
}
const m = maior({ nome: 'lua', altura: 25 }, { nome: 'sol', altura: 80 });
m.nome; // o nome não se perdeu || the name was not lost
""")),
        ideia(("keyof: o nome dos campos", "keyof: the field names"), [
            ("`keyof Peca` é a união dos nomes dos campos: `'nome' | 'altura'`. E `Peca['altura']` é o tipo daquele campo. Juntos, eles ligam um nome ao valor que mora nele.",
             "`keyof Piece` is the union of its field names: `'name' | 'height'`. And `Piece['height']` is that field's type. Together they link a name to the value living there."),
            ("Na função abaixo, `campo(peca, 'altura')` com o nome digitado errado não compila, e a resposta vem com o tipo daquele campo, não uma mistura de todos.",
             "In the function below, `field(piece, 'height')` with a mistyped name does not compile, and the answer comes with that field's type, not a mix of them all.")],
            termo=(("keyof", "keyof"), ("A união dos nomes dos campos de um tipo.", "The union of a type's field names.")), quem="rosa", **T("""
function campo<T, K extends keyof T>(objeto: T, chave: K): T[K] {
  return objeto[chave];
}
const alt = campo({ nome: 'lua', altura: 25 }, 'altura'); // number
""".replace("objeto", "«objeto|object»").replace("const alt", "const «alt|tall»"))),
    ], [
        linha(("Uma destas chamadas o compilador recusa. Qual?", "The compiler refuses one of these calls. Which?"), """
type Peca = { nome: string; altura: number };
function campo<T, K extends keyof T>(de: T, chave: K): T[K] { return de[chave]; }

const lua: Peca = { nome: 'lua', altura: 25 };
export const a: number = campo(lua, 'altura') * 2;
export const b: string = campo(lua, 'nome').toUpperCase();
export const c: number = campo(lua, 'nome');
export const d: number = campo([10, 20], 'length');
""".replace("lua:", "«lua|moon»:").replace("(lua,", "(«lua|moon»,").replace("de:", "«de|from»:").replace("de[", "«de|from»["), 7, "Type 'string' is not assignable to type 'number'.",
              [("Para cada linha, qual é o `K`? E o `T[K]`?", "For each line, what is `K`? And `T[K]`?"), ("O nome está guardado como texto. Onde ele vai parar?", "The name is stored as text. Where does it end up?"), ("Linha 7: `Peca['nome']` é `string`, e a constante pede `number`.", "Line 7: `Piece['name']` is `string`, and the constant asks for `number`.")],
              ("Se `campo` devolvesse `T[keyof T]`, a linha 5 também falharia: viria `string | number`. O `K` separado é que preserva qual campo foi pedido.", "If `field` returned `T[keyof T]`, line 5 would fail too: `string | number` would come out. The separate `K` is what preserves which field was asked for."),
              fbs={5: ("`T[K]` aqui é `number`: a conta é válida.", "`T[K]` here is `number`: the calculation is valid."), 8: ("Toda lista tem `length`, então ele faz parte de `keyof number[]`.", "Every list has `length`, so it belongs to `keyof number[]`.")}, erra=2322),
        codigo(("Escreva `ordenarPor(lista, chave)`: devolve uma lista **nova**, em ordem crescente do campo pedido, sem mexer na original. Só aceite nomes de campo que existem. E escreva `agrupar(lista, chaveDe)`, que recebe uma função e devolve um `Map` da chave para os itens.",
                "Write `sortBy(list, key)`: it returns a **new** list, ascending by the requested field, leaving the original alone. Accept only field names that exist. And write `groupBy(list, keyOf)`, which takes a function and returns a `Map` from the key to the items."), """
export function ordenarPor(lista: object[], chave: string): object[] {
  return lista;
}

export function agrupar(lista: object[], chaveDe: (item: object) => string): Map<string, object[]> {
  return new Map();
}

const pecas = [
  { nome: 'sol', altura: 80, cor: 'ambar' },
  { nome: 'lua', altura: 25, cor: 'azul' },
  { nome: 'mar', altura: 40, cor: 'azul' },
];
console.log(ordenarPor(pecas, 'altura'));
""".replace("chaveDe", "«chaveDe|keyOf»"), """
export function ordenarPor<T>(lista: readonly T[], chave: keyof T): T[] {
  return [...lista].sort((a, b) => (a[chave] < b[chave] ? -1 : a[chave] > b[chave] ? 1 : 0));
}

export function agrupar<T, C>(lista: readonly T[], chaveDe: (item: T) => C): Map<C, T[]> {
  const grupos = new Map<C, T[]>();
  for (const item of lista) {
    const chave = chaveDe(item);
    const grupo = grupos.get(chave);
    if (grupo) grupo.push(item);
    else grupos.set(chave, [item]);
  }
  return grupos;
}

const pecas = [
  { nome: 'sol', altura: 80, cor: 'ambar' },
  { nome: 'lua', altura: 25, cor: 'azul' },
  { nome: 'mar', altura: 40, cor: 'azul' },
];
console.log(ordenarPor(pecas, 'altura'));
""".replace("chaveDe", "«chaveDe|keyOf»"), [("tipo", "const _p = [{ nome: 'a', altura: 1 }];\n// @ts-expect-error\nordenarPor(_p, 'altra');", "`ordenarPor(pecas, 'altra')` compilou. Restrinja a chave: `chave: keyof T`.", "`sortBy(pieces, 'heigth')` compiled. Constrain the key: `key: keyof T`."),
      ("tipo", "const _o = ordenarPor([{ nome: 'a', altura: 1 }], 'nome');\ntype _a = Vale<Igual<typeof _o, { nome: string; altura: number }[]>>;", "A lista ordenada precisa manter o tipo dos itens: `T[]`.", "The sorted list must keep the items' type: `T[]`."),
      ("tipo", "const _g = agrupar([{ nome: 'a', altura: 1 }], (p) => p.altura > 30);\ntype _a = Vale<Igual<typeof _g, Map<boolean, { nome: string; altura: number }[]>>>;", "A chave do grupo pode ser de qualquer tipo, até booleano: precisa de um segundo parâmetro de tipo.", "The group key may be of any type, even boolean: it needs a second type parameter."),
      ("teste", "const o = [{ n: 3 }, { n: 10 }, { n: 1 }]; expect(ordenarPor(o, 'n').map(x => x.n)).toEqual([1, 3, 10]); expect(o.map(x => x.n)).toEqual([3, 10, 1]);", "`[3, 10, 1]` vira `[1, 3, 10]` numa lista nova. `sort` sozinho mexe na original e compara como texto.", "`[3, 10, 1]` becomes `[1, 3, 10]` in a new list. `sort` alone changes the original and compares as text."),
      ("teste", "expect(ordenarPor([{ n: 'b' }, { n: 'a' }], 'n').map(x => x.n)).toEqual(['a', 'b']);", "Precisa funcionar com texto também: compare com `<` e `>`, sem subtrair.", "It must work with text too: compare with `<` and `>`, without subtracting."),
      ("teste", "const g = agrupar([1, 2, 3, 4, 5], n => n % 2 === 0); expect([...g.entries()]).toEqual([[false, [1, 3, 5]], [true, [2, 4]]]);", "Agrupando 1 a 5 por par ou ímpar: `false → [1, 3, 5]` e `true → [2, 4]`.", "Grouping 1 to 5 by even or odd: `false → [1, 3, 5]` and `true → [2, 4]`.")],
               [("O que `ordenarPor` devolve depende de qual campo foi pedido? E o que `agrupar` devolve depende da chave?", "Does what `sortBy` returns depend on which field was asked for? And does what `groupBy` returns depend on the key?"), ("`<T>(lista: readonly T[], chave: keyof T)`. Não precisa de um `K`: o retorno não depende de qual campo foi pedido. Copie com `[...lista]` antes de ordenar.", "`<T>(list: readonly T[], key: keyof T)`. No `K` needed: the return does not depend on which field was asked for. Copy with `[...list]` before sorting."), ("Em `agrupar<T, C>`, use `grupos.get(chave)`: se houver lista, `push`; se não, `set(chave, [item])`.", "In `groupBy<T, C>`, use `groups.get(key)`: if there is a list, `push`; if not, `set(key, [item])`.")],
               ("Duas funções que você reencontra em todo projeto. O JavaScript novo já traz `toSorted` e `Map.groupBy`, com assinaturas parecidas com as suas. Um cuidado: `<` serve para número e código; para nome de gente use `localeCompare`, porque com `<` `'Ágata'` vem depois de `'Zeca'`.", "Two functions you will meet in every project. Newer JavaScript ships `toSorted` and `Map.groupBy`, with signatures much like yours. One caution: `<` works for numbers and codes; for people's names use `localeCompare`, because with `<` `'Ágata'` comes after `'Zeca'`."), pecas=["chave: keyof T", "[...lista].sort(", "new Map<C, T[]>()", "grupos.get(chave)"]),
        escolha(("Uma colega escreveu `function maior<T extends { altura: number }>(a: T, b: T): T` e outra propõe `function maior(a: { altura: number }, b: { altura: number }): { altura: number }`. Quando a versão genérica vale o esforço?", "One colleague wrote `function tallest<T extends { height: number }>(a: T, b: T): T` and another suggests `function tallest(a: { height: number }, b: { height: number }): { height: number }`. When is the generic version worth it?"), [
            op("Quando quem chama usa os outros campos do resultado", "When the caller uses the other fields of the result", "Isso. A simples aceita as mesmas peças, mas devolve só a altura. A genérica devolve a peça.", "Yes. The plain one accepts the same pieces, but gives back only the height. The generic one gives back the piece.", ok=True),
            op("Sempre, porque a versão simples recusa objetos com mais campos", "Always, because the plain version refuses objects with more fields", "Uma variável com campos a mais passa nas duas: o que conta é a forma.", "A variable with extra fields passes in both: what counts is the shape."),
            op("Quando a função é chamada muitas vezes, porque o genérico roda mais rápido", "When the function is called a lot, because the generic one runs faster", "Os dois viram o mesmo JavaScript. Tipos não mudam velocidade.", "Both become the same JavaScript. Types do not change speed."),
            op("Nunca: `T extends` e o tipo escrito direto querem dizer o mesmo", "Never: `T extends` and the type written directly mean the same", "Na entrada, quase. Na saída, não: `{ altura: number }` esquece o resto.", "On the input, almost. On the output, no: `{ height: number }` forgets the rest.")],
                [("O que cada versão devolve quando entram duas peças com nome?", "What does each version return when two pieces with names go in?"), ("Tente ler `.nome` do resultado em cada uma.", "Try reading `.name` from the result of each."), ("Só na genérica o nome continua lá. Se ninguém lê, a simples basta.", "Only in the generic one is the name still there. If nobody reads it, the plain one is enough.")],
                ("Genérico tem custo de leitura. Pague quando a informação precisa atravessar.", "Generics cost reading effort. Pay it when the information needs to get through."), quem="lumen"),
    ], ("`extends` é o mínimo que o molde exige; `T[K]` é o tipo que mora naquele campo.", "`extends` is the least the mold demands; `T[K]` is the type living in that field."), quem="rosa"),

    licao(("Tipos que nascem de tipos", "Types born from types"), 12, [
        ideia(("Tipos genéricos", "Generic types"), [
            ("Tipos também recebem parâmetros. No mundo 4 você escreveu um resultado para o preço; `Resultado<T>` serve para qualquer leitura. `Array<T>`, `Map<K, V>` e `Promise<T>` são o mesmo mecanismo.",
             "Types take parameters too. In world 4 you wrote a result for the price; `Result<T>` works for any reading. `Array<T>`, `Map<K, V>` and `Promise<T>` are the same mechanism.")],
            **T("""
type Resultado<T, E = string> =
  | { certo: true; valor: T }
  | { certo: false; erro: E };

type Leitura = Resultado<number>;
type Busca = Resultado<string[], 404 | 500>;
""".replace("Leitura", "«Leitura|Reading»").replace("Busca", "«Busca|Lookup»"))),
        ideia(("Um campo muda, os outros acompanham", "One field changes, the others follow"), [
            ("Um tipo **mapeado** percorre as chaves: `{ [K in keyof T]?: string }` tem os mesmos campos de `T`, todos opcionais e com texto. É a forma dos erros de um formulário. `Partial`, `Pick` e `Record`, do mundo 2, são tipos mapeados que já vêm prontos.",
             "A **mapped** type walks the keys: `{ [K in keyof T]?: string }` has the same fields as `T`, all optional and holding text. It is the shape of a form's errors. `Partial`, `Pick` and `Record`, from world 2, are mapped types that come ready-made."),
            ("Criou um campo no tipo original? Os derivados ganham junto. Copiou à mão? Um dia fica para trás.",
             "Added a field to the original type? The derived ones get it too. Copied by hand? One day it falls behind.")],
            termo=(("Tipo mapeado", "Mapped type"), ("Um tipo montado percorrendo as chaves de outro.", "A type built by walking the keys of another."))),
        ideia(("Todas as chaves de uma vez", "All the keys at once"), [
            ("`T['altura']` lê um campo. E `T[keyof T]` lê **todos de uma vez**: o resultado é a união do que mora em cada um. Junte com um tipo mapeado e você tem uma receita muito usada: monte algo **por campo** e depois abra tudo numa união.",
             "`T['height']` reads one field. And `T[keyof T]` reads **all of them at once**: the result is the union of what lives in each. Combine it with a mapped type and you get a much-used recipe: build something **per field**, then open it all into a union."),
            ("Repare no `-?`: ele **tira** o opcional que veio do tipo original. Sem ele, um campo opcional poria `undefined` dentro da união.",
             "Notice the `-?`: it **removes** the optional inherited from the original type. Without it, an optional field would put `undefined` into the union.")],
            quem="lumen", **T("""
type Peca = { nome: string; altura: number; nota?: string };

type Par = { [K in keyof Peca]-?: [K, Peca[K]] }[keyof Peca];
// ['nome', string] | ['altura', number] | ['nota', string | undefined] || ['name', string] | ['height', number] | ['nota', string | undefined]

const certo: Par = ['altura', 25];
const errado: Par = ['altura', 'lua']; // erro: altura guarda número || error: height holds a number
""".replace("nota?", "«nota|note»?").replace("['nota', string | undefined] || ['name'", "['nota', string | undefined] || ['name'").replace("['height', number] | ['nota'", "['height', number] | ['note'").replace("certo:", "«certo|good»:").replace("errado:", "«errado|bad»:"), erra=[2322])),
        ideia(("Escolher dentro da união", "Choosing inside a union"), [
            ("Você já conhece `Partial`, `Pick`, `Omit` e `Record`. Outros seis completam o dia a dia, e trabalham com uniões e funções: `Extract<U, X>` fica com os casos que combinam, `Exclude<U, X>` tira, `NonNullable<T>` tira `null` e `undefined`. `ReturnType<typeof f>` é o que a função devolve, `Parameters<typeof f>` o que ela recebe, e `Awaited<...>` abre a promessa.",
             "You already know `Partial`, `Pick`, `Omit` and `Record`. Six more round out daily work, and they deal with unions and functions: `Extract<U, X>` keeps the matching cases, `Exclude<U, X>` removes them, `NonNullable<T>` removes `null` and `undefined`. `ReturnType<typeof f>` is what the function returns, `Parameters<typeof f>` what it takes, and `Awaited<...>` opens the promise."),
            ("Uma armadilha: `Omit<Peca, 'codgo'>`, com a chave digitada errada, **compila** e não tira nada. `Pick` confere as chaves; `Omit` não.",
             "One trap: `Omit<Piece, 'cde'>`, with a mistyped key, **compiles** and removes nothing. `Pick` checks the keys; `Omit` does not.")],
            quem="rosa", **T("""
type Encomenda =
  | { situacao: 'emObra'; artesao: string }
  | { situacao: 'entregue'; prazo: string };

type EmObra = Extract<Encomenda, { situacao: 'emObra' }>;   // só o caso com artesao || only the case with artisan
type Situacao = Encomenda['situacao'];                       // 'emObra' | 'entregue' || 'inProgress' | 'delivered'

declare function carregar(id: string): Promise<Encomenda[]>;
type Carregada = Awaited<ReturnType<typeof carregar>>;       // Encomenda[] || Job[]
""")),
    ], [
        encaixe(("Quais valores cabem em `Erros`?", "Which values fit `Errors`?"), """
type Pedido = { cliente: string; quantidade: number };
type Erros = { [K in keyof Pedido]?: string };
""", [
            ("{}", True, "Todos os campos são opcionais: nenhum erro também é um estado.", "Every field is optional: no errors is a state too."),
            ("{ quantidade: '«precisa ser maior que zero|must be above zero»' }", True, "A chave vem de `Pedido`, mas o valor é sempre texto.", "The key comes from `Order`, but the value is always text."),
            ("{ quantidade: 0 }", False, "O tipo mapeado trocou `number` por `string`: aqui mora a mensagem.", "The mapped type swapped `number` for `string`: the message lives here."),
            ("{ telefone: '«inválido|invalid»' }", False, "`Pedido` não tem telefone. Erro de um campo que não existe é engano de digitação.", "`Order` has no phone. An error for a field that does not exist is a typo."),
            ("{ cliente: '«faltou|missing»', quantidade: undefined }", True, "Com `?` e `strict`, `undefined` explícito também passa. Quem quiser recusar liga `exactOptionalPropertyTypes`.", "With `?` and `strict`, an explicit `undefined` passes too. To refuse it, turn on `exactOptionalPropertyTypes`."),
            ("{ cliente: null }", False, "`null` não é texto nem ausência de campo.", "`null` is neither text nor an absent field.")],
                [("Escreva `Erros` por extenso: quais campos, com que tipo?", "Write `Errors` out in full: which fields, of which type?"), ("`{ cliente?: string; quantidade?: string }`.", "`{ customer?: string; quantity?: string }`."), ("Cabem o vazio, a mensagem de quantidade e o par com `undefined`.", "The empty one, the quantity message and the pair with `undefined` all fit.")],
                ("Este tipo volta no mundo 8, segurando os erros do formulário.", "This type returns in world 8, holding the form's errors.")),
        encaixe(("Quais valores cabem em `Fechada`?", "Which values fit `Closed`?"), """
type Situacao = 'aberta' | 'emObra' | 'entregue' | 'cancelada';
type Fechada = Exclude<Situacao, 'aberta' | 'emObra'>;
""".replace("aberta", "«aberta|open»").replace("cancelada", "«cancelada|cancelled»").replace("Fechada", "«Fechada|Closed»"), [
            ("'entregue'", True, "Sobrou na união depois de tirar as duas em andamento.", "It is left in the union after removing the two ongoing ones."),
            ("'emObra'", False, "Foi uma das excluídas.", "It was one of those excluded."),
            ("'«cancelada|cancelled»'", True, "Também encerra a encomenda, e ninguém a excluiu.", "It also closes the job, and nobody excluded it."),
            ("«ultima|final»()", True, "O retorno da função é exatamente `Extract<Situacao, 'entregue'>`: um caso de `Fechada`.", "The function's return is exactly `Extract<Stage, 'delivered'>`: one case of `Closed`."),
            ("«qualquer|anyStage»", False, "O tipo é `Situacao` inteira: pode ser `'aberta'`. O todo não cabe na parte.", "Its type is the whole `Stage`: it could be `'open'`. The whole does not fit into the part.")],
                [("Escreva `Fechada` por extenso, riscando as que saem.", "Write `Closed` out in full, crossing out the ones removed."), ("Sobram `'entregue'` e `'cancelada'`.", "`'delivered'` and `'cancelled'` are left."), ("Cabem três: os dois literais e o retorno da função.", "Three fit: the two literals and the function's return.")],
                ("Quando `Situacao` ganhar um caso, `Fechada` ganha junto. Se o caso novo não for de encerramento, é aqui que alguém precisa excluí-lo: `Exclude` é uma decisão por omissão.", "When `Stage` gains a case, `Closed` gains it too. If the new case does not close anything, someone must exclude it here: `Exclude` decides by omission."),
                quem="rosa", **T("""
declare function «ultima|final»(): Extract<Situacao, 'entregue'>;
declare const «qualquer|anyStage»: Situacao;
""", solto=True)),
        codigo(("Escreva o tipo `Resultado<T>` (campos `certo`, `valor` e `erro`) e a função `mapear`: ela transforma o valor quando deu certo e **repassa** a falha intacta quando não deu. Depois `ambos`: junta dois resultados num par, e na falha devolve o erro do **primeiro** que falhou.",
                "Write the type `Result<T>` (fields `ok`, `value` and `error`) and the function `mapResult`: it transforms the value when it worked and **passes on** the failure untouched when it did not. Then `both`: it joins two results into a pair, and on failure returns the error of the **first** that failed."), """
export type Resultado<T> = { certo: boolean; valor?: T; erro?: string };

export function mapear(r: Resultado<unknown>, fn: (valor: unknown) => unknown): Resultado<unknown> {
  return r;
}

export function ambos(a: Resultado<unknown>, b: Resultado<unknown>): Resultado<unknown> {
  return a;
}
""", """
export type Resultado<T> = { certo: true; valor: T } | { certo: false; erro: string };

export function mapear<A, B>(r: Resultado<A>, fn: (valor: A) => B): Resultado<B> {
  return r.certo ? { certo: true, valor: fn(r.valor) } : r;
}

export function ambos<A, B>(a: Resultado<A>, b: Resultado<B>): Resultado<[A, B]> {
  if (!a.certo) return a;
  if (!b.certo) return b;
  return { certo: true, valor: [a.valor, b.valor] };
}
""", [("tipo", "declare const _r: Resultado<number>;\nif (_r.certo) { const _v: number = _r.valor; } else { const _e: string = _r.erro; }", "`Resultado<T>` precisa ser uma união discriminada por `certo`: `valor` só no acerto, `erro` só na falha.", "`Result<T>` must be a union discriminated by `ok`: `value` only on success, `error` only on failure."),
      ("tipo", "declare const _r: Resultado<number>;\nconst _m = mapear(_r, (n) => n.toFixed(1));\ntype _a = Vale<Igual<typeof _m, Resultado<string>>>;", "Entra `Resultado<number>`, a função devolve texto, e deve sair `Resultado<string>`: são dois parâmetros de tipo.", "A `Result<number>` goes in, the function returns text, and a `Result<string>` should come out: that takes two type parameters."),
      ("tipo", "declare const _a: Resultado<number>; declare const _b: Resultado<string>;\nconst _p = ambos(_a, _b);\ntype _c = Vale<Igual<typeof _p, Resultado<[number, string]>>>;", "`ambos` devolve o par com os dois tipos: `Resultado<[A, B]>`.", "`both` returns the pair with both types: `Result<[A, B]>`."),
      ("teste", "expect(mapear({ certo: true, valor: 0 }, n => n + 1)).toEqual({ certo: true, valor: 1 });", "`mapear` com valor 0 e soma 1 deve dar 1.", "`mapResult` with value 0 and add 1 should give 1."),
      ("teste", "const f = vi.fn((n: number) => n); expect(mapear({ certo: false, erro: 'x' }, f)).toEqual({ certo: false, erro: 'x' }); expect(f).not.toHaveBeenCalled();", "Na falha, repasse o erro e **não** chame a função.", "On failure, pass on the error and do **not** call the function."),
      ("teste", "expect(ambos({ certo: true, valor: 1 }, { certo: true, valor: 'a' })).toEqual({ certo: true, valor: [1, 'a'] });", "Dois acertos viram o par `[1, 'a']`.", "Two successes become the pair `[1, 'a']`."),
      ("teste", "expect(ambos({ certo: false, erro: 'a' }, { certo: false, erro: 'b' })).toEqual({ certo: false, erro: 'a' }); expect(ambos({ certo: true, valor: 1 }, { certo: false, erro: 'b' })).toEqual({ certo: false, erro: 'b' });", "Com falha, devolva o erro do primeiro que falhou.", "On failure, return the error of the first that failed.")],
               [("Escreva a união primeiro. Que campo só existe em cada lado?", "Write the union first. Which field exists only on each side?"), ("`mapear<A, B>`: `A` é o que estava dentro, `B` o que a função devolve.", "`mapResult<A, B>`: `A` is what was inside, `B` what the function returns."), ("`return r.certo ? { certo: true, valor: fn(r.valor) } : r;` A falha não tem `A`, então serve para `B`.", "`return r.ok ? { ok: true, value: fn(r.value) } : r;` The failure holds no `A`, so it works for `B`.")],
               ("Agora a falha viaja por várias etapas sem um único `try`, e o tipo lembra dela em todas.", "Now the failure travels through several steps without a single `try`, and the type remembers it in all of them."), pecas=["<A, B>", "r.certo ?", "Resultado<[A, B]>", "if (!a.certo) return a;"]),
        escolha(("O formulário tem `type Erros = { cliente?: string; quantidade?: string }`, escrito à mão. O `Pedido` ganhou o campo `prazo`. O que muda se o tipo for `{ [K in keyof Pedido]?: string }`?", "The form has `type Errors = { customer?: string; quantity?: string }`, written by hand. `Order` gained the field `deadline`. What changes if the type is `{ [K in keyof Order]?: string }`?"), [
            op("`Erros` aceita `prazo` sozinho, sem ninguém lembrar de editar", "`Errors` accepts `deadline` by itself, with nobody remembering to edit", "Isso. Uma fonte só. Repare: ele não obriga a **mostrar** o erro na tela; para isso, percorra as chaves.", "Yes. A single source. Note that it does not force you to **show** the error on screen; for that, walk the keys.", ok=True),
            op("A tela mostra o erro do prazo sem nenhuma outra mudança no código", "The screen shows the deadline error with no other change to the code", "Tipos não geram tela. Alguém ainda precisa desenhar o campo.", "Types do not generate a screen. Someone still has to draw the field."),
            op("O compilador passa a exigir uma mensagem para cada campo", "The compiler starts demanding a message for each field", "O `?` deixa todos opcionais. Sem o `?`, aí sim ele exigiria.", "The `?` makes them all optional. Without the `?`, then yes, it would."),
            op("`Erros` passa a guardar o prazo como número, igual ao `Pedido`", "`Errors` starts holding the deadline as a number, like `Order`", "O tipo mapeado troca o tipo de cada campo por `string`.", "The mapped type swaps each field's type for `string`.")],
                [("O que o tipo mapeado lê para montar os campos?", "What does the mapped type read to build its fields?"), ("Lê `keyof Pedido` toda vez que compila.", "It reads `keyof Order` every time it compiles."), ("Campo novo em `Pedido` aparece em `Erros`, opcional e com texto.", "A new field in `Order` appears in `Errors`, optional and holding text.")],
                ("Derivar evita que dois lugares contem histórias diferentes.", "Deriving keeps two places from telling different stories."), quem="rosa"),
    ], ("Escreva um tipo e derive os outros. O que é copiado à mão fica para trás.", "Write one type and derive the rest. What is copied by hand falls behind.")),

    licao(("Quando não moldar", "When not to mold"), 11, [
        ideia(("Tipos que decidem", "Types that decide"), [
            ("`T extends U ? X : Y` é um **tipo condicional**, e `infer` tira um pedaço de dentro. É assim que `ReturnType` e `Awaited` funcionam. Você vai ler isso em bibliotecas bem mais do que escrever.",
             "`T extends U ? X : Y` is a **conditional type**, and `infer` pulls a piece out from inside. That is how `ReturnType` and `Awaited` work. You will read this in libraries far more often than write it.")],
            **T("""
type ItemDe<T> = T extends readonly (infer U)[] ? U : never;
type A = ItemDe<string[]>;            // string
type B = ItemDe<typeof lista>;        // { nome: string; altura: number }
declare const lista: { nome: string; altura: number }[];
type C = (typeof lista)[number];      // o mesmo, sem molde nenhum || the same, with no mold at all
""".replace("ItemDe", "«ItemDe|ItemOf»"))),
        ideia(("O preço da esperteza", "The price of cleverness"), [
            ("Um tipo complicado também é código: precisa ser lido, muda, quebra. Um erro de dez linhas por causa de três condicionais aninhados custa caro para quem não escreveu aquilo.",
             "A complicated type is code too: it must be read, it changes, it breaks. A ten-line error caused by three nested conditionals is expensive for whoever did not write it."),
            ("Antes de criar um molde, pergunte: já existem **três** usos de verdade? Uma união ou uma função comum resolveriam? A mensagem de erro ajuda quem chama? Na dúvida, repita uma vez e espere a terceira.",
             "Before making a mold, ask: are there already **three** real uses? Would a union or an ordinary function do? Does the error message help the caller? When in doubt, repeat once and wait for the third.")],
            quem="lumen"),
    ], [
        ordenar(("Um projeto tem três funções quase iguais, para peças, encomendas e artesãos. Em que ordem você chega ao genérico com segurança?", "A project has three nearly identical functions, for pieces, jobs and artisans. In which order do you reach the generic safely?"), [
            ("Cobrir as três com testes simples", "Cover all three with simple tests", "Sem isso, você não sabe se o molde mudou o comportamento.", "Without this, you cannot tell whether the mold changed the behaviour."),
            ("Com os testes verdes, igualar nomes e formato das três, até sobrar só o que varia", "With the tests green, align names and layout in all three, until only what varies is left", "Isto já mexe no código, então pede os testes antes. Às vezes o que sobra é uma regra de negócio, e juntar seria um erro.", "This already touches the code, so it needs the tests first. Sometimes what is left is a business rule, and merging would be a mistake."),
            ("Escrever uma versão com `T` só onde variou", "Write one version with `T` only where it varied", "O que não varia continua concreto e fácil de ler.", "What does not vary stays concrete and easy to read."),
            ("Apertar com `extends` o que o corpo usa", "Tighten with `extends` what the body uses", "O compilador pede exatamente os campos que faltam declarar.", "The compiler asks for exactly the fields left to declare."),
            ("Trocar as chamadas, uma por vez, e apagar as cópias", "Swap the calls, one at a time, and delete the copies", "Os testes do começo dizem se alguma troca mudou algo.", "The tests from the start tell you whether any swap changed something.")],
                [("O que protege você enquanto mexe?", "What protects you while you make changes?"), ("Testar, igualar, abstrair, restringir, trocar.", "Test, align, abstract, constrain, swap."), ("Os testes vêm antes de tudo, e apagar as cópias, no fim.", "Tests come before everything, and deleting the copies, last.")],
                ("Molde bom nasce de casos reais, não de previsão.", "A good mold is born from real cases, not from prediction."), embaralho=[2, 4, 0, 3, 1]),
        codigo(("Este tipo “inteligente” deixa a equipe perdida, e ainda aceita uma carga errada. Troque tudo por um mapa simples `Eventos` (`nova` leva `{ codigo: string }`, `quebrada` leva `{ codigo: string; trincas: number }`) e uma função `criarCanal` em que `ouvir` e `avisar` ligam o nome do evento à carga dele.",
                "This “clever” type leaves the team lost, and still accepts a wrong payload. Replace it all with a plain map `Events` (`added` carries `{ code: string }`, `broken` carries `{ code: string; cracks: number }`) and a function `createChannel` where `listen` and `notify` link the event's name to its payload."), """
type Carga<T> = T extends `«quebr|brok»${string}` ? { codigo: string; trincas?: any } : T extends string ? { codigo: string } : never;

export function criarCanal() {
  const ouvintes: Record<string, ((carga: Carga<string>) => void)[]> = {};
  return {
    ouvir<T extends string>(nome: T, tratar: (carga: Carga<T>) => void) {
    },
    avisar<T extends string>(nome: T, carga: Carga<T>) {
    },
  };
}
""", """
export type Eventos = {
  nova: { codigo: string };
  quebrada: { codigo: string; trincas: number };
};

export function criarCanal() {
  const ouvintes: { [K in keyof Eventos]: ((carga: Eventos[K]) => void)[] } = { nova: [], quebrada: [] };
  return {
    ouvir<K extends keyof Eventos>(nome: K, tratar: (carga: Eventos[K]) => void) {
      ouvintes[nome].push(tratar);
    },
    avisar<K extends keyof Eventos>(nome: K, carga: Eventos[K]) {
      for (const tratar of ouvintes[nome]) tratar(carga);
    },
  };
}
""", [("tipo", "type _a = Vale<Igual<keyof Eventos, 'nova' | 'quebrada'>>;", "Declare `Eventos` com exatamente dois campos: `nova` e `quebrada`.", "Declare `Events` with exactly two fields: `added` and `broken`."),
      ("tipo", "criarCanal().ouvir('quebrada', (c) => { type _a = Vale<Igual<typeof c, { codigo: string; trincas: number }>>; });", "Quem ouve `quebrada` precisa receber `trincas: number`: ligue `nome: K` a `Eventos[K]`.", "Whoever listens to `broken` must receive `cracks: number`: link `name: K` to `Events[K]`."),
      ("tipo", "// @ts-expect-error\ncriarCanal().avisar('nova', { codigo: 'a', trincas: 1 });\n// @ts-expect-error\ncriarCanal().avisar('quebrada', { codigo: 'a' });", "`avisar` aceitou a carga de outro evento.", "`notify` accepted another event's payload."),
      ("tipo", "// @ts-expect-error\ncriarCanal().ouvir('«perdida|lost»', () => {});", "Um evento que não existe devia ser recusado.", "An event that does not exist should be refused."),
      ("teste", "const c = criarCanal(), a = vi.fn(), b = vi.fn(); c.ouvir('quebrada', a); c.ouvir('nova', b); c.avisar('quebrada', { codigo: 'V', trincas: 2 }); expect(a).toHaveBeenCalledTimes(1); expect(a).toHaveBeenCalledWith({ codigo: 'V', trincas: 2 }); expect(b).not.toHaveBeenCalled();", "Só quem ouve aquele evento deve ser chamado, com a carga.", "Only whoever listens to that event should be called, with the payload."),
      ("teste", "const c = criarCanal(), d = criarCanal(), a = vi.fn(); c.ouvir('nova', a); c.ouvir('nova', a); c.avisar('nova', { codigo: 'V' }); d.avisar('nova', { codigo: 'V' }); expect(a).toHaveBeenCalledTimes(2);", "Vários ouvintes do mesmo evento são chamados, e cada canal tem os seus.", "Several listeners of the same event are all called, and each channel has its own.")],
               [("Escreva `Eventos` como um objeto comum: nome do evento → carga.", "Write `Events` as an ordinary object: event name → payload."), ("`ouvir<K extends keyof Eventos>(nome: K, tratar: (carga: Eventos[K]) => void)`.", "`listen<K extends keyof Events>(name: K, handle: (payload: Events[K]) => void)`."), ("Guarde com um tipo mapeado: `const ouvintes: { [K in keyof Eventos]: ((carga: Eventos[K]) => void)[] } = { nova: [], quebrada: [] };`", "Store with a mapped type: `const listeners: { [K in keyof Events]: ((payload: Events[K]) => void)[] } = { added: [], broken: [] };`")],
               ("Um mapa que qualquer pessoa lê, e o compilador liga nome e carga. É assim que `addEventListener` sabe que `'keydown'` traz um `KeyboardEvent`.", "A map anyone can read, and the compiler links name and payload. It is how `addEventListener` knows that `'keydown'` brings a `KeyboardEvent`."), pecas=["K extends keyof Eventos", "Eventos[K]", "[K in keyof Eventos]", ".push(tratar)"]),
        escolha(("Uma revisão traz `type Rotulo<T> = T extends 'azul' ? 'Azul' : T extends 'rubi' ? 'Rubi' : T extends 'ambar' ? 'Âmbar' : never` para mostrar o nome das cores na tela. O que você sugere?", "A review brings `type Tag<T> = T extends 'blue' ? 'Blue' : T extends 'ruby' ? 'Ruby' : T extends 'amber' ? 'Amber' : never` to show color names on screen. What do you suggest?"), [
            op("Um objeto `Record<Cor, string>`: resolve na tela e cobra cor nova", "A `Record<Color, string>` object: it works on screen and demands new colors", "Isso. A tela precisa de um **valor**. O objeto existe quando o programa roda, e o `Record` acusa a cor que faltar.", "Yes. The screen needs a **value**. The object exists when the program runs, and `Record` flags any missing color.", ok=True),
            op("Manter e acrescentar um caso por cor, porque tipo é mais seguro que objeto", "Keep it and add one case per color, because a type is safer than an object", "Um tipo some antes de rodar. Ele não consegue escrever nada na tela.", "A type is gone before running. It cannot write anything on screen."),
            op("Trocar por `string`, porque nome de cor não precisa de tipo nenhum", "Replace it with `string`, because color names need no type at all", "Aí ninguém avisa quando falta o nome de uma cor.", "Then nobody warns you when a color's name is missing."),
            op("Usar `infer` para o compilador deduzir o nome com a letra maiúscula", "Use `infer` so the compiler works out the capitalised name", "Existe até `Capitalize<T>`. Mas continua sendo só tipo, e “Âmbar” tem acento.", "There even is `Capitalize<T>`. But it is still only a type, and the Portuguese “Âmbar” needs an accent.")],
                [("De onde vem o texto que aparece na tela: de um tipo ou de um valor?", "Where does the text on screen come from: a type or a value?"), ("Tipos somem. Quem continua existindo quando o programa roda?", "Types vanish. What still exists when the program runs?"), ("Um objeto com uma entrada por cor, tipado como `Record<Cor, string>`.", "An object with one entry per color, typed as `Record<Color, string>`.")],
                ("O tipo mais bonito não substitui o dado mais simples.", "The prettiest type does not replace the simplest data."), quem="rosa"),
    ], ("Molde é para o que já se repetiu. Se um objeto ou uma união resolve, pare ali.", "A mold is for what has already repeated. If an object or a union does the job, stop there."), quem="lumen"),
]

DESAFIO = licao(("O molde das listas", "The list mold"), 18, [], [
    codigo(("O ateliê tem listas de peças, encomendas e artesãos, todas com `id`. Construa `Indice<T>`: recebe a lista, acha por `id` (`achar`), devolve um índice **novo** com um item alterado (`alterar(id, mudancas)`) e lista tudo (`todos()`). `alterar` não pode trocar o `id`, e um `id` desconhecido não muda nada.",
            "The workshop has lists of pieces, jobs and artisans, all with an `id`. Build `Index<T>`: it takes the list, finds by `id` (`lookup`), returns a **new** index with one item changed (`change(id, changes)`) and lists everything (`all()`). `change` cannot change the `id`, and an unknown `id` changes nothing."), """
export function criarIndice(lista: any[]) {
  return {
    achar: (id: any) => undefined,
    alterar: (id: any, mudancas: any) => criarIndice(lista),
    todos: () => lista,
  };
}

const pecas = criarIndice([{ id: 'v1', cor: 'azul' }, { id: 'v2', cor: 'rubi' }]);
console.log(pecas.achar('v2'));
""", """
export type Indice<T extends { id: string }> = {
  achar(id: string): T | undefined;
  alterar(id: string, mudancas: Partial<Omit<T, 'id'>>): Indice<T>;
  todos(): readonly T[];
};

export function criarIndice<T extends { id: string }>(lista: readonly T[]): Indice<T> {
  const mapa = new Map(lista.map((item) => [item.id, item]));
  return {
    achar: (id) => mapa.get(id),
    alterar: (id, mudancas) => criarIndice(lista.map((item) => (item.id === id ? { ...item, ...mudancas, id: item.id } : item))),
    todos: () => lista,
  };
}

const pecas = criarIndice([{ id: 'v1', cor: 'azul' }, { id: 'v2', cor: 'rubi' }]);
console.log(pecas.achar('v2'));
""", [("tipo", "const _i = criarIndice([{ id: 'a', altura: 1 }]);\ntype _a = Vale<Igual<ReturnType<typeof _i.achar>, { id: string; altura: number } | undefined>>;", "`achar` precisa devolver o tipo do item, ou `undefined`.", "`lookup` must return the item's type, or `undefined`."),
      ("tipo", "// @ts-expect-error\ncriarIndice([{ nome: '«sem id|no id»' }]);", "Uma lista sem `id` devia ser recusada: `T extends { id: string }`.", "A list without `id` should be refused: `T extends { id: string }`."),
      ("tipo", "const _i = criarIndice([{ id: 'a', altura: 1, cor: 'x' }]);\n_i.alterar('a', { altura: 2 });\n// @ts-expect-error\n_i.alterar('a', { altura: '2' });\n// @ts-expect-error\n_i.alterar('a', { id: 'b' });", "`mudancas` aceita alguns campos, com o tipo certo, e nunca o `id`: `Partial<Omit<T, 'id'>>`.", "`changes` accepts some fields, with the right type, and never the `id`: `Partial<Omit<T, 'id'>>`."),
      ("teste", "const i = criarIndice([{ id: 'a', n: 1 }, { id: 'b', n: 0 }]); expect(i.achar('b')).toEqual({ id: 'b', n: 0 }); expect(i.achar('z')).toBeUndefined();", "`achar('b')` devolve o item; `achar('z')`, `undefined`.", "`lookup('b')` returns the item; `lookup('z')`, `undefined`."),
      ("teste", "const i = criarIndice([{ id: 'a', n: 1 }, { id: 'b', n: 0 }]), j = i.alterar('a', { n: 9 }); expect(j.achar('a')).toEqual({ id: 'a', n: 9 }); expect(j.todos()).toHaveLength(2); expect(i.achar('a')).toEqual({ id: 'a', n: 1 });", "`alterar` devolve um índice novo com a mudança, e o antigo continua como era.", "`change` returns a new index with the change, and the old one stays as it was."),
      ("teste", "const i = criarIndice([{ id: 'a', n: 1 }]); const m = { id: 'x', n: 2 }; expect(i.alterar('a', m).todos()).toEqual([{ id: 'a', n: 2 }]);", "Uma variável com `id` a mais passa pelo tipo, porque campo sobrando só é erro em objeto escrito na hora. Garanta também rodando: ponha `id: item.id` por último.", "A variable carrying an extra `id` gets past the type, because spare fields are only an error in objects written on the spot. Guarantee it at run time too: put `id: item.id` last."),
      ("teste", "const i = criarIndice([{ id: 'a', n: 1 }]); expect(i.alterar('z', { n: 9 }).todos()).toEqual([{ id: 'a', n: 1 }]);", "`id` desconhecido não altera nem cria nada.", "An unknown `id` changes and creates nothing.")],
           [("O que toda lista precisa ter para entrar no índice?", "What must every list have to enter the index?"), ("`<T extends { id: string }>`; para as mudanças, `Partial<Omit<T, 'id'>>`.", "`<T extends { id: string }>`; for the changes, `Partial<Omit<T, 'id'>>`."), ("`alterar: (id, mudancas) => criarIndice(lista.map(item => item.id === id ? { ...item, ...mudancas, id: item.id } : item))`", "`change: (id, changes) => createIndex(list.map(item => item.id === id ? { ...item, ...changes, id: item.id } : item))`")],
           ("Um molde, três listas, e nenhum `any`. `Partial` ainda aceita `{ n: undefined }`, como você viu no mundo 2; em projeto, ligue `exactOptionalPropertyTypes`. Guarde a ideia de devolver um novo: é a regra de ouro do mundo 7.", "One mold, three lists, and no `any`. `Partial` still accepts `{ n: undefined }`, as you saw in world 2; in a project, turn on `exactOptionalPropertyTypes`. Keep the idea of returning a new one: it is the golden rule of world 7."), quem="lumen"),
    codigo(("Falta a tabela. `colunas` descreve cada coluna com um `campo`, um `titulo` e, se quiser, um `formatar` que recebe o valor **daquele campo**. `montarTabela(lista, colunas)` devolve linhas de texto, com os títulos na primeira. Sem `formatar`, use `String(valor)`.",
            "Now the table. `columns` describes each column with a `field`, a `title` and, optionally, a `format` that takes **that field's** value. `buildTable(list, columns)` returns rows of text, with the titles first. With no `format`, use `String(value)`."), """
type Coluna = { campo: string; titulo: string; formatar?: (valor: unknown) => string };

export function montarTabela(lista: object[], colunas: Coluna[]): string[][] {
  return [colunas.map((c) => c.titulo)];
}
""", """
type Coluna<T> = { [K in keyof T]-?: { campo: K; titulo: string; formatar?: (valor: T[K]) => string } }[keyof T];

function celula<T, K extends keyof T>(item: T, coluna: { campo: K; formatar?: (valor: T[K]) => string }): string {
  const valor = item[coluna.campo];
  return coluna.formatar ? coluna.formatar(valor) : String(valor);
}

export function montarTabela<T>(lista: readonly T[], colunas: readonly Coluna<T>[]): string[][] {
  return [colunas.map((c) => c.titulo), ...lista.map((item) => colunas.map((c) => celula(item, c)))];
}
""", [("tipo", "const _l = [{ nome: 'a', altura: 1 }];\n// @ts-expect-error\nmontarTabela(_l, [{ campo: 'altra', titulo: 'x' }]);", "Uma coluna com campo que não existe devia ser recusada.", "A column with a field that does not exist should be refused."),
      ("tipo", "const _l = [{ nome: 'a', altura: 1 }];\nmontarTabela(_l, [{ campo: 'altura', titulo: 'x', formatar: (v) => v.toFixed(1) }, { campo: 'nome', titulo: 'y', formatar: (v) => v.toUpperCase() }]);", "Em `formatar`, `v` precisa ter o tipo do campo daquela coluna: número em `altura`, texto em `nome`. Monte a união com um tipo mapeado: `{ [K in keyof T]-?: {...} }[keyof T]`.", "In `format`, `v` must have the type of that column's field: a number for `height`, text for `name`. Build the union with a mapped type: `{ [K in keyof T]-?: {...} }[keyof T]`."),
      ("tipo", "// @ts-expect-error\nmontarTabela([] as { a: string; b?: string }[], [undefined]);", "Com um campo opcional em `T`, a lista de colunas passou a aceitar `undefined`, e `c.titulo` quebraria. O `-?` no tipo mapeado tira o opcional: `[K in keyof T]-?:`.", "With an optional field in `T`, the column list started accepting `undefined`, and `c.title` would break. The `-?` in the mapped type removes the optional: `[K in keyof T]-?:`."),
      ("teste", "expect(montarTabela([{ nome: 'lua', altura: 25 }], [{ campo: 'nome', titulo: 'N' }, { campo: 'altura', titulo: 'A', formatar: v => `${v / 10} cm` }])).toEqual([['N', 'A'], ['lua', '2.5 cm']]);", "Títulos na primeira linha, e cada célula formatada quando houver `formatar`: `[['N', 'A'], ['lua', '2.5 cm']]`.", "Titles on the first row, and each cell formatted when there is a `format`: `[['N', 'A'], ['moon', '2.5 cm']]`."),
      ("teste", "expect(montarTabela([{ n: 0, s: false }], [{ campo: 's', titulo: 'S' }, { campo: 'n', titulo: 'N' }])).toEqual([['S', 'N'], ['false', '0']]);", "Valores 0 e `false` também viram texto: `'0'` e `'false'`, na ordem das colunas.", "Values 0 and `false` become text too: `'0'` and `'false'`, in column order."),
      ("teste", "expect(montarTabela([] as { n: number }[], [{ campo: 'n', titulo: 'N' }])).toEqual([['N']]);", "Lista vazia: só a linha de títulos.", "An empty list: only the title row.")],
           [("Primeiro aceite só campos de `T`: `campo: keyof T`. Depois pense em `formatar`.", "First accept only fields of `T`: `field: keyof T`. Then think about `format`."), ("Uma coluna para cada campo, em união: `{ [K in keyof T]-?: { campo: K; titulo: string; formatar?: (valor: T[K]) => string } }[keyof T]`.", "One column type per field, as a union: `{ [K in keyof T]-?: { field: K; title: string; format?: (value: T[K]) => string } }[keyof T]`."), ("Para ler a célula, uma função `celula<T, K extends keyof T>(item: T, coluna: { campo: K; formatar?: (valor: T[K]) => string })` liga o campo ao formato.", "To read a cell, a function `cell<T, K extends keyof T>(item: T, column: { field: K; format?: (value: T[K]) => string })` links the field to the format.")],
           ("Esse truque, um tipo mapeado virado união com `[keyof T]`, está por trás das bibliotecas de tabela e de formulário que você vai usar.", "That trick, a mapped type turned into a union with `[keyof T]`, is behind the table and form libraries you will use."), quem="rosa"),
    escolha(("Alguém quer juntar `montarTabela`, `criarIndice` e o canal de eventos num único `ColecaoBase<T, K, E, C>`, “para reaproveitar”. Qual é a melhor resposta?", "Someone wants to merge `buildTable`, `createIndex` and the event channel into a single `BaseCollection<T, K, E, C>`, “for reuse”. What is the best answer?"), [
        op("“Hoje quem usa um não usa os outros. Separados, cada um muda sem mexer nos demais”", "“Today whoever uses one does not use the others. Apart, each changes without touching the rest”", "Isso. Quatro parâmetros de tipo que nunca variam juntos são três moldes grudados.", "Yes. Four type parameters that never vary together are three molds stuck to each other.", ok=True),
        op("“Ótimo: quanto mais parâmetros de tipo, mais lugares o molde consegue atender”", "“Great: the more type parameters, the more places the mold can serve”", "Cada parâmetro é mais uma coisa que todo mundo precisa entender para usar qualquer parte.", "Each parameter is one more thing everybody must understand to use any part."),
        op("“Só se virar classe, porque genérico em função não pode ser reaproveitado”", "“Only as a class, because a generic function cannot be reused”", "Você reaproveitou `criarIndice` três vezes, sem classe.", "You reused `createIndex` three times, with no class."),
        op("“Sim, desde que os quatro tipos tenham `any` como valor padrão”", "“Yes, as long as the four types default to `any`”", "Aí ninguém percebe quando esquece um, e a informação some.", "Then nobody notices when they forget one, and the information vanishes.")],
            [("Os quatro parâmetros variam pela mesma razão?", "Do the four parameters vary for the same reason?"), ("Quem monta uma tabela precisa de eventos?", "Does someone building a table need events?"), ("Não. Reaproveitar também é conseguir usar só uma parte.", "No. Reuse also means being able to use just one part.")],
            ("Peças pequenas que se combinam valem mais que um molde que faz tudo.", "Small pieces that combine are worth more than one mold that does everything."), quem="lumen"),
], ("Um molde bom liga entrada e saída, exige o mínimo e não junta o que muda por motivos diferentes.", "A good mold links input and output, demands the minimum and does not join what changes for different reasons."), quem="lumen")
