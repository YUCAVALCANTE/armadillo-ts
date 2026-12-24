"""Mundo 03 · Joints: funções como contrato. Entradas e saídas, funções que recebem funções, testes que acham defeito, e o que muda com async."""
from base import P, T, banca, classificar, codigo, encaixe, escolha, glossario, ideia, licao, linha, op, ordenar

glossario({"bruto": "gross", "casa": "place", "precoFinal": "finalPrice", "cabe": "fits", "FOLGA_MINIMA": "MIN_GAP", "reta": "straight", "deLado": "sideways", "folha": "leaf", "lua": "moon", "sol": "sun", "espera": "wait", "rede": "network", "encaixe": "fit", "encaixa": "fits", "folga": "gap", "moldura": "frame", "opcoes": "options", "margem": "margin", "cortar": "cut", "corte": "slice", "arredondar": "round", "medir": "measureAll", "calcular": "calculate", "calcularEncaixe": "calculateFit",
           "aoTerminar": "onDone", "aoClicar": "onClick", "transformar": "transform", "filtrar": "keep", "criterio": "criterion", "aplicar": "apply", "dobro": "double", "numeros": "numbers", "formatar": "format", "casas": "places", "moeda": "currency",
           "imposto": "tax", "comImposto": "withTax", "carregar": "load", "carregada": "loaded", "salvar": "save", "salvas": "saved", "banco": "store", "tentar": "retry", "tentativas": "attempts", "ultimo": "last", "acao": "action", "vezes": "times", "ate": "until", "fatia": "slice", "dividir": "split", "lotes": "batches", "tamanhoLote": "batchSize",
           "largo": "wide", "justo": "snug", "apertado": "tight", "vao": "opening", "sobra": "spare", "girar": "rotate", "girada": "rotated", "alvo": "target", "resposta": "response", "feito": "done", "contador": "counter", "evento": "event", "desconto": "discount", "faixa": "bracket", "limite": "limit", "media": "average", "notas": "grades", "arquivo": "file", "arquivos": "files",
           "precoDe": "priceOf", "achada": "found", "cortada": "cut", "aviso": "notice", "curto": "short", "longo": "long", "posicao": "position", "arredondada": "rounded", "alturas": "heights", "salvarTudo": "saveAll", "lote": "batch", "registro": "log", "nomes": "names", "medida": "size", "mensagemDe": "messageOf", "falha": "failure",
           "codigoPeca": "pieceCode", "codigoCliente": "customerCode", "marca": "brand", "reservar": "reserve", "baixar": "download", "guardado": "stored"})

MUNDO = {"numero": "03", "nome": "Joints", "lugar": "m03",
         "titulo": P("Encaixe", "Joints"),
         "abertura": P("Uma função é uma junta: entra uma forma, sai outra. O tipo garante que as bordas se encontram; o teste, que a conta está certa.", "A function is a joint: one shape goes in, another comes out. The type makes sure the edges meet; the test, that the arithmetic is right."),
         "competencia": P("Escrever assinaturas que se explicam, tipar funções recebidas como parâmetro, testar bordas e lidar com promessas sem perder falhas", "Write self-explanatory signatures, type functions received as parameters, test edges and handle promises without losing failures")}

IMPOSTO = """
export function precoFinal(preco: number, quantidade: number): number {
  const bruto = preco * quantidade;
  return quantidade >= 10 ? bruto * 0.9 : bruto;
}
"""
ENCAIXE = """
export type Medida = { largura: number; altura: number };
export type Encaixe = { cabe: boolean; girada: boolean; folga: number };

const FOLGA_MINIMA = 2; // milímetros em cada eixo || millimetres on each axis

function sobra(peca: Medida, vao: Medida): number {
  return Math.min(vao.largura - peca.largura, vao.altura - peca.altura);
}

export function calcularEncaixe(peca: Medida, vao: Medida): Encaixe {
  const reta = sobra(peca, vao);
  if (reta >= FOLGA_MINIMA) return { cabe: true, girada: false, folga: reta };
  const deLado = sobra({ largura: peca.altura, altura: peca.largura }, vao);
  if (deLado >= FOLGA_MINIMA) return { cabe: true, girada: true, folga: deLado };
  return { cabe: false, girada: false, folga: Math.max(reta, deLado) };
}
"""

