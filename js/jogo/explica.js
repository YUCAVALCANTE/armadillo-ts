// Armadillo.ts: o que cada diagnóstico do TypeScript quer dizer, em linguagem de gente. A mensagem original aparece junto,
// porque ler o compilador é parte do ofício. As chaves são os códigos oficiais (TS2322 etc.).
import { L } from './i18n.js';

const aspas = m => [...String(m).matchAll(/'((?:[^']|'(?=\w))+?)'(?=[\s.,:;)]|$)/g)].map(x => x[1]);
const E = {
  2322: () => L('A peça não tem a forma da moldura: o valor à direita não cabe no tipo pedido à esquerda. Compare os dois tipos da mensagem e decida qual está errado: o valor ou a anotação.', 'The piece does not match its frame: the value on the right does not fit the type asked for on the left. Compare the two types in the message and decide which one is wrong: the value or the annotation.'),
  2345: () => L('O argumento não cabe no parâmetro da função. Olhe o que a função pede antes de mudar o que você entrega.', 'The argument does not fit the function parameter. Check what the function asks for before changing what you pass.'),
  2339: a => L(`Nesse tipo não existe \`${a[0]}\`. Se o valor é uma união, estreite antes; se é um objeto, confira o contrato.`, `This type has no \`${a[0]}\`. If the value is a union, narrow it first; if it is an object, check the contract.`),
  2551: a => L(`\`${a[0]}\` não existe, mas \`${a.at(-1)}\` existe: parece erro de digitação.`, `\`${a[0]}\` does not exist, but \`${a.at(-1)}\` does: it looks like a typo.`),
  2353: a => L(`Um objeto escrito na hora não pode levar propriedade que o tipo não conhece: \`${a[0]}\`. Costuma ser erro de digitação ou contrato incompleto.`, `An object written in place cannot carry a property the type does not know: \`${a[0]}\`. Usually a typo or an incomplete contract.`),
  2561: a => L(`A propriedade \`${a[0]}\` não existe no tipo; o compilador sugere um nome parecido.`, `Property \`${a[0]}\` is not in the type; the compiler suggests a similar name.`),
  2820: a => L(`\`${a[0]}\` não está na lista de valores aceitos; o compilador sugere \`${a.at(-1)}\`.`, `\`${a[0]}\` is not on the list of accepted values; the compiler suggests \`${a.at(-1)}\`.`),
  2741: a => L(`Falta a propriedade obrigatória \`${a[0]}\`.`, `The required property \`${a[0]}\` is missing.`),
  2739: () => L('Faltam propriedades obrigatórias. A mensagem lista quais.', 'Required properties are missing. The message lists them.'),
  2740: () => L('Faltam várias propriedades: provavelmente é outro tipo de valor, não um esquecimento.', 'Many properties are missing: probably a different kind of value, not an oversight.'),
  2531: () => L('O valor pode ser `null` aqui. Teste antes de usar.', 'The value may be `null` here. Check before using it.'),
  2532: () => L('O valor pode ser `undefined` aqui. Teste antes de usar.', 'The value may be `undefined` here. Check before using it.'),
  18047: a => L(`\`${a[0]}\` pode ser \`null\` nesta linha. Trate a ausência antes de usar.`, `\`${a[0]}\` may be \`null\` on this line. Handle its absence first.`),
  18048: a => L(`\`${a[0]}\` pode ser \`undefined\` nesta linha. Trate a ausência antes de usar.`, `\`${a[0]}\` may be \`undefined\` on this line. Handle its absence first.`),
  18049: a => L(`\`${a[0]}\` pode ser \`null\` ou \`undefined\` nesta linha.`, `\`${a[0]}\` may be \`null\` or \`undefined\` on this line.`),
  18046: a => L(`\`${a[0]}\` é \`unknown\`: ninguém sabe o que tem dentro. Teste o tipo antes de usar.`, `\`${a[0]}\` is \`unknown\`: nobody knows what is inside. Check its type before using it.`),
  2304: a => L(`O nome \`${a[0]}\` não existe aqui. Falta criar, importar ou corrigir a escrita.`, `The name \`${a[0]}\` does not exist here. Create it, import it or fix the spelling.`),
  2552: a => L(`O nome \`${a[0]}\` não existe; o compilador achou um parecido.`, `The name \`${a[0]}\` does not exist; the compiler found a similar one.`),
  2554: () => L('A função recebeu argumentos a mais ou a menos do que declara.', 'The function got more or fewer arguments than it declares.'),
  2307: () => L('Esse módulo não foi encontrado. Confira o caminho do `import`.', 'That module was not found. Check the `import` path.'),
  2305: () => L('O módulo existe, mas não exporta esse nome.', 'The module exists but does not export that name.'),
  7006: a => L(`O parâmetro \`${a[0]}\` ficou sem tipo e viraria \`any\` em silêncio. Anote o tipo.`, `Parameter \`${a[0]}\` has no type and would silently become \`any\`. Annotate it.`),
  7031: a => L(`\`${a[0]}\` foi desestruturado de um parâmetro sem tipo. Anote o objeto inteiro.`, `\`${a[0]}\` was destructured from an untyped parameter. Annotate the whole object.`),
  7053: () => L('A chave usada não é garantidamente uma chave desse objeto. Restrinja o tipo da chave (`keyof`) ou use um `Record`.', 'The key used is not guaranteed to be a key of that object. Restrict the key type (`keyof`) or use a `Record`.'),
  2367: () => L('Esses dois tipos nunca são iguais: a comparação seria sempre falsa. Quase sempre é texto trocado.', 'These two types never overlap: the comparison would always be false. Almost always a mistyped string.'),
  2366: () => L('Existe um caminho em que a função termina sem devolver nada. Falta cobrir algum caso.', 'There is a path where the function ends without returning. Some case is not covered.'),
  2355: () => L('A função promete um valor e não devolve nenhum.', 'The function promises a value and returns none.'),
  2540: a => L(`\`${a[0]}\` é só leitura. Crie um valor novo em vez de mudar o antigo.`, `\`${a[0]}\` is read-only. Create a new value instead of changing the old one.`),
  2542: () => L('Essa coleção é só leitura. Crie outra em vez de mudar esta.', 'This collection is read-only. Create another instead of changing this one.'),
  2344: () => L('O tipo passado não cumpre a restrição do genérico (`extends`).', 'The type passed does not meet the generic constraint (`extends`).'),
  2769: () => L('Nenhuma das versões dessa função aceita esses argumentos. Leia a última parte da mensagem: ela mostra a tentativa mais próxima.', 'No version of this function accepts these arguments. Read the last part of the message: it shows the closest attempt.'),
  2698: () => L('Só dá para espalhar (`...`) um objeto. O tipo aqui ainda pode ser outra coisa.', 'Only objects can be spread (`...`). The type here may still be something else.'),
  2349: () => L('Isso não é uma função, então não dá para chamar.', 'This is not a function, so it cannot be called.'),
  2362: () => L('Conta só funciona entre números.', 'Arithmetic only works between numbers.'),
  2363: () => L('Conta só funciona entre números.', 'Arithmetic only works between numbers.'),
  2365: () => L('Esse operador não funciona entre esses dois tipos.', 'This operator does not work between these two types.'),
  2588: a => L(`\`${a[0]}\` é \`const\`: não dá para atribuir de novo.`, `\`${a[0]}\` is a \`const\`: it cannot be reassigned.`),
  2493: () => L('A tupla não tem essa posição.', 'The tuple has no such position.'),
  1360: () => L('O valor não satisfaz o tipo pedido no `satisfies`. A segunda linha da mensagem diz onde.', 'The value does not satisfy the type asked for in `satisfies`. The second line of the message says where.'),
  17004: () => L('Arquivo com JSX precisa terminar em `.tsx`.', 'A file with JSX must end in `.tsx`.'),
  2604: () => L('Isso não pode ser usado como componente.', 'This cannot be used as a component.'),
  2786: () => L('Isso não pode ser usado como componente: confira o que a função devolve.', 'This cannot be used as a component: check what the function returns.'),
  1005: () => L('Faltou um sinal na escrita: vírgula, parêntese, chave ou ponto e vírgula.', 'A symbol is missing: comma, bracket, brace or semicolon.'),
  1109: () => L('Aqui devia haver um valor e não há.', 'A value was expected here and there is none.'),
  17008: () => L('Uma etiqueta JSX foi aberta e não foi fechada.', 'A JSX tag was opened and never closed.'),
  1002: () => L('Um texto foi aberto e não foi fechado: falta uma aspa.', 'A string was opened and never closed: a quote is missing.'),
};
export function explicar(e) { const f = E[e.cod]; return f ? f(aspas(e.msg[0].en)) : null; }

