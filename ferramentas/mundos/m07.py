"""Mundo 07 · Light: estado, eventos, imutabilidade e reducer. A luz muda, e a janela inteira acompanha sem se contradizer."""
from base import P, T, banca, classificar, codigo, encaixe, escolha, glossario, ideia, licao, linha, op, ordenar

glossario({"aceso": "lit", "acesa": "lit", "acesas": "lit", "apagar": "turnOff", "acender": "turnOn", "alternar": "toggle", "luz": "light", "luzes": "lights", "contador": "counter", "somar": "addUp", "escolhida": "chosen", "escolhidas": "chosen", "escolher": "choose", "painel": "pane", "paineis": "panes", "busca": "query", "filtradas": "filtered",
           "acao": "action", "acoes": "actions", "reduzir": "reducer", "limpar": "clear", "marcar": "mark", "brilho": "brightness", "carrinho": "basket", "quantos": "howMany", "mudar": "change", "despachar": "dispatch", "proximo": "next", "anterior": "previous", "tipo": "kind", "id": "id", "atualizar": "update", "enderecos": "addresses", "cidade": "city",
           "historico": "history", "desfazer": "undo", "refazer": "redo", "passado": "past", "presente": "present", "futuro": "future", "adicionar": "add", "remover": "remove", "interruptor": "switchButton", "selecionada": "selected", "selecionadas": "selected", "todas": "all", "novas": "updated", "nova": "updated", "antigo": "old", "rascunho": "draft", "endereco": "address", "atual": "current"})

MUNDO = {"numero": "07", "nome": "Light", "lugar": "m07",
         "titulo": P("Luz", "Light"),
         "abertura": P("Acender um vidro é mudar o estado. O React compara o antes e o depois, então o antes precisa continuar inteiro.", "Lighting a piece of glass means changing state. React compares before and after, so the before must stay whole."),
         "competencia": P("Tipar e atualizar estado sem corrompê-lo, guardar só o essencial, subir o estado ao lugar certo e testar um reducer sem tela", "Type and update state without corrupting it, store only the essentials, lift state to the right place and test a reducer with no screen")}

