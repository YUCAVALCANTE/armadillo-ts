"""Mundo 04 · Choices: uniões, ausência, casos discriminados e provas escritas à mão. Cada caso com a sua peça, e nenhum esquecido."""
from base import P, T, banca, classificar, codigo, encaixe, escolha, glossario, ideia, licao, linha, op, ordenar

glossario({"lua": "moon", "sol": "sun", "bruto": "raw", "rotulo": "caption", "lerMedida": "readMeasure", "texto": "text", "contato": "contact", "telefone": "phone", "apelido": "nickname", "recado": "message", "saudacao": "greeting", "andar": "floor", "endereco": "address", "rua": "street",
           "encomenda": "job", "situacao": "stage", "aberta": "open", "emObra": "inProgress", "entregue": "delivered", "cancelada": "cancelled", "motivo": "reason", "dias": "days", "descricao": "description", "nunca": "never", "faltou": "missing",
           "disponivel": "available", "quebrada": "broken", "desconhecida": "unknownPiece", "trincas": "cracks", "local": "place", "vistaEm": "seenAt", "aviso": "notice", "avisos": "notices", "tipo": "kind", "ehPeca": "isPiece", "garantir": "ensure", "falha": "failure", "sucesso": "success", "certo": "ok",
           "lerPreco": "readPrice", "resultado": "result", "forma": "shape", "circulo": "circle", "retangulo": "rectangle", "triangulo": "triangle", "raio": "radius", "area": "area", "base": "base", "porta": "door", "senha": "password", "prateleira": "shelf", "consertar": "repair", "etapa": "step", "entregueEm": "deliveredAt", "previsao": "forecast", "artesao": "artisan", "entrega": "delivery", "andarDe": "floorOf", "lote": "batch", "ligar": "call", "partes": "parts", "numero": "number"})

MUNDO = {"numero": "04", "nome": "Choices", "lugar": "m04",
         "titulo": P("Escolhas", "Choices"),
         "abertura": P("Uma peça pode estar inteira, quebrada ou perdida. O compilador acompanha cada caminho e cobra o que você esqueceu.", "A piece can be whole, broken or lost. The compiler follows every path and calls in what you forgot."),
         "competencia": P("Modelar alternativas com uniões discriminadas, tratar a ausência sem engolir o zero e provar ao compilador o que um valor é", "Model alternatives with discriminated unions, handle absence without swallowing zero and prove to the compiler what a value is")}

ENCOMENDA = """
type Encomenda =
  | { situacao: 'aberta'; previsao: number }
  | { situacao: 'emObra'; artesao: string }
  | { situacao: 'entregue'; entregueEm: string };
"""