export const FORCADO = {
  any: () => L('Tem um `any` na linha {n}. Ele desliga a conferência para tudo o que toca: o erro some da tela, não do programa.', 'There is an `any` on line {n}. It switches checking off for everything it touches: the error leaves the screen, not the program.'),
  as: () => L('Tem um `as` na linha {n}. Ele manda o compilador acreditar sem conferir. Aqui dá para provar o tipo em vez de afirmar.', 'There is an `as` on line {n}. It tells the compiler to believe without checking. Here you can prove the type instead of asserting it.'),
  '!': () => L('Tem um `!` na linha {n} jurando que o valor existe. Trate a ausência de verdade.', 'There is a `!` on line {n} swearing the value exists. Handle its absence for real.'),
  'ts-ignore': () => L('A linha {n} cala o compilador com um comentário. Resolva a causa.', 'Line {n} silences the compiler with a comment. Fix the cause.'),
};

const R = {
  Tempo: () => L('O código demorou demais e foi interrompido. Alguma promessa nunca termina?', 'The code took too long and was stopped. Is there a promise that never settles?'),
  LoopSemFim: e => L(`O laço da linha ${e.msg} passou de dois milhões de voltas e foi interrompido.`, `The loop on line ${e.msg} went past two million turns and was stopped.`),
  TypeError: e => (/reading '|read properties/.test(e.msg) ? L('O programa compilou e quebrou rodando: tentou ler algo dentro de `undefined` ou `null`.', 'The program compiled and broke at run time: it tried to read inside `undefined` or `null`.') : /not a function/.test(e.msg) ? L('O programa compilou e quebrou rodando: chamou como função algo que não é.', 'The program compiled and broke at run time: it called something that is not a function.') : L('O programa compilou e quebrou rodando: o valor não era do tipo esperado.', 'The program compiled and broke at run time: the value was not of the expected type.')),
};
export const explicarQueda = e => (R[e.nome] || (() => L('O programa compilou, mas lançou um erro quando rodou.', 'The program compiled but threw an error when it ran.')))(e);