LICOES = [
    licao(("A fotografia do estado", "The snapshot of state"), 11, [
        ideia(("Estado é memória entre renders", "State is memory between renders"), [
            ("Uma variável comum nasce de novo a cada render. `useState` guarda um valor entre um render e outro, e devolve um par: o valor e a função que pede a troca.",
             "An ordinary variable is born again on every render. `useState` keeps a value between one render and the next, and returns a pair: the value and the function that requests a change."),
            ("O tipo costuma ser deduzido do valor inicial. Quando o começo conta pouco, diga: `useState<Peca | null>(null)` ou `useState<string[]>([])`. Sem isso, a lista vazia vira `never[]`, e nada entra nela.",
             "The type is usually inferred from the initial value. When the start says little, spell it out: `useState<Piece | null>(null)` or `useState<string[]>([])`. Without it, the empty list becomes `never[]`, and nothing goes in.")],
            termo=(("Estado", "State"), ("O que um componente lembra entre um render e outro.", "What a component remembers between one render and the next."))),
        ideia(("Cada render vê a sua foto", "Each render sees its own snapshot"), [
            ("`setBrilho(brilho + 1)` não muda a variável `brilho`. Pede um render novo, em que ela valerá outra coisa. Neste render, e em todas as funções criadas nele, ela é uma **foto**.",
             "`setBrightness(brightness + 1)` does not change the variable `brightness`. It asks for a new render, in which it will hold something else. In this render, and in every function created in it, it is a **snapshot**."),
            ("Quando o novo valor depende do anterior, passe uma função: `setBrilho(b => b + 1)`. O React a chama com o valor mais recente da fila.",
             "When the new value depends on the previous one, pass a function: `setBrightness(b => b + 1)`. React calls it with the latest value in the queue.")],
            quem="lumen", **T("""
import { useState } from 'react';

export function App() {
  const [brilho, setBrilho] = useState(0);
  const tres = () => {
    setBrilho(brilho + 1); // 0 + 1
    setBrilho(brilho + 1); // 0 + 1 de novo: a foto não mudou || 0 + 1 again: the snapshot did not change
  };
  return <button type="button" onClick={tres}>«Brilho|Brightness»: {brilho}</button>;
}
""".replace("tres", "«duas|twice»"), react=True)),
        ideia(("As regras dos hooks", "The rules of hooks"), [
            ("Função que começa com `use` é um **hook**. O React não sabe o nome dos seus estados: ele os reconhece pela **ordem** das chamadas. Por isso a ordem precisa ser a mesma em todo render.",
             "A function starting with `use` is a **hook**. React does not know your states' names: it recognises them by the **order** of the calls. So the order must be the same on every render."),
            ("Daí duas regras. Chame hooks só no **topo** do componente: nunca dentro de `if`, laço, função interna, ou depois de um `return`. E só em **componentes** ou em outros hooks. O ESLint confere com `rules-of-hooks`; o `tsc`, não. A exceção é `use`, do React 19, que pode ficar dentro de um `if`.",
             "Hence two rules. Call hooks only at the **top** of the component: never inside an `if`, a loop, an inner function, or after a `return`. And only in **components** or other hooks. ESLint checks this with `rules-of-hooks`; `tsc` does not. The exception is React 19's `use`, which may sit inside an `if`.")],
            quem="rosa", termo=(("Hook", "Hook"), ("Uma função `use...` que liga o componente a algo do React, como estado ou efeito.", "A `use...` function that connects the component to something in React, such as state or an effect.")), **T("""
import { useState } from 'react';

export function Painel({ nome }: { nome: string | null }) {
  const [aceso, setAceso] = useState(false); // antes de qualquer return || before any return
  if (nome === null) return null;
  return <button type="button" onClick={() => setAceso(!aceso)}>{nome}: {aceso ? 'on' : 'off'}</button>;
}
""", react=True)),
    ], [
        escolha(("`brilho` vale 0. Num clique rodam `setBrilho(brilho + 5)` e depois `setBrilho(b => b + 1)`. O que aparece no próximo render?", "`brightness` is 0. One click runs `setBrightness(brightness + 5)` and then `setBrightness(b => b + 1)`. What appears on the next render?"), [
            op("6", "6", "Isso. A fila é “troque por 5” e depois “some 1 ao que houver”: 0, 5, 6.", "Yes. The queue is “replace with 5” and then “add 1 to whatever is there”: 0, 5, 6.", ok=True),
            op("5", "5", "A segunda chamada não se perde: a função recebe o 5 que já estava na fila.", "The second call is not lost: the function receives the 5 already in the queue."),
            op("1", "1", "Seria assim se a função recebesse a foto. Ela recebe o valor da fila.", "It would be so if the function received the snapshot. It receives the queue's value."),
            op("5 e, logo depois, 6", "5 and, right after, 6", "O React junta as trocas de um mesmo evento num render só.", "React batches the changes from one event into a single render.")],
                [("Escreva a fila de pedidos, na ordem.", "Write down the queue of requests, in order."), ("O primeiro pedido é um valor pronto. O segundo é uma função.", "The first request is a ready value. The second is a function."), ("A função recebe 5 e devolve 6.", "The function receives 5 and returns 6.")],
                ("Valor substitui; função continua de onde a fila parou.", "A value replaces; a function carries on from where the queue stopped."), quem="armadillo"),
        classificar(("Todas estas chamadas compilam. Quais o React aguenta?", "All of these calls compile. Which can React handle?"),
                    [("pode", "Pode", "Fine"), ("quebra", "Quebra a regra", "Breaks the rule")], [
            ("`const [busca, setBusca] = useState('')` na primeira linha do componente", "`const [query, setQuery] = useState('')` on the component's first line", "pode", "No topo, sempre na mesma ordem.", "At the top, always in the same order."),
            ("`if (admin) { const [x, setX] = useState(0); }`", "`if (admin) { const [x, setX] = useState(0); }`", "quebra", "Num render ele existe, no outro não: os estados seguintes trocam de lugar.", "It exists on one render and not on the next: the following states swap places."),
            ("`if (!peca) return null;` e, na linha seguinte, `useState(peca.nome)`", "`if (!piece) return null;` and, on the next line, `useState(piece.name)`", "quebra", "O `return` pula o hook em alguns renders. É o caso que mais aparece em revisão.", "The `return` skips the hook on some renders. This is the one that shows up most in review."),
            ("`useState` dentro de uma função sua chamada `useLampada`", "`useState` inside a function of yours called `useLamp`", "pode", "É um hook seu: vale enquanto ele também for chamado no topo.", "It is your own hook: fine as long as it too is called at the top."),
            ("`pecas.map(p => { const [aceso] = useState(false); ... })`", "`pieces.map(p => { const [lit] = useState(false); ... })`", "quebra", "A quantidade de hooks mudaria com a lista. Faça um componente por item, e cada um tem o seu estado.", "The number of hooks would change with the list. Make one component per item, and each has its own state."),
            ("`onClick={() => { const [n] = useState(0); }}`", "`onClick={() => { const [n] = useState(0); }}`", "quebra", "O clique acontece fora do render. O React lança “Invalid hook call”.", "The click happens outside rendering. React throws “Invalid hook call”.")],
                    [("Em todo render, quantas chamadas de hook acontecem, e em que ordem?", "On every render, how many hook calls happen, and in what order?"), ("Se um `if`, um `return` ou uma lista pode mudar essa conta, quebra.", "If an `if`, a `return` or a list can change that count, it breaks."), ("Podem só a primeira linha do componente e o hook próprio.", "Only the component's first line and the custom hook are fine.")],
                    ("O conserto quase nunca é um truque: suba o hook para o topo, ou crie um componente menor que só existe quando precisa.", "The fix is hardly ever a trick: move the hook to the top, or make a smaller component that only exists when needed.")),
        codigo(("O botão `+3` soma só 1, e a peça escolhida nem compila. Conserte os dois: `+3` chama `subir` **três vezes** e tem de somar 3, e clicar numa peça mostra `Escolhida: V-2`. O brilho nunca passa de 10.",
                "The `+3` button adds only 1, and the chosen piece does not even compile. Fix both: `+3` calls `raise` **three times** and must add 3, and clicking a piece shows `Chosen: V-2`. Brightness never goes above 10."), """
import { useState } from 'react';

export function Painel() {
  const [brilho, setBrilho] = useState(0);
  const [escolhida, setEscolhida] = useState(null);

  function subir() {
    setBrilho(brilho + 1);
  }

  return (
    <section>
      <p>«Brilho|Brightness»: {brilho}</p>
      <button type="button" onClick={() => { subir(); subir(); subir(); }}>+3</button>
      {['V-1', 'V-2'].map((codigo) => (
        <button type="button" key={codigo} onClick={() => setEscolhida(codigo)}>{codigo}</button>
      ))}
      {escolhida && <p>«Escolhida|Chosen»: {escolhida}</p>}
    </section>
  );
}

export const Mostra = Painel;
""".replace("subir", "«subir|raise»"), """
import { useState } from 'react';

export function Painel() {
  const [brilho, setBrilho] = useState(0);
  const [escolhida, setEscolhida] = useState<string | null>(null);

  function subir() {
    setBrilho((b) => Math.min(10, b + 1));
  }

  return (
    <section>
      <p>«Brilho|Brightness»: {brilho}</p>
      <button type="button" onClick={() => { subir(); subir(); subir(); }}>+3</button>
      {['V-1', 'V-2'].map((codigo) => (
        <button type="button" key={codigo} onClick={() => setEscolhida(codigo)}>{codigo}</button>
      ))}
      {escolhida && <p>«Escolhida|Chosen»: {escolhida}</p>}
    </section>
  );
}

export const Mostra = Painel;
""".replace("subir", "«subir|raise»"), [("teste", "const { container } = render(<Painel />); await user.click(screen.getByRole('button', { name: '+3' })); expect(container).toHaveTextContent('«Brilho|Brightness»: 3');", "Um clique em `+3` precisa levar o brilho a 3. Cada chamada ainda vê a foto antiga: passe uma função.", "One click on `+3` must take brightness to 3. Each call still sees the old snapshot: pass a function."),
      ("teste", "const { container } = render(<Painel />); const b = screen.getByRole('button', { name: '+3' }); for (let i = 0; i < 5; i++) await user.click(b); expect(container).toHaveTextContent('«Brilho|Brightness»: 10');", "Depois de cinco cliques, o brilho para em 10.", "After five clicks, brightness stops at 10."),
      ("teste", "const { container } = render(<Painel />); expect(container).not.toHaveTextContent('«Escolhida|Chosen»'); await user.click(screen.getByRole('button', { name: 'V-2' })); expect(container).toHaveTextContent('«Escolhida|Chosen»: V-2');", "Clicar em `V-2` mostra `Escolhida: V-2`; antes disso, nada.", "Clicking `V-2` shows `Chosen: V-2`; before that, nothing.")],
               [("Que tipo o compilador deduz de `useState(null)`? Cabe um texto ali?", "Which type does the compiler infer from `useState(null)`? Does text fit there?"), ("`useState<string | null>(null)`, e uma função no `setBrilho`.", "`useState<string | null>(null)`, and a function in `setBrightness`."), ("`setBrilho((b) => Math.min(10, b + 1));`", "`setBrightness((b) => Math.min(10, b + 1));`")],
               ("Três pedidos na fila, três somas. E o tipo agora conhece o “ninguém escolhido ainda”.", "Three requests in the queue, three sums. And the type now knows about “nobody chosen yet”."), pecas=["useState<string | null>(null)", "(b) => b + 1", "Math.min(10, "], react=True),
        ordenar(("A pessoa clica em “Acender”. Ponha em ordem o que acontece.", "Someone clicks “Turn on”. Put what happens in order."), [
            ("O React chama a função do `onClick`", "React calls the `onClick` function", "Ela é a que nasceu no último render, com a foto daquele momento.", "It is the one born in the last render, holding that moment's snapshot."),
            ("`setAceso(true)` entra na fila", "`setLit(true)` joins the queue", "Nada muda ainda: `aceso` continua `false` nesta função.", "Nothing changes yet: `lit` is still `false` in this function."),
            ("A função do clique termina", "The click function ends", "Outras trocas do mesmo clique entram na mesma leva.", "Other changes from the same click join the same batch."),
            ("O componente é chamado de novo, com `aceso` igual a `true`", "The component is called again, with `lit` equal to `true`", "Um render novo, com uma foto nova.", "A new render, with a new snapshot."),
            ("O React compara as descrições e muda o DOM", "React compares the descriptions and changes the DOM", "Só o que ficou diferente é tocado.", "Only what is different gets touched.")],
                [("A troca acontece no meio da função ou depois dela?", "Does the change happen in the middle of the function or after it?"), ("Fila, fim do evento, render, DOM.", "Queue, end of event, render, DOM."), ("O DOM é sempre o último.", "The DOM is always last.")],
                ("Por isso um `console.log(aceso)` logo depois de `setAceso(true)` mostra `false`.", "That is why a `console.log(lit)` right after `setLit(true)` shows `false`."), embaralho=[3, 1, 4, 0, 2], quem="rosa"),
    ], ("O estado é uma foto de cada render. Se o novo depende do anterior, passe uma função.", "State is a snapshot of each render. If the new depends on the previous, pass a function.")),

    licao(("Troque, não mexa", "Replace, do not touch"), 11, [
        ideia(("O React compara a referência", "React compares the reference"), [
            ("`pecas.push(nova); setPecas(pecas)` entrega a **mesma** lista. O React compara com `Object.is`, vê que nada mudou e não desenha. Pior: a foto do render anterior foi alterada pelas costas.",
             "`pieces.push(added); setPieces(pieces)` hands over the **same** list. React compares with `Object.is`, sees nothing changed and does not draw. Worse: the previous render's snapshot was altered behind its back."),
            ("Entregue sempre um valor novo: `[...pecas, nova]`, `pecas.filter(...)`, `pecas.map(...)`, `{ ...peca, aceso: true }`.",
             "Always hand over a new value: `[...pieces, added]`, `pieces.filter(...)`, `pieces.map(...)`, `{ ...piece, lit: true }`.")],
            termo=(("Imutabilidade", "Immutability"), ("Não alterar o que existe: criar uma versão nova com a mudança.", "Not altering what exists: creating a new version with the change."))),
        ideia(("Cópia rasa", "Shallow copy"), [
            ("`{ ...pedido }` copia só o primeiro andar. `copia.endereco` ainda é o mesmo objeto. Para mudar a cidade, copie cada andar do caminho, e só ele, como no exemplo.",
             "`{ ...order }` copies only the first level. `copy.address` is still the same object. To change the city, copy each level along the way, and only those, as in the example."),
            ("Com `Set` e `Map` é igual: crie outro, `new Set(antigo)`, e mude o novo. Se o caminho tem quatro andares, o problema costuma ser a forma do estado: achate-a.",
             "With `Set` and `Map` it is the same: create another, `new Set(old)`, and change the new one. If the path has four levels, the problem is usually the shape of the state: flatten it.")],
            quem="lumen", **T("""
type Pedido = { cliente: string; endereco: { rua: string; cidade: string } };

const mudarCidade = (pedido: Pedido, cidade: string): Pedido => ({
  ...pedido,
  endereco: { ...pedido.endereco, cidade },
});
""".replace("mudarCidade", "«mudarCidade|changeCity»").replace("rua", "«rua|street»"))),
    ], [
        classificar(("`pecas` é estado, uma lista de objetos. Cada troca está certa?", "`pieces` is state, a list of objects. Is each change right?"),
                    [("novo", "Entrega algo novo", "Hands over something new"), ("mexe", "Corrompe o estado", "Corrupts the state")], [
            ("`setPecas([...pecas, nova])`", "`setPieces([...pieces, added])`", "novo", "Lista nova, com os mesmos itens e mais um.", "A new list, with the same items plus one."),
            ("`const c = [...pecas]; c[0].aceso = true; setPecas(c)`", "`const c = [...pieces]; c[0].lit = true; setPieces(c)`", "mexe", "A lista é nova, mas `c[0]` é o mesmo objeto do estado antigo.", "The list is new, but `c[0]` is the same object as in the old state."),
            ("`setPecas(pecas.filter(p => p.id !== id))`", "`setPieces(pieces.filter(p => p.id !== id))`", "novo", "`filter` devolve uma lista nova.", "`filter` returns a new list."),
            ("`setPecas(pecas.reverse())`", "`setPieces(pieces.reverse())`", "mexe", "`reverse` vira a própria lista e devolve ela mesma: o React nem desenha.", "`reverse` flips the list itself and returns it: React does not even draw."),
            ("`setPecas(pecas.with(0, { ...pecas[0], aceso: true }))`", "`setPieces(pieces.with(0, { ...pieces[0], lit: true }))`", "novo", "`with` devolve uma cópia com aquela posição trocada, e o item também é novo.", "`with` returns a copy with that position replaced, and the item is new too."),
            ("`pecas.length = 0; setPecas([])`", "`pieces.length = 0; setPieces([])`", "mexe", "A troca seria boa, mas a linha de antes já esvaziou a foto antiga.", "The change would be fine, but the line before it already emptied the old snapshot.")],
                    [("Siga cada objeto: ele nasceu agora ou já estava no estado?", "Follow each object: was it born now, or was it already in state?"), ("Alguns métodos devolvem uma lista nova; outros mexem na própria.", "Some methods return a new list; others change the list itself."), ("Corrompem: `c[0].aceso = true`, `reverse()` e `length = 0`.", "These corrupt it: `c[0].lit = true`, `reverse()` and `length = 0`.")],
                    ("Se declarar o estado como `useState<readonly Peca[]>`, o compilador pega dois dos três. O de dentro do item só com campos `readonly`.", "If you declare the state as `useState<readonly Piece[]>`, the compiler catches two of the three. The one inside the item needs `readonly` fields.")),
        codigo(("Escreva as três trocas do estado da janela, sem mexer no que recebem: `alternar(paineis, id)` acende ou apaga aquele painel; `pintar(paineis, id, cor)` muda `vidro.cor`; `marcar(ids, id)` recebe um `ReadonlySet`, e devolve outro com o `id` incluído ou, se já estava, retirado. Painel que não mudou continua **o mesmo objeto**.",
                "Write the three changes to the window's state, without touching what they receive: `toggle(panes, id)` turns that pane on or off; `paint(panes, id, color)` changes `glass.color`; `mark(ids, id)` takes a `ReadonlySet` and returns another with the `id` added or, if it was there, removed. A pane that did not change stays **the same object**."), """
export type Painel = { id: string; aceso: boolean; vidro: { cor: string; altura: number } };

export function alternar(paineis: Painel[], id: string): Painel[] {
  const painel = paineis.find((p) => p.id === id);
  if (painel) painel.aceso = !painel.aceso;
  return paineis;
}

export function pintar(paineis: Painel[], id: string, cor: string): Painel[] {
  return paineis;
}

export function marcar(ids: Set<string>, id: string): Set<string> {
  ids.add(id);
  return ids;
}
""".replace("pintar", "«pintar|paint»"), """
export type Painel = { id: string; aceso: boolean; vidro: { cor: string; altura: number } };

export function alternar(paineis: readonly Painel[], id: string): Painel[] {
  return paineis.map((p) => (p.id === id ? { ...p, aceso: !p.aceso } : p));
}

export function pintar(paineis: readonly Painel[], id: string, cor: string): Painel[] {
  return paineis.map((p) => (p.id === id ? { ...p, vidro: { ...p.vidro, cor } } : p));
}

export function marcar(ids: ReadonlySet<string>, id: string): Set<string> {
  const novas = new Set(ids);
  if (!novas.delete(id)) novas.add(id);
  return novas;
}
""".replace("pintar", "«pintar|paint»"), [("tipo", "declare const _p: readonly Painel[]; declare const _s: ReadonlySet<string>;\nalternar(_p, 'a'); «pintar|paint»(_p, 'a', 'x'); marcar(_s, 'a');", "Receba `readonly Painel[]` e `ReadonlySet<string>`: o tipo promete que você não mexe.", "Take `readonly Pane[]` and `ReadonlySet<string>`: the type promises you will not touch them."),
      ("teste", "const l = [{ id: 'a', aceso: false, vidro: { cor: 'x', altura: 1 } }, { id: 'b', aceso: true, vidro: { cor: 'y', altura: 2 } }]; const r = alternar(l, 'a'); expect(r.map(p => p.aceso)).toEqual([true, true]); expect(l[0].aceso).toBe(false); expect(r).not.toBe(l);", "`alternar` acende o painel na lista nova, e a antiga continua apagada.", "`toggle` lights the pane in the new list, and the old one stays off."),
      ("teste", "const l = [{ id: 'a', aceso: false, vidro: { cor: 'x', altura: 1 } }, { id: 'b', aceso: true, vidro: { cor: 'y', altura: 2 } }]; expect(alternar(l, 'a')[1]).toBe(l[1]); expect(«pintar|paint»(l, 'a', 'z')[1]).toBe(l[1]);", "O painel que não mudou precisa ser o **mesmo** objeto: copie só o que mudou.", "The pane that did not change must be the **same** object: copy only what changed."),
      ("teste", "const l = [{ id: 'a', aceso: false, vidro: { cor: 'x', altura: 1 } }]; const r = «pintar|paint»(l, 'a', 'z'); expect(r[0]).toEqual({ id: 'a', aceso: false, vidro: { cor: 'z', altura: 1 } }); expect(l[0].vidro.cor).toBe('x');", "`pintar` muda a cor na cópia e guarda a altura. A cor antiga não pode mudar: copie também o `vidro`.", "`paint` changes the colour in the copy and keeps the height. The old colour must not change: copy the `glass` too."),
      ("teste", "const s = new Set(['a']); const r = marcar(s, 'b'); expect([...r]).toEqual(['a', 'b']); expect([...s]).toEqual(['a']); expect([...marcar(r, 'a')]).toEqual(['b']);", "`marcar` devolve um conjunto novo: inclui o que não estava e tira o que estava.", "`mark` returns a new set: it adds what was not there and removes what was.")],
               [("Quantos andares há entre a lista e `cor`?", "How many levels are there between the list and `color`?"), ("`map`, com `p.id === id ? cópia : p`. A cópia de `pintar` tem um espalhamento por andar.", "`map`, with `p.id === id ? copy : p`. The copy in `paint` has one spread per level."), ("`{ ...p, vidro: { ...p.vidro, cor } }`; e em `marcar`: `const n = new Set(ids); if (!n.delete(id)) n.add(id); return n;`", "`{ ...p, glass: { ...p.glass, color } }`; and in `mark`: `const n = new Set(ids); if (!n.delete(id)) n.add(id); return n;`")],
               ("Guardar o mesmo objeto quando nada mudou é o que permite ao React pular o que está igual.", "Keeping the same object when nothing changed is what lets React skip what is unchanged."), pecas=["paineis.map(", "{ ...p, aceso: !p.aceso }", "{ ...p.vidro, cor }", "new Set(ids)"]),
        escolha(("O botão “desfazer” volta para uma lista que já tem a mudança nova. O histórico guarda `[...historico, paineis]` a cada troca. Onde está o defeito?", "The “undo” button goes back to a list that already has the new change. The history stores `[...history, panes]` on each change. Where is the defect?"), [
            op("Alguma troca altera o painel no lugar, e o histórico guarda o mesmo objeto", "Some change alters the pane in place, and the history holds the same object", "Isso. O histórico guarda referências. Mexeu no objeto, mexeu no passado.", "Yes. The history holds references. Touch the object and you touch the past.", ok=True),
            op("Falta usar `structuredClone` em cada lista antes de guardar no histórico", "Each list needs `structuredClone` before going into the history", "Esconde o defeito a um custo alto: tudo vira objeto novo, e o React desenha tudo de novo.", "It hides the defect at a high price: everything becomes a new object, and React redraws it all."),
            op("O histórico devia ser um `useRef`, porque o estado guarda só um valor", "The history should be a `useRef`, because state keeps only one value", "Estado guarda uma lista sem problema.", "State holds a list with no problem."),
            op("O React atualiza as fotos antigas quando o estado muda outra vez", "React updates old snapshots when state changes again", "O React nunca toca nelas. Quem tocou foi o nosso código.", "React never touches them. Our code did.")],
                [("O que o histórico guarda: cópias ou setas para os mesmos objetos?", "What does the history hold: copies or arrows to the same objects?"), ("Quem poderia ter mudado um objeto que já estava lá?", "Who could have changed an object that was already there?"), ("Uma troca como `painel.aceso = true` em algum lugar.", "A change like `pane.lit = true` somewhere.")],
                ("Com trocas imutáveis, desfazer é só guardar as versões. Você vai fazer isso na missão.", "With immutable changes, undo is just keeping the versions. You will do it in the mission."), quem="rosa"),
    ], ("Estado novo é objeto novo, em cada andar do caminho que mudou.", "New state means a new object, at every level of the path that changed.")),

    licao(("Guarde só o essencial", "Keep only the essentials"), 11, [
        ideia(("Estado derivado", "Derived state"), [
            ("Se dá para **calcular** a partir das props ou de outro estado, não guarde. `filtradas`, `total` e `temErro` são contas. Guardar uma cópia é prometer atualizá-la em todo lugar, para sempre.",
             "If you can **compute** it from props or other state, do not store it. `filtered`, `total` and `hasError` are calculations. Storing a copy means promising to update it everywhere, forever."),
            ("Sinal de alerta: um `useEffect` que só chama `setAlgo` quando outra coisa muda. Isso desenha a tela duas vezes, e na primeira ela mente. Calcule no render.",
             "A warning sign: a `useEffect` that only calls `setSomething` when something else changes. That draws the screen twice, and the first time it lies. Compute it while rendering.")],
            termo=(("Estado derivado", "Derived state"), ("Um valor que se calcula do que já existe. Não precisa ser guardado.", "A value computed from what already exists. It need not be stored."))),
        ideia(("Quem é o dono?", "Who owns it?"), [
            ("Dois componentes precisam do mesmo dado? O estado **sobe** para o pai mais próximo dos dois. Desce como prop, e a mudança sobe por uma função: `aoMudar: (id: string) => void`.",
             "Do two components need the same data? The state is **lifted** to their closest shared parent. It comes down as a prop, and the change goes up through a function: `onChange: (id: string) => void`."),
            ("E guarde o `id` da peça escolhida, não a peça. Se a lista atualizar, um objeto copiado fica velho; o `id` continua achando o certo.",
             "And store the chosen piece's `id`, not the piece. If the list updates, a copied object goes stale; the `id` still finds the right one.")],
            quem="rosa"),
    ], [
        classificar(("Uma tela de catálogo com busca. O que precisa ser estado?", "A catalogue screen with search. What needs to be state?"),
                    [("estado", "Precisa guardar", "Must be stored"), ("conta", "Dá para calcular", "Can be computed")], [
            ("O texto digitado na busca", "The text typed in the search", "estado", "Só a pessoa sabe. Não vem de nenhum outro dado.", "Only the person knows it. It comes from no other data."),
            ("As peças que combinam com a busca", "The pieces that match the search", "conta", "Peças mais texto: um `filter` no render.", "Pieces plus text: a `filter` while rendering."),
            ("O `id` da peça escolhida", "The chosen piece's `id`", "estado", "É uma decisão da pessoa.", "It is the person's decision."),
            ("O nome da peça escolhida", "The chosen piece's name", "conta", "Ache pelo `id` na lista.", "Find it in the list by `id`."),
            ("Se o botão “Limpar” fica desabilitado", "Whether the “Clear” button is disabled", "conta", "`busca === ''` já responde.", "`query === ''` already answers."),
            ("Se o painel de filtros está aberto", "Whether the filter panel is open", "estado", "Um clique abriu, e nada mais na tela diz isso.", "A click opened it, and nothing else on screen says so.")],
                    [("Se apagasse este dado, daria para refazê-lo com os outros?", "If you deleted this data, could you rebuild it from the rest?"), ("Decisões e digitação são estado.", "Decisions and typing are state."), ("Calculáveis: a lista filtrada, o nome e o botão desabilitado.", "Computable: the filtered list, the name and the disabled button.")],
                    ("Três estados pequenos, e a tela inteira sai deles.", "Three small states, and the whole screen comes from them.")),
        codigo(("Este catálogo guarda quatro estados e se contradiz: adicionar uma peça não atualiza a lista filtrada. Deixe só `pecas`, `busca` e `escolhidaId`. A busca ignora maiúsculas. Mostre `2 de 3 peças` e a peça escolhida, que some se for filtrada para fora.",
                "This catalogue stores four states and contradicts itself: adding a piece does not update the filtered list. Keep only `pieces`, `query` and `chosenId`. The search ignores case. Show `2 of 3 pieces` and the chosen piece, which disappears if it is filtered out."), """
import { useState } from 'react';

type Peca = { id: string; nome: string };

export function Catalogo({ iniciais }: { iniciais: Peca[] }) {
  const [pecas, setPecas] = useState(iniciais);
  const [busca, setBusca] = useState('');
  const [filtradas, setFiltradas] = useState(iniciais);
  const [escolhida, setEscolhida] = useState<Peca | null>(null);

  return (
    <section>
      <label>«Buscar|Search» <input value={busca} onChange={(e) => {
        setBusca(e.target.value);
        setFiltradas(pecas.filter((p) => p.nome.includes(e.target.value)));
      }} /></label>
      <p role="status">{filtradas.length} «de|of» {pecas.length} «peças|pieces»</p>
      <ul>
        {filtradas.map((p) => <li key={p.id}><button type="button" onClick={() => setEscolhida(p)}>{p.nome}</button></li>)}
      </ul>
      <button type="button" onClick={() => setPecas([...pecas, { id: `n${pecas.length}`, nome: '«Nova lua|New moon»' }])}>«Adicionar|Add»</button>
      {escolhida && <p>«Escolhida|Chosen»: {escolhida.nome}</p>}
    </section>
  );
}

export const Mostra = () => <Catalogo iniciais={[{ id: 'a', nome: '«Lua|Moon»' }, { id: 'b', nome: '«Sol|Sun»' }]} />;
""".replace("Catalogo", "«Catalogo|Catalogue»").replace("iniciais", "«iniciais|initial»"), """
import { useState } from 'react';

type Peca = { id: string; nome: string };

export function Catalogo({ iniciais }: { iniciais: Peca[] }) {
  const [pecas, setPecas] = useState(iniciais);
  const [busca, setBusca] = useState('');
  const [escolhidaId, setEscolhidaId] = useState<string | null>(null);

  const filtradas = pecas.filter((p) => p.nome.toLowerCase().includes(busca.toLowerCase()));
  const escolhida = filtradas.find((p) => p.id === escolhidaId);

  return (
    <section>
      <label>«Buscar|Search» <input value={busca} onChange={(e) => setBusca(e.target.value)} /></label>
      <p role="status">{filtradas.length} «de|of» {pecas.length} «peças|pieces»</p>
      <ul>
        {filtradas.map((p) => <li key={p.id}><button type="button" onClick={() => setEscolhidaId(p.id)}>{p.nome}</button></li>)}
      </ul>
      <button type="button" onClick={() => setPecas([...pecas, { id: `n${pecas.length}`, nome: '«Nova lua|New moon»' }])}>«Adicionar|Add»</button>
      {escolhida && <p>«Escolhida|Chosen»: {escolhida.nome}</p>}
    </section>
  );
}

export const Mostra = () => <Catalogo iniciais={[{ id: 'a', nome: '«Lua|Moon»' }, { id: 'b', nome: '«Sol|Sun»' }]} />;
""".replace("Catalogo", "«Catalogo|Catalogue»").replace("iniciais", "«iniciais|initial»"), [
        ("teste", "render(<Mostra />); await user.click(screen.getByRole('button', { name: '«Adicionar|Add»' })); expect(screen.getAllByRole('listitem')).toHaveLength(3); expect(screen.getByRole('status')).toHaveTextContent('3 «de|of» 3');", "Ao adicionar, a peça nova precisa aparecer na lista. Calcule `filtradas` no render, em vez de guardar.", "On adding, the new piece must appear in the list. Compute `filtered` while rendering instead of storing it."),
        ("teste", "render(<Mostra />); await user.type(screen.getByRole('textbox'), '«LU|MOO»'); expect(screen.getAllByRole('listitem')).toHaveLength(1); expect(screen.getByRole('status')).toHaveTextContent('1 «de|of» 2');", "Buscar em maiúsculas precisa achar a Lua: compare tudo em minúsculas.", "Searching in upper case must find the Moon: compare everything in lower case."),
        ("teste", "render(<Mostra />); await user.type(screen.getByRole('textbox'), '«lu|moo»'); await user.click(screen.getByRole('button', { name: '«Adicionar|Add»' })); expect(screen.getByRole('status')).toHaveTextContent('2 «de|of» 3');", "Com a busca ativa, a peça nova que combina também entra: `2 de 3`.", "With an active search, a new matching piece gets in too: `2 of 3`."),
        ("teste", "const { container } = render(<Mostra />); await user.click(screen.getByRole('button', { name: '«Sol|Sun»' })); expect(container).toHaveTextContent('«Escolhida: Sol|Chosen: Sun»'); await user.type(screen.getByRole('textbox'), '«lu|moo»'); expect(container).not.toHaveTextContent('«Escolhida|Chosen»:');", "A escolhida que saiu do filtro precisa sumir da tela. Guarde o `id` e procure em `filtradas`.", "A chosen piece filtered out must leave the screen. Store the `id` and look it up in `filtered`."),
        ("!texto", r"useEffect", "Não precisa de `useEffect`: é uma conta, faça no render.", "No `useEffect` needed: it is a calculation, do it while rendering.")],
               [("Quais dos quatro estados saem dos outros por conta?", "Which of the four states can be computed from the others?"), ("`filtradas` vira uma `const` no meio do componente. A escolhida vira um `find`.", "`filtered` becomes a `const` in the middle of the component. The chosen one becomes a `find`."), ("`const filtradas = pecas.filter(p => p.nome.toLowerCase().includes(busca.toLowerCase())); const escolhida = filtradas.find(p => p.id === escolhidaId);`", "`const filtered = pieces.filter(p => p.name.toLowerCase().includes(query.toLowerCase())); const chosen = filtered.find(p => p.id === chosenId);`")],
               ("Menos um estado, menos um lugar para esquecer. E agora ela não tem como se contradizer.", "One state fewer, one place fewer to forget. And now it has no way to contradict itself."), pecas=["const filtradas = pecas.filter(", ".toLowerCase()", "filtradas.find("], react=True),
        escolha(("`<Editor peca={peca} />` faz `useState(peca.nome)`. Ao escolher outra peça, o campo continua com o nome da anterior. Qual é o conserto mais simples?", "`<Editor piece={piece} />` does `useState(piece.name)`. On choosing another piece, the field keeps the previous one's name. What is the simplest fix?"), [
            op("Dar uma chave: `<Editor key={peca.id} peca={peca} />`", "Give it a key: `<Editor key={piece.id} piece={piece} />`", "Isso. Outra chave é outro componente: o estado nasce de novo com a peça nova.", "Yes. Another key means another component: the state is born again with the new piece.", ok=True),
            op("Um `useEffect` que chama `setNome` sempre que a prop `peca` muda", "A `useEffect` calling `setName` whenever the `piece` prop changes", "Funciona com um render errado no meio, e apaga o que a pessoa digitou se a mesma peça vier atualizada.", "It works with one wrong render in between, and wipes what the person typed if the same piece arrives updated."),
            op("Trocar `useState(peca.nome)` por `useState(() => peca.nome)`", "Swap `useState(piece.name)` for `useState(() => piece.name)`", "A função também só é usada no primeiro render.", "The function is also used only on the first render."),
            op("Ler `peca.nome` direto e não ter estado nenhum no editor", "Read `piece.name` directly and keep no state in the editor", "Aí não dá para guardar o rascunho enquanto a pessoa digita.", "Then there is nowhere to keep the draft while the person types.")],
                [("Quantas vezes o valor inicial de `useState` é usado?", "How many times is `useState`'s initial value used?"), ("Uma: quando o componente nasce. Como fazê-lo nascer de novo?", "Once: when the component is born. How do you make it be born again?"), ("Mudando a `key`.", "By changing the `key`.")],
                ("A `key` não serve só para listas: ela diz quem é quem.", "A `key` is not just for lists: it says who is who."), quem="lumen"),
    ], ("Se dá para calcular, não guarde. E guarde o `id`, não a cópia.", "If you can compute it, do not store it. And store the `id`, not the copy."), quem="rosa"),

    licao(("Um lugar para as regras", "One place for the rules"), 12, [
        ideia(("Reducer", "Reducer"), [
            ("Quando várias trocas mexem no mesmo estado, junte as regras numa função pura: `(estado, acao) => estado novo`. A tela só diz **o que aconteceu**; o reducer decide o que muda.",
             "When several changes touch the same state, gather the rules in a pure function: `(state, action) => new state`. The screen only says **what happened**; the reducer decides what changes."),
            ("As ações são uma união discriminada. O compilador cobra o campo certo em cada `dispatch`, e o retorno anotado cobra cada caso: se um ficar de fora, a função pode terminar sem devolver nada, e isso não compila.",
             "Actions are a discriminated union. The compiler demands the right field in each `dispatch`, and the annotated return demands every case: leave one out and the function may end without returning anything, which does not compile.")],
            termo=(("Reducer", "Reducer"), ("Uma função pura que recebe o estado e uma ação e devolve o próximo estado.", "A pure function that takes the state and an action and returns the next state."))),
        ideia(("useReducer na tela", "useReducer on screen"), [
            ("No componente, `useReducer(reduzir, inicial)` toma o lugar do `useState`. Ele devolve o par **estado e `dispatch`**. `dispatch(acao)` põe a ação na fila; o React chama o seu reducer e, se voltar um estado diferente, desenha de novo.",
             "In the component, `useReducer(reducer, initial)` takes the place of `useState`. It returns the pair **state and `dispatch`**. `dispatch(action)` queues the action; React calls your reducer and, if a different state comes back, draws again."),
            ("Os tipos saem todos do reducer: não precisa anotar nada na chamada.",
             "All the types come from the reducer: there is nothing to annotate in the call.")],
            quem="rosa", **T("""
import { useReducer } from 'react';

type Acao = { tipo: 'subir' } | { tipo: 'zerar' };

function reduzir(brilho: number, acao: Acao): number {
  switch (acao.tipo) {
    case 'subir': return Math.min(10, brilho + 1);
    case 'zerar': return 0;
  }
}

export function Lampada() {
  const [brilho, dispatch] = useReducer(reduzir, 0);
  return (
    <p>
      {brilho} <button type="button" onClick={() => dispatch({ tipo: 'subir' })}>+</button>
      <button type="button" onClick={() => dispatch({ tipo: 'zerar' })}>«Zerar|Reset»</button>
    </p>
  );
}
""".replace("subir", "«subir|raise»").replace("'zerar'", "'«zerar|reset»'").replace("Lampada", "«Lampada|Lamp»"), react=True)),
        ideia(("Testar sem tela", "Test without a screen"), [
            ("O reducer não sabe que o React existe. Você testa com um valor de entrada e um de saída, sem clicar em nada, em milésimos de segundo.",
             "The reducer does not know React exists. You test it with a value in and a value out, clicking nothing, in milliseconds."),
            ("Vale a pena quando há regras. Para um interruptor sozinho, `useState` diz a mesma coisa com menos linhas.",
             "It pays off when there are rules. For a lone switch, `useState` says the same with fewer lines.")],
            quem="lumen", **T("""
type Acao = { tipo: 'subir' } | { tipo: 'ajustar'; brilho: number };

function reduzir(brilho: number, acao: Acao): number {
  switch (acao.tipo) {
    case 'subir': return Math.min(10, brilho + 1);
    case 'ajustar': return acao.brilho;
  }
}

const depois = [{ tipo: 'subir' } as const, { tipo: 'subir' } as const].reduce(reduzir, 0); // 2
""".replace("subir", "«subir|raise»").replace("ajustar", "«ajustar|set»").replace("depois", "«depois|after»"))),
    ], [
        linha(("Um destes `dispatch` o compilador recusa. Qual?", "The compiler refuses one of these `dispatch` calls. Which?"), """
type Acao =
  | { tipo: 'alternar'; id: string }
  | { tipo: 'pintar'; id: string; cor: 'azul' | 'rubi' }
  | { tipo: 'limpar' };
declare function dispatch(acao: Acao): void;
declare const cor: string;

dispatch({ tipo: 'alternar', id: 'V-1' });
dispatch({ tipo: 'pintar', id: 'V-1', cor: 'rubi' });
dispatch({ tipo: 'limpar' });
dispatch({ tipo: 'pintar', id: 'V-1', cor });
""".replace("pintar", "«pintar|paint»"), 11, "Type 'string' is not assignable to type '\"azul\" | \"rubi\"'.",
              [("Para cada linha, ache o caso da união e confira os campos.", "For each line, find the union's case and check the fields."), ("Que tipo tem a variável `cor` da linha 6?", "Which type does the `color` variable from line 6 have?"), ("`string` pode ser qualquer texto; a ação aceita dois.", "`string` can be any text; the action accepts two.")],
              ("O valor pode até ser `'rubi'` na hora. O compilador só tem o tipo, e o tipo permite `'roxo'`. Prove antes, como no mundo 4.", "The value may even be `'ruby'` at the time. The compiler only has the type, and the type allows `'purple'`. Prove it first, as in world 4."),
              fbs={9: ("`'rubi'` escrito ali é um literal da união.", "`'ruby'` written there is a literal from the union."), 10: ("`limpar` não leva mais nada.", "`clear` carries nothing else.")}, erra=2322),
        codigo(("Escreva o reducer do carrinho do ateliê. `adicionar` soma 1 (ou cria com quantidade 1); `mudar` põe a quantidade pedida, e quantidade 0 ou menor **remove**; `limpar` esvazia. Uma ação que não muda nada devolve **o mesmo estado**. Escreva o tipo `Acao` também.",
                "Write the workshop's basket reducer. `add` adds 1 (or creates it with quantity 1); `change` sets the requested quantity, and a quantity of 0 or below **removes** it; `clear` empties it. An action that changes nothing returns **the same state**. Write the `Action` type as well."), """
export type Item = { codigo: string; quantidade: number };
export type Acao = { tipo: string; codigo?: string; quantidade?: number };

export function reduzir(itens: readonly Item[], acao: Acao): readonly Item[] {
  return itens;
}
""", """
export type Item = { codigo: string; quantidade: number };
export type Acao =
  | { tipo: 'adicionar'; codigo: string }
  | { tipo: 'mudar'; codigo: string; quantidade: number }
  | { tipo: 'limpar' };

export function reduzir(itens: readonly Item[], acao: Acao): readonly Item[] {
  switch (acao.tipo) {
    case 'adicionar': {
      const atual = itens.find((i) => i.codigo === acao.codigo);
      if (!atual) return [...itens, { codigo: acao.codigo, quantidade: 1 }];
      return itens.map((i) => (i === atual ? { ...i, quantidade: i.quantidade + 1 } : i));
    }
    case 'mudar': {
      const atual = itens.find((i) => i.codigo === acao.codigo);
      if (!atual || atual.quantidade === acao.quantidade) return itens;
      if (acao.quantidade <= 0) return itens.filter((i) => i !== atual);
      return itens.map((i) => (i === atual ? { ...i, quantidade: acao.quantidade } : i));
    }
    case 'limpar':
      return itens.length === 0 ? itens : [];
  }
}
""", [("tipo", "// @ts-expect-error\nconst _a: Acao = { tipo: 'mudar', codigo: 'a' };\n// @ts-expect-error\nconst _b: Acao = { tipo: '«voar|fly»' };\nconst _c: Acao[] = [{ tipo: 'limpar' }, { tipo: 'adicionar', codigo: 'a' }, { tipo: 'mudar', codigo: 'a', quantidade: 1 }];", "`Acao` precisa ser uma união de três casos, cada um com os próprios campos obrigatórios.", "`Action` must be a union of three cases, each with its own required fields."),
      ("teste", "const e: Item[] = [{ codigo: 'a', quantidade: 1 }]; expect(reduzir(e, { tipo: 'adicionar', codigo: 'a' })).toEqual([{ codigo: 'a', quantidade: 2 }]); expect(reduzir(e, { tipo: 'adicionar', codigo: 'b' })).toEqual([{ codigo: 'a', quantidade: 1 }, { codigo: 'b', quantidade: 1 }]); expect(e).toEqual([{ codigo: 'a', quantidade: 1 }]);", "`adicionar` soma 1 ao que existe ou cria com 1, sem mexer no estado antigo.", "`add` adds 1 to what exists or creates it with 1, without touching the old state."),
      ("teste", "const e: Item[] = [{ codigo: 'a', quantidade: 1 }, { codigo: 'b', quantidade: 2 }]; expect(reduzir(e, { tipo: 'mudar', codigo: 'a', quantidade: 5 })[0]).toEqual({ codigo: 'a', quantidade: 5 }); expect(reduzir(e, { tipo: 'mudar', codigo: 'a', quantidade: 0 })).toEqual([{ codigo: 'b', quantidade: 2 }]); expect(reduzir(e, { tipo: 'mudar', codigo: 'a', quantidade: -3 })).toHaveLength(1);", "`mudar` para 5 dá 5; para 0 ou negativo, o item sai.", "`change` to 5 gives 5; to 0 or negative, the item goes."),
      ("teste", "const e: Item[] = [{ codigo: 'a', quantidade: 1 }]; expect(reduzir(e, { tipo: 'mudar', codigo: 'z', quantidade: 3 })).toBe(e); expect(reduzir(e, { tipo: 'mudar', codigo: 'a', quantidade: 1 })).toBe(e);", "Código desconhecido, ou a mesma quantidade: devolva o **mesmo** estado, para o React nem desenhar.", "Unknown code, or the same quantity: return the **same** state, so React does not even draw."),
      ("teste", "expect(reduzir([{ codigo: 'a', quantidade: 1 }], { tipo: 'limpar' })).toEqual([]); const v: Item[] = []; expect(reduzir(v, { tipo: 'limpar' })).toBe(v);", "`limpar` esvazia, e um carrinho já vazio continua o mesmo.", "`clear` empties it, and an already empty basket stays the same.")],
               [("Escreva a união primeiro: o `switch` se completa sozinho.", "Write the union first: the `switch` fills itself in."), ("Em cada caso, ache o item com `find` e pense: existe? muda alguma coisa?", "In each case, find the item with `find` and think: does it exist? does anything change?"), ("Em `mudar`: se não achou ou é igual, `return itens`; se `quantidade <= 0`, `filter`; senão, `map` com cópia.", "In `change`: if not found or equal, `return items`; if `quantity <= 0`, `filter`; otherwise, `map` with a copy.")],
               ("As regras do carrinho num lugar só, sem React, e testáveis em milissegundos.", "The basket's rules in one place, with no React, and testable in milliseconds."), pecas=["switch (acao.tipo)", "itens.find(", "itens.filter(", "{ ...i, quantidade:"]),
        escolha(("Um componente tem `aberto` e `busca`, dois `useState` que nunca mudam juntos. A colega sugere um `useReducer` “para ficar profissional”. O que você acha?", "A component has `open` and `query`, two `useState`s that never change together. A colleague suggests a `useReducer` “to look professional”. What do you think?"), [
            op("Deixar como está: não há regra comum para juntar", "Leave it as it is: there is no shared rule to gather", "Isso. Reducer paga o próprio custo quando várias ações mexem no mesmo estado.", "Yes. A reducer pays for itself when several actions touch the same state.", ok=True),
            op("Trocar, porque o reducer evita renders que o `useState` faria", "Switch, because a reducer avoids renders `useState` would cause", "Os dois desenham igual: quando o estado muda.", "Both draw alike: when the state changes."),
            op("Trocar, porque com dois estados os tipos deixam de ser conferidos", "Switch, because with two states the types stop being checked", "Cada `useState` tem o próprio tipo, conferido do mesmo jeito.", "Each `useState` has its own type, checked just the same."),
            op("Juntar os dois num objeto só, que é o meio do caminho entre eles", "Merge the two into one object, which is halfway between them", "Aí mudar um exige copiar o outro, sem ganhar nada.", "Then changing one means copying the other, for no gain.")],
                [("Que regra envolve os dois ao mesmo tempo?", "Which rule involves both at once?"), ("Nenhuma. O que o reducer juntaria?", "None. What would the reducer gather?"), ("Nada: dois `useState` contam a história em duas linhas.", "Nothing: two `useState`s tell the story in two lines.")],
                ("Ferramenta maior não é sinal de código melhor.", "A bigger tool is not a sign of better code."), quem="rosa"),
    ], ("A tela conta o que aconteceu; o reducer decide o que muda. E ele se testa sem tela.", "The screen says what happened; the reducer decides what changes. And it can be tested with no screen."), quem="lumen"),
]