LICOES = [
    licao(("Ou isto, ou aquilo", "Either this or that"), 10, [
        ideia(("União e estreitamento", "Union and narrowing"), [
            ("`number | string` diz que o valor é **um dos dois**. Enquanto você não souber qual, só pode usar o que os dois têm em comum. Depois de um `if (typeof x === 'string')`, o compilador **estreita**: dentro do bloco é texto; no `else`, ou depois dele **se o bloco terminar com `return`**, é número.",
             "`number | string` says the value is **one of the two**. Until you know which, you may only use what both have in common. After an `if (typeof x === 'string')`, the compiler **narrows**: inside the block it is text; in the `else`, or after it **if the block ends with `return`**, it is a number."),
            ("Ele segue o fluxo do programa: `return`, `else`, `&&` e comparações contam. Não precisa de `as`: precisa de um teste de verdade.",
             "It follows the program's flow: `return`, `else`, `&&` and comparisons all count. You do not need `as`: you need a real test.")],
            termo=(("Estreitamento", "Narrowing"), ("O compilador reduz uma união ao tipo que sobrou depois de um teste.", "The compiler reduces a union to the type left after a test."))),
        ideia(("O teste que engole o zero", "The test that swallows zero"), [
            ("`if (altura)` parece testar se a altura existe. Testa outra coisa: se ela é **verdadeira**. Os valores `0`, `''`, `NaN`, `null` e `undefined` caem todos no mesmo saco.",
             "`if (height)` looks like it tests whether the height exists. It tests something else: whether it is **truthy**. The values `0`, `''`, `NaN`, `null` and `undefined` all fall into the same bag."),
            ("Rebaixo de 0 mm, estoque 0 e desconto 0 são valores legítimos. Pergunte o que você quer saber: `if (altura !== undefined)`.",
             "A 0 mm recess, a stock of 0 and a discount of 0 are legitimate values. Ask what you actually want to know: `if (height !== undefined)`.")],
            quem="lumen", **T("""
function rotulo(altura: number | undefined): string {
  if (altura) return `${altura} mm`;  // 0 não entra aqui || 0 does not get in here
  return '«sem medida|no measure»';               // e cai aqui || and lands here
}
""")),
    ], [
        linha(("O valor pode ser texto ou número. Qual linha o compilador recusa?", "The value may be text or a number. Which line does the compiler refuse?"), """
export function lerMedida(valor: string | number): number {
  const texto = valor.toString();
  if (valor === '') return 0;
  if (typeof valor === 'number') {
    return valor / 10;
  }
  return valor / 10;
}
""", 7, "The left-hand side of an arithmetic operation must be of type 'any', 'number', 'bigint' or an enum type.",
              [("Anote, linha a linha, o que `valor` ainda pode ser.", "Note, line by line, what `value` can still be."), ("Quem passa do `if` da linha 4 não era número.", "Whatever gets past the `if` on line 4 was not a number."), ("Na linha 7 só sobra `string`, e dividir texto por 10 não faz sentido.", "On line 7 only `string` is left, and dividing text by 10 makes no sense.")],
              ("O mesmo código, `valor / 10`, é certo na linha 5 e errado na 7. O tipo depende do lugar, não só da variável.", "The same code, `value / 10`, is right on line 5 and wrong on 7. The type depends on the place, not only on the variable."),
              fbs={2: ("`toString` existe em texto e em número: o que os dois têm em comum pode ser usado sem teste.", "`toString` exists on both text and numbers: what both share can be used with no test."), 5: ("Aqui dentro o teste já provou que é número.", "In here the test already proved it is a number."), 3: ("Comparar com `''` é permitido: `valor` pode ser texto.", "Comparing with `''` is allowed: `value` may be text.")}, erra=2362),
        codigo(("O leitor de medidas recebe número (milímetros) ou texto como `'12 cm'` e `'120.5 mm'`: um número sem sinal, com ponto no decimal, **um** espaço e `cm` ou `mm`, e mais nada. Devolva sempre **milímetros**. Texto que não segue o formato vira `undefined`, e `0` é uma medida válida.",
                "The measure reader takes a number (millimetres) or text such as `'12 cm'` and `'120.5 mm'`: an unsigned number with a decimal point, **one** space and `cm` or `mm`, and nothing else. Always return **millimetres**. Text that does not follow the format becomes `undefined`, and `0` is a valid measure."), """
export function lerMedida(valor: number | string): number {
  return valor;
}

console.log(lerMedida(35), lerMedida('12 cm'), lerMedida('120 mm'), lerMedida('0 mm'), lerMedida('«palmo|span»'));
""", r"""
export function lerMedida(valor: number | string): number | undefined {
  if (typeof valor === 'number') return valor;
  const partes = valor.match(/^(\d+(?:\.\d+)?) (cm|mm)$/);
  if (!partes) return undefined;
  const numero = Number(partes[1]);
  return partes[2] === 'cm' ? numero * 10 : numero;
}

console.log(lerMedida(35), lerMedida('12 cm'), lerMedida('120 mm'), lerMedida('0 mm'), lerMedida('«palmo|span»'));
""", [("tipo", "type _a = Vale<Igual<ReturnType<typeof lerMedida>, number | undefined>>;", "O retorno precisa contar que a leitura pode falhar: `number | undefined`.", "The return must say that reading may fail: `number | undefined`."),
      ("roda", "lerMedida(35) === 35 && lerMedida(0) === 0", "Número já está em milímetros: devolva como veio, inclusive o 0.", "A number is already in millimetres: return it as it came, 0 included."),
      ("roda", "lerMedida('12 cm') === 120", "12 cm são 120 mm.", "12 cm is 120 mm."),
      ("roda", "lerMedida('120 mm') === 120", "`'120 mm'` já está em milímetros.", "`'120 mm'` is already in millimetres."),
      ("roda", "lerMedida('0 mm') === 0", "`'0 mm'` é uma medida: devolva 0, não `undefined`. Teste a leitura, não se o número é verdadeiro.", "`'0 mm'` is a measure: return 0, not `undefined`. Test the reading, not whether the number is truthy."),
      ("roda", "['«palmo|span»', '12', '', 'cm', 'x cm', ' cm'].every(x => lerMedida(x) === undefined)", "Texto sem número, sem unidade ou vazio devolve `undefined`. Lembre que `Number('')` é 0.", "Text with no number, no unit or empty returns `undefined`. Remember that `Number('')` is 0."),
      ("roda", "['12 cm x', '12x cm', '-3 cm', '12  cm', '12 cm '].every(x => lerMedida(x) === undefined)", "Algo sobrando também quebra o formato: `'12 cm x'`, `'12x cm'` e `'-3 cm'` devolvem `undefined`. Numa expressão regular, `^` prende o começo e `$` prende o fim. `parseFloat` deixaria passar.", "Anything extra breaks the format too: `'12 cm x'`, `'12x cm'` and `'-3 cm'` return `undefined`. In a regular expression, `^` pins the start and `$` pins the end. `parseFloat` would let them through."),
      ("roda", "lerMedida('2.5 cm') === 25", "`'2.5 cm'` são 25 mm: aceite o ponto decimal.", "`'2.5 cm'` is 25 mm: accept the decimal point.")],
               [("Quantos formatos diferentes chegam? Um `if` para cada.", "How many different formats arrive? One `if` for each."), ("Uma expressão regular confere o formato inteiro e separa as partes: `(\\d+)` guarda o número, `(cm|mm)` guarda a unidade.", "A regular expression checks the whole format and separates the parts: `(\\d+)` keeps the number, `(cm|mm)` keeps the unit."), (r"`const p = valor.match(/^(\d+(?:\.\d+)?) (cm|mm)$/); if (!p) return undefined;` e depois `p[2] === 'cm' ? Number(p[1]) * 10 : Number(p[1])`.", r"`const p = value.match(/^(\d+(?:\.\d+)?) (cm|mm)$/); if (!p) return undefined;` and then `p[2] === 'cm' ? Number(p[1]) * 10 : Number(p[1])`.")],
               ("O tipo de retorno conta a história inteira, e o zero sobreviveu.", "The return type tells the whole story, and zero survived."), pecas=["typeof valor === 'number'", "| undefined", ".match(", "Number("]),
        escolha(("O relatório mostra “sem estoque informado” para peças com estoque **0**. O código é `peca.estoque ? peca.estoque : 'sem estoque informado'`. O tipo é `estoque?: number`. Por que o compilador não avisou?", "The report shows “no stock given” for pieces with a stock of **0**. The code is `piece.stock ? piece.stock : 'no stock given'`. The type is `stock?: number`. Why did the compiler not warn?"), [
            op("Os tipos batem dos dois lados; a confusão é entre falso e ausente", "The types match on both sides; the mix-up is between falsy and missing", "Isso. `0` é `number`, e nos dois ramos o tipo está certo. Só um teste com estoque 0 mostra o defeito.", "Yes. `0` is a `number`, and both branches have the right type. Only a test with stock 0 shows the defect.", ok=True),
            op("Um campo opcional desliga a conferência dentro do operador ternário", "An optional field turns off checking inside the ternary operator", "Nada é desligado: o estreitamento funciona dentro do ternário.", "Nothing is turned off: narrowing works inside the ternary."),
            op("O modo `strict` só confere ausência quando o campo é `null`", "The `strict` mode only checks absence when the field is `null`", "`strictNullChecks` cobre os dois, `null` e `undefined`.", "`strictNullChecks` covers both, `null` and `undefined`."),
            op("O TypeScript trata 0 e `undefined` como o mesmo tipo em condições", "TypeScript treats 0 and `undefined` as the same type in conditions", "São tipos diferentes. Quem junta os dois é a regra de verdade do JavaScript.", "They are different types. What lumps them together is JavaScript's truthiness rule.")],
                [("Substitua `estoque` por 0 e siga a conta.", "Replace `stock` with 0 and follow the logic."), ("O compilador confere tipos. O 0 tem o tipo certo?", "The compiler checks types. Does 0 have the right type?"), ("Tem. O conserto é `peca.estoque ?? 'sem estoque informado'`.", "It does. The fix is `piece.stock ?? 'no stock given'`.")],
                ("Falso não é ausente. Pergunte por `undefined`, ou use `??`.", "Falsy is not missing. Ask about `undefined`, or use `??`."), quem="rosa"),
    ], ("Teste de verdade estreita o tipo. E `if (x)` engole 0 e texto vazio: pergunte pelo que falta.", "A real test narrows the type. And `if (x)` swallows 0 and empty text: ask about what is missing.")),

    licao(("Quando não há nada", "When there is nothing"), 10, [
        ideia(("Dois jeitos de faltar", "Two ways of missing"), [
            ("`undefined` aparece sozinho: campo que não existe, busca que não achou, função sem retorno. `null` alguém **escreveu**: “sabemos que não tem”. Algumas funções do próprio JavaScript devolvem `null` quando não acham, como `match` e `document.querySelector`: o tipo diz qual. Com `strict`, nenhum dos dois cabe em `string` sem aviso.",
             "`undefined` shows up on its own: a field that is not there, a search that found nothing, a function with no return. `null` was **written** by someone: “we know there is none”. Some of JavaScript's own functions return `null` when they find nothing, such as `match` and `document.querySelector`: the type tells you which. With `strict`, neither fits into `string` unnoticed."),
            ("Esse aviso é o motivo de muita gente adotar TypeScript. “Cannot read properties of undefined” é o erro mais comum de JavaScript em produção, e é ele que o `strictNullChecks` tira do caminho.",
             "That warning is why many people adopt TypeScript. “Cannot read properties of undefined” is the most common JavaScript error in production, and it is the one `strictNullChecks` clears away.")]),
        ideia(("?. e ??", "?. and ??"), [
            ("`cliente.endereco?.rua` para no `?.` e devolve `undefined` se `endereco` faltar. `valor ?? padrao` usa o padrão **só** para `null` e `undefined`. Já `||` troca também o 0, o texto vazio e o `false`.",
             "`customer.address?.street` stops at `?.` and returns `undefined` if `address` is missing. `value ?? fallback` uses the fallback **only** for `null` and `undefined`. `||`, on the other hand, also replaces 0, empty text and `false`."),
            ("Use `?.` onde a falta é **esperada**. Espalhar `?.` por garantia esconde o defeito: em vez de quebrar perto da causa, a tela fica em branco longe dela.",
             "Use `?.` where absence is **expected**. Sprinkling `?.` just in case hides the defect: instead of breaking near the cause, the screen goes blank far from it.")],
            quem="rosa", **T("""
type Cliente = { nome: string; apelido?: string; endereco?: { rua: string; andar?: number } };

const andarDe = (c: Cliente) => c.endereco?.andar ?? '«térreo|ground»'; // andar 0 continua 0 || floor 0 stays 0
""")),
    ], [
        classificar(("Um cliente tem `apelido: ''` e `andar: 0`. O que cada expressão devolve?", "A customer has `nickname: ''` and `floor: 0`. What does each expression return?"),
                    [("valor", "O valor do cliente", "The customer's value"), ("padrao", "O padrão", "The fallback")], [
            ("`andar || 1`", "`floor || 1`", "padrao", "0 é falso, e `||` troca. O elevador vai para o andar errado.", "0 is falsy, and `||` replaces it. The lift goes to the wrong floor."),
            ("`andar ?? 1`", "`floor ?? 1`", "valor", "`??` só troca `null` e `undefined`: fica 0.", "`??` only replaces `null` and `undefined`: it stays 0."),
            ("`apelido ?? 'visitante'`", "`nickname ?? 'guest'`", "valor", "O texto vazio **é** um valor para `??`. Se para você vazio é ausência, teste isso às claras.", "Empty text **is** a value to `??`. If empty means missing to you, test for it openly."),
            ("`apelido || 'visitante'`", "`nickname || 'guest'`", "padrao", "Aqui `||` faz o que se quer: apelido vazio vira visitante.", "Here `||` does what you want: an empty nickname becomes guest."),
            ("`andar === undefined ? 1 : andar`", "`floor === undefined ? 1 : floor`", "valor", "Pergunta exatamente pela falta.", "It asks exactly about absence.")],
                    [("Para cada operador: 0 e `''` contam como falta?", "For each operator: do 0 and `''` count as missing?"), ("`||` olha se é falso; `??` olha se é `null` ou `undefined`.", "`||` checks for falsy; `??` checks for `null` or `undefined`."), ("Só as duas com `||` devolvem o padrão.", "Only the two with `||` return the fallback.")],
                    ("Nenhum dos dois é errado: `||` serve quando vazio **é** ausência. O erro é usar sem ter decidido.", "Neither is wrong: `||` fits when empty **is** absence. The mistake is using it without having decided.")),
        linha(("Uma linha destas o compilador recusa. Qual?", "The compiler refuses one of these lines. Which?"), """
type Cliente = { nome: string; contato?: { telefone: string | null } };

export function ligar(cliente: Cliente): string {
  const telefone = cliente.contato?.telefone;
  if (telefone === undefined) return '«sem contato|no contact»';
  return telefone.trim();
}
""", 6, "'telefone' is possibly 'null'.",
              [("Quantos valores diferentes `telefone` pode ter na linha 4?", "How many different values can `phone` have on line 4?"), ("Três: texto, `null` e `undefined`. Quais o `if` eliminou?", "Three: text, `null` and `undefined`. Which did the `if` remove?"), ("Sobrou `null` na linha 6. `telefone == null` cobre os dois de uma vez.", "`null` is left on line 6. `phone == null` covers both at once.")],
              ("É o único lugar em que muita gente aceita `==`: `x == null` é verdadeiro para `null` e para `undefined`, e o compilador entende.", "This is the one place where many people accept `==`: `x == null` is true for `null` and for `undefined`, and the compiler understands it."),
              fbs={4: ("O `?.` já cuida da falta de `contato`.", "The `?.` already covers a missing `contact`."), 5: ("Este teste está certo, só não cobre tudo.", "This test is right, it just does not cover everything.")}, erra=18047),
        codigo(("Escreva `saudacao(cliente)`. Use o apelido; se ele faltar **ou estiver vazio**, use o nome. Se houver endereço com andar, acrescente ` (andar 3)`, e o andar **0** também aparece.",
                "Write `greeting(customer)`. Use the nickname; if it is missing **or empty**, use the name. If there is an address with a floor, add ` (floor 3)`, and floor **0** shows up too."), """
type Cliente = {
  nome: string;
  apelido?: string | null;
  endereco?: { rua: string; andar?: number };
};

export function saudacao(cliente: Cliente): string {
  return `«Olá|Hello», ${cliente.apelido} («andar|floor» ${cliente.endereco.andar})`;
}

console.log(saudacao({ nome: 'Rosa', apelido: null, endereco: { rua: 'A', andar: 0 } }));
console.log(saudacao({ nome: 'Lúmen', apelido: '' }));
""", """
type Cliente = {
  nome: string;
  apelido?: string | null;
  endereco?: { rua: string; andar?: number };
};

export function saudacao(cliente: Cliente): string {
  const nome = cliente.apelido || cliente.nome;
  const andar = cliente.endereco?.andar;
  return `«Olá|Hello», ${nome}${andar === undefined ? '' : ` («andar|floor» ${andar})`}`;
}

console.log(saudacao({ nome: 'Rosa', apelido: null, endereco: { rua: 'A', andar: 0 } }));
console.log(saudacao({ nome: 'Lúmen', apelido: '' }));
""", [("roda", "saudacao({ nome: 'Ana', apelido: 'Nina' }) === '«Olá|Hello», Nina'", "Com apelido e sem endereço: `Olá, Nina`, sem parênteses.", "With a nickname and no address: `Hello, Nina`, no parentheses."),
      ("roda", "saudacao({ nome: 'Ana' }) === '«Olá|Hello», Ana' && saudacao({ nome: 'Ana', apelido: null }) === '«Olá|Hello», Ana'", "Sem apelido, use o nome.", "With no nickname, use the name."),
      ("roda", "saudacao({ nome: 'Ana', apelido: '' }) === '«Olá|Hello», Ana'", "Apelido vazio também conta como falta aqui: `??` deixaria `Olá, `.", "An empty nickname also counts as missing here: `??` would leave `Hello, `."),
      ("roda", "saudacao({ nome: 'Ana', endereco: { rua: 'x', andar: 3 } }) === '«Olá, Ana (andar 3)|Hello, Ana (floor 3)»'", "Com andar 3: `Olá, Ana (andar 3)`.", "With floor 3: `Hello, Ana (floor 3)`."),
      ("roda", "saudacao({ nome: 'Ana', endereco: { rua: 'x', andar: 0 } }) === '«Olá, Ana (andar 0)|Hello, Ana (floor 0)»'", "O andar 0 sumiu. Pergunte por `undefined`, não se o andar é verdadeiro.", "Floor 0 vanished. Ask about `undefined`, not whether the floor is truthy."),
      ("roda", "saudacao({ nome: 'Ana', endereco: { rua: 'x' } }) === '«Olá|Hello», Ana'", "Endereço sem andar não mostra parênteses.", "An address with no floor shows no parentheses.")],
               [("Em qual dos dois campos o vazio conta como falta? E em qual o zero é valor?", "In which of the two fields does empty count as missing? And in which is zero a value?"), ("`||` para o apelido. Para o andar, `?.` e depois comparar com `undefined`.", "`||` for the nickname. For the floor, `?.` and then compare with `undefined`."), ("`const nome = cliente.apelido || cliente.nome; const andar = cliente.endereco?.andar;`", "`const name = customer.nickname || customer.name; const floor = customer.address?.floor;`")],
               ("Dois campos, duas regras de ausência, e cada operador escolhido por um motivo.", "Two fields, two rules of absence, and each operator chosen for a reason."), pecas=["||", "??", "?.", "=== undefined"]),
    ], ("`??` troca só o que falta; `||` troca tudo que é falso. Decida antes de escolher.", "`??` replaces only what is missing; `||` replaces everything falsy. Decide before choosing."), quem="rosa"),

    licao(("Um caso, uma peça", "One case, one piece"), 12, [
        ideia(("Estados impossíveis", "Impossible states"), [
            ("`{ carregando: boolean; erro?: string; dados?: Peca[] }` aceita oito combinações, e só três fazem sentido. As outras cinco, como “carregando com erro e com dados”, viram `if` e defeito.",
             "`{ loading: boolean; error?: string; data?: Piece[] }` accepts eight combinations, and only three make sense. The other five, such as “loading with an error and with data”, turn into `if`s and defects."),
            ("Uma **união discriminada** descreve só os casos que existem. Todos têm um campo em comum com um literal diferente (o **discriminante**), e cada caso traz só os campos dele.",
             "A **discriminated union** describes only the cases that exist. They all share one field with a different literal (the **discriminant**), and each case carries only its own fields.")],
            termo=(("União discriminada", "Discriminated union"), ("Uma união em que um campo literal diz qual é o caso e quais campos ele tem.", "A union in which a literal field tells which case it is and which fields it has.")), **T(ENCOMENDA)),
        ideia(("O caso esquecido", "The forgotten case"), [
            ("Num `switch` pelo discriminante, cada `case` já sabe os campos do seu caso. Depois de cobrir todos, não sobra nada: o tipo vira `never`, que não aceita valor nenhum.",
             "In a `switch` on the discriminant, each `case` already knows its own fields. After covering them all, nothing is left: the type becomes `never`, which accepts no value at all."),
            ("Use isso como alarme. `const faltou: never = encomenda` no fim só compila se **tudo** foi coberto. No dia em que alguém criar um caso novo, o compilador lista cada `switch` que precisa mudar. Depois do alarme, **lance um erro**: se um valor inesperado chegar rodando, a falha aparece ali.",
             "Use it as an alarm. `const missing: never = job` at the end only compiles if **everything** was covered. The day someone adds a case, the compiler lists every `switch` that needs to change. After the alarm, **throw an error**: if an unexpected value arrives at run time, the failure shows up right there."),
            ("Você vai encontrar outras duas grafias do mesmo alarme: dentro de um `default`, e com `satisfies never`. As três valem. O `default` perigoso é o que dá uma **resposta** em vez do alarme.",
             "You will meet two other spellings of the same alarm: inside a `default`, and with `satisfies never`. All three work. The dangerous `default` is the one that gives an **answer** instead of the alarm.")],
            quem="lumen", **T(ENCOMENDA + """
function descricao(e: Encomenda): string {
  switch (e.situacao) {
    case 'aberta': return `${e.previsao} «dias|days»`;
    case 'emObra': return e.artesao;
  }
  const faltou: never = e; // erro: falta 'entregue' || error: 'delivered' is missing
  throw new Error(`«caso não tratado|unhandled case»: ${JSON.stringify(faltou)}`);
}
""", erra=[2322])),
    ], [
        encaixe(("Quais encomendas podem existir?", "Which jobs can exist?"), ENCOMENDA, [
            ("{ situacao: 'aberta', previsao: 5 }", True, "O caso `aberta` pede só a previsão.", "The `open` case asks only for the forecast."),
            ("{ situacao: 'entregue', artesao: 'Rosa' }", False, "`artesao` é do caso `emObra`. Entregue pede `entregueEm`.", "`artisan` belongs to `inProgress`. Delivered asks for `deliveredAt`."),
            ("{ situacao: 'emObra', artesao: 'Rosa' }", True, "Discriminante e campo do mesmo caso.", "Discriminant and field from the same case."),
            ("{ situacao: 'aberta' }", False, "Sem a previsão o caso está incompleto.", "Without the forecast the case is incomplete."),
            ("{ situacao: 'emObra', artesao: 'Rosa', entregueEm: '2026-05-02' }", False, "Em obra e já entregue: estado impossível, e o tipo recusa.", "In progress and already delivered: an impossible state, and the type refuses it."),
            ("{ situacao: 'entregue', entregueEm: '2026-05-02' }", True, "O caso entregue, completo.", "The delivered case, complete.")],
                [("Leia o discriminante primeiro; ele decide quais campos valem.", "Read the discriminant first; it decides which fields count."), ("Campo de um caso não serve no outro.", "A field from one case does not belong in another."), ("Cabem três, uma de cada situação, sem campo faltando nem sobrando.", "Three fit, one per stage, with no field missing or spare.")],
                ("Com três campos opcionais, todas as seis passariam. Aqui o tipo já fez metade do trabalho.", "With three optional fields, all six would pass. Here the type already did half the work.")),
        codigo(("Troque os campos soltos por uma união discriminada `Entrega`, com três casos em `tipo`: `'retirada'` (sem mais nada), `'correio'` com `codigo: string` e `'obra'` com `andar: number`. Depois escreva `instrucao` com um `switch` que cubra todos e com o alarme de `never`.",
                "Replace the loose fields with a discriminated union `Delivery`, with three cases in `kind`: `'pickup'` (nothing else), `'mail'` with `code: string` and `'site'` with `floor: number`. Then write `instruction` with a `switch` that covers them all and the `never` alarm."), """
type «Entrega|Delivery» = { tipo: string; codigo?: string; andar?: number };

export function «instrucao|instruction»(entrega: «Entrega|Delivery»): string {
  // retirada -> Retire no balcão || pickup -> Collect at the counter
  // correio  -> Rastreio BR-7 || mail -> Tracking BR-7
  // obra     -> Entregar no andar 3 || site -> Deliver to floor 3
  return '';
}

console.log(«instrucao|instruction»({ tipo: '«correio|mail»', codigo: 'BR-7' }));
""", """
type «Entrega|Delivery» =
  | { tipo: '«retirada|pickup»' }
  | { tipo: '«correio|mail»'; codigo: string }
  | { tipo: '«obra|site»'; andar: number };

export function «instrucao|instruction»(entrega: «Entrega|Delivery»): string {
  switch (entrega.tipo) {
    case '«retirada|pickup»': return '«Retire no balcão|Collect at the counter»';
    case '«correio|mail»': return `«Rastreio|Tracking» ${entrega.codigo}`;
    case '«obra|site»': return `«Entregar no andar|Deliver to floor» ${entrega.andar}`;
  }
  const faltou: never = entrega;
  throw new Error(`«caso não tratado|unhandled case»: ${JSON.stringify(faltou)}`);
}

console.log(«instrucao|instruction»({ tipo: '«correio|mail»', codigo: 'BR-7' }));
""", [("tipo", "const _a: «Entrega|Delivery» = { tipo: '«retirada|pickup»' }; const _b: «Entrega|Delivery» = { tipo: '«correio|mail»', codigo: 'x' }; const _c: «Entrega|Delivery» = { tipo: '«obra|site»', andar: 0 };", "Os três casos precisam ser aceitos, cada um com o próprio campo.", "All three cases must be accepted, each with its own field."),
      ("tipo", "// @ts-expect-error\nconst _a: «Entrega|Delivery» = { tipo: '«correio|mail»' };", "Correio sem código devia ser recusado: o campo é obrigatório **naquele caso**.", "Mail without a code should be refused: the field is required **in that case**."),
      ("tipo", "// @ts-expect-error\nconst _a: «Entrega|Delivery» = { tipo: '«barco|boat»' };", "`tipo` ainda aceita qualquer texto. Use literais.", "`kind` still accepts any text. Use literals."),
      ("tipo", "// @ts-expect-error\nconst _a: «Entrega|Delivery» = { tipo: '«retirada|pickup»', andar: 2 };", "Retirada com andar não existe: cada caso só tem os campos dele.", "A pickup with a floor does not exist: each case has only its own fields."),
      ("roda", "«instrucao|instruction»({ tipo: '«retirada|pickup»' }) === '«Retire no balcão|Collect at the counter»'", "Retirada: `Retire no balcão`.", "Pickup: `Collect at the counter`."),
      ("roda", "«instrucao|instruction»({ tipo: '«obra|site»', andar: 0 }) === '«Entregar no andar|Deliver to floor» 0'", "Obra no andar 0: `Entregar no andar 0`.", "Site on floor 0: `Deliver to floor 0`."),
      ("roda", "«instrucao|instruction»({ tipo: '«correio|mail»', codigo: 'A1' }) === '«Rastreio|Tracking» A1'", "Correio: `Rastreio A1`.", "Mail: `Tracking A1`."),
      ("texto", r"(?::|\bsatisfies)\s*never\b", "Falta o alarme: no fim da função, `const faltou: never = entrega;`.", "The alarm is missing: at the end of the function, `const missing: never = delivery;`.")],
               [("Escreva cada caso como um objeto completo. Quais campos existem em cada um?", "Write each case as a complete object. Which fields exist in each?"), ("Una os três com `|`; em cada um, `tipo` é um literal diferente.", "Join the three with `|`; in each, `kind` is a different literal."), ("`| { tipo: 'correio'; codigo: string }` e, no fim do `switch`, `const faltou: never = entrega;` seguido de `throw new Error(...)`.", "`| { kind: 'mail'; code: string }` and, after the `switch`, `const missing: never = delivery;` followed by `throw new Error(...)`.")],
               ("Nenhum `?`, nenhum `!`, e os campos certos em cada caso. No mundo 9 a tela inteira vai ser uma união dessas.", "No `?`, no `!`, and the right fields in each case. In world 9 the whole screen will be one of these unions."), pecas=["switch (entrega.tipo)", "case", "| {", "const faltou: never = entrega;"]),
        escolha(("A equipe criou a situação `'cancelada'` no tipo `Encomenda`. Uma das telas usa `default: return 'Entregue'`. O que acontece?", "The team added a `'cancelled'` stage to the `Job` type. One of the screens uses `default: return 'Delivered'`. What happens?"), [
            op("Compila, e a cancelada aparece como entregue", "It compiles, and the cancelled job shows as delivered", "Isso. O `default` com resposta engole casos futuros. Com `never`, o build pararia bem ali.", "Yes. A `default` with an answer swallows future cases. With `never`, the build would stop right there.", ok=True),
            op("O compilador acusa o `default`, porque agora falta um caso no `switch`", "The compiler flags the `default`, because the `switch` now lacks a case", "O `default` cobre tudo aos olhos dele: não falta nada.", "To the compiler the `default` covers everything: nothing is missing."),
            op("O programa lança um erro quando chega a primeira encomenda cancelada", "The program throws an error when the first cancelled job arrives", "Nada quebra. É pior: a informação errada parece certa.", "Nothing breaks. It is worse: the wrong information looks right."),
            op("A tela fica vazia, porque nenhum `case` combina com o novo valor", "The screen is empty, because no `case` matches the new value", "Sem `default` seria assim. Com ele, a tela mostra “Entregue”.", "Without a `default` it would be so. With it, the screen shows “Delivered”.")],
                [("Leia o `default` como “tudo o que eu ainda não conheço”.", "Read `default` as “everything I do not know yet”."), ("O que ele responde para o que não conhece?", "What does it answer for what it does not know?"), ("Responde “Entregue”. Ninguém é avisado.", "It answers “Delivered”. Nobody is told.")],
                ("Em união que é sua, prefira o alarme de `never` ao `default`. Em dado que vem de fora, o `default` precisa existir, e dizer “não reconhecido”.", "In a union you own, prefer the `never` alarm to a `default`. For data from outside, a `default` must exist, and say “not recognised”."), quem="lumen"),
    ], ("Descreva só os estados que existem, e deixe `never` avisar quando surgir um novo.", "Describe only the states that exist, and let `never` warn you when a new one appears.")),

    licao(("A prova escrita à mão", "The handwritten proof"), 11, [
        ideia(("Predicado de tipo", "Type predicate"), [
            ("Quando o teste é longo, ponha numa função. Mas uma função que devolve `boolean` não estreita nada para quem chama. O retorno `x is Peca` diz: **se eu devolver verdadeiro, trate como `Peca`**.",
             "When the test is long, put it in a function. But a function returning `boolean` narrows nothing for its caller. The return `x is Piece` says: **if I return true, treat it as a `Piece`**."),
            ("Nos casos simples o compilador já deduz o predicado sozinho: desde a versão 5.5, `lista.filter(x => x !== undefined)` devolve a lista sem `undefined` no tipo.",
             "In simple cases the compiler now infers the predicate by itself: since version 5.5, `list.filter(x => x !== undefined)` returns the list without `undefined` in its type.")],
            termo=(("Predicado de tipo", "Type predicate"), ("Um retorno `x is T`: o verdadeiro da função vale como prova para o compilador.", "A return of `x is T`: the function's true counts as proof to the compiler."))),
        ideia(("O falso também é prova", "False is proof too"), [
            ("Com `x: Peca | string`, o `else` de `if (ehPeca(x))` vira `string`: o compilador entende que falso quer dizer **não é `Peca`**. Se o predicado também recusa peça de nome vazio, o `else` mente, porque ali pode haver uma peça.",
             "With `x: Piece | string`, the `else` of `if (isPiece(x))` becomes `string`: the compiler takes false to mean **it is not a `Piece`**. If the predicate also refuses pieces with an empty name, the `else` lies, because a piece may be there."),
            ("Para dado que chega como `unknown` não há problema: o `else` continua `unknown`. Se `x` já pode ser `Peca`, separe: um predicado para a **forma** e uma função `boolean` comum para a **regra**.",
             "For data arriving as `unknown` there is no problem: the `else` stays `unknown`. If `x` may already be a `Piece`, split it: a predicate for the **shape** and a plain `boolean` function for the **rule**.")],
            quem="rosa"),
        ideia(("Quando o as é aceitável", "When as is acceptable"), [
            ("Há casos em que você sabe mais do que o compilador. Regras da oficina para escrever `as`: só **depois de uma prova** que ele não consegue ver, num lugar **só**, com um comentário dizendo por quê. A marca do mundo 3 é um bom exemplo.",
             "Sometimes you know more than the compiler does. Workshop rules for writing `as`: only **after a proof** it cannot see, in **one** place, with a comment saying why. The brand from world 3 is a good example."),
            ("E se precisar calar uma linha, use `@ts-expect-error`, nunca `@ts-ignore`. Os dois calam; mas o primeiro vira erro no dia em que o problema for resolvido, e o segundo fica lá para sempre, escondendo o próximo.",
             "And if you must silence a line, use `@ts-expect-error`, never `@ts-ignore`. Both silence it; but the first becomes an error the day the problem is fixed, while the second stays forever, hiding the next one.")]),
        ideia(("O predicado pode mentir", "A predicate can lie"), [
            ("O compilador **não confere** se o corpo prova o que o retorno afirma. `function ehPeca(x: unknown): x is Peca { return true; }` compila. É um `as` com cara de teste, e merece o mesmo cuidado, com testes de verdade para ele.",
             "The compiler **does not check** whether the body proves what the return claims. `function isPiece(x: unknown): x is Piece { return true; }` compiles. It is an `as` dressed as a test, and deserves the same care, with real tests of its own."),
            ("Detalhe que derruba muita gente: `typeof null === 'object'`. Antes de olhar um campo, exclua o `null`. Depois, `'nome' in x` prova que o campo existe, e `typeof x.nome` prova o tipo dele.",
             "A detail that trips many people: `typeof null === 'object'`. Before looking at a field, rule out `null`. Then `'name' in x` proves the field exists, and `typeof x.name` proves its type.")],
            quem="lumen", **T("""
type Peca = { nome: string };

function ehPeca(x: unknown): x is Peca {
  return typeof x === 'object' && x !== null && 'nome' in x && typeof x.nome === 'string';
}
""")),
    ], [
        ordenar(("Monte o teste de uma peça vinda de fora. A ordem importa: cada passo depende do anterior.", "Build the test for a piece from outside. Order matters: each step depends on the previous one."), [
            ("`typeof x === 'object' && x !== null`", "`typeof x === 'object' && x !== null`", "Sem isso, `in` quebra com texto, número ou `null`, que também responde `'object'`.", "Without this, `in` breaks on text, numbers or `null`, which also answers `'object'`."),
            ("`'altura' in x`", "`'height' in x`", "Só agora dá para perguntar pelo campo. Antes, o compilador nem deixa ler `x.altura`.", "Only now can you ask about the field. Before this, the compiler will not even let you read `x.height`."),
            ("`typeof x.altura === 'number'`", "`typeof x.height === 'number'`", "O campo existe; falta provar o tipo dele.", "The field exists; its type still needs proof."),
            ("`x.altura > 0`", "`x.height > 0`", "A regra do negócio vem por último: comparar com 0 só compila depois que o tipo é `number`. De brinde, `NaN` cai aqui.", "The business rule comes last: comparing with 0 only compiles once the type is `number`. As a bonus, `NaN` fails here.")],
                [("O que quebraria se você começasse pelo campo?", "What would break if you started with the field?"), ("Do mais geral ao mais fino: é objeto? Não é nulo? Tem o campo? O campo presta?", "From general to fine: is it an object? Not null? Has the field? Is the field any good?"), ("Objeto não nulo, `in`, `typeof` do campo, e a comparação no fim.", "Non-null object, `in`, `typeof` of the field, and the comparison at the end.")],
                ("Com `&&`, cada prova abre a porta da próxima, para o programa e para o compilador.", "With `&&`, each proof opens the door to the next, for the program and for the compiler."), embaralho=[2, 0, 3, 1]),
        codigo(("Escreva `ehPeca`, um predicado que prova `Peca` a partir de `unknown`: `nome` é texto **não vazio**, `altura` é número finito, e `cor` é `'azul'` ou `'ambar'`. Depois use-o para que `aproveitar` devolva só as peças boas.",
                "Write `isPiece`, a predicate that proves `Piece` from `unknown`: `name` is **non-empty** text, `height` is a finite number, and `color` is `'blue'` or `'amber'`. Then use it so that `keepGood` returns only the good pieces."), """
export type Peca = { nome: string; altura: number; cor: 'azul' | 'ambar' };

export function ehPeca(x: unknown): boolean {
  return true;
}

export function «aproveitar|keepGood»(lote: unknown[]): Peca[] {
  return [];
}

console.log(«aproveitar|keepGood»([{ nome: 'lua', altura: 25, cor: 'azul' }, null, 'sol', { nome: '', altura: 1, cor: 'azul' }]));
""", """
export type Peca = { nome: string; altura: number; cor: 'azul' | 'ambar' };

export function ehPeca(x: unknown): x is Peca {
  return typeof x === 'object' && x !== null
    && 'nome' in x && typeof x.nome === 'string' && x.nome !== ''
    && 'altura' in x && typeof x.altura === 'number' && Number.isFinite(x.altura)
    && 'cor' in x && (x.cor === 'azul' || x.cor === 'ambar');
}

export function «aproveitar|keepGood»(lote: unknown[]): Peca[] {
  return lote.filter(ehPeca);
}

console.log(«aproveitar|keepGood»([{ nome: 'lua', altura: 25, cor: 'azul' }, null, 'sol', { nome: '', altura: 1, cor: 'azul' }]));
""", [("tipo", "declare const _x: unknown;\nif (ehPeca(_x)) { const _p: Peca = _x; }", "`ehPeca` devolve só `boolean`, e quem chama não ganha nada. O retorno deve ser `x is Peca`.", "`isPiece` returns just a `boolean`, and the caller gains nothing. The return must be `x is Piece`."),
      ("roda", "ehPeca({ nome: 'lua', altura: 25, cor: 'azul' }) === true", "Uma peça completa e certa deve passar.", "A complete, correct piece must pass."),
      ("roda", "[null, undefined, 'lua', 7, [], {}].every(x => ehPeca(x) === false)", "`null`, texto, número, lista e objeto vazio não são peças. Lembre que `typeof null` é `'object'`.", "`null`, text, numbers, lists and an empty object are not pieces. Remember that `typeof null` is `'object'`."),
      ("roda", "!ehPeca({ nome: '', altura: 1, cor: 'azul' }) && !ehPeca({ nome: 7, altura: 1, cor: 'azul' })", "`nome` precisa ser texto e não pode ser vazio.", "`name` must be text and cannot be empty."),
      ("roda", "!ehPeca({ nome: 'a', altura: NaN, cor: 'azul' }) && !ehPeca({ nome: 'a', altura: '3', cor: 'azul' })", "`altura` precisa ser um número finito: `NaN` e texto não servem.", "`height` must be a finite number: `NaN` and text will not do."),
      ("roda", "!ehPeca({ nome: 'a', altura: 1, cor: '«roxo|purple»' }) && ehPeca({ nome: 'a', altura: 0, cor: 'ambar' })", "`cor` só pode ser `'azul'` ou `'ambar'`, e altura 0 é válida.", "`color` can only be `'blue'` or `'amber'`, and height 0 is valid."),
      ("roda", "«aproveitar|keepGood»([{ nome: 'a', altura: 1, cor: 'azul' }, 5, null]).length === 1", "`aproveitar` deve filtrar o lote com `ehPeca`.", "`keepGood` must filter the batch with `isPiece`.")],
               [("O que o compilador precisa ver antes de deixar você ler `x.nome`?", "What does the compiler need to see before letting you read `x.name`?"), ("Encadeie com `&&`: objeto, não nulo, campo existe (`in`), tipo do campo, regra.", "Chain with `&&`: object, not null, field exists (`in`), type of the field, rule."), ("`'altura' in x && typeof x.altura === 'number' && Number.isFinite(x.altura)`, e em `aproveitar`: `return lote.filter(ehPeca);`", "`'height' in x && typeof x.height === 'number' && Number.isFinite(x.height)`, and in `keepGood`: `return batch.filter(isPiece);`")],
               ("O `filter` entendeu o predicado e devolveu `Peca[]` sem nenhum `as`. Num projeto maior, uma biblioteca de esquema (Zod, Valibot) escreve esse teste por você.", "`filter` understood the predicate and returned `Piece[]` with no `as`. In a bigger project, a schema library (Zod, Valibot) writes this test for you."), pecas=["x is Peca", "x !== null", "'nome' in x", "typeof x.nome === 'string'", "&&"]),
        escolha(("Na revisão aparece `const isAdmin = (u: unknown): u is Admin => typeof u === 'object'`. O build está verde. Qual é o comentário mais útil?", "In review you see `const isAdmin = (u: unknown): u is Admin => typeof u === 'object'`. The build is green. What is the most useful comment?"), [
            op("“O teste não prova o que o retorno afirma: até `null` vira Admin”", "“The test does not prove what the return claims: even `null` becomes Admin”", "Isso. O compilador confia no predicado sem conferir. Aqui um visitante vira administrador.", "Yes. The compiler trusts the predicate without checking. Here a visitor becomes an administrator.", ok=True),
            op("“Troque por uma função com `function`, porque predicado em seta não estreita”", "“Use a `function` declaration, because arrow predicates do not narrow”", "Funciona dos dois jeitos.", "It works both ways."),
            op("“Pode juntar: se estivesse errado, o `tsc` teria recusado o predicado”", "“Good to merge: if it were wrong, `tsc` would have refused the predicate”", "É exatamente o que ele não faz. Predicado é uma promessa sua.", "That is exactly what it does not do. A predicate is your promise."),
            op("“Use `as Admin` direto, que é mais curto e dá a mesma garantia”", "“Use `as Admin` directly, it is shorter and gives the same guarantee”", "Dá a mesma garantia que este predicado: nenhuma.", "It gives the same guarantee as this predicate: none.")],
                [("Que valores fazem `typeof u === 'object'` dar verdadeiro?", "Which values make `typeof u === 'object'` true?"), ("O compilador lê o retorno. Ele confere o corpo?", "The compiler reads the return. Does it check the body?"), ("Não confere. `isAdmin(null)`, `isAdmin([])` e `isAdmin({})` dão verdadeiro.", "It does not. `isAdmin(null)`, `isAdmin([])` and `isAdmin({})` are all true.")],
                ("Predicado errado é pior que `any`: espalha uma certeza falsa. Teste-o como qualquer regra.", "A wrong predicate is worse than `any`: it spreads false certainty. Test it like any other rule."), quem="rosa"),
    ], ("`x is T` é uma promessa que o compilador não confere. Prove campo a campo, e teste a prova.", "`x is T` is a promise the compiler does not check. Prove it field by field, and test the proof."), quem="lumen"),
]