LICOES = [
    licao(("A assinatura conta a história", "The signature tells the story"), 10, [
        ideia(("O que entra, o que sai", "What goes in, what comes out"), [
            ("`function cortar(largura: number, margem = 2): number` já responde quase tudo: precisa de um número, aceita outro, devolve um. O valor padrão torna `margem` opcional **e** a infere como `number`.",
             "`function cut(width: number, margin = 2): number` already answers almost everything: it needs a number, accepts another, returns one. The default value makes `margin` optional **and** infers it as `number`."),
            ("O retorno poderia ser inferido, mas em função **exportada** vale escrever. Se alguém mexer no corpo e passar a devolver `undefined` num caminho, o erro aparece dentro da função, e não em vinte arquivos que a usam.",
             "The return could be inferred, but in an **exported** function it pays to write it. If someone edits the body and starts returning `undefined` on some path, the error shows up inside the function, not in the twenty files that use it.")],
            termo=(("Assinatura", "Signature"), ("Os parâmetros e o retorno de uma função: tudo o que quem chama precisa saber.", "A function's parameters and return: all the caller needs to know."))),
        ideia(("Três booleanos em fila", "Three booleans in a row"), [
            ("`montar('folha', true, false, true)`: o tipo confere, e ninguém entende. Trocar dois booleanos de lugar compila e quebra a obra.",
             "`mount('leaf', true, false, true)`: the type checks, and nobody understands it. Swapping two booleans compiles and ruins the job."),
            ("A partir do terceiro parâmetro, ou quando dois vizinhos têm o mesmo tipo, receba um **objeto de opções**: `montar('folha', { girada: true, restauro: true })`. Cada valor vai com o nome, e a ordem deixa de importar.",
             "From the third parameter on, or when two neighbours share a type, take an **options object**: `mount('leaf', { rotated: true, restoration: true })`. Each value travels with its name, and order stops mattering.")],
            quem="rosa", **T("""
type Opcoes = { margem?: number; girada?: boolean };

function cortar(largura: number, { margem = 2, girada = false }: Opcoes = {}): string {
  return `${largura - margem} mm${girada ? ' «(girada)|(rotated)»' : ''}`;
}

cortar(120);
cortar(120, { girada: true });
""")),
        ideia(("Um texto com marca", "Text with a brand"), [
            ("Apelido não protege: `type Codigo = string` aceita qualquer texto. Quando trocar dois valores custa caro (o código da peça pelo do cliente), dê a cada um uma **marca**: um campo que só existe no tipo. Um texto comum deixa de caber, e um código não entra no lugar do outro.",
             "An alias does not protect: `type Code = string` accepts any text. When swapping two values is expensive (the piece's code for the customer's), give each a **brand**: a field that exists only in the type. Plain text no longer fits, and one code cannot take the other's place."),
            ("A marca nasce num lugar só: a função que confere. É ali, depois da prova, que mora o único `as`. Rodando, continua sendo um texto comum, sem custo nenhum.",
             "The brand is born in a single place: the function that checks. That is where the only `as` lives, right after the proof. At run time it is still plain text, at no cost.")],
            quem="lumen", termo=(("Tipo de marca", "Branded type"), ("Um tipo comum mais um campo que só o compilador vê, para que dois textos iguais por fora não se misturem.", "A plain type plus a field only the compiler sees, so that two strings that look alike do not get mixed up.")), **T("""
type CodigoPeca = string & { readonly __marca: 'peca' };
type CodigoCliente = string & { readonly __marca: 'cliente' };

function codigoPeca(texto: string): CodigoPeca {
  if (!/^V-[0-9]+$/.test(texto)) throw new Error(`«código inválido|invalid code»: ${texto}`);
  return texto as CodigoPeca; // o único “as”, depois da prova || the only “as”, after the proof
}
""".replace("__marca", "«__marca|__brand»"))),
    ], [
        escolha(("Esta função compila e o pedido saiu com a chapa cortada ao contrário. Qual mudança impede esse engano de voltar?", "This function compiles and the order went out with the sheet cut the wrong way round. Which change stops this mistake from coming back?"), [
            op("Receber `{ largura, altura }` em vez de dois números soltos", "Take `{ width, height }` instead of two loose numbers", "Isso. Com nome, `cortar({ altura: 40, largura: 90 })` está certo em qualquer ordem, e o olho pega a troca na revisão.", "Yes. With names, `cut({ height: 40, width: 90 })` is right in any order, and the eye catches a swap in review.", ok=True),
            op("Anotar o retorno da função como `string` para o compilador conferir", "Annotate the function's return as `string` so the compiler checks it", "O retorno já está certo. O engano está na ordem de quem chama.", "The return is already right. The mistake is in the caller's order."),
            op("Criar `type Largura = number` e `type Altura = number` e usar nos parâmetros", "Create `type Width = number` and `type Height = number` and use them on the parameters", "Documenta, mas não protege: os dois apelidos são `number`, e a tipagem é estrutural. A troca continua compilando. Só com marca protegeria.", "It documents but does not protect: both aliases are `number`, and typing is structural. The swap still compiles. Only a brand would protect."),
            op("Ligar `strict` no projeto, que passa a conferir a ordem dos argumentos", "Turn on `strict` in the project, which starts checking argument order", "Nenhuma opção sabe que 40 devia ser a altura. Para o compilador, número é número.", "No option knows 40 should be the height. To the compiler, a number is a number.")],
                [("Para o compilador, o que diferencia o primeiro número do segundo?", "To the compiler, what tells the first number from the second?"), ("Se nada diferencia, dê nome a eles na chamada.", "If nothing does, name them at the call."), ("`cortar({ largura: 90, altura: 40 })` não deixa dúvida nem na revisão.", "`cut({ width: 90, height: 40 })` leaves no doubt, even in review.")],
                ("Dois vizinhos do mesmo tipo são um convite à troca. Objeto com nomes resolve; apelido de `number`, não.", "Two neighbours of the same type invite a swap. A named object fixes it; an alias of `number` does not."), quem="lumen", **T("""
function cortar(largura: number, altura: number): string {
  return `${largura} x ${altura}`;
}

cortar(40, 90); // o pedido era 90 de largura por 40 de altura || the order was 90 wide by 40 high
""")),
        linha(("Alguém mexeu no corpo da função. Graças ao retorno anotado, o erro aparece aqui dentro. Em qual linha?", "Someone edited the function body. Thanks to the annotated return, the error shows up in here. On which line?"), """
type Peca = { nome: string; preco: number };

export function precoDe(pecas: Peca[], nome: string): number {
  const achada = pecas.find(p => p.nome === nome);
  if (achada === undefined) {
    return null;
  }
  return achada.preco;
}
""", 6, "Type 'null' is not assignable to type 'number'.",
              [("A assinatura promete `number` em todos os caminhos.", "The signature promises `number` on every path."), ("Siga cada `return` e pergunte: isto é um número?", "Follow each `return` and ask: is this a number?"), ("`return null` na linha 6 quebra a promessa.", "`return null` on line 6 breaks the promise.")],
              ("Agora há uma decisão a tomar, e ela é sua: mudar o contrato para `number | null` (e quem chama passa a tratar) ou lançar um erro. O que não dá é devolver 0.", "Now there is a decision to make, and it is yours: change the contract to `number | null` (and callers must handle it) or throw an error. What you cannot do is return 0."),
              fbs={4: ("`find` pode devolver `undefined`, e a linha 5 trata isso. Até aqui está certo.", "`find` may return `undefined`, and line 5 handles it. So far so good."), 8: ("Aqui `achada` já não pode ser `undefined`: o `if` saiu antes.", "Here `found` can no longer be `undefined`: the `if` returned earlier.")}, erra=2322),
        encaixe(("A função `reservar` só aceita `CodigoPeca`. Quais valores ela recebe?", "The function `reserve` only takes a `PieceCode`. Which values does it accept?"), "type CodigoPeca = string & { readonly __marca: 'peca' };".replace("__marca", "«__marca|__brand»"), [
            ("codigoPeca('V-7')", True, "Passou pela função que confere, e saiu com a marca.", "It went through the function that checks, and came out branded."),
            ("'V-7'", False, "O texto está certo, mas ninguém provou. Sem a marca, não entra.", "The text is right, but nobody proved it. Without the brand, it does not get in."),
            ("cliente", False, "É um código, com a marca de **outro** dono. É esta troca que o apelido deixava passar.", "It is a code, with **another** owner's brand. This is the swap the alias let through."),
            ("guardado", True, "`const` com o resultado da função: a marca acompanha o valor.", "A `const` holding the function's result: the brand travels with the value."),
            ("codigoPeca('V-7').trim()", False, "`trim` devolve `string` comum: o texto novo não foi conferido, e a marca se perde. É o certo.", "`trim` returns a plain `string`: the new text was not checked, so the brand is lost. As it should be.")],
                [("Pergunte de onde veio cada valor: passou pela função que confere peças?", "Ask where each value came from: did it go through the function that checks pieces?"), ("Um método de texto devolve texto comum, sem marca.", "A text method returns plain text, with no brand."), ("Cabem dois: a chamada direta e `guardado`.", "Two fit: the direct call and `stored`.")],
                ("A marca não muda o valor, muda quem pode usá-lo. Reserve para o que custa caro trocar: identificadores, dinheiro, texto já limpo.", "The brand does not change the value, it changes who may use it. Save it for what is expensive to mix up: identifiers, money, sanitised text."),
                quem="lumen", **T("""
type CodigoCliente = string & { readonly __marca: 'cliente' };
declare function codigoPeca(texto: string): CodigoPeca;
declare const cliente: CodigoCliente;
const guardado = codigoPeca('V-1');
""".replace("__marca", "«__marca|__brand»"), solto=True)),
        codigo(("Refaça `formatar` com um objeto de opções. `casas` vale 2 se não vier, e `moeda` vale `'R$'`. O resultado é `R$ 12,50`: a moeda, um espaço e o valor com vírgula.",
                "Rework `format` with an options object. `places` defaults to 2 and `currency` to `'R$'`. The result is `R$ 12.50`: the currency, a space and the value."), """
export function formatar(valor: number, casas: number, moeda: string): string {
  return valor.toFixed(casas);
}

console.log(formatar(12.5, 2, 'R$'));
""", """
type Opcoes = { casas?: number; moeda?: string };

export function formatar(valor: number, { casas = 2, moeda = 'R$' }: Opcoes = {}): string {
  return `${moeda} ${valor.toFixed(casas)«.replace('.', ',')|»}`;
}

console.log(formatar(12.5));
""", [("tipo", "formatar(1); formatar(1, {}); formatar(1, { casas: 0 }); formatar(1, { moeda: 'US$' });", "As opções são opcionais, todas elas: `formatar(1)`, `formatar(1, {})` e `formatar(1, { casas: 0 })` precisam compilar.", "The options are optional, all of them: `format(1)`, `format(1, {})` and `format(1, { places: 0 })` must compile."),
      ("tipo", "// @ts-expect-error\nformatar(1, { casa: 0 });", "`{ casa: 0 }`, com erro de digitação, devia ser recusado. Escreva o tipo das opções com os dois campos.", "`{ place: 0 }`, with a typo, should be refused. Write the options type with both fields."),
      ("roda", "formatar(12.5) === 'R$ «12,50|12.50»'", "Sem opções, 12.5 vira `R$ 12,50`.", "With no options, 12.5 becomes `R$ 12.50`."),
      ("roda", "formatar(12.5, { moeda: 'US$' }) === 'US$ «12,50|12.50»'", "Trocar só a moeda mantém as duas casas.", "Changing only the currency keeps the two places."),
      ("roda", "formatar(12, { casas: 0 }) === 'R$ 12'", "Com `casas: 0`, nada depois da vírgula. O 0 foi trocado pelo padrão? `||` faz isso; o valor padrão do parâmetro, não.", "With `places: 0`, nothing after the point. Was the 0 swapped for the default? `||` does that; a parameter default does not.")],
               [("Quais valores precisam vir sempre, e quais têm um padrão razoável?", "Which values must always come, and which have a sensible default?"), ("Desestruture no parâmetro: `{ casas = 2, moeda = 'R$' }: Opcoes = {}`.", "Destructure in the parameter: `{ places = 2, currency = 'R$' }: Options = {}`."), ("O `= {}` do fim deixa chamar sem o segundo argumento. Depois: `` `${moeda} ${valor.toFixed(casas).replace('.', ',')}` ``.", "The final `= {}` allows calling with no second argument. Then: `` `${currency} ${value.toFixed(places)}` ``.")],
               ("Cada chamada agora diz o que está mudando. No trabalho, prefira `Intl.NumberFormat` para moeda: ele já conhece as regras de cada país.", "Every call now says what it is changing. At work, prefer `Intl.NumberFormat` for currency: it already knows each country's rules."),
               pecas=["type Opcoes = ", "casas?: number", "moeda?: string", "= {}"]),
    ], ("Assinatura boa se lê na chamada. Dois vizinhos do mesmo tipo pedem um objeto de opções.", "A good signature reads well at the call. Two neighbours of the same type call for an options object.")),

    licao(("Funções que recebem funções", "Functions that take functions"), 11, [
        ideia(("O tipo de uma função", "The type of a function"), [
            ("`(peca: Peca) => boolean` é um tipo como outro qualquer: descreve uma função que recebe uma peça e devolve verdadeiro ou falso. O nome `peca` ali é só documentação.",
             "`(piece: Piece) => boolean` is a type like any other: it describes a function that takes a piece and returns true or false. The name `piece` there is just documentation."),
            ("Na chamada, você não anota nada: em `pecas.filter(p => p.altura > 30)`, o compilador já sabe que `p` é uma `Peca`, porque o contrato de `filter` diz. Isso é **tipagem pelo contexto**.",
             "At the call, you annotate nothing: in `pieces.filter(p => p.height > 30)`, the compiler already knows `p` is a `Piece`, because the contract of `filter` says so. This is **contextual typing**.")],
            termo=(("Callback", "Callback"), ("Uma função que você entrega para outra chamar, na hora em que ela quiser.", "A function you hand to another one, to be called whenever it wants."))),
        ideia(("Menos parâmetros cabem", "Fewer parameters fit"), [
            ("`['a', 'b'].forEach(x => ...)` funciona, embora `forEach` entregue três argumentos: ignorar argumento é seguro. O contrário não: uma função que **exige** dois não serve onde só chega um.",
             "`['a', 'b'].forEach(x => ...)` works even though `forEach` hands over three arguments: ignoring an argument is safe. The reverse is not: a function that **requires** two does not work where only one arrives."),
            ("Essa folga tem uma pegadinha clássica: em `['10', '10', '10'].map(parseInt)`, o `map` passa o índice como segundo argumento, e `parseInt` o usa como base numérica. Compila, e o resultado é `[10, NaN, 2]`.",
             "This slack hides a classic trap: in `['10', '10', '10'].map(parseInt)`, `map` passes the index as the second argument, and `parseInt` uses it as the numeric base. It compiles, and the result is `[10, NaN, 2]`.")],
            quem="lumen", **T("""
type Aviso = (nome: string, altura: number) => void;

const curto: Aviso = nome => console.log(nome);        // ignora o segundo || ignores the second
const longo: Aviso = (nome, altura, cor) => {};        // erro: pede três || error: asks for three
""", erra=[2322, 7006])),
        ideia(("Uma função, várias assinaturas", "One function, several signatures"), [
            ("Algumas funções declaram mais de um jeito de chamar: são as **sobrecargas**. O compilador tenta uma por uma, de cima para baixo. Se nenhuma serve, o erro é `No overload matches this call`, seguido do motivo de cada tentativa: ache a assinatura que você queria usar e leia só o motivo dela.",
             "Some functions declare more than one way to be called: these are **overloads**. The compiler tries them one by one, top to bottom. If none fits, the error is `No overload matches this call`, followed by the reason for each attempt: find the signature you meant to use and read only its reason."),
            ("Você vai ler isso mais do que escrever. Quando o retorno não muda, uma união no parâmetro basta.",
             "You will read these more than write them. When the return does not change, a union in the parameter is enough.")],
            quem="lumen", termo=(("Sobrecarga", "Overload"), ("Mais de uma assinatura para a mesma função, tentadas de cima para baixo.", "More than one signature for the same function, tried top to bottom.")), **T("""
function lerMedidas(entrada: string): number;
function lerMedidas(entrada: string[]): number[];
function lerMedidas(entrada: string | string[]): number | number[] {
  return Array.isArray(entrada) ? entrada.map(Number) : Number(entrada);
}

lerMedidas('30');         // number
lerMedidas(['30', '45']); // number[]
lerMedidas(30);           // erro: nenhuma das duas serve || error: neither one fits
""".replace("lerMedidas", "«lerMedidas|readMeasures»").replace("entrada", "«entrada|input»"), erra=[2769])),
    ], [
        encaixe(("O depósito aceita um critério de busca. Quais funções cabem?", "The storeroom takes a search criterion. Which functions fit?"), """
type Peca = { nome: string; altura: number };
type Criterio = (peca: Peca, posicao: number) => boolean;""", [
            ("p => p.altura > 30", True, "Recebe a peça, ignora a posição e devolve booleano.", "Takes the piece, ignores the position and returns a boolean."),
            ("() => true", True, "Ignorar todos os argumentos também é seguro.", "Ignoring every argument is safe too."),
            ("p => p.nome", False, "Devolve texto. Num `if` funcionaria, mas o contrato pede `boolean`.", "It returns text. In an `if` it would work, but the contract asks for `boolean`."),
            ("(p, i) => i % 2 === 0", True, "Usa os dois argumentos que o contrato entrega.", "Uses both arguments the contract provides."),
            ("(p, i, lista) => lista.length > i", False, "Exige três argumentos, e só chegam dois: `lista` seria `undefined`.", "It requires three arguments and only two arrive: `list` would be `undefined`."),
            ("async p => p.altura > 30", False, "`async` devolve `Promise<boolean>`, e uma promessa é sempre verdadeira num `if`. Esse erro o tipo salva.", "`async` returns `Promise<boolean>`, and a promise is always truthy in an `if`. The type saves you from this one.")],
                [("Olhe duas coisas: quantos argumentos a função exige e o que ela devolve.", "Look at two things: how many arguments the function requires and what it returns."), ("Pedir menos do que chega pode. Pedir mais, não.", "Asking for less than arrives is fine. Asking for more is not."), ("Cabem três: a que olha a altura, `() => true` e a que usa a posição.", "Three fit: the one checking height, `() => true` and the one using the position.")],
                ("O caso `async` é o mais traiçoeiro em JavaScript puro: `if (criterio(p))` com uma promessa deixa passar tudo.", "The `async` case is the nastiest in plain JavaScript: `if (criterion(p))` with a promise lets everything through.")),
        codigo(("Escreva `aplicar`: recebe uma lista de alturas e uma função `transformar`, e devolve a lista nova. `transformar` recebe **só o número**, para que funções com parâmetro extra não levem o índice por engano, como o `parseInt`.",
                "Write `apply`: it takes a list of heights and a `transform` function, and returns the new list. `transform` gets **only the number**, so that functions with an extra parameter do not receive the index by mistake, as `parseInt` did."), """
export function aplicar(alturas: readonly number[], transformar: unknown) {
  return alturas;
}

const arredondar = (valor: number, casas = 0) => Number(valor.toFixed(casas));
console.log(aplicar([10.126, 10.126, 10.126], arredondar));
""", """
export function aplicar(alturas: readonly number[], transformar: (altura: number) => number): number[] {
  return alturas.map(a => transformar(a));
}

const arredondar = (valor: number, casas = 0) => Number(valor.toFixed(casas));
console.log(aplicar([10.126, 10.126, 10.126], arredondar));
""", [("tipo", "type _p = Parameters<typeof aplicar>[1]; type _a = Vale<Igual<Parameters<_p>['length'], 1>>; type _b = Vale<Igual<ReturnType<_p>, number>>;", "`transformar` recebe um número só e devolve um número.", "`transform` takes a single number and returns a number."),
      ("tipo", "type _a = Vale<Igual<ReturnType<typeof aplicar>, number[]>>;", "O retorno de `aplicar` é `number[]`.", "The return of `apply` is `number[]`."),
      ("roda", "aplicar([1, 2, 3], x => x * 2).join() === '2,4,6'", "Cada altura deve passar pela função.", "Every height must go through the function."),
      ("roda", "aplicar([10.126, 10.126, 10.126], arredondar).join() === '10,10,10'", "O índice vazou: `alturas.map(transformar)` entrega três argumentos, e `arredondar` usou o segundo como casas. Chame `transformar(a)` você mesmo.", "The index leaked: `heights.map(transform)` hands over three arguments, and `round` used the second as places. Call `transform(a)` yourself.")],
               [("O que `map` entrega para a função, além do item?", "What does `map` hand to the function besides the item?"), ("O tipo do parâmetro é `(altura: number) => number`.", "The parameter's type is `(height: number) => number`."), ("`return alturas.map(a => transformar(a));` entrega um argumento só.", "`return heights.map(a => transform(a));` hands over a single argument.")],
               ("O compilador aceitaria `alturas.map(transformar)`: parâmetro opcional cabe. Quem pegou o defeito foi rodar.", "The compiler would accept `heights.map(transform)`: an optional parameter fits. Running it is what caught the defect."),
               pecas=["(altura: number) => number", ".map(", "=>"]),
        escolha(("`salvarTodas(pecas, aoTerminar)` tem o contrato `aoTerminar: () => void`. Rosa passa uma função que devolve um número, e o compilador aceita. Por quê?", "`saveAll(pieces, onDone)` has the contract `onDone: () => void`. Rosa passes a function that returns a number, and the compiler accepts it. Why?"), [
            op("`void` num callback quer dizer “o retorno será ignorado”", "`void` in a callback means “the return will be ignored”", "Certo. Por isso `lista.forEach(x => outra.push(x))` compila, mesmo com `push` devolvendo um número.", "Right. That is why `list.forEach(x => other.push(x))` compiles, even though `push` returns a number.", ok=True),
            op("`void` e `undefined` são sinônimos, e todo número vira `undefined`", "`void` and `undefined` are synonyms, and every number becomes `undefined`", "Nada é convertido, e os dois não são iguais: um callback `() => undefined` recusaria o número.", "Nothing is converted, and the two are not the same: a `() => undefined` callback would refuse the number."),
            op("O compilador não confere o retorno de funções passadas como argumento", "The compiler does not check the return of functions passed as arguments", "Confere sim: em `Criterio`, devolver texto era erro.", "It does: in `Criterion`, returning text was an error."),
            op("Um número cabe em qualquer tipo quando a função vem de outra pessoa", "A number fits any type when the function comes from someone else", "Não existe essa regra. O que manda é o contrato do parâmetro.", "There is no such rule. What rules is the parameter's contract.")],
                [("O que `salvarTodas` faz com o que o callback devolve?", "What does `saveAll` do with what the callback returns?"), ("Se ninguém usa o retorno, que mal ele faz?", "If nobody uses the return, what harm does it do?"), ("`void` como retorno de callback é uma promessa de quem **chama**: não vou olhar.", "`void` as a callback's return is a promise by the **caller**: I will not look.")],
                ("Cuidado com o lado ruim: um callback `() => void` também aceita uma função `async`, e ninguém espera a promessa dela.", "Watch the bad side: a `() => void` callback also accepts an `async` function, and nobody awaits its promise."), quem="rosa"),
    ], ("Ignorar argumento é seguro; exigir a mais, não. `() => void` diz que o retorno será ignorado, e aceita até uma promessa.", "Ignoring an argument is safe; requiring extra is not. `() => void` says the return will be ignored, and accepts even a promise."), quem="rosa"),

    licao(("O teste que acha defeito", "The test that finds defects"), 13, [
        ideia(("O que o tipo não vê", "What the type does not see"), [
            ("`preco * 0.9` e `preco * 0.09` têm o mesmo tipo. Conta errada, limite trocado e regra esquecida passam pelo compilador. Quem pega é o **teste**: um exemplo com a resposta que você já sabe.",
             "`price * 0.9` and `price * 0.09` have the same type. Wrong arithmetic, a swapped limit and a forgotten rule all get past the compiler. What catches them is a **test**: an example whose answer you already know."),
            ("Aqui você usa o vocabulário do **Vitest**, o mesmo do Jest: `test` dá nome ao caso, `expect(recebido).toBe(esperado)` confere. Para objetos e listas, `toEqual` compara o conteúdo; `toBe` compara identidade.",
             "Here you use the vocabulary of **Vitest**, the same as Jest's: `test` names the case, `expect(received).toBe(expected)` checks it. For objects and lists, `toEqual` compares contents; `toBe` compares identity.")],
            termo=(("Teste de unidade", "Unit test"), ("Um exemplo executável: com esta entrada, esta função tem de dar esta saída.", "An executable example: with this input, this function must give this output.")), **T("""
import { expect, test } from 'vitest';

const comImposto = (preco: number) => preco * 1.1;

test('«soma 10% de imposto|adds 10% tax»', () => {
  expect(comImposto(200)).toBeCloseTo(220); // 200 * 1.1 dá 220.00000000000003 || 200 * 1.1 gives 220.00000000000003
});
""")),
        ideia(("Teste nas bordas", "Test at the edges"), [
            ("Defeito mora na **virada da regra**. Se o desconto vale “a partir de 10”, testar 5 e 50 não prova nada sobre `>=` ou `>`. Os casos que valem são 9 e 10.",
             "Defects live at the **turn of the rule**. If the discount applies “from 10”, testing 5 and 50 proves nothing about `>=` versus `>`. The cases that matter are 9 and 10."),
            ("Como saber se os testes prestam? **Quebre o código de propósito** e veja se algum reclama. Cada versão quebrada é um **mutante**; mutante que sobrevive mostra um caso que ninguém confere. É o que a oficina faz com os seus testes agora.",
             "How do you know the tests are any good? **Break the code on purpose** and see whether any complains. Each broken version is a **mutant**; a surviving mutant shows a case nobody checks. That is what the workshop does with your tests now.")],
            quem="lumen", termo=(("Mutante", "Mutant"), ("Uma cópia do código com um defeito plantado, para medir se os testes percebem.", "A copy of the code with a planted defect, to measure whether the tests notice."))),
    ], [
        escolha(("A regra: “pedido de 10 peças ou mais tem 10% de desconto”. Você só pode escrever **dois** testes. Quais acham mais defeitos?", "The rule: “orders of 10 pieces or more get 10% off”. You may write only **two** tests. Which find the most defects?"), [
            op("9 peças sem desconto e 10 peças com desconto", "9 pieces with no discount and 10 pieces with it", "Isso. Os dois lados da virada: pegam `>` no lugar de `>=`, limite 9 ou 11 e desconto que nunca acontece.", "Yes. Both sides of the turn: they catch `>` instead of `>=`, a limit of 9 or 11, and a discount that never happens.", ok=True),
            op("1 peça sem desconto e 100 peças com desconto", "1 piece with no discount and 100 pieces with it", "Passariam com o limite em 2, em 50 ou em 99. Longe da borda, quase tudo passa.", "They would pass with the limit at 2, at 50 or at 99. Far from the edge, nearly anything passes."),
            op("10 peças com desconto e 10 peças de outro preço com desconto", "10 pieces with a discount and 10 pieces at another price with it", "Conferem a conta duas vezes e nunca o caso sem desconto.", "They check the arithmetic twice and never the no-discount case."),
            op("0 peças dando total 0 e 5 peças dando o preço cheio", "0 pieces giving a total of 0 and 5 pieces giving full price", "O desconto inteiro poderia ser apagado do código, e os dois passariam.", "The whole discount could be deleted from the code, and both would pass.")],
                [("Onde a regra muda de resposta?", "Where does the rule change its answer?"), ("Imagine alguém trocar `>=` por `>`. Qual teste reclama?", "Imagine someone swaps `>=` for `>`. Which test complains?"), ("Só o caso com exatamente 10 vê essa troca.", "Only the case with exactly 10 sees that swap.")],
                ("Um teste vale pelo defeito que ele acharia. Escolha os dois lados de cada virada.", "A test is worth the defect it would find. Pick both sides of every turn."), quem="lumen"),
        codigo(("Agora escreva os testes de `precoFinal`. A regra: preço vezes quantidade, e pedidos de **10 peças ou mais** têm 10% de desconto. A função está certa e você não mexe nela. A oficina vai plantar **quatro** defeitos, um de cada vez, e os seus testes precisam reprovar todos. Escreva pelo menos dois testes.",
                "Now write the tests for `finalPrice`. The rule: price times quantity, and orders of **10 pieces or more** get 10% off. The function is right and you do not touch it. The workshop will plant **four** defects, one at a time, and your tests must fail every one. Write at least two tests."), {"/preco.ts": IMPOSTO, "/preco.test.ts": """
import { expect, test } from 'vitest';
import { precoFinal } from './preco';

test('«5 peças pagam o preço cheio|5 pieces pay full price»', () => {
  expect(precoFinal(100, 5)).toBe(500);
});
"""}, {"/preco.test.ts": """
import { expect, test } from 'vitest';
import { precoFinal } from './preco';

test('«9 peças pagam o preço cheio|9 pieces pay full price»', () => {
  expect(precoFinal(100, 9)).toBe(900);
});

test('«10 peças têm 10% de desconto|10 pieces get 10% off»', () => {
  expect(precoFinal(100, 10)).toBe(900);
});
"""}, [], [("Em que quantidade a regra muda? Teste os dois lados dela.", "At what quantity does the rule change? Test both sides of it."), ("O preço também entra na conta: um teste com preço 1 e quantidade 1 esconde muita coisa.", "The price is in the arithmetic too: a test with price 1 and quantity 1 hides a lot."), ("`expect(precoFinal(100, 9)).toBe(900)` e `expect(precoFinal(100, 10)).toBe(900)`: iguais por coincidência, e os dois são necessários.", "`expect(finalPrice(100, 9)).toBe(900)` and `expect(finalPrice(100, 10)).toBe(900)`: equal by coincidence, and both are needed.")],
               ("Os quatro defeitos caíram. Repare que cobrir 100% das linhas não bastava: 5 e 50 passam por todas as linhas e deixam `>` vivo.", "All four defects fell. Note that covering 100% of the lines was not enough: 5 and 50 run every line and leave `>` alive."),
               editaveis=["/preco.test.ts"], principal="/preco.test.ts", testes=["/preco.test.ts"], minTestes=2, quem="lumen", mutantes=[
                   ("/preco.ts", IMPOSTO.replace(">= 10", "> 10"), "Troquei `>=` por `>`: com exatamente 10 peças o desconto some, e nenhum teste viu.", "I swapped `>=` for `>`: with exactly 10 pieces the discount vanishes, and no test saw it."),
                   ("/preco.ts", IMPOSTO.replace(">= 10", ">= 9"), "Baixei o limite para 9: quem compra 9 passou a ganhar desconto. Teste o último caso sem desconto.", "I lowered the limit to 9: buyers of 9 now get a discount. Test the last case with no discount."),
                   ("/preco.ts", IMPOSTO.replace("0.9", "0.09"), "O desconto virou 91%: `0.09` no lugar de `0.9`. Falta conferir o valor com desconto.", "The discount became 91%: `0.09` instead of `0.9`. The discounted value goes unchecked."),
                   ("/preco.ts", IMPOSTO.replace("bruto * 0.9 : bruto", "bruto * 0.9 : preco"), "Sem desconto, a função passou a devolver o preço de uma peça só. Use uma quantidade maior que 1.", "With no discount, the function now returns the price of a single piece. Use a quantity above 1.")]),
        ordenar(("Apareceu um defeito em produção: peça de altura 0 some do relatório. Em que ordem você trabalha?", "A defect showed up in production: pieces with height 0 vanish from the report. In which order do you work?"), [
            ("Repetir o defeito com o menor exemplo possível", "Reproduce the defect with the smallest possible example", "Sem repetir, você não sabe se consertou.", "If you cannot reproduce it, you cannot know you fixed it."),
            ("Escrever um teste com esse exemplo e ver ele **falhar**", "Write a test with that example and watch it **fail**", "Teste que nasce passando pode estar conferindo outra coisa.", "A test that is born passing may be checking something else."),
            ("Consertar o código: `if (altura)` vira `if (altura !== undefined)`", "Fix the code: `if (height)` becomes `if (height !== undefined)`", "O conserto vem depois da prova do defeito.", "The fix comes after the proof of the defect."),
            ("Rodar **todos** os testes, não só o novo", "Run **all** the tests, not just the new one", "O conserto pode ter quebrado um vizinho.", "The fix may have broken a neighbour."),
            ("Abrir o pull request com o teste junto", "Open the pull request with the test included", "O teste fica para sempre: esse defeito não volta em silêncio.", "The test stays forever: this defect will not return in silence.")],
                [("Como você vai saber que consertou?", "How will you know you fixed it?"), ("O teste precisa falhar antes para valer depois.", "The test must fail first to be worth something later."), ("Repetir, teste vermelho, conserto, todos verdes, pull request.", "Reproduce, red test, fix, all green, pull request.")],
                ("Vermelho antes do verde: ver o teste falhar é a prova de que ele olha para o defeito certo.", "Red before green: seeing the test fail proves it is looking at the right defect."), embaralho=[2, 4, 1, 3, 0]),
    ], ("Teste os dois lados de cada virada. Teste bom é o que falha quando o código quebra.", "Test both sides of every turn. A good test is one that fails when the code breaks."), quem="lumen"),

    licao(("A resposta que chega depois", "The answer that arrives later"), 12, [
        ideia(("Promise<T>", "Promise<T>"), [
            ("Função `async` sempre devolve uma promessa: `async function carregar(): Promise<Peca>`. O `await` abre a promessa e entrega a `Peca`. Esquecer o `await` deixa você com a caixa fechada na mão, e o tipo mostra: `Promise<Peca>` não tem `.nome`.",
             "An `async` function always returns a promise: `async function load(): Promise<Piece>`. `await` opens the promise and hands you the `Piece`. Forget the `await` and you are left holding the closed box, and the type shows it: `Promise<Piece>` has no `.name`."),
            ("A promessa também pode **falhar**, e disso o tipo não fala: não existe `Promise<Peca, Erro>`. Em `catch (e)`, o `e` é `unknown`, porque em JavaScript qualquer coisa pode ser lançada.",
             "The promise may also **fail**, and the type says nothing about it: there is no `Promise<Piece, Error>`. In `catch (e)`, `e` is `unknown`, because in JavaScript anything can be thrown.")],
            termo=(("Promessa", "Promise"), ("Um valor que ainda vai chegar, ou falhar. `await` espera e entrega o de dentro.", "A value that has yet to arrive, or fail. `await` waits and hands over what is inside."))),
        ideia(("Promessa solta", "Floating promise"), [
            ("Chamar uma função `async` sem `await` nem `.catch` cria uma **promessa solta**: se ela falhar, ninguém fica sabendo. O `tsc` não reclama; quem pega é o ESLint, com `no-floating-promises`, que usa os tipos.",
             "Calling an `async` function with neither `await` nor `.catch` creates a **floating promise**: if it fails, nobody finds out. `tsc` does not complain; ESLint does, with `no-floating-promises`, which uses the types."),
            ("O caso mais comum é `forEach` com `async`, e esse quem acusa é outra regra, `no-misused-promises`: ligue as duas. O `forEach` não espera nada: o programa segue antes de salvar. Para um por um, `for...of` com `await`; para todos juntos, `await Promise.all(lista.map(...))`.",
             "The most common case is `forEach` with `async`, and that one is caught by another rule, `no-misused-promises`: turn both on. `forEach` waits for nothing: the program moves on before saving. One at a time, `for...of` with `await`; all together, `await Promise.all(list.map(...))`.")],
            quem="rosa", **T("""
declare function salvar(nome: string): Promise<void>;
const nomes = ['folha', 'lua'];

nomes.forEach(async n => { await salvar(n); }); // compila e não espera || compiles and does not wait

for (const n of nomes) await salvar(n);         // uma de cada vez || one at a time
await Promise.all(nomes.map(n => salvar(n)));   // todas juntas || all together
""")),
        ideia(("Quando falha", "When it fails"), [
            ("O `try/catch` pega a falha de tudo o que você **esperou** com `await` lá dentro. O `e` chega como `unknown`: prove com `e instanceof Error` antes de ler `e.message`, porque alguém pode ter lançado um texto. Isso vale para o bloco `catch`. No método `.catch(e => ...)` o `e` é `any`: escreva `.catch((e: unknown) => ...)`.",
             "A `try/catch` catches the failure of whatever you **awaited** inside it. The `e` arrives as `unknown`: prove it with `e instanceof Error` before reading `e.message`, because someone may have thrown a string. That holds for the `catch` block. In the `.catch(e => ...)` method, `e` is `any`: write `.catch((e: unknown) => ...)`."),
            ("Só pegue a falha se tiver o que fazer com ela: tentar de novo, avisar, ou dar contexto. Para dar contexto sem perder a origem, passe a falha antiga em `cause`: o registro mostra as duas, a de fora e a de dentro.",
             "Only catch a failure if you have something to do with it: retry, tell someone, or add context. To add context without losing the origin, pass the old failure as `cause`: the log shows both, the outer one and the inner one.")],
            quem="lumen", **T("""
declare function baixar(codigo: string): Promise<string>;

async function carregar(codigo: string): Promise<string> {
  try {
    return await baixar(codigo); // sem o await, o catch não vê a falha || without await, the catch misses the failure
  } catch (e) {
    throw new Error(`«não carregou|could not load» ${codigo}`, { cause: e });
  }
}
""")),
    ], [
        linha(("Falta um `await`. Em qual linha o compilador percebe?", "An `await` is missing. On which line does the compiler notice?"), """
type Peca = { nome: string; altura: number };

declare function carregar(codigo: string): Promise<Peca>;

export async function etiqueta(codigo: string): Promise<string> {
  const peca = carregar(codigo);
  console.log('ok');
  return `${peca.nome}: ${codigo}`;
}
""", 8, "Property 'nome' does not exist on type 'Promise<Peca>'.",
              [("A causa está numa linha e o aviso em outra. O compilador só reclama quando alguém **usa** a promessa como se fosse a peça.", "The cause is on one line and the warning on another. The compiler only complains when someone **uses** the promise as if it were the piece."), ("Guardar uma promessa numa constante é permitido.", "Storing a promise in a constant is allowed."), ("Na linha 8, `peca` ainda é `Promise<Peca>`, que não tem `nome`.", "On line 8, `piece` is still a `Promise<Piece>`, which has no `name`.")],
              ("O conserto é na linha 6: `await carregar(codigo)`. Se a função só pusesse a peça inteira num texto, sem ler campo nenhum, não haveria erro nenhum, e sairia `[object Promise]`.", "The fix is on line 6: `await load(code)`. If the function only put the whole piece into a string, reading no field, there would be no error at all, and out would come `[object Promise]`."),
              fbs={6: ("É aqui que falta o `await`, mas guardar uma promessa é válido: às vezes é o que se quer. O aviso aparece onde ela é usada como peça.", "This is where the `await` is missing, but storing a promise is valid: sometimes it is what you want. The warning shows up where it is used as a piece.")}, erra=2339),
        classificar(("Dez peças para salvar no servidor, que recusa mais de três pedidos ao mesmo tempo. O que cada código faz?", "Ten pieces to save on a server that refuses more than three requests at once. What does each code do?"),
                    [("solta", "Não espera salvar", "Does not wait"), ("fila", "Uma de cada vez", "One at a time"), ("junto", "Dez ao mesmo tempo", "Ten at once")], [
            ("`pecas.forEach(async p => { await salvar(p); })`", "`pieces.forEach(async p => { await save(p); })`", "solta", "Os dez pedidos saem, e o programa segue sem esperar. Se um falhar, o erro se perde.", "All ten requests go out, and the program moves on without waiting. If one fails, the error is lost."),
            ("`for (const p of pecas) await salvar(p);`", "`for (const p of pieces) await save(p);`", "fila", "Seguro para o servidor e lento: o tempo é a soma dos dez.", "Safe for the server and slow: the time is the sum of all ten."),
            ("`await Promise.all(pecas.map(p => salvar(p)));`", "`await Promise.all(pieces.map(p => save(p)));`", "junto", "Rápido, e este servidor recusa sete. `Promise.all` falha no primeiro erro, mas os outros pedidos continuam. Se quiser esperar todos e saber quais falharam, use `Promise.allSettled`.", "Fast, and this server refuses seven. `Promise.all` fails at the first error, but the other requests keep going. To wait for them all and learn which ones failed, use `Promise.allSettled`."),
            ("`pecas.map(p => salvar(p));`", "`pieces.map(p => save(p));`", "solta", "Cria dez promessas e joga a lista fora: ninguém espera.", "Creates ten promises and throws the list away: nobody waits.")],
                    [("Para cada linha: alguém espera a promessa? Quantas estão em voo ao mesmo tempo?", "For each line: does anyone await the promise? How many are in flight at once?"), ("`forEach` ignora o que a função devolve, inclusive promessas.", "`forEach` ignores what the function returns, promises included."), ("Só `for...of` com `await` faz uma por vez. As sem `await` por fora são soltas.", "Only `for...of` with `await` goes one at a time. Those with no `await` outside are floating.")],
                    ("Nenhuma das quatro atende ao limite de três com velocidade. Para isso se trabalha em **lotes**, que é o próximo exercício.", "None of the four meets the limit of three with speed. For that you work in **batches**, which is the next exercise."), quem="lumen"),
        codigo(("Salve em **lotes**: `salvarTudo` salva `tamanhoLote` peças ao mesmo tempo, espera o lote acabar e só então começa o próximo. Devolva quantas foram salvas. Se uma falhar, a falha precisa **chegar a quem chamou**. O lote é um inteiro a partir de 1; qualquer outro valor, inclusive `NaN`, lança um `RangeError`.",
                "Save in **batches**: `saveAll` saves `batchSize` pieces at the same time, waits for the batch to finish and only then starts the next one. Return how many were saved. If one fails, the failure must **reach the caller**. The batch size is a whole number from 1 up; anything else, `NaN` included, throws a `RangeError`."), """
type Salvar = (nome: string) => Promise<void>;

export async function salvarTudo(nomes: readonly string[], salvar: Salvar, tamanhoLote: number): Promise<number> {
  nomes.forEach(async n => {
    await salvar(n);
  });
  return nomes.length;
}

const registro: string[] = [];
salvarTudo(['folha', 'lua', 'sol'], async n => { registro.push(n); }, 2)
  .then(total => console.log(total, registro));
""", """
type Salvar = (nome: string) => Promise<void>;

export async function salvarTudo(nomes: readonly string[], salvar: Salvar, tamanhoLote: number): Promise<number> {
  if (!Number.isInteger(tamanhoLote) || tamanhoLote < 1) throw new RangeError('«tamanhoLote precisa ser um inteiro, 1 ou mais|batchSize must be a whole number, 1 or more»');
  for (let i = 0; i < nomes.length; i += tamanhoLote) {
    const lote = nomes.slice(i, i + tamanhoLote);
    await Promise.all(lote.map(n => salvar(n)));
  }
  return nomes.length;
}

const registro: string[] = [];
salvarTudo(['folha', 'lua', 'sol'], async n => { registro.push(n); }, 2)
  .then(total => console.log(total, registro));
""", [("teste", "const _f: string[] = []; await salvarTudo(['a', 'b', 'c'], async n => { await _espera(5); _f.push(n); }, 2); expect(_f).toHaveLength(3);", "A função terminou antes de salvar: há promessa solta. `forEach` não espera.", "The function finished before saving: there is a floating promise. `forEach` does not wait."),
      ("teste", "let _v = 0, _m = 0; await salvarTudo(['a', 'b', 'c', 'd', 'e'], async () => { _m = Math.max(_m, ++_v); await _espera(5); _v--; }, 2); expect(_m).toBeLessThanOrEqual(2);", "Mais de dois pedidos saíram ao mesmo tempo com lote de 2. Espere um lote terminar antes do próximo.", "More than two requests went out at once with a batch of 2. Wait for one batch to finish before the next."),
      ("teste", "let _v = 0, _m = 0; await salvarTudo(['a', 'b', 'c', 'd'], async () => { _m = Math.max(_m, ++_v); await _espera(5); _v--; }, 2); expect(_m).toBe(2);", "As peças estão indo uma por uma. Dentro do lote elas devem sair juntas, com `Promise.all`.", "The pieces are going one by one. Within a batch they should go out together, with `Promise.all`."),
      ("teste", "await expect(salvarTudo(['a', 'b'], async n => { if (n === 'b') throw new Error('x'); }, 1)).rejects.toThrow('x');", "Uma falha ao salvar sumiu. Ela precisa rejeitar a promessa de `salvarTudo`: não engula com `catch` vazio.", "A failure while saving vanished. It must reject the promise from `saveAll`: do not swallow it with an empty `catch`."),
      ("teste", "const _s = vi.fn(async () => { if (_s.mock.calls.length > 5) throw new Error('«laço sem fim|endless loop»'); }); await expect(salvarTudo(['a'], _s, 0)).rejects.toThrow(RangeError);", "Com lote 0 o laço não anda nunca, e a página trava. Recuse antes de começar: `throw new RangeError(...)`.", "With a batch of 0 the loop never moves, and the page freezes. Refuse before starting: `throw new RangeError(...)`."),
      ("roda", "(await salvarTudo([], async () => {}, 3)) === 0", "Lista vazia devolve 0.", "An empty list returns 0."),
      ("teste", "await expect(salvarTudo(['a'], async () => {}, NaN)).rejects.toThrow(RangeError);", "Com `NaN`, `tamanhoLote < 1` é falso, o laço para sem salvar e a função diz que salvou. Use `Number.isInteger`.", "With `NaN`, `batchSize < 1` is false, the loop stops without saving and the function claims it saved. Use `Number.isInteger`.")],
               [("Desenhe a linha do tempo com 5 peças e lote de 2. Quando começa a terceira?", "Draw the timeline with 5 pieces and a batch of 2. When does the third one start?"), ("Um laço que anda de `tamanhoLote` em `tamanhoLote`, e `slice` para pegar o pedaço.", "A loop that steps by `batchSize`, and `slice` to take each chunk."), ("`for (let i = 0; i < nomes.length; i += tamanhoLote) await Promise.all(nomes.slice(i, i + tamanhoLote).map(n => salvar(n)));`", "`for (let i = 0; i < names.length; i += batchSize) await Promise.all(names.slice(i, i + batchSize).map(n => save(n)));`")],
               ("Rápido sem derrubar o servidor, e nenhuma falha some. Os tipos eram iguais do começo ao fim: aqui, só rodar mostrava a diferença.", "Fast without knocking the server over, and no failure vanishes. The types were identical from start to finish: here, only running showed the difference."),
               pecas=["await Promise.all(", ".slice(i, i + tamanhoLote)", ".map(n => salvar(n))"]),
        codigo(("O registro do ateliê mostra `[object Object]` quando algo falha. Escreva `mensagemDe(e: unknown)`: de um `Error`, a mensagem; de um texto, o próprio texto; do resto, `falha desconhecida`. E faça `carregar` tentar `baixar` e, se falhar, lançar um `Error` novo com a mensagem `V-1: ` mais a da falha, guardando a original em `cause`.",
                "The workshop's log shows `[object Object]` when something fails. Write `messageOf(e: unknown)`: from an `Error`, its message; from a string, the string itself; from anything else, `unknown failure`. And make `load` try `download` and, if it fails, throw a new `Error` whose message is `V-1: ` plus the failure's, keeping the original in `cause`."), """
type Baixar = (codigo: string) => Promise<string>;

export function mensagemDe(e: unknown): string {
  return String(e);
}

export async function carregar(codigo: string, baixar: Baixar): Promise<string> {
  return baixar(codigo);
}

carregar('V-1', async () => { throw new Error('«sem rede|offline»'); })
  .catch((e: unknown) => console.log(mensagemDe(e)));
""", """
type Baixar = (codigo: string) => Promise<string>;

export function mensagemDe(e: unknown): string {
  if (e instanceof Error) return e.message;
  if (typeof e === 'string') return e;
  return '«falha desconhecida|unknown failure»';
}

export async function carregar(codigo: string, baixar: Baixar): Promise<string> {
  try {
    return await baixar(codigo);
  } catch (e) {
    throw new Error(`${codigo}: ${mensagemDe(e)}`, { cause: e });
  }
}

carregar('V-1', async () => { throw new Error('«sem rede|offline»'); })
  .catch((e: unknown) => console.log(mensagemDe(e)));
""", [("tipo", "type _a = Vale<Igual<typeof mensagemDe, (e: unknown) => string>>;", "Mantenha `(e: unknown) => string`: num `catch`, é isso que chega.", "Keep `(e: unknown) => string`: that is what a `catch` hands you."),
      ("roda", "mensagemDe(new Error('x')) === 'x' && mensagemDe(new TypeError('y')) === 'y'", "De um `Error`, ou de um filho dele como `TypeError`, saia só a mensagem. `String(e)` põe `Error: ` na frente.", "From an `Error`, or a child of it such as `TypeError`, return only the message. `String(e)` puts `Error: ` in front."),
      ("roda", "mensagemDe('z') === 'z'", "Se lançaram um texto, ele é a mensagem.", "If a string was thrown, it is the message."),
      ("roda", "[undefined, null, 7, { erro: 1 }].every(x => mensagemDe(x) === '«falha desconhecida|unknown failure»')", "`undefined`, `null`, número e objeto solto viram `falha desconhecida`.", "`undefined`, `null`, a number and a loose object become `unknown failure`."),
      ("teste", "expect(await carregar('V-1', async c => c + '!')).toBe('V-1!');", "Quando dá certo, devolva o que `baixar` trouxe.", "When it works, return what `download` brought."),
      ("teste", "await expect(carregar('V-9', async () => { throw new Error('rede'); })).rejects.toThrow('V-9: rede');", "A falha nova deve dizer qual peça e por quê: `V-9: rede`. O `catch` só enxerga o que você esperou: é `return await`, não só `return`.", "The new failure must say which piece and why: `V-9: network`. The `catch` only sees what you awaited: it is `return await`, not just `return`."),
      ("teste", "const _o = new Error('x'); const _e = await carregar('a', async () => { throw _o; }).then(() => null, e => e); expect(_e?.cause).toBe(_o);", "A falha original se perdeu. Passe-a adiante: `new Error(texto, { cause: e })`.", "The original failure was lost. Pass it on: `new Error(text, { cause: e })`.")],
               [("Três formas de falha, três caminhos. Qual teste prova que algo é um `Error`?", "Three kinds of failure, three paths. Which test proves something is an `Error`?"), ("`e instanceof Error` e `typeof e === 'string'`. Em `carregar`, um `try` com `return await`.", "`e instanceof Error` and `typeof e === 'string'`. In `load`, a `try` with `return await`."), ("`` catch (e) { throw new Error(`${codigo}: ${mensagemDe(e)}`, { cause: e }); } ``", "`` catch (e) { throw new Error(`${code}: ${messageOf(e)}`, { cause: e }); } ``")],
               ("O registro agora diz qual peça, por quê, e guarda a falha de origem. O `mensagemDe` você vai reencontrar em todo projeto, com outro nome.", "The log now says which piece, why, and keeps the original failure. You will meet `messageOf` again in every project, under another name."),
               pecas=["e instanceof Error", "typeof e === 'string'", "try {", "return await", "{ cause: e }"], quem="lumen"),
    ], ("Toda promessa precisa de alguém que espere. O tipo conta o valor que chega, nunca a falha.", "Every promise needs someone to await it. The type tells the value that arrives, never the failure."), quem="rosa"),
]