_estado = """
export type Painel = { id: string; nome: string; aceso: boolean };
export type Vitral = { paineis: readonly Painel[]; selecionadas: ReadonlySet<string> };
"""
_acao = """
export type Acao =
  | { tipo: 'alternar'; id: string }
  | { tipo: 'marcar'; id: string }
  | { tipo: 'acender' }
  | { tipo: 'apagar' };
"""
_reduzir = _estado + _acao + """
export function reduzir(vitral: Vitral, acao: Acao): Vitral {
  const luz = (aceso: boolean): Vitral => ({
    paineis: vitral.paineis.map((p) => (vitral.selecionadas.has(p.id) && p.aceso !== aceso ? { ...p, aceso } : p)),
    selecionadas: new Set(),
  });
  switch (acao.tipo) {
    case 'alternar':
      return { ...vitral, paineis: vitral.paineis.map((p) => (p.id === acao.id ? { ...p, aceso: !p.aceso } : p)) };
    case 'marcar': {
      const selecionadas = new Set(vitral.selecionadas);
      if (!selecionadas.delete(acao.id)) selecionadas.add(acao.id);
      return { ...vitral, selecionadas };
    }
    case 'acender':
      return luz(true);
    case 'apagar':
      return luz(false);
  }
}
"""
DESAFIO = licao(("Acender a rosácea", "Light the rose window"), 22, [], [
    codigo(("Comece pelas regras, sem tela. `alternar` acende ou apaga um painel; `marcar` põe ou tira da seleção; `acender` e `apagar` valem para **todas as selecionadas** e depois limpam a seleção. Nada do estado recebido pode mudar.",
            "Start with the rules, with no screen. `toggle` turns one pane on or off; `mark` adds to or removes from the selection; `turnOn` and `turnOff` apply to **every selected pane** and then clear the selection. Nothing in the state received may change."), _estado + _acao + """
export function reduzir(vitral: Vitral, acao: Acao): Vitral {
  return vitral;
}
""", _reduzir, [
        ("teste", "const v: Vitral = { paineis: [{ id: 'a', nome: 'A', aceso: false }, { id: 'b', nome: 'B', aceso: true }], selecionadas: new Set(['a']) }; const r = reduzir(v, { tipo: 'alternar', id: 'b' }); expect(r.paineis.map(p => p.aceso)).toEqual([false, false]); expect([...r.selecionadas]).toEqual(['a']); expect(v.paineis[1].aceso).toBe(true);", "`alternar` troca só aquele painel, guarda a seleção e não mexe no estado antigo.", "`toggle` flips only that pane, keeps the selection and leaves the old state alone."),
        ("teste", "const v: Vitral = { paineis: [], selecionadas: new Set(['a']) }; const r = reduzir(v, { tipo: 'marcar', id: 'b' }); expect([...r.selecionadas]).toEqual(['a', 'b']); expect([...reduzir(r, { tipo: 'marcar', id: 'a' }).selecionadas]).toEqual(['b']); expect([...v.selecionadas]).toEqual(['a']);", "`marcar` inclui, e na segunda vez retira. Crie um `Set` novo.", "`mark` adds, and the second time removes. Create a new `Set`."),
        ("teste", "const v: Vitral = { paineis: [{ id: 'a', nome: 'A', aceso: false }, { id: 'b', nome: 'B', aceso: true }, { id: 'c', nome: 'C', aceso: false }], selecionadas: new Set(['a', 'b']) }; const r = reduzir(v, { tipo: 'acender' }); expect(r.paineis.map(p => p.aceso)).toEqual([true, true, false]); expect(r.selecionadas.size).toBe(0); expect(v.selecionadas.size).toBe(2);", "`acender` deixa acesas as selecionadas (a que já estava acesa continua), e limpa a seleção.", "`turnOn` leaves the selected ones lit (one already lit stays so), and clears the selection."),
        ("teste", "const v: Vitral = { paineis: [{ id: 'a', nome: 'A', aceso: true }, { id: 'c', nome: 'C', aceso: true }], selecionadas: new Set(['a']) }; const r = reduzir(v, { tipo: 'apagar' }); expect(r.paineis.map(p => p.aceso)).toEqual([false, true]); expect(r.paineis[1]).toBe(v.paineis[1]);", "`apagar` apaga só as selecionadas, e o painel que não mudou continua o mesmo objeto.", "`turnOff` turns off only the selected ones, and an unchanged pane stays the same object.")],
           [("`acender` e `apagar` são a mesma regra com um valor diferente.", "`turnOn` and `turnOff` are the same rule with a different value."), ("Comece por `alternar`, com `map`. Em `marcar`, copie o conjunto.", "Start with `toggle`, using `map`. In `mark`, copy the set."), ("`const luz = (aceso: boolean): Vitral => ({ paineis: vitral.paineis.map(p => vitral.selecionadas.has(p.id) ? { ...p, aceso } : p), selecionadas: new Set() });`", "`const light = (lit: boolean): Glass => ({ panes: glass.panes.map(p => glass.selected.has(p.id) ? { ...p, lit } : p), selected: new Set() });`")],
           ("As regras da luz prontas e conferidas, antes de existir qualquer botão.", "The light's rules are ready and checked, before a single button exists."), quem="lumen"),
    codigo(("Agora a tela, sobre o reducer. Cada painel tem um botão que o acende (`aria-pressed`) e uma caixa `Selecionar Lua`. Em cima, `Acender selecionadas` e `Apagar selecionadas`, desabilitados sem seleção, e um `role=\"status\"` com `1 de 3 acesos`.",
            "Now the screen, on top of the reducer. Each pane has a button that lights it (`aria-pressed`) and a `Select Moon` checkbox. Above, `Turn on selected` and `Turn off selected`, disabled with no selection, and a `role=\"status\"` with `1 of 3 lit`."), {
        "/App.tsx": """
import { useReducer } from 'react';
import { reduzir, type Painel } from './vitral';

export function Rosacea({ iniciais }: { iniciais: readonly Painel[] }) {
  const [vitral, dispatch] = useReducer(reduzir, { paineis: iniciais, selecionadas: new Set<string>() });
  return <ul>{vitral.paineis.map((p) => <li key={p.id}>{p.nome}</li>)}</ul>;
}

export const Mostra = () => (
  <Rosacea iniciais={[{ id: 'a', nome: '«Lua|Moon»', aceso: false }, { id: 'b', nome: '«Sol|Sun»', aceso: true }, { id: 'c', nome: '«Mar|Sea»', aceso: false }]} />
);
""".replace("Rosacea", "«Rosacea|RoseWindow»").replace("iniciais", "«iniciais|initial»"), "/vitral.ts": _reduzir}, {
        "/App.tsx": """
import { useReducer } from 'react';
import { reduzir, type Painel } from './vitral';

export function Rosacea({ iniciais }: { iniciais: readonly Painel[] }) {
  const [vitral, dispatch] = useReducer(reduzir, { paineis: iniciais, selecionadas: new Set<string>() });
  const acesos = vitral.paineis.filter((p) => p.aceso).length;
  const semSelecao = vitral.selecionadas.size === 0;
  return (
    <section>
      <p role="status">{acesos} «de|of» {vitral.paineis.length} «acesos|lit»</p>
      <button type="button" disabled={semSelecao} onClick={() => dispatch({ tipo: 'acender' })}>«Acender selecionadas|Turn on selected»</button>
      <button type="button" disabled={semSelecao} onClick={() => dispatch({ tipo: 'apagar' })}>«Apagar selecionadas|Turn off selected»</button>
      <ul>
        {vitral.paineis.map((p) => (
          <li key={p.id}>
            <button type="button" aria-pressed={p.aceso} onClick={() => dispatch({ tipo: 'alternar', id: p.id })}>{p.nome}</button>
            <label>
              <input type="checkbox" checked={vitral.selecionadas.has(p.id)} onChange={() => dispatch({ tipo: 'marcar', id: p.id })} /> «Selecionar|Select» {p.nome}
            </label>
          </li>
        ))}
      </ul>
    </section>
  );
}

export const Mostra = () => (
  <Rosacea iniciais={[{ id: 'a', nome: '«Lua|Moon»', aceso: false }, { id: 'b', nome: '«Sol|Sun»', aceso: true }, { id: 'c', nome: '«Mar|Sea»', aceso: false }]} />
);
""".replace("Rosacea", "«Rosacea|RoseWindow»").replace("iniciais", "«iniciais|initial»").replace("acesos", "«acesos|litCount»").replace("««acesos|litCount»|lit»", "«acesos|lit»").replace("semSelecao", "«semSelecao|nothingSelected»")}, [
        ("teste", "render(<Mostra />); const b = screen.getByRole('button', { name: '«Lua|Moon»' }); expect(b).toHaveAttribute('aria-pressed', 'false'); await user.click(b); expect(b).toHaveAttribute('aria-pressed', 'true'); expect(screen.getByRole('status')).toHaveTextContent('2 «de|of» 3 «acesos|lit»');", "Clicar em `Lua` acende: `aria-pressed=\"true\"`, e o aviso passa a `2 de 3 acesos`.", "Clicking `Moon` lights it: `aria-pressed=\"true\"`, and the status becomes `2 of 3 lit`."),
        ("teste", "render(<Mostra />); const a = screen.getByRole('button', { name: '«Acender selecionadas|Turn on selected»' }); expect(a).toBeDisabled(); await user.click(screen.getByRole('checkbox', { name: '«Selecionar Lua|Select Moon»' })); expect(a).toBeEnabled(); expect(screen.getByRole('button', { name: '«Lua|Moon»' })).toHaveAttribute('aria-pressed', 'false');", "Marcar `Selecionar Lua` libera os botões de cima, e não acende nada ainda.", "Ticking `Select Moon` enables the buttons above, and lights nothing yet."),
        ("teste", "render(<Mostra />); await user.click(screen.getByRole('checkbox', { name: '«Selecionar Lua|Select Moon»' })); await user.click(screen.getByRole('checkbox', { name: '«Selecionar Mar|Select Sea»' })); await user.click(screen.getByRole('button', { name: '«Acender selecionadas|Turn on selected»' })); expect(screen.getByRole('status')).toHaveTextContent('3 «de|of» 3'); expect(screen.getByRole('checkbox', { name: '«Selecionar Lua|Select Moon»' })).not.toBeChecked();", "Com Lua e Mar marcadas, `Acender selecionadas` dá `3 de 3 acesos` e desmarca as caixas.", "With Moon and Sea ticked, `Turn on selected` gives `3 of 3 lit` and unticks the boxes."),
        ("teste", "const { container } = render(<Mostra />); expect(await _axe(container)).toEqual([]);", "A verificação de acessibilidade achou um problema: cada caixa precisa de rótulo, e cada botão, de nome.", "The accessibility check found a problem: each box needs a label, and each button a name.")],
           [("Quais números da tela são contas? Não crie estado para eles.", "Which numbers on screen are calculated? Do not create state for them."), ("Uma caixa controlada: `checked={vitral.selecionadas.has(p.id)}` e `onChange` com `dispatch`.", "A controlled checkbox: `checked={glass.selected.has(p.id)}` and `onChange` with `dispatch`."), ("`<button type=\"button\" aria-pressed={p.aceso} onClick={() => dispatch({ tipo: 'alternar', id: p.id })}>{p.nome}</button>`", "`<button type=\"button\" aria-pressed={p.lit} onClick={() => dispatch({ kind: 'toggle', id: p.id })}>{p.name}</button>`")],
           ("A tela só conta o que aconteceu. Repare que você não precisou depurar nenhuma regra aqui.", "The screen only says what happened. Notice you did not have to debug a single rule here."), react=True, editaveis=["/App.tsx"], quem="rosa"),
    codigo(("Falta o “desfazer”. Escreva `comHistorico(reduzir)`: recebe qualquer reducer e devolve outro, cujo estado é `{ passado, presente, futuro }` e que entende também `desfazer` e `refazer`. Uma ação nova apaga o futuro. Se o presente não mudou, nada entra no passado.",
            "“Undo” is missing. Write `withHistory(reducer)`: it takes any reducer and returns another, whose state is `{ past, present, future }` and which also understands `undo` and `redo`. A new action clears the future. If the present did not change, nothing enters the past."), """
export type Historico<E> = { passado: readonly E[]; presente: E; futuro: readonly E[] };
export type AcaoHistorico<A> = A | { tipo: 'desfazer' } | { tipo: 'refazer' };

export function comHistorico(reduzir: any) {
  return (h: any, acao: any) => h;
}

type Passo = { tipo: 'somar'; quanto: number };
const conta = comHistorico((n: number, a: Passo) => n + a.quanto);
""".replace("AcaoHistorico", "«AcaoHistorico|HistoryAction»").replace("comHistorico", "«comHistorico|withHistory»").replace("quanto", "«quanto|by»").replace("Passo", "«Passo|Step»").replace("conta", "«conta|sums»"), """
export type Historico<E> = { passado: readonly E[]; presente: E; futuro: readonly E[] };
export type AcaoHistorico<A> = A | { tipo: 'desfazer' } | { tipo: 'refazer' };

export function comHistorico<E, A extends { tipo: string }>(reduzir: (estado: E, acao: A) => E) {
  const ehVolta = (acao: AcaoHistorico<A>): acao is { tipo: 'desfazer' } | { tipo: 'refazer' } => acao.tipo === 'desfazer' || acao.tipo === 'refazer';
  return (h: Historico<E>, acao: AcaoHistorico<A>): Historico<E> => {
    if (ehVolta(acao)) {
      const { passado, presente, futuro } = h;
      if (acao.tipo === 'desfazer') {
        if (passado.length === 0) return h;
        return { passado: passado.slice(0, -1), presente: passado[passado.length - 1], futuro: [presente, ...futuro] };
      }
      if (futuro.length === 0) return h;
      return { passado: [...passado, presente], presente: futuro[0], futuro: futuro.slice(1) };
    }
    const presente = reduzir(h.presente, acao);
    return presente === h.presente ? h : { passado: [...h.passado, h.presente], presente, futuro: [] };
  };
}

type Passo = { tipo: 'somar'; quanto: number };
const conta = comHistorico((n: number, a: Passo) => n + a.quanto);
""".replace("AcaoHistorico", "«AcaoHistorico|HistoryAction»").replace("comHistorico", "«comHistorico|withHistory»").replace("quanto", "«quanto|by»").replace("Passo", "«Passo|Step»").replace("conta", "«conta|sums»").replace("ehVolta", "«ehVolta|isTravel»"), [
        ("tipo", "const _r = «comHistorico|withHistory»((n: number, a: { tipo: 'somar'; q: number }) => n + a.q);\ntype _a = Vale<Igual<ReturnType<typeof _r>, Historico<number>>>;\n// @ts-expect-error\n_r({ passado: [], presente: 0, futuro: [] }, { tipo: '«voar|fly»' });\n_r({ passado: [], presente: 0, futuro: [] }, { tipo: 'desfazer' });", "Troque os `any`: `E` é o estado, `A` a ação. O resultado é `Historico<E>`, e ação desconhecida não compila.", "Replace the `any`s: `E` is the state, `A` the action. The result is `History<E>`, and an unknown action does not compile."),
        ("teste", "const i = { passado: [], presente: 1, futuro: [] }; const a = «conta|sums»(i, { tipo: 'somar', «quanto|by»: 2 }); expect(a).toEqual({ passado: [1], presente: 3, futuro: [] }); expect(i.passado).toHaveLength(0);", "Uma ação guarda o presente no passado: de 1 somando 2, `{ passado: [1], presente: 3, futuro: [] }`.", "An action stores the present in the past: from 1 adding 2, `{ past: [1], present: 3, future: [] }`."),
        ("teste", "const b = «conta|sums»({ passado: [1, 3], presente: 6, futuro: [] }, { tipo: 'desfazer' }); expect(b).toEqual({ passado: [1], presente: 3, futuro: [6] }); expect(«conta|sums»(b, { tipo: 'refazer' })).toEqual({ passado: [1, 3], presente: 6, futuro: [] });", "`desfazer` traz o último do passado e guarda o presente no futuro; `refazer` faz o caminho de volta.", "`undo` brings back the last of the past and stores the present in the future; `redo` goes the other way."),
        ("teste", "const c = «conta|sums»({ passado: [1], presente: 3, futuro: [6, 9] }, { tipo: 'somar', «quanto|by»: 1 }); expect(c).toEqual({ passado: [1, 3], presente: 4, futuro: [] });", "Uma ação nova depois de desfazer apaga o futuro.", "A new action after an undo clears the future."),
        ("teste", "const v = { passado: [], presente: 3, futuro: [] }; expect(«conta|sums»(v, { tipo: 'desfazer' })).toBe(v); expect(«conta|sums»(v, { tipo: 'refazer' })).toBe(v); expect(«conta|sums»(v, { tipo: 'somar', «quanto|by»: 0 })).toBe(v);", "Sem passado, sem futuro ou sem mudança: devolva o mesmo histórico.", "With no past, no future or no change: return the same history.")],
           [("Desenhe três caixas: passado, presente, futuro. Para onde vai cada valor em cada ação?", "Draw three boxes: past, present, future. Where does each value go in each action?"), ("Trate `desfazer` e `refazer` antes; o resto é do reducer recebido. O compilador não separa sozinho uma ação genérica: um predicado (`acao is ...`) ajuda.", "Handle `undo` and `redo` first; the rest belongs to the given reducer. The compiler cannot split a generic action by itself: a predicate (`action is ...`) helps."), ("Desfazer: `{ passado: passado.slice(0, -1), presente: passado[passado.length - 1], futuro: [presente, ...futuro] }`.", "Undo: `{ past: past.slice(0, -1), present: past[past.length - 1], future: [present, ...future] }`.")],
           ("Desfazer para qualquer reducer, em vinte linhas. Só funciona porque nenhuma versão antiga foi alterada.", "Undo for any reducer, in twenty lines. It only works because no old version was ever altered."), quem="lumen"),
], ("Regras puras embaixo, tela fina em cima, e o passado intacto: por isso dá para voltar.", "Pure rules below, a thin screen above, and the past intact: that is why you can go back."), quem="lumen")