_situacao = """
export type Peca =
  | { estado: 'disponivel'; codigo: string; prateleira: number }
  | { estado: 'quebrada'; codigo: string; trincas: number }
  | { estado: 'desconhecida'; bruto: string };
"""
DESAFIO = licao(("Inteira, quebrada ou perdida", "Whole, broken or lost"), 18, [], [
    codigo(("O inventário recebe cada peça como um registro solto. Escreva `classificar`: com prateleira vira **disponível**; com `trincas` maior que 0 vira **quebrada** (mesmo com prateleira); qualquer registro sem `codigo`, **ou com ele vazio**, ou que não dê para decidir, vira **desconhecida**, guardando o texto do registro (`JSON.stringify`). Prateleira 0 existe.",
            "The inventory gets each piece as a loose record. Write `classify`: with a shelf it becomes **available**; with `cracks` above 0 it becomes **broken** (even with a shelf); any record with no `code`, **or with an empty one**, or that cannot be decided, becomes **unknownPiece**, keeping the record's text (`JSON.stringify`). Shelf 0 exists."), """
export type Registro = { codigo?: string | null; prateleira?: number | null; trincas?: number };
""".replace("Registro", "«Registro|Entry»") + _situacao + """
export function «classificar|classify»(r: «Registro|Entry»): Peca {
  return { estado: 'desconhecida', bruto: JSON.stringify(r) };
}

console.log(«classificar|classify»({ codigo: 'V-1', prateleira: 0 }));
console.log(«classificar|classify»({ codigo: 'V-2', prateleira: 3, trincas: 2 }));
console.log(«classificar|classify»({ prateleira: 3 }));
""", """
export type Registro = { codigo?: string | null; prateleira?: number | null; trincas?: number };
""".replace("Registro", "«Registro|Entry»") + _situacao + """
export function «classificar|classify»(r: «Registro|Entry»): Peca {
  const { codigo, prateleira, trincas = 0 } = r;
  if (codigo) {
    if (trincas > 0) return { estado: 'quebrada', codigo, trincas };
    if (prateleira != null) return { estado: 'disponivel', codigo, prateleira };
  }
  return { estado: 'desconhecida', bruto: JSON.stringify(r) };
}

console.log(«classificar|classify»({ codigo: 'V-1', prateleira: 0 }));
console.log(«classificar|classify»({ codigo: 'V-2', prateleira: 3, trincas: 2 }));
console.log(«classificar|classify»({ prateleira: 3 }));
""", [("teste", "expect(«classificar|classify»({ codigo: 'a', prateleira: 3 })).toEqual({ estado: 'disponivel', codigo: 'a', prateleira: 3 });", "Código e prateleira, sem trincas: disponível.", "Code and shelf, no cracks: available."),
      ("teste", "expect(«classificar|classify»({ codigo: 'a', prateleira: 0 })).toEqual({ estado: 'disponivel', codigo: 'a', prateleira: 0 });", "A prateleira 0 existe: a peça dela está disponível.", "Shelf 0 exists: its piece is available."),
      ("teste", "expect(«classificar|classify»({ codigo: 'a', prateleira: 3, trincas: 2 })).toEqual({ estado: 'quebrada', codigo: 'a', trincas: 2 });", "Peça com trinca é quebrada, mesmo estando na prateleira. Olhe as trincas primeiro.", "A piece with a crack is broken, even on a shelf. Look at the cracks first."),
      ("teste", "expect(«classificar|classify»({ codigo: 'a', prateleira: 1, trincas: 0 }).estado).toBe('disponivel');", "0 trincas é uma peça inteira.", "0 cracks is a whole piece."),
      ("teste", "for (const r of [{}, { prateleira: 3 }, { codigo: null, trincas: 1 }, { codigo: '', prateleira: 1 }, { codigo: 'a' }, { codigo: 'a', prateleira: null }]) expect(«classificar|classify»(r)).toEqual({ estado: 'desconhecida', bruto: JSON.stringify(r) });", "Sem código (ou com ele vazio), ou sem prateleira e sem trinca, não dá para decidir: devolva desconhecida com o registro em texto.", "With no code (or an empty one), or with neither shelf nor cracks, it cannot be decided: return unknownPiece with the record as text.")],
           [("Em que ordem decidir? Uma peça com trinca e prateleira é o quê?", "In what order should you decide? What is a piece with both a crack and a shelf?"), ("Primeiro o código. Depois trincas maiores que 0. Depois a prateleira, com `!= null` para o 0 passar.", "First the code. Then cracks above 0. Then the shelf, with `!= null` so that 0 gets through."), ("`if (codigo) { if (trincas > 0) return {...}; if (prateleira != null) return {...}; }` e, no fim, desconhecida.", "`if (code) { if (cracks > 0) return {...}; if (shelf != null) return {...}; }` and, at the end, unknownPiece.")],
           ("Cada registro virou um caso de verdade, e o que não dá para decidir ficou guardado, não jogado fora.", "Every record became a real case, and what cannot be decided was kept, not thrown away."), quem="lumen"),
    codigo(("Agora `aviso(peca)`, a frase que o morador lê. Um `switch` com o alarme de `never` (se usar `default`, é ali que ele fica). Atenção ao plural das trincas.",
            "Now `notice(piece)`, the sentence people read. A `switch` with the `never` alarm (if you use a `default`, that is where it goes). Mind the plural of cracks."), _situacao + """
export function aviso(peca: Peca): string {
  // disponivel   -> V-1: prateleira 3 || available    -> V-1: shelf 3
  // quebrada     -> V-2: 1 trinca / 2 trincas || broken       -> V-2: 1 crack / 2 cracks
  // desconhecida -> Peça não reconhecida || unknownPiece -> Piece not recognised
  return '';
}

console.log(aviso({ estado: 'quebrada', codigo: 'V-2', trincas: 1 }));
""", _situacao + """
export function aviso(peca: Peca): string {
  switch (peca.estado) {
    case 'disponivel': return `${peca.codigo}: «prateleira|shelf» ${peca.prateleira}`;
    case 'quebrada': return `${peca.codigo}: ${peca.trincas} ${peca.trincas === 1 ? '«trinca|crack»' : '«trincas|cracks»'}`;
    case 'desconhecida': return '«Peça não reconhecida|Piece not recognised»';
  }
  const faltou: never = peca;
  throw new Error(`«caso não tratado|unhandled case»: ${JSON.stringify(faltou)}`);
}

console.log(aviso({ estado: 'quebrada', codigo: 'V-2', trincas: 1 }));
""", [("roda", "aviso({ estado: 'disponivel', codigo: 'V-1', prateleira: 0 }) === 'V-1: «prateleira|shelf» 0'", "Disponível: `V-1: prateleira 0`.", "Available: `V-1: shelf 0`."),
      ("roda", "aviso({ estado: 'quebrada', codigo: 'V-2', trincas: 1 }) === 'V-2: 1 «trinca|crack»'", "Uma trinca só, no singular.", "A single crack, in the singular."),
      ("roda", "aviso({ estado: 'quebrada', codigo: 'V-2', trincas: 3 }) === 'V-2: 3 «trincas|cracks»'", "Três trincas, no plural.", "Three cracks, in the plural."),
      ("roda", "aviso({ estado: 'desconhecida', bruto: '{}' }) === '«Peça não reconhecida|Piece not recognised»'", "Desconhecida: `Peça não reconhecida`, sem mostrar o registro cru.", "Unknown: `Piece not recognised`, without showing the raw record."),
      ("texto", r"(?::|\bsatisfies)\s*never\b", "Falta o alarme de `never`, depois do `switch` ou dentro do `default`.", "The `never` alarm is missing, after the `switch` or inside the `default`."),
      ("tipo", "type _a = Vale<Igual<typeof aviso, (peca: Peca) => string>>;", "A assinatura precisa continuar `(peca: Peca) => string`.", "The signature must stay `(piece: Piece) => string`.")],
           [("Dentro de cada `case`, quais campos existem?", "Inside each `case`, which fields exist?"), ("`switch (peca.estado)` e um `return` por caso.", "`switch (piece.status)` and one `return` per case."), ("Depois do `switch`: `const faltou: never = peca;` e `throw new Error(...)`.", "After the `switch`: `const missing: never = piece;` and `throw new Error(...)`.")],
           ("Todos os estados cobertos. Se surgir `'emprestada'`, o compilador para aqui e mostra onde.", "Every state is covered. If `'onLoan'` appears, the compiler stops here and shows where."), quem="rosa"),
    codigo(("Volte ao mundo 1. O leitor de preços devolvia 0 para etiqueta ilegível, e vidro de graça foi para a rua. Refaça com um **resultado**: `{ certo: true, preco }` ou `{ certo: false, motivo }`. Motivos: `'vazio'`, `'ilegivel'` e `'negativo'`.",
            "Back to world 1. The price reader returned 0 for an unreadable label, and free glass went out the door. Redo it with a **result**: `{ ok: true, price }` or `{ ok: false, reason }`. Reasons: `'empty'`, `'unreadable'` and `'negative'`."), """
type Leitura = { certo: boolean; preco?: number; motivo?: string };

export function lerPreco(bruto: string): Leitura {
  return { certo: true, preco: Number(bruto) };
}

for (const x of ['120', ' ', '«caro|pricey»', '-5']) console.log(lerPreco(x));
""".replace("Leitura", "«Leitura|Reading»"), """
type Leitura =
  | { certo: true; preco: number }
  | { certo: false; motivo: '«vazio|empty»' | '«ilegivel|unreadable»' | '«negativo|negative»' };

export function lerPreco(bruto: string): Leitura {
  if (bruto.trim() === '') return { certo: false, motivo: '«vazio|empty»' };
  const preco = Number(bruto);
  if (!Number.isFinite(preco)) return { certo: false, motivo: '«ilegivel|unreadable»' };
  if (preco < 0) return { certo: false, motivo: '«negativo|negative»' };
  return { certo: true, preco };
}

for (const x of ['120', ' ', '«caro|pricey»', '-5']) console.log(lerPreco(x));
""".replace("Leitura", "«Leitura|Reading»"), [("tipo", "const _r = lerPreco('1');\nif (_r.certo) { const _p: number = _r.preco; } else { const _m: '«vazio|empty»' | '«ilegivel|unreadable»' | '«negativo|negative»' = _r.motivo; }", "Depois de testar `certo`, `preco` precisa ser `number` e `motivo` um dos três literais. Escreva uma união de dois casos.", "After testing `ok`, `price` must be a `number` and `reason` one of the three literals. Write a union of two cases."),
      ("tipo", "const _r = lerPreco('1');\n// @ts-expect-error\n_r.preco;", "Dá para ler `preco` sem conferir se deu certo. No caso de falha, esse campo não deve existir.", "`price` can be read without checking whether it worked. In the failure case that field must not exist."),
      ("teste", "expect(lerPreco('120')).toEqual({ certo: true, preco: 120 }); expect(lerPreco('0')).toEqual({ certo: true, preco: 0 });", "`'120'` dá 120, e `'0'` é um preço de cortesia válido.", "`'120'` gives 120, and `'0'` is a valid courtesy price."),
      ("teste", "expect(lerPreco('')).toEqual({ certo: false, motivo: '«vazio|empty»' }); expect(lerPreco('  ')).toEqual({ certo: false, motivo: '«vazio|empty»' });", "Vazio, ou só espaços: motivo `vazio`. Teste antes de converter, porque `Number('')` é 0.", "Empty, or just spaces: reason `empty`. Test before converting, because `Number('')` is 0."),
      ("teste", "expect(lerPreco('«caro|pricey»')).toEqual({ certo: false, motivo: '«ilegivel|unreadable»' }); expect(lerPreco('Infinity')).toEqual({ certo: false, motivo: '«ilegivel|unreadable»' });", "Texto que não vira número finito: `ilegivel`.", "Text that does not become a finite number: `unreadable`."),
      ("teste", "expect(lerPreco('-5')).toEqual({ certo: false, motivo: '«negativo|negative»' });", "Preço abaixo de zero: `negativo`.", "A price below zero: `negative`.")],
           [("Quantos casos o resultado tem? Quais campos existem em cada um?", "How many cases does the result have? Which fields exist in each?"), ("`{ certo: true; preco: number } | { certo: false; motivo: ... }`: o discriminante pode ser um booleano literal.", "`{ ok: true; price: number } | { ok: false; reason: ... }`: the discriminant may be a literal boolean."), ("Trate `bruto.trim() === ''` antes de `Number(bruto)`, depois `Number.isFinite`, depois o sinal.", "Handle `raw.trim() === ''` before `Number(raw)`, then `Number.isFinite`, then the sign.")],
           ("Agora é impossível usar o preço sem antes perguntar se ele existe. O vidro de graça só sai quando a etiqueta diz 0.", "Now it is impossible to use the price without first asking whether it exists. Free glass only goes out when the label says 0."), quem="lumen"),
], ("Modele os casos que existem, trate a falha como um deles e deixe o compilador cobrar o resto.", "Model the cases that exist, treat failure as one of them and let the compiler demand the rest."), quem="lumen")