_bom = ENCAIXE
DESAFIO = licao(("A peça entra no vão?", "Does the piece fit the opening?"), 20, [], [
    codigo(("Encomenda da obra: `calcularEncaixe(peca, vao)`. A peça cabe quando sobram **pelo menos 2 mm em cada eixo**. Se não couber de pé, tente **girada** (largura no lugar da altura). Devolva `{ cabe, girada, folga }`, em que `folga` é a **menor** sobra dos dois eixos; se não couber de jeito nenhum, `girada` é `false` e a folga é a da melhor posição.",
            "An order from the site: `calculateFit(piece, opening)`. The piece fits when at least **2 mm are left on each axis**. If it does not fit upright, try it **rotated** (width in place of height). Return `{ fits, rotated, gap }`, where `gap` is the **smaller** of the two leftovers; if it does not fit at all, `rotated` is `false` and the gap is that of the better position."), """
export type Medida = { largura: number; altura: number };
export type Encaixe = { cabe: boolean; girada: boolean; folga: number };

export function calcularEncaixe(peca: Medida, vao: Medida): Encaixe {
  // comece pela peça de pé || start with the piece upright
  return { cabe: false, girada: false, folga: 0 };
}

console.log(calcularEncaixe({ largura: 40, altura: 90 }, { largura: 45, altura: 95 }));
console.log(calcularEncaixe({ largura: 90, altura: 40 }, { largura: 45, altura: 95 }));
""", ENCAIXE + """
console.log(calcularEncaixe({ largura: 40, altura: 90 }, { largura: 45, altura: 95 }));
console.log(calcularEncaixe({ largura: 90, altura: 40 }, { largura: 45, altura: 95 }));
""", [("tipo", "type _a = Vale<Igual<typeof calcularEncaixe, (peca: Medida, vao: Medida) => Encaixe>>;", "A assinatura precisa continuar a mesma: outras partes da obra já a usam.", "The signature must stay the same: other parts of the job already use it."),
      ("teste", "expect(calcularEncaixe({ largura: 40, altura: 90 }, { largura: 45, altura: 95 })).toEqual({ cabe: true, girada: false, folga: 5 });", "40 × 90 num vão de 45 × 95 cabe de pé, com folga 5.", "40 × 90 in a 45 × 95 opening fits upright, with a gap of 5."),
      ("teste", "expect(calcularEncaixe({ largura: 40, altura: 90 }, { largura: 42, altura: 99 })).toEqual({ cabe: true, girada: false, folga: 2 });", "Sobram 2 de um lado e 9 do outro: a folga é a **menor**, 2, e com exatamente 2 a peça cabe.", "2 are left on one side and 9 on the other: the gap is the **smaller**, 2, and with exactly 2 the piece fits."),
      ("teste", "expect(calcularEncaixe({ largura: 90, altura: 40 }, { largura: 45, altura: 95 })).toEqual({ cabe: true, girada: true, folga: 5 });", "90 × 40 não cabe de pé em 45 × 95, mas girada cabe.", "90 × 40 does not fit upright in 45 × 95, but rotated it does."),
      ("teste", "expect(calcularEncaixe({ largura: 40, altura: 40 }, { largura: 41, altura: 80 }).cabe).toBe(false);", "Sobra 1 mm na largura: menos que 2, não cabe.", "1 mm is left on the width: less than 2, it does not fit."),
      ("teste", "expect(calcularEncaixe({ largura: 80, altura: 40 }, { largura: 45, altura: 80 })).toEqual({ cabe: false, girada: false, folga: 0 });", "De pé faltam 35. Girada sobra 0, que ainda é menos de 2: não cabe, e a folga é a da melhor posição, 0.", "Upright 35 are missing. Rotated, 0 is left, still less than 2: it does not fit, and the gap is that of the better position, 0."),
      ("teste", "expect(calcularEncaixe({ largura: 60, altura: 100 }, { largura: 50, altura: 95 })).toEqual({ cabe: false, girada: false, folga: -10 });", "Quando não cabe, a folga é a da melhor posição (a menos negativa): de pé faltam 10, girada faltam 50.", "When it does not fit, the gap is that of the better position (the least negative): upright 10 are missing, rotated 50 are.")],
           [("Uma pergunta se repete duas vezes, com a peça de pé e girada. Qual?", "One question is asked twice, upright and rotated. Which?"), ("Faça uma função que devolve a menor sobra: `Math.min(vao.largura - peca.largura, vao.altura - peca.altura)`.", "Make a function that returns the smaller leftover: `Math.min(opening.width - piece.width, opening.height - piece.height)`."), ("Chame com a peça e com `{ largura: peca.altura, altura: peca.largura }`. No fim, `folga: Math.max(reta, deLado)`.", "Call it with the piece and with `{ width: piece.height, height: piece.width }`. In the end, `gap: Math.max(straight, sideways)`.")],
           ("Uma função pequena, usada duas vezes, resolveu a peça de pé e a girada sem repetir a conta. Reparou que `peca` e `vao` são vizinhos do mesmo tipo? Trocar os dois compila. Aqui a assinatura já era usada pela obra e ficou; numa função nova, prefira `calcularEncaixe({ peca, vao })`.", "One small function, used twice, solved both upright and rotated without repeating the arithmetic. Did you notice that `piece` and `opening` are neighbours of the same type? Swapping them compiles. Here the job already used this signature, so it stayed; in a new function, prefer `calculateFit({ piece, opening })`.")),
    codigo(("Agora os testes que vão junto com a função. São **cinco** defeitos plantados. Escreva pelo menos três testes, e dê a cada um um nome que diga a regra, não a conta.",
            "Now the tests that ship with the function. There are **five** planted defects. Write at least three tests, and give each one a name that states the rule, not the arithmetic."), {"/encaixe.ts": ENCAIXE, "/encaixe.test.ts": """
import { expect, test } from 'vitest';
import { calcularEncaixe } from './encaixe';

test('«cabe de pé com folga sobrando|fits upright with room to spare»', () => {
  expect(calcularEncaixe({ largura: 40, altura: 90 }, { largura: 60, altura: 120 }).cabe).toBe(true);
});
"""}, {"/encaixe.test.ts": """
import { expect, test } from 'vitest';
import { calcularEncaixe } from './encaixe';

test('«com exatamente 2 mm de folga, cabe|with exactly 2 mm of gap, it fits»', () => {
  expect(calcularEncaixe({ largura: 40, altura: 90 }, { largura: 42, altura: 99 })).toEqual({ cabe: true, girada: false, folga: 2 });
});

test('«com 1 mm num dos eixos, não cabe|with 1 mm on one axis, it does not fit»', () => {
  expect(calcularEncaixe({ largura: 40, altura: 40 }, { largura: 41, altura: 80 }).cabe).toBe(false);
});

test('«gira quando só cabe deitada|rotates when it only fits sideways»', () => {
  expect(calcularEncaixe({ largura: 90, altura: 40 }, { largura: 45, altura: 95 })).toEqual({ cabe: true, girada: true, folga: 5 });
});
"""}, [], [("Quais são as viradas desta regra? A folga mínima é uma. E a posição?", "What are the turns in this rule? The minimum gap is one. What about the position?"), ("Prefira conferir o objeto inteiro com `toEqual`: `cabe`, `girada` e `folga` de uma vez.", "Prefer checking the whole object with `toEqual`: `fits`, `rotated` and `gap` at once."), ("Um caso com folga exata de 2 e sobras diferentes nos eixos (2 e 9), um com 1, e um que só cabe girado.", "One case with a gap of exactly 2 and different leftovers (2 and 9), one with 1, and one that only fits rotated.")],
           ("Cinco defeitos, nenhum vivo. Repare no quanto três casos bem escolhidos seguram.", "Five defects, none alive. Notice how much three well-chosen cases hold up."),
           editaveis=["/encaixe.test.ts"], principal="/encaixe.test.ts", testes=["/encaixe.test.ts"], minTestes=3, quem="lumen", mutantes=[
               ("/encaixe.ts", _bom.replace("reta >= FOLGA", "reta > FOLGA"), "Com folga de exatamente 2 mm a peça de pé passou a ser recusada, e ninguém viu.", "With a gap of exactly 2 mm the upright piece is now refused, and nobody saw."),
               ("/encaixe.ts", _bom.replace("FOLGA_MINIMA = 2", "FOLGA_MINIMA = 1"), "Baixei a folga mínima para 1 mm. Falta um caso que **não** cabe por pouco.", "I lowered the minimum gap to 1 mm. A case that **narrowly** does not fit is missing."),
               ("/encaixe.ts", _bom.replace("Math.min(", "Math.max("), "Passei a usar a maior sobra: uma peça larga demais passa se sobrar altura. Use sobras diferentes nos dois eixos.", "I started using the larger leftover: a piece too wide passes if there is spare height. Use different leftovers on the two axes."),
               ("/encaixe.ts", _bom.replace("girada: true", "girada: false"), "A peça girada passou a dizer que está de pé. Confira o campo `girada`.", "The rotated piece now claims to be upright. Check the `rotated` field."),
               ("/encaixe.ts", _bom.replace("{ largura: peca.altura, altura: peca.largura }", "peca"), "Tirei o giro: a peça nunca mais é tentada de lado.", "I removed the rotation: the piece is never tried sideways.")]),
    escolha(("Um colega quer trocar o retorno por `folga` só, porque “dá para saber se cabe: é só ver se é maior ou igual a 2”. O que você responde na revisão?", "A colleague wants to return just the `gap`, because “you can tell whether it fits: just check if it is at least 2”. What do you answer in review?"), [
        op("A regra dos 2 mm sairia da função e se repetiria em cada tela", "The 2 mm rule would leave the function and repeat in every screen", "Isso. O retorno carrega a decisão junto com a medida. No dia em que o mínimo for 3, muda um lugar.", "Yes. The return carries the decision along with the measure. The day the minimum becomes 3, one place changes.", ok=True),
        op("Um número é mais lento de comparar do que ler um campo booleano pronto", "A number is slower to compare than reading a ready-made boolean field", "A diferença não é mensurável. O problema é de desenho, não de velocidade.", "The difference is not measurable. The problem is design, not speed."),
        op("Funções exportadas em TypeScript precisam devolver um objeto com nome", "Exported functions in TypeScript must return a named object", "Não precisam. Muita função boa devolve só um número.", "They do not. Many good functions return just a number."),
        op("Pode trocar, desde que o comentário da função avise do limite de 2 mm", "Go ahead, as long as the function's comment mentions the 2 mm limit", "Comentário não impede ninguém de escrever `> 2` em vez de `>= 2` na quinta tela.", "A comment stops nobody from writing `> 2` instead of `>= 2` in the fifth screen.")],
            [("Quem passaria a saber a regra dos 2 mm?", "Who would then have to know the 2 mm rule?"), ("O que acontece quando a regra mudar?", "What happens when the rule changes?"), ("Uma decisão repetida em dez lugares vira dez decisões.", "A decision repeated in ten places becomes ten decisions.")],
            ("O retorno também é desenho: devolva a decisão, não só os ingredientes.", "The return is design too: hand back the decision, not just the ingredients."), quem="rosa"),
], ("O tipo une as bordas; o teste confere a conta. Teste as viradas e quebre o código de propósito.", "The type joins the edges; the test checks the arithmetic. Test the turns and break the code on purpose."), quem="lumen")
