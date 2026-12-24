"""Mundo 08 · Frames: listas, chaves, formulários, erros que se leem e testes pela mão de quem usa."""
from base import P, T, banca, classificar, codigo, encaixe, escolha, glossario, ideia, licao, linha, op, ordenar

glossario({"ocupado": "busy", "anterior": "previous", "novo": "updated", "solta": "release", "falha": "reject", "campos": "fields", "campo": "field", "enviar": "submit", "enviado": "sent", "validar": "validate", "rascunho": "draft", "mudar": "change", "cliente": "customer", "quantidade": "quantity", "prazo": "deadline", "mensagem": "message", "aviso": "notice", "tarefa": "task", "tarefas": "tasks", "feita": "done", "remover": "remove", "adicionar": "add",
           "guardar": "save", "aoEnviar": "onSend", "aoGuardar": "onSave", "limpar": "clear", "peso": "weight", "tentou": "tried", "resposta": "reply", "enviando": "pending", "vazio": "empty", "chave": "key", "novos": "next", "linhas": "rows", "linhaPedido": "orderRow", "email": "email", "senha": "password", "lerPedido": "readOrder", "id": "id", "dica": "hint", "campoTexto": "textField", "recado": "message", "nova": "updated", "certo": "ok", "tipo": "kind", "contador": "counter", "aoMudar": "onChange", "inicial": "initial", "ir": "go", "linha": "row", "linhas": "rows", "alvo": "target", "adicionar": "add", "formulario": "orderForm", "focar": "focusOn", "leitura": "reading", "parte": "part", "marca": "mark", "duplicada": "repeated", "teclado": "keyboard", "marcado": "marked", "reservada": "reserved", "reserva": "booking", "vista": "shown", "mostrar": "show"})

MUNDO = {"numero": "08", "nome": "Frames", "lugar": "m08",
         "titulo": P("Molduras", "Frames"),
         "abertura": P("O formulário é a moldura por onde o pedido entra. Rótulo, teclado, erro que se entende: sem isso, a peça mais bonita não é encomendada.", "The form is the frame an order comes in through. A label, the keyboard, an error that makes sense: without them, the finest piece never gets ordered."),
         "competencia": P("Renderizar listas com identidade estável, tipar formulários, mostrar erros acessíveis com foco no lugar certo e testar pelo que a pessoa percebe", "Render lists with stable identity, type forms, show accessible errors with focus in the right place and test by what the person perceives")}

CONTADOR = """
import { useState } from 'react';

type Props = { inicial?: number; aoMudar: (quantidade: number) => void };

export function Contador({ inicial = 1, aoMudar }: Props) {
  const [quantidade, setQuantidade] = useState(inicial);
  const ir = (nova: number) => {
    if (nova < 1 || nova > 99) return;
    setQuantidade(nova);
    aoMudar(nova);
  };
  return (
    <div role="group" aria-label="«Quantidade|Quantity»">
      <button type="button" onClick={() => ir(quantidade - 1)}>«Menos|Less»</button>
      <span role="status">{quantidade}</span>
      <button type="button" onClick={() => ir(quantidade + 1)}>«Mais|More»</button>
    </div>
  );
}

export const Mostra = () => <Contador aoMudar={() => {}} />;
"""

LICOES = [
    licao(("Quem é quem na lista", "Who is who in the list"), 11, [
        ideia(("A chave é identidade", "The key is identity"), [
            ("Quando uma lista muda, o React precisa saber qual item é qual. A `key` responde. Com a mesma chave, ele **reaproveita** o componente, com o estado e o que estava digitado. Com chave nova, cria outro.",
             "When a list changes, React needs to know which item is which. The `key` answers. With the same key it **reuses** the component, along with its state and whatever was typed. With a new key, it creates another."),
            ("A chave precisa ser única entre irmãos e não mudar de um render para o outro. Um `id` que vem com o dado é o ideal.",
             "The key must be unique among siblings and must not change between renders. An `id` that comes with the data is ideal.")],
            termo=(("key", "key"), ("O nome que diz ao React qual item é qual entre dois renders.", "The name that tells React which item is which between two renders."))),
        ideia(("O índice mente", "The index lies"), [
            ("`key={i}` cala o aviso do console e cria um defeito pior. Se o primeiro item sai, o segundo passa a ser o `0` e **herda** o texto digitado e a caixa marcada do que saiu.",
             "`key={i}` silences the console warning and creates a worse defect. If the first item goes, the second becomes `0` and **inherits** the typed text and ticked box of the one that left."),
            ("`key={Math.random()}` é o contrário: tudo nasce de novo a cada render, e o campo perde o foco a cada letra. O índice só serve para uma lista que nunca muda de ordem nem de tamanho.",
             "`key={Math.random()}` is the opposite: everything is born again on every render, and the field loses focus at every letter. The index only works for a list that never changes order or size.")],
            quem="lumen", **T("""
type Peca = { id: string; nome: string };

export const Lista = ({ pecas }: { pecas: readonly Peca[] }) => (
  <ul>
    {pecas.map((p) => (
      <li key={p.id}>{p.nome} <input aria-label={`«Recado para|Note for» ${p.nome}`} /></li>
    ))}
  </ul>
);
""", react=True)),
    ], [
        classificar(("Cada linha tem um campo de texto, e dá para remover e reordenar. A chave serve?", "Each row has a text field, and rows can be removed and reordered. Does the key work?"),
                    [("serve", "Serve", "Works"), ("falha", "Vai trocar as linhas", "Will mix up the rows")], [
            ("`key={peca.id}`, que veio do servidor", "`key={piece.id}`, which came from the server", "serve", "Única e estável.", "Unique and stable."),
            ("`key={i}`, a posição na lista", "`key={i}`, the position in the list", "falha", "Remover a primeira muda a chave de todas as outras.", "Removing the first changes the key of all the others."),
            ("`key={peca.nome}`, e pode haver duas “Lua”", "`key={piece.name}`, and there may be two “Moon”s", "falha", "Repetida: o React avisa, e pode sumir com uma delas.", "Repeated: React warns, and may drop one of them."),
            ("`key={crypto.randomUUID()}` escrito dentro do `map`", "`key={crypto.randomUUID()}` written inside the `map`", "falha", "Muda a cada render: o campo perde o texto e o foco.", "It changes on every render: the field loses its text and focus."),
            ("Um `id` criado com `crypto.randomUUID()` quando a linha é adicionada", "An `id` made with `crypto.randomUUID()` when the row is added", "serve", "Nasce uma vez e fica guardado com o dado.", "Born once and stored with the data."),
            ("`` key={`${pedido.id}-${peca.id}`} ``, um par que não se repete", "`` key={`${order.id}-${piece.id}`} ``, a pair that never repeats", "serve", "Composta de partes estáveis, continua estável.", "Made of stable parts, it stays stable.")],
                    [("Remova a primeira linha na cabeça. As outras guardam a mesma chave?", "Remove the first row in your head. Do the others keep the same key?"), ("Duas perguntas: é única entre irmãos? É a mesma no próximo render?", "Two questions: is it unique among siblings? Is it the same next render?"), ("Falham o índice, o nome repetido e o sorteio dentro do `map`.", "The index, the repeated name and the random key inside the `map` fail.")],
                    ("O console avisa da chave que **falta** e da **repetida**. A **instável**, como o índice ou o sorteio, passa calada, e é a que mais estraga.", "The console warns about a **missing** key and a **repeated** one. An **unstable** key, such as the index or a random value, passes silently, and it does the most damage.")),
        codigo(("Remova a primeira tarefa e veja o defeito: o recado digitado nela passa para a de baixo. Conserte a identidade das linhas. Os dados chegam **sem** `id`, então `criar` precisa dar um a cada tarefa nova, e `iniciais` também.",
                "Remove the first task and watch the defect: the note typed in it moves to the one below. Fix the rows' identity. The data arrives **without** an `id`, so `create` must give one to each new task, and so must `initial`."), """
import { useState } from 'react';

type Tarefa = { nome: string };
const criar = (nome: string): Tarefa => ({ nome });
const iniciais = [criar('«Cortar|Cut»'), criar('«Soldar|Solder»')];

export function Lista() {
  const [tarefas, setTarefas] = useState<Tarefa[]>(iniciais);
  return (
    <section>
      <button type="button" onClick={() => setTarefas([criar('«Polir|Polish»'), ...tarefas])}>«Adicionar no começo|Add at the start»</button>
      <ul>
        {tarefas.map((t, i) => (
          <li key={i}>
            <label>{t.nome} <input /></label>
            <button type="button" onClick={() => setTarefas(tarefas.filter((x) => x !== t))}>«Remover|Remove» {t.nome}</button>
          </li>
        ))}
      </ul>
    </section>
  );
}

export const Mostra = Lista;
""".replace("criar", "«criar|create»").replace("iniciais", "«iniciais|initial»"), """
import { useState } from 'react';

type Tarefa = { id: string; nome: string };
const criar = (nome: string): Tarefa => ({ id: crypto.randomUUID(), nome });
const iniciais = [criar('«Cortar|Cut»'), criar('«Soldar|Solder»')];

export function Lista() {
  const [tarefas, setTarefas] = useState<Tarefa[]>(iniciais);
  return (
    <section>
      <button type="button" onClick={() => setTarefas([criar('«Polir|Polish»'), ...tarefas])}>«Adicionar no começo|Add at the start»</button>
      <ul>
        {tarefas.map((t) => (
          <li key={t.id}>
            <label>{t.nome} <input /></label>
            <button type="button" onClick={() => setTarefas(tarefas.filter((x) => x !== t))}>«Remover|Remove» {t.nome}</button>
          </li>
        ))}
      </ul>
    </section>
  );
}

export const Mostra = Lista;
""".replace("criar", "«criar|create»").replace("iniciais", "«iniciais|initial»"), [
        ("teste", "render(<Lista />); await user.type(screen.getByLabelText('«Cortar|Cut»'), 'x'); await user.click(screen.getByRole('button', { name: '«Remover Cortar|Remove Cut»' })); expect(screen.getByLabelText('«Soldar|Solder»')).toHaveValue('');", "Ao remover `Cortar`, o recado dele foi parar em `Soldar`. A chave precisa seguir a tarefa, não a posição.", "On removing `Cut`, its note ended up in `Solder`. The key must follow the task, not the position."),
        ("teste", "render(<Lista />); const c = screen.getByLabelText('«Soldar|Solder»'); await user.type(c, 'y'); await user.click(screen.getByRole('button', { name: '«Adicionar no começo|Add at the start»' })); expect(screen.getByLabelText('«Soldar|Solder»')).toBe(c); expect(c).toHaveValue('y');", "Ao adicionar no começo, o campo de `Soldar` precisa continuar o mesmo, com o texto.", "On adding at the start, the `Solder` field must stay the same one, with its text."),
        ("teste", "render(<Lista />); const b = screen.getByRole('button', { name: '«Adicionar no começo|Add at the start»' }); await user.click(b); await user.click(b); expect(screen.getAllByRole('listitem')).toHaveLength(4); const cs = screen.getAllByLabelText ? screen.getAllByLabelText('«Polir|Polish»') : []; await user.type(cs[0], 'z'); expect(cs[1]).toHaveValue('');", "Duas tarefas podem ter o mesmo nome: o nome não serve de chave.", "Two tasks may share a name: the name will not do as a key.")],
               [("O que, numa tarefa, nunca muda e nunca se repete? Hoje, nada.", "What, in a task, never changes and never repeats? Today, nothing."), ("Crie o `id` junto com a tarefa, em `criar`, e não no `map`.", "Create the `id` along with the task, in `create`, not in the `map`."), ("`({ id: crypto.randomUUID(), nome })` e depois `key={t.id}`.", "`({ id: crypto.randomUUID(), name })` and then `key={t.id}`.")],
               ("Agora o recado segue a tarefa, para onde ela for.", "Now the note follows the task wherever it goes."), pecas=["id: crypto.randomUUID()", "key={t.id}", "id: string;"], react=True),
        escolha(("`<Linha key={p.id} peca={p} />`, e dentro de `Linha` alguém lê `props.key`. O que vem?", "`<Row key={p.id} piece={p} />`, and inside `Row` someone reads `props.key`. What comes?"), [
            op("`undefined`: a `key` é do React e não chega ao componente", "`undefined`: the `key` belongs to React and never reaches the component", "Isso. Se a linha precisa do `id`, passe outra vez, com outro nome.", "Yes. If the row needs the `id`, pass it again under another name.", ok=True),
            op("O `id` da peça, como qualquer outra prop que foi escrita ali", "The piece's `id`, like any other prop written there", "`key` e as outras props parecem iguais no JSX, mas só ela fica com o React.", "`key` looks like the other props in JSX, but it alone stays with React."),
            op("A posição da linha, porque o React converte a chave em índice", "The row's position, because React turns the key into an index", "O React usa a chave como veio, em texto.", "React uses the key as it came, as text."),
            op("Um erro que derruba a tela, porque `key` é uma palavra reservada", "An error that brings the screen down, because `key` is a reserved word", "Não derruba: vem `undefined`, e em desenvolvimento um aviso.", "It does not: you get `undefined`, plus a warning in development.")],
                [("Para quem a `key` é escrita: para o componente ou para o React?", "Who is the `key` written for: the component or React?"), ("Se ela é do React, o componente recebe?", "If it is React's, does the component receive it?"), ("Não recebe. Passe `id={p.id}` também.", "It does not. Pass `id={p.id}` too.")],
                ("Pequeno, mas custa uma tarde na primeira vez.", "Small, but it costs an afternoon the first time."), quem="rosa"),
    ], ("A chave é o nome do item, não a posição dele. Dê o `id` quando o dado nasce.", "The key is the item's name, not its position. Give it the `id` when the data is born.")),

    licao(("O campo e o tipo", "The field and the type"), 12, [
        ideia(("Campo controlado", "Controlled field"), [
            ("Num campo **controlado**, o estado manda: `value={nome}` e `onChange={e => setNome(e.target.value)}`. O que está na tela e o que está no programa são sempre o mesmo.",
             "In a **controlled** field, state is in charge: `value={name}` and `onChange={e => setName(e.target.value)}`. What is on screen and what is in the program are always the same."),
            ("Dentro do atributo, o tipo do evento é deduzido. Se a função fica fora, escreva: `(e: ChangeEvent<HTMLInputElement>) => void`.",
             "Inside the attribute, the event's type is inferred. If the function lives outside, write it: `(e: ChangeEvent<HTMLInputElement>) => void`.")],
            termo=(("Campo controlado", "Controlled field"), ("Um campo cujo valor vem do estado, e não do DOM.", "A field whose value comes from state, not from the DOM."))),
        ideia(("Digitado não é pronto", "Typed is not finished"), [
            ("`<input type=\"number\">` também entrega **texto**, e entrega `''` enquanto o que está lá não é número, como `-` ou `1e`: você não distingue vazio de inválido. Por isso muitas vezes vale `type=\"text\"` com `inputMode=\"numeric\"`, que abre o teclado de números no celular. E se você converter a cada letra, apagar o campo vira `0` na cara da pessoa.",
             "`<input type=\"number\">` hands over **text** too, and hands over `''` while what is there is not a number, such as `-` or `1e`: you cannot tell empty from invalid. That is why `type=\"text\"` with `inputMode=\"numeric\"`, which opens the number keypad on phones, is often better. And if you convert at each letter, clearing the field turns into `0` in the person's face."),
            ("Use dois tipos: o **rascunho**, todo em texto, e o **pedido**, com os tipos de verdade. Uma função passa de um para o outro na hora de enviar, ou diz o que falta.",
             "Use two types: the **draft**, all text, and the **order**, with the real types. One function goes from one to the other when submitting, or says what is missing.")],
            quem="lumen", **T("""
type Rascunho = { cliente: string; quantidade: string };
type Pedido = { cliente: string; quantidade: number };
type Erros = { [K in keyof Rascunho]?: string };

type Leitura = { certo: true; pedido: Pedido } | { certo: false; erros: Erros };
""".replace("Leitura", "«Leitura|Reading»"))),
        ideia(("Cada evento, o seu tipo", "Each event has its type"), [
            ("Dentro do JSX o tipo vem de graça. Fora dele, escreva: `ChangeEvent`, `MouseEvent`, `KeyboardEvent`, `SubmitEvent`, sempre com o elemento entre `<...>`. Para receber a função como prop, use o tipo dela pronta: `MouseEventHandler<HTMLButtonElement>`. (`FormEvent` ainda aparece em código antigo; está marcado como obsoleto.)",
             "Inside the JSX the type comes for free. Outside, write it: `ChangeEvent`, `MouseEvent`, `KeyboardEvent`, `SubmitEvent`, always with the element inside `<...>`. To receive the function as a prop, use its ready-made type: `MouseEventHandler<HTMLButtonElement>`. (`FormEvent` still shows up in older code; it is marked as deprecated.)"),
            ("Prefira `currentTarget` a `target`. `currentTarget` é o elemento em que **você** pôs a função, e tem o tipo dele. `target` é onde a pessoa tocou, que pode ser o ícone dentro do botão: por isso o tipo é vago.",
             "Prefer `currentTarget` to `target`. `currentTarget` is the element **you** put the function on, and has its type. `target` is where the person touched, which may be the icon inside the button: that is why its type is vague.")],
            quem="rosa", **T("""
import type { KeyboardEvent, MouseEventHandler } from 'react';

type Props = { aoGuardar: MouseEventHandler<HTMLButtonElement> };

export function Barra({ aoGuardar }: Props) {
  const teclado = (e: KeyboardEvent<HTMLInputElement>) => {
    if (e.key === 'Escape') e.currentTarget.value = '';
  };
  return (
    <p>
      <input aria-label="«Recado|Note»" onKeyDown={teclado} />
      <button type="button" onClick={aoGuardar}>«Guardar|Save»</button>
    </p>
  );
}
""".replace("Barra", "«Barra|Bar»"), react=True)),
    ], [
        linha(("O valor vem de um campo numérico. Qual linha o compilador recusa?", "The value comes from a number field. Which line does the compiler refuse?"), """
import { useState, type ChangeEvent } from 'react';

export function Campo() {
  const [quantidade, setQuantidade] = useState(1);
  const mudar = (e: ChangeEvent<HTMLInputElement>) => {
    if (e.target.value === '') return;
    setQuantidade(e.target.value);
  };
  return <input type="number" aria-label="«Quantidade|Quantity»" value={quantidade} onChange={mudar} />;
}
""", 7, "Argument of type 'string' is not assignable to parameter of type 'SetStateAction<number>'.",
              [("Que tipo `useState(1)` guarda?", "Which type does `useState(1)` hold?"), ("O que `value` devolve num campo, mesmo com `type=\"number\"`?", "What does `value` return in a field, even with `type=\"number\"`?"), ("Sempre texto. A linha 7 põe texto onde só cabe número.", "Always text. Line 7 puts text where only a number fits.")],
              ("Trocar por `Number(...)` compila, e a linha 6 passa a impedir a pessoa de apagar o campo. O conserto de verdade é guardar o rascunho em texto.", "Switching to `Number(...)` compiles, and line 6 then stops people from clearing the field. The real fix is to store the draft as text."),
              fbs={6: ("Comparar texto com `''` é válido. É ruim para quem digita, mas compila.", "Comparing text with `''` is valid. It is bad for whoever types, but it compiles."), 9: ("`value` aceita número ou texto.", "`value` accepts a number or text.")}, erra=2345, react=True),
        linha(("Três funções de evento escritas fora do JSX. Qual linha o compilador recusa?", "Three event functions written outside the JSX. Which line does the compiler refuse?"), """
import type { KeyboardEvent, MouseEvent } from 'react';

export function aoTeclar(e: KeyboardEvent<HTMLInputElement>) {
  if (e.key === 'Enter') console.log(e.currentTarget.value);
}
export function aoTocar(e: MouseEvent<HTMLButtonElement>) {
  console.log(e.currentTarget.name, e.clientX);
}
export function aoSoltar(e: KeyboardEvent<HTMLInputElement>) {
  console.log(e.target.value);
}
""".replace("aoTeclar", "«aoTeclar|onType»").replace("aoTocar", "«aoTocar|onTouch»").replace("aoSoltar", "«aoSoltar|onRelease»"), 10, "Property 'value' does not exist on type 'EventTarget'.",
              [("Duas palavras parecidas aparecem aqui: `target` e `currentTarget`.", "Two similar words show up here: `target` and `currentTarget`."), ("Qual das duas o React sabe de que elemento é?", "For which of the two does React know the element?"), ("`e.target` é um `EventTarget` qualquer, sem `value`. Está na linha 10.", "`e.target` is any `EventTarget`, with no `value`. It is on line 10.")],
              ("O conserto é `e.currentTarget.value`, e não um `as HTMLInputElement`. O `ChangeEvent` é uma das exceções, com `FocusEvent` e `SubmitEvent`: neles o `target` já vem com tipo.", "The fix is `e.currentTarget.value`, not an `as HTMLInputElement`. `ChangeEvent` is one of the exceptions, with `FocusEvent` and `SubmitEvent`: there `target` comes typed."),
              fbs={4: ("`currentTarget` é o `<input>` em que a função foi posta: tem `value`.", "`currentTarget` is the `<input>` the function was put on: it has `value`."), 7: ("Um `<button>` tem `name`, e todo clique tem `clientX`.", "A `<button>` has a `name`, and every click has a `clientX`.")}, erra=2339, react=True, quem="rosa"),
        codigo(("Escreva `lerPedido(rascunho)`. O cliente, sem os espaços das pontas, não pode ser vazio. A quantidade precisa ser um **inteiro de 1 a 99, escrito só com dígitos**. O prazo é opcional: vazio vira `null`, e preenchido precisa ser uma data real no formato `2026-05-31`. Junte **todos** os erros, não só o primeiro.",
                "Write `readOrder(draft)`. The customer, with the outer spaces trimmed, cannot be empty. The quantity must be a **whole number from 1 to 99, written in digits only**. The deadline is optional: empty becomes `null`, and when filled it must be a real date in the format `2026-05-31`. Collect **all** the errors, not just the first."), """
export type Rascunho = { cliente: string; quantidade: string; prazo: string };
export type Pedido = { cliente: string; quantidade: number; prazo: string | null };
export type Erros = { [K in keyof Rascunho]?: string };
export type Leitura = { certo: true; pedido: Pedido } | { certo: false; erros: Erros };

export function lerPedido(rascunho: Rascunho): Leitura {
  return { certo: true, pedido: { cliente: rascunho.cliente, quantidade: Number(rascunho.quantidade), prazo: rascunho.prazo } };
}

console.log(lerPedido({ cliente: '  Rosa ', quantidade: '3', prazo: '' }));
console.log(lerPedido({ cliente: '', quantidade: '2.5', prazo: '2026-02-31' }));
""".replace("Leitura", "«Leitura|Reading»"), r"""
export type Rascunho = { cliente: string; quantidade: string; prazo: string };
export type Pedido = { cliente: string; quantidade: number; prazo: string | null };
export type Erros = { [K in keyof Rascunho]?: string };
export type Leitura = { certo: true; pedido: Pedido } | { certo: false; erros: Erros };

function dataReal(texto: string): boolean {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(texto)) return false;
  const data = new Date(`${texto}T00:00:00Z`);
  return !Number.isNaN(data.getTime()) && data.toISOString().startsWith(texto);
}

export function lerPedido(rascunho: Rascunho): Leitura {
  const erros: Erros = {};
  const cliente = rascunho.cliente.trim();
  const quantidade = /^\d{1,2}$/.test(rascunho.quantidade.trim()) ? Number(rascunho.quantidade) : 0;
  if (cliente === '') erros.cliente = '«Escreva o nome de quem encomenda.|Enter the name of who is ordering.»';
  if (quantidade < 1) erros.quantidade = '«Use um número inteiro de 1 a 99.|Use a whole number from 1 to 99.»';
  if (rascunho.prazo !== '' && !dataReal(rascunho.prazo)) erros.prazo = '«Use uma data que exista, como 2026-05-31.|Use a date that exists, such as 2026-05-31.»';
  if (Object.keys(erros).length > 0) return { certo: false, erros };
  return { certo: true, pedido: { cliente, quantidade, prazo: rascunho.prazo || null } };
}

console.log(lerPedido({ cliente: '  Rosa ', quantidade: '3', prazo: '' }));
console.log(lerPedido({ cliente: '', quantidade: '2.5', prazo: '2026-02-31' }));
""".replace("Leitura", "«Leitura|Reading»").replace("dataReal", "«dataReal|realDate»"), [
        ("teste", "expect(lerPedido({ cliente: '  Rosa ', quantidade: '3', prazo: '' })).toEqual({ certo: true, pedido: { cliente: 'Rosa', quantidade: 3, prazo: null } });", "`'  Rosa '`, 3 e sem prazo: o pedido sai com `'Rosa'`, o número 3 e `null`.", "`'  Rosa '`, 3 and no deadline: the order comes out with `'Rosa'`, the number 3 and `null`."),
        ("teste", "for (const q of ['', '0', '100', '2.5', 'x', '-1', ' ', '1e1', '0x10']) { const r = lerPedido({ cliente: 'a', quantidade: q, prazo: '' }); expect(r.certo).toBe(false); if (!r.certo) expect(Object.keys(r.erros)).toEqual(['quantidade']); }", "Vazio, 0, 100, 2.5, texto, negativo, `1e1` e `0x10` são quantidades inválidas, e só esse campo tem erro. `Number('1e1')` é 10 e `Number('0x10')` é 16: confira os dígitos antes de converter.", "Empty, 0, 100, 2.5, text, negative, `1e1` and `0x10` are invalid quantities, and only that field has an error. `Number('1e1')` is 10 and `Number('0x10')` is 16: check the digits before converting."),
        ("teste", "expect(lerPedido({ cliente: 'a', quantidade: '1', prazo: '' }).certo).toBe(true); expect(lerPedido({ cliente: 'a', quantidade: '99', prazo: '' }).certo).toBe(true);", "1 e 99 são válidos: os limites entram.", "1 and 99 are valid: the limits are included."),
        ("teste", "const p = (prazo: string) => lerPedido({ cliente: 'a', quantidade: '1', prazo }).certo; expect(p('2026-05-31')).toBe(true); expect(p('31/05/2026')).toBe(false); expect(p('2026-02-31')).toBe(false); expect(p('2026-13-01')).toBe(false); expect(p('2028-02-29')).toBe(true);", "31 de fevereiro não existe, e 29 de fevereiro de 2028, sim. `new Date` aceita o 31 e pula para março: compare a data de volta com o texto.", "31 February does not exist, and 29 February 2028 does. `new Date` accepts the 31st and jumps to March: compare the date back with the text."),
        ("teste", "const r = lerPedido({ cliente: '  ', quantidade: '', prazo: 'x' }); expect(r.certo).toBe(false); if (!r.certo) { expect(Object.keys(r.erros).sort()).toEqual(['cliente', 'prazo', 'quantidade'].sort()); expect(Object.values(r.erros).every(m => m!.length > 8)).toBe(true); }", "Com três campos errados, devolva os três erros, com frases que ajudem a consertar.", "With three wrong fields, return all three errors, in sentences that help fix them.")],
               [("Comece com `const erros: Erros = {}` e preencha campo a campo.", "Start with `const errors: Errors = {}` and fill it field by field."), ("Para a quantidade, confira o **texto** antes de converter: `/^\\d{1,2}$/` só aceita um ou dois dígitos. Aí falta recusar o zero.", "For the quantity, check the **text** before converting: `/^\\d{1,2}$/` only accepts one or two digits. Then all that is left is to refuse zero."), (r"Data: teste `/^\d{4}-\d{2}-\d{2}$/`, crie `new Date(texto + 'T00:00:00Z')`, confira `getTime()` e se `toISOString()` começa com o mesmo texto.", r"Date: test `/^\d{4}-\d{2}-\d{2}$/`, create `new Date(text + 'T00:00:00Z')`, check `getTime()` and whether `toISOString()` starts with the same text.")],
               ("Do rascunho ao pedido numa função só, sem React e fácil de testar. Depois dela, ninguém mais precisa duvidar da quantidade.", "From draft to order in a single function, with no React and easy to test. After it, nobody needs to doubt the quantity again."), pecas=["const erros: Erros = {};", ".trim()", ".test(rascunho.quantidade)", "Object.keys(erros).length"]),
        escolha(("Um formulário de 12 campos tem 12 `useState` e 12 funções `mudarX`. Qual refatoração ainda deixa o compilador pegar o nome de campo errado?", "A 12-field form has 12 `useState`s and 12 `changeX` functions. Which refactor still lets the compiler catch a wrong field name?"), [
            op("Um estado `Rascunho` e `mudar(campo: keyof Rascunho, valor: string)`", "One `Draft` state and `change(field: keyof Draft, value: string)`", "Isso: `setRascunho(r => ({ ...r, [campo]: valor }))`. Com `keyof`, `mudar('clinete', ...)` não compila.", "Yes: `setDraft(d => ({ ...d, [field]: value }))`. With `keyof`, `change('custmer', ...)` does not compile.", ok=True),
            op("Um `Record<string, string>` com o nome do campo vindo de `e.target.name`", "A `Record<string, string>` with the field name coming from `e.target.name`", "Curto, mas qualquer nome serve, e o erro só aparece ao enviar.", "Short, but any name will do, and the mistake only shows on submit."),
            op("Um `useReducer` com 12 ações, uma para cada campo do formulário", "A `useReducer` with 12 actions, one for each field in the form", "Fica seguro, e com as mesmas 12 repetições, agora em outro lugar.", "It is safe, with the same 12 repetitions, now somewhere else."),
            op("Doze `useRef`, para não desenhar a tela a cada letra digitada", "Twelve `useRef`s, to avoid redrawing the screen at each letter", "Troca um problema de escrita por outro, e a tela deixa de saber o que foi digitado.", "It trades one writing problem for another, and the screen no longer knows what was typed.")],
                [("O que os 12 campos têm em comum? E o que muda?", "What do the 12 fields share? And what changes?"), ("Só o nome do campo muda. Que tipo descreve “um nome de campo que existe”?", "Only the field name changes. Which type describes “a field name that exists”?"), ("`keyof Rascunho`.", "`keyof Draft`.")],
                ("Mundo 5 trabalhando no mundo 8.", "World 5 at work in world 8."), quem="rosa"),
    ], ("Digitação é texto. Guarde o rascunho como texto e converta uma vez, com todos os erros juntos.", "Typing is text. Keep the draft as text and convert once, with all the errors together."), quem="rosa"),

    licao(("O erro que se entende", "An error that makes sense"), 12, [
        ideia(("Três ligações", "Three links"), [
            ("Uma borda vermelha não diz nada a quem não a vê. O erro precisa de três ligações: o **rótulo** com o campo (`<label htmlFor>`), o campo marcado com `aria-invalid`, e a mensagem ligada por `aria-describedby`, para ser lida quando a pessoa chega ao campo.",
             "A red border says nothing to someone who cannot see it. The error needs three links: the **label** to the field (`<label htmlFor>`), the field marked with `aria-invalid`, and the message linked by `aria-describedby`, so it is read when the person reaches the field."),
            ("Placeholder não é rótulo: some ao digitar, e costuma ter pouco contraste.",
             "A placeholder is not a label: it vanishes when you type, and tends to have low contrast.")],
            **T("""
import { useId } from 'react';

function Campo({ rotulo, erro }: { rotulo: string; erro?: string }) {
  const id = useId();
  return (
    <p>
      <label htmlFor={id}>{rotulo}</label>
      <input id={id} aria-invalid={erro !== undefined} aria-describedby={erro ? `${id}-erro` : undefined} />
      {erro && <span id={`${id}-erro`}>{erro}</span>}
    </p>
  );
}
""".replace("rotulo", "«rotulo|label»"), react=True)),
        ideia(("Quando avisar, e para onde ir", "When to warn, and where to go"), [
            ("Reclamar na primeira letra irrita; reclamar só no fim esconde. Um meio-termo bom: validar ao **enviar** e, dali em diante, atualizar enquanto a pessoa corrige.",
             "Complaining at the first letter annoys; complaining only at the end hides. A good middle way: validate on **submit** and, from then on, update while the person corrects."),
            ("Se o envio falhou, leve o **foco** ao primeiro campo com erro. Quem usa teclado ou leitor de tela não precisa caçar. Não desabilite o botão de enviar: um botão apagado não explica o que falta.",
             "If submitting failed, move **focus** to the first field with an error. Keyboard and screen reader users need not hunt for it. Do not disable the submit button: a greyed-out button does not explain what is missing.")],
            quem="lumen", termo=(("aria-describedby", "aria-describedby"), ("Liga um campo a um texto que é lido junto com ele.", "Links a field to a text that is read along with it."))),
        ideia(("useRef: alcançar o elemento", "useRef: reaching the element"), [
            ("Focar um campo não é desenhar: é dar uma ordem ao navegador. Para isso existe o `useRef`. `useRef<HTMLInputElement>(null)` guarda uma caixinha `{ current }` que sobrevive aos renders; você passa `ref={campoRef}` e o React põe o elemento lá dentro. Mudar `current` **não** desenha de novo.",
             "Focusing a field is not drawing: it is giving the browser an order. That is what `useRef` is for. `useRef<HTMLInputElement>(null)` keeps a little `{ current }` box that survives renders; you pass `ref={fieldRef}` and React puts the element inside. Changing `current` does **not** draw again."),
            ("O tipo é `HTMLInputElement | null` porque, antes do primeiro desenho, não há elemento: daí o `?.`. Use o ref em eventos, nunca durante o render. E no React 19 o `ref` é uma prop comum: se o componente repassa `...resto`, ele já chega ao `<input>`. O `forwardRef` que você vai ver em código antigo servia para isso.",
             "Its type is `HTMLInputElement | null` because, before the first drawing, there is no element: hence the `?.`. Use the ref in events, never while rendering. And in React 19 `ref` is an ordinary prop: if the component passes `...rest` on, it already reaches the `<input>`. The `forwardRef` you will see in older code was for this.")],
            quem="rosa", **T("""
import { useRef } from 'react';

export function Busca() {
  const campoRef = useRef<HTMLInputElement>(null);
  return (
    <p>
      <input ref={campoRef} aria-label="«Buscar|Search»" />
      <button type="button" onClick={() => campoRef.current?.focus()}>«Voltar à busca|Back to the search»</button>
    </p>
  );
}
""".replace("Busca()", "«Busca|SearchBox»()"), react=True)),
    ], [
        encaixe(("`CampoProps` descreve o componente de campo. Quais usos cabem?", "`FieldProps` describes the field component. Which uses fit?"), """
import type { ComponentProps } from 'react';
type CampoProps = Omit<ComponentProps<'input'>, 'id' | 'aria-invalid' | 'aria-describedby'> & { rotulo: string; erro?: string };
""".replace("rotulo", "«rotulo|label»"), [
            ("{ rotulo: 'Email', type: 'email', autoComplete: 'email' }".replace("rotulo", "«rotulo|label»"), True, "Tudo o que um `<input>` aceita, mais o rótulo.", "Everything an `<input>` accepts, plus the label."),
            ("{ placeholder: 'Email' }", False, "Sem rótulo não compila. É esta a ideia do tipo.", "Without a label it does not compile. That is the point of the type."),
            ("{ rotulo: '«Senha|Password»', id: 'x' }".replace("rotulo:", "«rotulo|label»:"), False, "O `id` é do componente: ele liga rótulo e campo. Se vier de fora, a ligação quebra.", "The `id` belongs to the component: it links label and field. From outside, it breaks the link."),
            ("{ rotulo: '«Quantidade|Quantity»', inputMode: 'numeric', erro: '«De 1 a 99.|From 1 to 99.»' }".replace("rotulo:", "«rotulo|label»:"), True, "`inputMode` abre o teclado de números no celular.", "`inputMode` opens the number keypad on phones."),
            ("{ rotulo: '«Nome|Name»', erro: null }".replace("rotulo:", "«rotulo|label»:"), False, "Sem erro é `undefined`, ou nem escrever. `null` não está no tipo.", "No error is `undefined`, or not writing it. `null` is not in the type."),
            ("{ rotulo: '«Nome|Name»', required: true, onBlur: () => {} }".replace("rotulo:", "«rotulo|label»:"), True, "`required` e `onBlur` vêm do `<input>`.", "`required` and `onBlur` come from `<input>`.")],
                [("O que o `Omit` tira? O que o `&` acrescenta?", "What does `Omit` take away? What does `&` add?"), ("Falta rótulo em alguma? Sobra `id` em alguma?", "Is a label missing in any? Is there a stray `id` in any?"), ("Não cabem: a sem rótulo, a com `id` e a com `erro: null`.", "These do not fit: the one with no label, the one with `id` and the one with `error: null`.")],
                ("`Omit` aqui protege: o que o componente controla, ninguém passa por cima.", "`Omit` protects here: what the component controls, nobody overrides."), react=True),
        codigo(("Faça o formulário avisar direito. Ao enviar com erro: cada campo errado fica com `aria-invalid` e a mensagem ligada por `aria-describedby`, e o **primeiro** errado recebe o foco. Depois da primeira tentativa, o erro some assim que o campo é corrigido. Com tudo certo, chame `aoEnviar(pedido)`.",
                "Make the form warn properly. On submitting with errors: each wrong field gets `aria-invalid` and its message linked by `aria-describedby`, and the **first** wrong one gets focus. After the first try, an error goes away as soon as its field is corrected. With everything right, call `onSend(order)`."), {
            "/App.tsx": """
import { useState, type SubmitEvent } from 'react';
import { lerPedido, type Pedido } from './pedido';

export function Formulario({ aoEnviar }: { aoEnviar: (pedido: Pedido) => void }) {
  const [rascunho, setRascunho] = useState({ cliente: '', quantidade: '' });

  function enviar(e: SubmitEvent<HTMLFormElement>) {
    e.preventDefault();
    const r = lerPedido(rascunho);
    if (r.certo) aoEnviar(r.pedido);
    else alert('«Erro|Error»');
  }

  return (
    <form onSubmit={enviar} noValidate>
      <label htmlFor="cliente">«Cliente|Customer»</label>
      <input id="cliente" value={rascunho.cliente} onChange={(e) => setRascunho({ ...rascunho, cliente: e.target.value })} />
      <label htmlFor="quantidade">«Quantidade|Quantity»</label>
      <input id="quantidade" inputMode="numeric" value={rascunho.quantidade} onChange={(e) => setRascunho({ ...rascunho, quantidade: e.target.value })} />
      <button type="submit">«Encomendar|Order»</button>
    </form>
  );
}

export const Mostra = () => <Formulario aoEnviar={() => {}} />;
""".replace("Formulario", "«Formulario|Form»"),
            "/pedido.ts": """
export type Rascunho = { cliente: string; quantidade: string };
export type Pedido = { cliente: string; quantidade: number };
export type Erros = { [K in keyof Rascunho]?: string };

export function lerPedido(r: Rascunho): { certo: true; pedido: Pedido } | { certo: false; erros: Erros } {
  const erros: Erros = {};
  const cliente = r.cliente.trim(), quantidade = /^\\d{1,2}$/.test(r.quantidade.trim()) ? Number(r.quantidade) : 0;
  if (!cliente) erros.cliente = '«Escreva o nome de quem encomenda.|Enter the name of who is ordering.»';
  if (quantidade < 1) erros.quantidade = '«Use um número inteiro de 1 a 99.|Use a whole number from 1 to 99.»';
  return Object.keys(erros).length ? { certo: false, erros } : { certo: true, pedido: { cliente, quantidade } };
}
"""}, {
            "/App.tsx": """
import { useId, useRef, useState, type ComponentProps, type SubmitEvent } from 'react';
import { lerPedido, type Pedido, type Rascunho } from './pedido';

type CampoProps = Omit<ComponentProps<'input'>, 'id' | 'aria-invalid' | 'aria-describedby'> & { rotulo: string; erro?: string };

function Campo({ rotulo, erro, ...resto }: CampoProps) {
  const id = useId();
  return (
    <>
      <label htmlFor={id}>{rotulo}</label>
      <input {...resto} id={id} aria-invalid={erro !== undefined} aria-describedby={erro ? `${id}-erro` : undefined} />
      {erro && <p id={`${id}-erro`} className="erro">{erro}</p>}
    </>
  );
}

export function Formulario({ aoEnviar }: { aoEnviar: (pedido: Pedido) => void }) {
  const [rascunho, setRascunho] = useState<Rascunho>({ cliente: '', quantidade: '' });
  const [tentou, setTentou] = useState(false);
  const clienteRef = useRef<HTMLInputElement>(null);
  const quantidadeRef = useRef<HTMLInputElement>(null);
  const leitura = lerPedido(rascunho);
  const erros = tentou && !leitura.certo ? leitura.erros : {};
  const mudar = (campo: keyof Rascunho, valor: string) => setRascunho((r) => ({ ...r, [campo]: valor }));

  function enviar(e: SubmitEvent<HTMLFormElement>) {
    e.preventDefault();
    if (leitura.certo) return aoEnviar(leitura.pedido);
    setTentou(true);
    (leitura.erros.cliente ? clienteRef : quantidadeRef).current?.focus();
  }

  return (
    <form onSubmit={enviar} noValidate>
      <Campo ref={clienteRef} rotulo="«Cliente|Customer»" value={rascunho.cliente} erro={erros.cliente} onChange={(e) => mudar('cliente', e.target.value)} />
      <Campo ref={quantidadeRef} rotulo="«Quantidade|Quantity»" inputMode="numeric" value={rascunho.quantidade} erro={erros.quantidade} onChange={(e) => mudar('quantidade', e.target.value)} />
      <button type="submit">«Encomendar|Order»</button>
    </form>
  );
}

export const Mostra = () => <Formulario aoEnviar={() => {}} />;
""".replace("Formulario", "«Formulario|Form»").replace("rotulo", "«rotulo|label»").replace("resto", "«resto|rest»")}, [
        ("teste", "const f = vi.fn(); render(<Formulario aoEnviar={f} />); expect(screen.getByLabelText('«Cliente|Customer»')).not.toBeInvalid(); await user.click(screen.getByRole('button', { name: '«Encomendar|Order»' })); expect(f).not.toHaveBeenCalled(); expect(screen.getByLabelText('«Cliente|Customer»')).toBeInvalid(); expect(screen.getByLabelText('«Quantidade|Quantity»')).toBeInvalid();".replace("Formulario", "«Formulario|Form»"), "Antes de enviar, nenhum erro. Depois de enviar vazio, os dois campos com `aria-invalid={true}`.", "Before submitting, no error. After submitting empty, both fields with `aria-invalid={true}`."),
        ("teste", "render(<Mostra />); await user.click(screen.getByRole('button')); expect(screen.getByLabelText('«Cliente|Customer»')).toHaveAccessibleDescription('«Escreva o nome de quem encomenda.|Enter the name of who is ordering.»'); expect(screen.getByLabelText('«Quantidade|Quantity»')).toHaveAccessibleDescription('«Use um número inteiro de 1 a 99.|Use a whole number from 1 to 99.»');", "A mensagem precisa estar ligada ao campo: `aria-describedby` com o `id` do texto do erro.", "The message must be linked to the field: `aria-describedby` with the `id` of the error text."),
        ("teste", "render(<Mostra />); await user.click(screen.getByRole('button')); expect(screen.getByLabelText('«Cliente|Customer»')).toHaveFocus(); await user.type(screen.getByLabelText('«Cliente|Customer»'), 'Rosa'); await user.click(screen.getByRole('button')); expect(screen.getByLabelText('«Quantidade|Quantity»')).toHaveFocus();", "O foco vai para o **primeiro** campo errado; com o cliente certo, vai para a quantidade.", "Focus goes to the **first** wrong field; with the customer right, it goes to the quantity."),
        ("teste", "render(<Mostra />); await user.click(screen.getByRole('button')); await user.type(screen.getByLabelText('«Cliente|Customer»'), 'R'); expect(screen.getByLabelText('«Cliente|Customer»')).not.toBeInvalid(); expect(screen.getByLabelText('«Quantidade|Quantity»')).toBeInvalid();", "Corrigiu o campo, o erro dele some na hora, e o do outro fica. Calcule os erros a partir do rascunho.", "Correct a field and its error goes at once, while the other's stays. Compute the errors from the draft."),
        ("teste", "const f = vi.fn(); render(<Formulario aoEnviar={f} />); await user.type(screen.getByLabelText('«Cliente|Customer»'), ' Rosa '); await user.type(screen.getByLabelText('«Quantidade|Quantity»'), '3{Enter}'); expect(f).toHaveBeenCalledTimes(1); expect(f).toHaveBeenCalledWith({ cliente: 'Rosa', quantidade: 3 });".replace("Formulario", "«Formulario|Form»"), "Com tudo certo, Enter envia uma vez, com o pedido já convertido.", "With everything right, Enter submits once, with the order already converted.")],
               [("Que estado novo é preciso? Só um: a pessoa já tentou enviar?", "What new state is needed? Just one: has the person tried to submit?"), ("`const r = lerPedido(rascunho)` no render, e `const erros = tentou && !r.certo ? r.erros : {}`.", "`const r = readOrder(draft)` while rendering, and `const errors = tried && !r.ok ? r.errors : {}`."), ("Para o foco: um `useRef<HTMLInputElement>(null)` por campo e, no envio, `(r.erros.cliente ? clienteRef : quantidadeRef).current?.focus()`.", "For focus: one `useRef<HTMLInputElement>(null)` per field and, on submit, `(r.errors.customer ? customerRef : quantityRef).current?.focus()`.")],
               ("Quem não vê a tela, quem só usa o teclado e quem está com pressa recebem a mesma ajuda. Repetiu rótulo, campo e mensagem? É hora de um componente `Campo` com o `CampoProps` de antes.", "Those who cannot see the screen, those who only use the keyboard and those in a hurry all get the same help. Repeating label, field and message? Time for a `Field` component with the `FieldProps` from before."), pecas=["aria-invalid={", "aria-describedby={", "useRef<HTMLInputElement>(null)", ".current?.focus()"], react=True, editaveis=["/App.tsx"]),
        escolha(("Uma equipe deixa “Enviar” desabilitado até o formulário estar perfeito. O suporte recebe: “o botão não funciona”. O que muda primeiro?", "A team keeps “Submit” disabled until the form is perfect. Support hears: “the button does not work”. What changes first?"), [
            op("Deixar o botão ativo e, no clique, mostrar os erros e focar o primeiro", "Keep the button active and, on click, show the errors and focus the first", "Isso. O clique vira a pergunta “o que falta?”, e a tela responde.", "Yes. The click becomes the question “what is missing?”, and the screen answers.", ok=True),
            op("Pôr um `title` no botão desabilitado, com a lista do que está faltando", "Put a `title` on the disabled button, listing what is missing", "Botão desabilitado não recebe foco, e `title` não aparece no toque.", "A disabled button gets no focus, and `title` does not show on touch."),
            op("Aumentar o contraste do botão desabilitado, para ele ser mais notado", "Raise the disabled button's contrast, so it is noticed more", "Ele já foi notado. Falta dizer por que não funciona.", "It was already noticed. What is missing is why it does not work."),
            op("Validar cada letra digitada, para o botão acender o mais cedo possível", "Validate every letter typed, so the button lights as early as possible", "A pessoa vê erros antes de terminar a palavra, e o botão continua mudo.", "People see errors before finishing the word, and the button stays silent.")],
                [("O que a pessoa descobre ao olhar um botão apagado?", "What does someone learn from a greyed-out button?"), ("Quem deveria dizer o que falta?", "Who should say what is missing?"), ("O próprio envio: clicou, os erros aparecem e o foco vai ao primeiro.", "The submission itself: click, the errors appear and focus goes to the first.")],
                ("Desabilitar cabe **durante** o envio, para não mandar duas vezes. Aí existe um motivo, e a tela diz qual.", "Disabling fits **while** submitting, to avoid sending twice. Then there is a reason, and the screen says so."), quem="rosa"),
    ], ("Rótulo, erro ligado ao campo e foco no primeiro: três ligações que qualquer pessoa sente.", "A label, the error linked to the field and focus on the first: three links anyone can feel."), quem="lumen"),

    licao(("Enviar e provar", "Send and prove"), 13, [
        ideia(("Ações de formulário", "Form actions"), [
            ("No React 19, `<form action={funcao}>` chama a função com um `FormData`. O `useActionState` guarda a última resposta e diz se o envio ainda está em curso (`enviando`), sem três `useState` à mão.",
             "In React 19, `<form action={fn}>` calls the function with a `FormData`. `useActionState` keeps the last reply and tells whether submission is still running (`pending`), without three handmade `useState`s."),
            ("Atenção ao tipo: `dados.get('cliente')` devolve `FormDataEntryValue | null`, isto é, texto, **arquivo** ou nada. É dado de fora: prove antes de usar.",
             "Mind the type: `data.get('customer')` returns `FormDataEntryValue | null`, that is, text, a **file** or nothing. It is outside data: prove it before using it.")],
            **T("""
import { useActionState } from 'react';

type Resposta = { mensagem: string } | null;

export function App() {
  const [resposta, enviar, enviando] = useActionState(async («_anterior|_previous»: Resposta, dados: FormData): Promise<Resposta> => {
    const nome = dados.get('nome');
    if (typeof nome !== 'string' || nome.trim() === '') return { mensagem: '«Falta o nome.|The name is missing.»' };
    return { mensagem: `«Anotado|Noted», ${nome}.` };
  }, null);
  return (
    <form action={enviar}>
      <label>«Nome|Name» <input name="nome" /></label>
      <button disabled={enviando}>«Enviar|Send»</button>
      <p role="status">{resposta?.mensagem}</p>
    </form>
  );
}
""", react=True)),
        ideia(("Testar como quem usa", "Test like someone using it"), [
            ("Um bom teste acha o botão pelo **papel e nome**: `getByRole('button', { name: 'Enviar' })`. É como a pessoa e o leitor de tela o encontram. Se o teste não acha, talvez ninguém ache.",
             "A good test finds the button by **role and name**: `getByRole('button', { name: 'Send' })`. That is how people and screen readers find it. If the test cannot, perhaps nobody can."),
            ("Uma região `role=\"status\"` só é anunciada com segurança se **já existe** quando o texto muda: deixe-a sempre na tela, vazia, e mude o que está dentro. Evite conferir classe, estado interno ou nome de componente: isso quebra numa refatoração que não mudou nada para quem usa. `getBy` falha se não acha; `queryBy` devolve `null`, para provar que algo **não** está lá; `findBy` espera aparecer. Para agir, comece com `const user = userEvent.setup()`: ele repete os eventos que um clique ou uma tecla de verdade causam.",
             "A `role=\"status\"` region is only reliably announced if it **already exists** when its text changes: keep it on screen, empty, and change what is inside. Avoid checking classes, internal state or component names: that breaks on a refactor that changed nothing for users. `getBy` fails if not found; `queryBy` returns `null`, to prove something is **not** there; `findBy` waits for it to appear. To act, start with `const user = userEvent.setup()`: it reproduces the events a real click or key press causes.")],
            quem="lumen", termo=(("Papel (role)", "Role"), ("O que um elemento é para as tecnologias de apoio: botão, título, lista.", "What an element is to assistive technology: button, heading, list."))),
        ideia(("O palpite otimista", "The optimistic guess"), [
            ("Um clique em “Reservar” leva meio segundo para voltar do servidor. `useOptimistic` mostra o resultado **esperado** já no clique, só enquanto a ação corre. Terminou? O palpite some e vale o estado de verdade: se você guardou a resposta, nada muda na tela; se falhou, ela volta sozinha ao que era.",
             "A click on “Reserve” takes half a second to come back from the server. `useOptimistic` shows the **expected** result right at the click, only while the action runs. Finished? The guess goes away and the real state counts: if you stored the reply, nothing changes on screen; if it failed, it goes back by itself."),
            ("O palpite só vale dentro de uma ação: um `startTransition(async () => ...)` ou a função de um `<form action>`. Depois de um `await`, embrulhe o `set` do estado de verdade em outro `startTransition`: o React ainda pede isso. E otimismo pede honestidade: se voltou atrás, **diga por quê**.",
             "The guess only counts inside an action: a `startTransition(async () => ...)` or the function of a `<form action>`. After an `await`, wrap the real state's `set` in another `startTransition`: React still asks for that. And optimism calls for honesty: if it went back, **say why**.")],
            quem="rosa", **T("""
import { startTransition, useOptimistic, useState } from 'react';

export function Nome({ guardar }: { guardar: (nome: string) => Promise<string> }) {
  const [nome, setNome] = useState('«Lua|Moon»');
  const [visto, mostrar] = useOptimistic(nome);
  const trocar = () => startTransition(async () => {
    mostrar('«Luar|Moonlight»');
    const novo = await guardar('«Luar|Moonlight»');
    startTransition(() => setNome(novo));
  });
  return <button type="button" onClick={trocar}>{visto}</button>;
}
""".replace("mostrar", "«mostrar|show»").replace("visto", "«visto|shown»").replace("trocar", "«trocar|swap»").replace("Nome(", "«Nome|Name»("), react=True)),
    ], [
        classificar(("Qual consulta usar em cada prova?", "Which query should each check use?"),
                    [("get", "`getByRole`", "`getByRole`"), ("query", "`queryByRole`", "`queryByRole`"), ("find", "`findByRole`", "`findByRole`")], [
            ("O botão “Enviar” está na tela desde o começo", "The “Send” button is on screen from the start", "get", "Já está lá. Se não estiver, falhe com uma mensagem clara.", "It is already there. If not, fail with a clear message."),
            ("Nenhum alerta aparece antes de enviar", "No alert appears before submitting", "query", "`getBy` falharia ao não achar. `queryBy` devolve `null`.", "`getBy` would fail on not finding it. `queryBy` returns `null`."),
            ("A confirmação aparece depois que o servidor responde", "The confirmation appears after the server replies", "find", "Ela ainda não existe quando a linha roda: é preciso esperar.", "It does not exist yet when the line runs: you must wait."),
            ("O título “Encomendas” é de nível 2", "The “Jobs” heading is level 2", "get", "`getByRole('heading', { name, level: 2 })`.", "`getByRole('heading', { name, level: 2 })`."),
            ("A peça removida saiu da lista", "The removed piece has left the list", "query", "Provar ausência é trabalho do `queryBy`.", "Proving absence is `queryBy`'s job.")],
                    [("O elemento já está lá, não deve estar, ou ainda vai chegar?", "Is the element already there, should it not be, or is it still coming?"), ("Já está: `get`. Não deve estar: `query`. Vai chegar: `find`.", "Already there: `get`. Should not be: `query`. Coming: `find`."), ("Só a confirmação do servidor pede `find`.", "Only the server's confirmation calls for `find`.")],
                    ("Usar `find` para tudo também passa, e deixa cada falha um segundo mais lenta e menos clara.", "Using `find` for everything also passes, and makes every failure a second slower and less clear.")),
        codigo(("O servidor às vezes recusa. Complete com `useActionState`: enquanto envia, o botão diz `Enviando...` e fica desabilitado; no fim, um `role=\"status\"` mostra `Pedido 7 anotado.` ou, na falha, um `role=\"alert\"` mostra o motivo, e o que a pessoa digitou **continua no campo**. Se a rede cair e `guardar` rejeitar, vale o mesmo: um motivo e o texto no campo. Nome vazio, ou só espaços, também vira um `role=\"alert\"`, sem chamar o servidor.",
                "The server sometimes refuses. Complete it with `useActionState`: while sending, the button says `Sending...` and is disabled; at the end, a `role=\"status\"` shows `Order 7 noted.` or, on failure, a `role=\"alert\"` shows the reason, and what the person typed **stays in the field**. If the network drops and `save` rejects, the same applies: a reason, and the text kept in the field. An empty name, or just spaces, also becomes a `role=\"alert\"`, without calling the server."), """
import { useActionState } from 'react';

type Resposta = { certo: true; id: number } | { certo: false; motivo: string };
type Props = { guardar: (cliente: string) => Promise<Resposta> };

export function Encomenda({ guardar }: Props) {
  return (
    <form>
      <label>«Cliente|Customer» <input name="cliente" /></label>
      <button type="submit">«Enviar|Send»</button>
    </form>
  );
}

const servidor = (cliente: string) => new Promise<Resposta>((ok) => setTimeout(() => ok(cliente === 'Rosa' ? { certo: true, id: 7 } : { certo: false, motivo: '«Só a Rosa tem conta.|Only Rosa has an account.»' }), 600));
export const Mostra = () => <Encomenda guardar={servidor} />;
""".replace("Encomenda", "«Encomenda|JobForm»").replace("motivo", "«motivo|reason»").replace("servidor", "«servidor|server»"), """
import { useActionState } from 'react';

type Resposta = { certo: true; id: number } | { certo: false; motivo: string };
type Props = { guardar: (cliente: string) => Promise<Resposta> };
type Estado = { cliente: string; resposta: Resposta | null };

export function Encomenda({ guardar }: Props) {
  const [estado, enviar, enviando] = useActionState(async (_: Estado, dados: FormData): Promise<Estado> => {
    const bruto = dados.get('cliente');
    const cliente = typeof bruto === 'string' ? bruto.trim() : '';
    if (cliente === '') return { cliente, resposta: { certo: false, motivo: '«Escreva o nome.|Enter the name.»' } };
    const resposta = await guardar(cliente).catch((): Resposta => ({ certo: false, motivo: '«Não deu para enviar. Tente de novo.|Could not send. Try again.»' }));
    return { cliente: resposta.certo ? '' : cliente, resposta };
  }, { cliente: '', resposta: null });

  return (
    <form action={enviar}>
      <label>«Cliente|Customer» <input name="cliente" defaultValue={estado.cliente} /></label>
      <button type="submit" disabled={enviando}>{enviando ? '«Enviando...|Sending...»' : '«Enviar|Send»'}</button>
      <p role="status">{estado.resposta?.certo === true && `«Pedido|Order» ${estado.resposta.id} «anotado|noted».`}</p>
      {estado.resposta?.certo === false && <p role="alert">{estado.resposta.motivo}</p>}
    </form>
  );
}

const servidor = (cliente: string) => new Promise<Resposta>((ok) => setTimeout(() => ok(cliente === 'Rosa' ? { certo: true, id: 7 } : { certo: false, motivo: '«Só a Rosa tem conta.|Only Rosa has an account.»' }), 600));
export const Mostra = () => <Encomenda guardar={servidor} />;
""".replace("Encomenda", "«Encomenda|JobForm»").replace("motivo", "«motivo|reason»").replace("servidor", "«servidor|server»").replace("Estado", "«Situacao|FormState»").replace("bruto", "«bruto|raw»"), [
        ("teste", "const f = vi.fn().mockResolvedValue({ certo: true, id: 7 }); render(<Encomenda guardar={f} />); await user.type(screen.getByRole('textbox'), 'Rosa'); await user.click(screen.getByRole('button')); await waitFor(() => expect(screen.getByRole('status')).toHaveTextContent('«Pedido 7 anotado|Order 7 noted»')); expect(f).toHaveBeenCalledWith('Rosa');".replace("Encomenda", "«Encomenda|JobForm»"), "Com `Rosa`, chame `guardar('Rosa')` e mostre `Pedido 7 anotado.` num `role=\"status\"`.", "With `Rosa`, call `save('Rosa')` and show `Order 7 noted.` in a `role=\"status\"`."),
        ("teste", "let solta = (_: unknown) => {}; const f = vi.fn(() => new Promise<any>(r => { solta = r; })); render(<Encomenda guardar={f} />); await user.type(screen.getByRole('textbox'), 'Rosa'); await user.click(screen.getByRole('button')); expect(screen.getByRole('button', { name: '«Enviando...|Sending...»' })).toBeDisabled(); await act(async () => solta({ certo: true, id: 1 })); expect(screen.getByRole('button', { name: '«Enviar|Send»' })).toBeEnabled();".replace("Encomenda", "«Encomenda|JobForm»"), "Durante o envio, o botão diz `Enviando...` e fica desabilitado; depois volta.", "While sending, the button says `Sending...` and is disabled; afterwards it comes back."),
        ("teste", "const f = vi.fn().mockResolvedValue({ certo: false, «motivo|reason»: '«Conta fechada|Account closed»' }); render(<Encomenda guardar={f} />); await user.type(screen.getByRole('textbox'), 'Ana'); await user.click(screen.getByRole('button')); expect(await screen.findByRole('alert')).toHaveTextContent('«Conta fechada|Account closed»'); expect(screen.getByRole('textbox')).toHaveValue('Ana'); expect(screen.queryByRole('status')?.textContent ?? '').not.toMatch(/«anotado|noted»/);".replace("Encomenda", "«Encomenda|JobForm»"), "Na recusa, mostre o motivo num `role=\"alert\"` e devolva o texto ao campo: o React limpa o formulário depois da ação, então passe `defaultValue`.", "On refusal, show the reason in a `role=\"alert\"` and give the text back to the field: React resets the form after the action, so pass `defaultValue`."),
        ("teste", "const f = vi.fn().mockResolvedValue({ certo: true, id: 7 }); render(<Encomenda guardar={f} />); await user.type(screen.getByRole('textbox'), '   '); await user.click(screen.getByRole('button')); expect(await screen.findByRole('alert')).toBeInTheDocument(); expect(f).not.toHaveBeenCalled();".replace("Encomenda", "«Encomenda|JobForm»"), "Nome vazio, ou só espaços: avise num `role=\"alert\"`, sem chamar o servidor.", "An empty name, or just spaces: warn in a `role=\"alert\"`, without calling the server."),
        ("teste", "const f = vi.fn().mockRejectedValue(new Error('offline')); render(<Encomenda guardar={f} />); await user.type(screen.getByRole('textbox'), 'Rosa'); await user.click(screen.getByRole('button')); expect(await screen.findByRole('alert')).toBeInTheDocument(); expect(screen.getByRole('textbox')).toHaveValue('Rosa');".replace("Encomenda", "«Encomenda|JobForm»"), "A rede caiu, `guardar` rejeitou, e o formulário inteiro sumiu com o que estava escrito. Trate a rejeição dentro da ação e devolva um motivo.", "The network dropped, `save` rejected, and the whole form vanished with what was typed. Handle the rejection inside the action and return a reason.")],
               [("O que precisa sobreviver entre um envio e outro? A resposta e o texto digitado.", "What must survive between one submission and the next? The reply and the typed text."), ("`const [estado, enviar, enviando] = useActionState(async (_, dados: FormData) => {...}, inicial)` e `<form action={enviar}>`.", "`const [state, submit, pending] = useActionState(async (_, data: FormData) => {...}, initial)` and `<form action={submit}>`."), ("`const bruto = dados.get('cliente'); const cliente = typeof bruto === 'string' ? bruto.trim() : '';` e devolva `{ cliente, resposta }`, com `defaultValue={estado.cliente}`.", "`const raw = data.get('customer'); const customer = typeof raw === 'string' ? raw.trim() : '';` and return `{ customer, reply }`, with `defaultValue={state.customer}`.")],
               ("Envio, espera, recusa e acerto num só estado, e ninguém perde o que digitou. Um detalhe de produto: ao desabilitar o botão que tem o foco, o navegador larga o foco no começo da página. Depois de uma recusa, leve-o ao campo.", "Sending, waiting, refusal and success in a single state, and nobody loses what they typed. A product detail: when you disable the button that has focus, the browser drops focus at the top of the page. After a refusal, move it to the field."), pecas=["useActionState(", "<form action={enviar}>", "defaultValue={", "typeof bruto === 'string'".replace("bruto", "«bruto|raw»")], react=True),
        codigo(("`Reserva` só muda depois que o servidor responde, e quem usa clica duas vezes. Com `useOptimistic`, mostre `Reservada` já no clique. Se `guardar` falhar, o botão volta a `Reservar`, e um `role=\"alert\"` diz `Não deu para reservar. Tente de novo.` até a próxima tentativa. Enquanto a resposta não chega, outro clique não faz nada.",
                "`Booking` only changes after the server replies, and people click twice. With `useOptimistic`, show `Reserved` right at the click. If `save` fails, the button goes back to `Reserve`, and a `role=\"alert\"` says `Could not reserve. Try again.` until the next attempt. Until the reply arrives, another click does nothing."), """
import { useState } from 'react';

export function Reserva({ guardar }: { guardar: (reservada: boolean) => Promise<boolean> }) {
  const [reservada, setReservada] = useState(false);
  const mudar = async () => setReservada(await guardar(!reservada));
  return (
    <p>
      <button type="button" onClick={mudar}>{reservada ? '«Reservada|Reserved»' : '«Reservar|Reserve»'}</button>
    </p>
  );
}

const demo = (r: boolean) => new Promise<boolean>((ok, falha) => setTimeout(() => (Math.random() < 0.5 ? ok(r) : falha(new Error('x'))), 1200));
export const Mostra = () => <Reserva guardar={demo} />;
""", """
import { startTransition, useOptimistic, useRef, useState } from 'react';

export function Reserva({ guardar }: { guardar: (reservada: boolean) => Promise<boolean> }) {
  const [reservada, setReservada] = useState(false);
  const [vista, mostrar] = useOptimistic(reservada);
  const [erro, setErro] = useState(false);

  const ocupado = useRef(false);

  function mudar() {
    if (ocupado.current) return;
    ocupado.current = true;
    setErro(false); // fora da ação: some já no clique || outside the action: gone right at the click
    startTransition(async () => {
      mostrar(!vista);
      try {
        const nova = await guardar(!vista);
        startTransition(() => setReservada(nova));
      } catch {
        startTransition(() => setErro(true));
      } finally {
        ocupado.current = false;
      }
    });
  }

  return (
    <p>
      <button type="button" onClick={mudar}>{vista ? '«Reservada|Reserved»' : '«Reservar|Reserve»'}</button>
      {erro && <span role="alert">«Não deu para reservar. Tente de novo.|Could not reserve. Try again.»</span>}
    </p>
  );
}

const demo = (r: boolean) => new Promise<boolean>((ok, falha) => setTimeout(() => (Math.random() < 0.5 ? ok(r) : falha(new Error('x'))), 1200));
export const Mostra = () => <Reserva guardar={demo} />;
""", [("teste", "let ok = (_v: boolean) => {}; render(<Reserva guardar={() => new Promise<boolean>(r => { ok = r; })} />); const b = screen.getByRole('button'); expect(b).toHaveTextContent(/^«Reservar|Reserve»$/); await user.click(b); expect(b).toHaveTextContent(/^«Reservada|Reserved»$/); await act(async () => ok(true));", "Cliquei, e o botão ficou parado esperando o servidor. Chame o `mostrar` do `useOptimistic` antes do `await`.", "I clicked, and the button stood still waiting for the server. Call `useOptimistic`'s setter before the `await`."),
      ("teste", "const f = vi.fn(async (r: boolean) => r); render(<Reserva guardar={f} />); const b = screen.getByRole('button'); await user.click(b); await act(async () => { await _espera(20); }); expect(b).toHaveTextContent(/^«Reservada|Reserved»$/); expect(f).toHaveBeenCalledWith(true); await user.click(b); await act(async () => { await _espera(20); }); expect(b).toHaveTextContent(/^«Reservar|Reserve»$/);", "Deu certo no servidor, e a tela voltou atrás. O palpite some no fim da ação: guarde a resposta com `setReservada`.", "It worked on the server, and the screen went back. The guess goes away when the action ends: store the reply with `setReserved`."),
      ("teste", "let no = () => {}; render(<Reserva guardar={() => new Promise<boolean>((_, r) => { no = () => r(new Error('x')); })} />); const b = screen.getByRole('button'); await user.click(b); await act(async () => no()); await waitFor(() => expect(b).toHaveTextContent(/^«Reservar|Reserve»$/)); expect(screen.getByRole('alert')).toHaveTextContent('«Não deu para reservar|Could not reserve»');", "O servidor recusou: o botão precisa voltar a `Reservar`, e um `role=\"alert\"` conta que não deu.", "The server refused: the button must go back to `Reserve`, and a `role=\"alert\"` must say it failed."),
      ("teste", "let ok = (_v: boolean) => {}; const f = vi.fn(() => new Promise<boolean>(r => { ok = r; })); render(<Reserva guardar={f} />); const b = screen.getByRole('button'); await user.dblClick(b); expect(f).toHaveBeenCalledTimes(1); expect(b).toHaveTextContent(/^«Reservada|Reserved»$/); await act(async () => ok(true));", "O clique duplo reservou e cancelou. Enquanto a resposta não chega, ignore os outros cliques: um `useRef(false)` guarda que você está ocupado, sem esperar um render.", "The double click reserved and cancelled. Until the reply arrives, ignore other clicks: a `useRef(false)` remembers that you are busy, without waiting for a render."),
      ("teste", "let n = 0, ok = (_v: boolean) => {}; render(<Reserva guardar={() => n++ === 0 ? Promise.reject(new Error('x')) : new Promise<boolean>(r => { ok = r; })} />); const b = screen.getByRole('button'); await user.click(b); expect(await screen.findByRole('alert')).toBeInTheDocument(); await user.click(b); expect(b).toHaveTextContent(/^«Reservada|Reserved»$/); expect(screen.queryByRole('alert')).toBeNull(); await act(async () => ok(true));", "Na segunda tentativa, a tela mostrou `Reservada` junto com o erro antigo. Um `set` dentro da ação só aparece no fim dela: limpe o erro **antes** do `startTransition`.", "On the second attempt, the screen showed `Reserved` together with the old error. A `set` inside the action only appears when it ends: clear the error **before** `startTransition`.")],
               [("São dois valores: o que o servidor confirmou e o que a tela mostra enquanto espera.", "There are two values: what the server confirmed and what the screen shows while waiting."), ("`const [vista, mostrar] = useOptimistic(reservada);`, e o botão desenha `vista`.", "`const [shown, show] = useOptimistic(reserved);`, and the button draws `shown`."), ("Antes: `if (ocupado.current) return;` e `setErro(false)`. Depois: `startTransition(async () => { mostrar(!vista); try { const nova = await guardar(!vista); startTransition(() => setReservada(nova)); } catch { startTransition(() => setErro(true)); } })`", "First: `if (busy.current) return;` and `setFailed(false)`. Then: `startTransition(async () => { show(!shown); try { const next = await save(!shown); startTransition(() => setReserved(next)); } catch { startTransition(() => setFailed(true)); } })`")],
               ("O desfazer veio de graça: era só o palpite que tinha mudado. Use em ações que quase sempre dão certo. Para um pagamento, espere a resposta.", "The undo came for free: only the guess had changed. Use it for actions that nearly always succeed. For a payment, wait for the reply."), pecas=["useOptimistic(reservada)", "startTransition(async () => {", "mostrar(!vista);", "catch {"], react=True, quem="rosa"),
        codigo(("Escreva os testes de `Contador`, um campo de quantidade com `Menos` e `Mais`: começa em `inicial` (opcional, vale 1), vai de 1 a 99 e avisa `aoMudar` a cada mudança. Quatro versões quebradas esperam os seus testes. Procure pelos papéis, como quem usa.",
                "Write the tests for `Counter`, a quantity field with `Less` and `More`: it starts at `initial` (optional, 1 by default), goes from 1 to 99 and calls `onChange` on each change. Four broken versions await your tests. Find things by role, as a user would."), {
            "/Contador.test.tsx": """
import { expect, test, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { Contador } from './Contador';

test('«começa em 1|starts at 1»', () => {
  render(<Contador aoMudar={() => {}} />);
  expect(screen.getByRole('status')).toHaveTextContent('1');
});
""",
            "/Contador.tsx": CONTADOR}, {
            "/Contador.test.tsx": """
import { expect, test, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { Contador } from './Contador';

test('«começa em 1|starts at 1»', () => {
  render(<Contador aoMudar={() => {}} />);
  expect(screen.getByRole('status')).toHaveTextContent('1');
});

test('«Mais soma e avisa|More adds and reports»', async () => {
  const user = userEvent.setup();
  const aoMudar = vi.fn();
  render(<Contador aoMudar={aoMudar} />);
  await user.click(screen.getByRole('button', { name: '«Mais|More»' }));
  expect(screen.getByRole('status')).toHaveTextContent('2');
  expect(aoMudar).toHaveBeenCalledWith(2);
});

test('«não passa dos limites, nem avisa|does not cross the limits, nor report»', async () => {
  const user = userEvent.setup();
  const aoMudar = vi.fn();
  render(<Contador inicial={1} aoMudar={aoMudar} />);
  await user.click(screen.getByRole('button', { name: '«Menos|Less»' }));
  expect(screen.getByRole('status')).toHaveTextContent('1');
  expect(aoMudar).not.toHaveBeenCalled();
});

test('«chega a 99 e para|reaches 99 and stops»', async () => {
  const user = userEvent.setup();
  render(<Contador inicial={98} aoMudar={() => {}} />);
  const mais = screen.getByRole('button', { name: '«Mais|More»' });
  await user.click(mais);
  await user.click(mais);
  expect(screen.getByRole('status')).toHaveTextContent('99');
});
""".replace("mais", "«mais|more»")}, [],
               [("Quais são as viradas da regra? 1, 99 e o aviso.", "Where does the rule turn? 1, 99 and the report."), ("`const user = userEvent.setup();` e depois `await user.click(...)`. `const aoMudar = vi.fn();` registra as chamadas; `inicial={98}` evita 98 cliques.", "`const user = userEvent.setup();` and then `await user.click(...)`. `const onChange = vi.fn();` records the calls; `initial={98}` saves 98 clicks."), ("Em 1, clique em `Menos` e confira duas coisas: a tela continua 1 e `aoMudar` **não** foi chamado.", "At 1, click `Less` and check two things: the screen still says 1 and `onChange` was **not** called.")],
               ("Quatro defeitos pegos, e nenhum teste sabe que existe um `useState` lá dentro. Troque por um reducer, e eles continuam valendo.", "Four defects caught, and no test knows there is a `useState` inside. Swap it for a reducer, and they still hold."),
               pecas=["vi.fn()", "userEvent.setup()", "await user.click(", "getByRole('button', { name: ", ".not.toHaveBeenCalled()"], react=True, editaveis=["/Contador.test.tsx"], principal="/Contador.test.tsx", testes=["/Contador.test.tsx"], minTestes=3, mutantes=[
                   ("/Contador.tsx", CONTADOR.replace("useState(inicial)", "useState(0)"), "A quantidade agora começa em 0 e nenhum teste viu.", "The quantity now starts at 0 and no test saw it."),
                   ("/Contador.tsx", CONTADOR.replace("nova < 1 ||", "nova < 0 ||"), "Tirei o limite de baixo: `Menos` leva a 0. Teste o clique em `Menos` quando já está em 1.", "I removed the lower limit: `Less` goes to 0. Test clicking `Less` when it is already at 1."),
                   ("/Contador.tsx", CONTADOR.replace("nova > 99", "nova > 100"), "O teto subiu para 100. Comece perto do limite, com `inicial={98}`, e passe dele.", "The ceiling rose to 100. Start near the limit, with `initial={98}`, and go past it."),
                   ("/Contador.tsx", CONTADOR.replace("aoMudar(nova);", "aoMudar(quantidade);"), "`aoMudar` recebe a quantidade **antiga**. Confira o valor avisado, não só que houve um aviso.", "`onChange` receives the **old** quantity. Check the reported value, not just that it was called.")]),
    ], ("Teste o que a pessoa percebe: papel, nome, texto. O resto é livre para mudar.", "Test what the person perceives: role, name, text. The rest is free to change."), quem="lumen"),
]

_modelo = """
export type Linha = { id: string; peca: string; quantidade: string };
export type Rascunho = { cliente: string; linhas: readonly Linha[] };
export type Pedido = { cliente: string; linhas: { peca: string; quantidade: number }[] };
export type Erro = { alvo: string; mensagem: string };
"""
_ler = _modelo + """
export function lerPedido(rascunho: Rascunho): { certo: true; pedido: Pedido } | { certo: false; erros: Erro[] } {
  const erros: Erro[] = [];
  const cliente = rascunho.cliente.trim();
  if (cliente === '') erros.push({ alvo: 'cliente', mensagem: '«Escreva o nome de quem encomenda.|Enter the name of who is ordering.»' });
  if (rascunho.linhas.length === 0) erros.push({ alvo: 'adicionar', mensagem: '«Adicione ao menos uma peça.|Add at least one piece.»' });
  const linhas = rascunho.linhas.map((l, i) => {
    const peca = l.peca.trim();
    const quantidade = /^\\d+$/.test(l.quantidade.trim()) ? Number(l.quantidade) : 0;
    if (peca === '') erros.push({ alvo: `peca-${l.id}`, mensagem: `«Peça ${i + 1}: escreva qual é.|Piece ${i + 1}: say which one.»` });
    if (quantidade < 1) erros.push({ alvo: `quantidade-${l.id}`, mensagem: `«Peça ${i + 1}: use um número inteiro, de 1 para cima.|Piece ${i + 1}: use a whole number, 1 or more.»` });
    return { peca, quantidade };
  });
  return erros.length > 0 ? { certo: false, erros } : { certo: true, pedido: { cliente, linhas } };
}
"""
DESAFIO = licao(("O pedido completo", "The complete order"), 24, [], [
    codigo(("Um pedido tem um cliente e várias peças. Escreva `lerPedido`, que devolve o pedido ou uma **lista de erros**, na ordem da tela. Cada erro diz o `alvo`, o `id` do campo: `cliente`, `peca-<id>`, `quantidade-<id>`, ou `adicionar`, quando não há nenhuma linha. Quantidade é inteiro de 1 para cima, escrito só com dígitos. A mensagem de uma linha diz qual é, contando de 1: `Peça 2: ...`.",
            "An order has a customer and several pieces. Write `readOrder`, which returns the order or a **list of errors**, in screen order. Each error names its `target`, the field's `id`: `customer`, `piece-<id>`, `quantity-<id>`, or `add` when there are no rows at all. Quantity is a whole number, 1 or more, written in digits only. A row's message says which one, counting from 1: `Piece 2: ...`."), _modelo + """
export function lerPedido(rascunho: Rascunho): { certo: true; pedido: Pedido } | { certo: false; erros: Erro[] } {
  return { certo: false, erros: [] };
}
""", _ler, [
        ("teste", "expect(lerPedido({ cliente: ' Rosa ', linhas: [{ id: '1', peca: ' «Lua|Moon» ', quantidade: '2' }] })).toEqual({ certo: true, pedido: { cliente: 'Rosa', linhas: [{ peca: '«Lua|Moon»', quantidade: 2 }] } });", "Tudo certo: textos sem espaço nas pontas, quantidade em número, e as linhas sem o `id`, que é só da tela.", "All good: text with outer spaces trimmed, quantity as a number, and rows without the `id`, which belongs to the screen only."),
        ("teste", "const r = lerPedido({ cliente: '', linhas: [] }); expect(r.certo).toBe(false); if (!r.certo) expect(r.erros.map(e => e.alvo)).toEqual(['cliente', 'adicionar']);", "Sem cliente e sem linhas: dois erros, com os alvos `cliente` e `adicionar`.", "No customer and no rows: two errors, with targets `customer` and `add`."),
        ("teste", "const r = lerPedido({ cliente: 'a', linhas: [{ id: 'x', peca: 'p', quantidade: '1' }, { id: 'y', peca: ' ', quantidade: '0' }] }); expect(r.certo).toBe(false); if (!r.certo) expect(r.erros.map(e => e.alvo)).toEqual(['peca-y', 'quantidade-y']);", "Só a segunda linha está errada: `peca-y` e `quantidade-y`, nessa ordem.", "Only the second row is wrong: `piece-y` and `quantity-y`, in that order."),
        ("teste", "const r = lerPedido({ cliente: 'a', linhas: [{ id: 'x', peca: 'p', quantidade: '1' }, { id: 'y', peca: ' ', quantidade: '0' }] }); if (!r.certo) for (const e of r.erros) expect(e.mensagem).toMatch(/^«Peça|Piece» 2: /);", "No resumo, dois erros iguais não dizem onde consertar. Comece a mensagem por `Peça 2: `, a posição na tela.", "In the summary, two equal errors do not say where to fix. Start the message with `Piece 2: `, the position on screen."),
        ("teste", "for (const q of ['', '1.5', '-2', 'x', '1e1']) { const r = lerPedido({ cliente: 'a', linhas: [{ id: 'x', peca: 'p', quantidade: q }] }); expect(r.certo).toBe(false); if (!r.certo) { expect(r.erros).toHaveLength(1); expect(r.erros[0].mensagem.length).toBeGreaterThan(8); } }", "Vazio, 1.5, negativo, texto e `1e1` são quantidades inválidas, com uma mensagem que ajude.", "Empty, 1.5, negative, text and `1e1` are invalid quantities, with a message that helps.")],
           [("Junte os erros numa lista só, na ordem em que os campos aparecem.", "Gather the errors in a single list, in the order the fields appear."), ("Percorra as linhas com `map`: ele devolve a linha pronta, e no caminho você dá `push` nos erros.", "Walk the rows with `map`: it returns the finished row, and along the way you `push` errors."), ("`` erros.push({ alvo: `quantidade-${l.id}`, mensagem: '...' }) `` quando o texto não passa em `/^\\d+$/` ou vale 0. O `map` também entrega a posição: `(l, i)`.", "`` errors.push({ target: `quantity-${r.id}`, message: '...' }) `` when the text fails `/^\\d+$/` or is 0. `map` also hands you the position: `(r, i)`.")],
           ("Uma lista em ordem de tela: o primeiro erro é justamente onde o foco deve ir.", "A list in screen order: the first error is exactly where focus should go."), quem="lumen"),
    codigo(("Agora o formulário. `Adicionar peça` cria uma linha com `Peça 1` vazia, com foco nela, e `Quantidade 1` já em `1`; `Remover peça 1` tira a linha e devolve o foco ao botão `Adicionar peça`, porque o botão que tinha o foco sumiu. Ao enviar com erros, um resumo com `role=\"alert\"` lista as mensagens, cada uma um **link** que leva ao campo; os campos ficam marcados, com a mensagem ligada por `aria-describedby`; e o foco vai para o primeiro alvo. Tudo certo: `aoEnviar(pedido)`.",
            "Now the form. `Add piece` creates a row with an empty `Piece 1`, which gets focus, and `Quantity 1` already set to `1`; `Remove piece 1` takes the row out and gives focus back to the `Add piece` button, because the button that had focus is gone. On submitting with errors, a summary with `role=\"alert\"` lists the messages, each one a **link** that leads to its field; the fields are marked, with the message linked by `aria-describedby`; and focus goes to the first target. All good: `onSend(order)`."), {
        "/Formulario.tsx": """
import { useState, type SubmitEvent } from 'react';
import { lerPedido, type Pedido, type Rascunho } from './pedido';

export function Formulario({ aoEnviar }: { aoEnviar: (pedido: Pedido) => void }) {
  const [rascunho, setRascunho] = useState<Rascunho>({ cliente: '', linhas: [] });
  return (
    <form noValidate>
      <label htmlFor="cliente">«Cliente|Customer»</label>
      <input id="cliente" value={rascunho.cliente} onChange={(e) => setRascunho({ ...rascunho, cliente: e.target.value })} />
      <button type="button" id="adicionar">«Adicionar peça|Add piece»</button>
      <button type="submit">«Encomendar|Order»</button>
    </form>
  );
}

export const Mostra = () => <Formulario aoEnviar={() => {}} />;
""", "/pedido.ts": _ler}, {
        "/Formulario.tsx": """
import { useState, type SubmitEvent } from 'react';
import { lerPedido, type Linha, type Pedido, type Rascunho } from './pedido';

const focar = (id: string) => document.getElementById(id)?.focus();

export function Formulario({ aoEnviar }: { aoEnviar: (pedido: Pedido) => void }) {
  const [rascunho, setRascunho] = useState<Rascunho>({ cliente: '', linhas: [] });
  const [tentou, setTentou] = useState(false);
  const leitura = lerPedido(rascunho);
  const erros = tentou && !leitura.certo ? leitura.erros : [];

  function adicionar() {
    setRascunho({ ...rascunho, linhas: [...rascunho.linhas, { id: crypto.randomUUID(), peca: '', quantidade: '1' }] });
  }
  function remover(id: string) {
    setRascunho({ ...rascunho, linhas: rascunho.linhas.filter((l) => l.id !== id) });
    focar('adicionar'); // o botão que tinha o foco vai sumir || the button that had focus is about to vanish
  }
  function mudar(id: string, parte: Partial<Linha>) {
    setRascunho({ ...rascunho, linhas: rascunho.linhas.map((l) => (l.id === id ? { ...l, ...parte } : l)) });
  }
  function enviar(e: SubmitEvent<HTMLFormElement>) {
    e.preventDefault();
    if (leitura.certo) return aoEnviar(leitura.pedido);
    setTentou(true);
    focar(leitura.erros[0].alvo);
  }
  const marca = (id: string) => {
    const «errado|wrong» = erros.some((x) => x.alvo === id);
    return { id, 'aria-invalid': «errado|wrong», 'aria-describedby': «errado|wrong» ? `«erro|error»-${id}` : undefined };
  };

  return (
    <form onSubmit={enviar} noValidate>
      {erros.length > 0 && (
        <div role="alert">
          <ul>
            {erros.map((x) => (
              <li key={x.alvo} id={`«erro|error»-${x.alvo}`}>
                <a href={`#${x.alvo}`} onClick={(e) => { e.preventDefault(); focar(x.alvo); }}>{x.mensagem}</a>
              </li>
            ))}
          </ul>
        </div>
      )}
      <label htmlFor="cliente">«Cliente|Customer»</label>
      <input {...marca('cliente')} value={rascunho.cliente} onChange={(e) => setRascunho({ ...rascunho, cliente: e.target.value })} />
      {rascunho.linhas.map((l, i) => (
        <fieldset key={l.id}>
          <legend>«Item|Item» {i + 1}</legend>
          <label htmlFor={`peca-${l.id}`}>«Peça|Piece» {i + 1}</label>
          <input autoFocus {...marca(`peca-${l.id}`)} value={l.peca} onChange={(e) => mudar(l.id, { peca: e.target.value })} />
          <label htmlFor={`quantidade-${l.id}`}>«Quantidade|Quantity» {i + 1}</label>
          <input {...marca(`quantidade-${l.id}`)} inputMode="numeric" value={l.quantidade} onChange={(e) => mudar(l.id, { quantidade: e.target.value })} />
          <button type="button" onClick={() => remover(l.id)}>«Remover peça|Remove piece» {i + 1}</button>
        </fieldset>
      ))}
      <button type="button" id="adicionar" onClick={adicionar}>«Adicionar peça|Add piece»</button>
      <button type="submit">«Encomendar|Order»</button>
    </form>
  );
}

export const Mostra = () => <Formulario aoEnviar={() => {}} />;
"""}, [
        ("teste", "render(<Mostra />); await user.click(screen.getByRole('button', { name: '«Adicionar peça|Add piece»' })); expect(screen.getByLabelText('«Peça 1|Piece 1»')).toHaveFocus(); expect(screen.getByLabelText('«Quantidade 1|Quantity 1»')).toBeInTheDocument();", "`Adicionar peça` cria os campos `Peça 1` e `Quantidade 1`, e o foco vai para o primeiro. A linha só existe depois do render, então focar no clique não adianta: ponha `autoFocus` no campo.", "`Add piece` creates the fields `Piece 1` and `Quantity 1`, and focus goes to the first. The row only exists after the render, so focusing in the click is too early: put `autoFocus` on the field."),
        ("teste", "render(<Mostra />); const a = screen.getByRole('button', { name: '«Adicionar peça|Add piece»' }); await user.click(a); await user.type(screen.getByLabelText('«Peça 1|Piece 1»'), '«Lua|Moon»'); await user.click(a); await user.type(screen.getByLabelText('«Peça 2|Piece 2»'), '«Sol|Sun»'); await user.click(screen.getByRole('button', { name: '«Remover peça 1|Remove piece 1»' })); expect(screen.getByLabelText('«Peça 1|Piece 1»')).toHaveValue('«Sol|Sun»'); expect(screen.queryByLabelText('«Peça 2|Piece 2»')).toBeNull();", "Ao remover a primeira linha, `Sol` passa a ser a `Peça 1`, com o texto dela.", "On removing the first row, `Sun` becomes `Piece 1`, with its own text."),
        ("teste", "render(<Mostra />); const a = screen.getByRole('button', { name: '«Adicionar peça|Add piece»' }); await user.click(a); await user.click(screen.getByRole('button', { name: '«Remover peça 1|Remove piece 1»' })); expect(a).toHaveFocus();", "O botão `Remover peça 1` sumiu com a linha, e o foco caiu no vazio: quem usa teclado volta ao começo da página. Leve-o a `Adicionar peça`.", "The `Remove piece 1` button vanished with its row, and focus fell into nothing: keyboard users go back to the top of the page. Move it to `Add piece`."),
        ("teste", "render(<Mostra />); await user.type(screen.getByLabelText('«Cliente|Customer»'), 'Rosa'); await user.click(screen.getByRole('button', { name: '«Adicionar peça|Add piece»' })); await user.click(screen.getByRole('button', { name: '«Encomendar|Order»' })); const c = screen.getByLabelText('«Peça 1|Piece 1»'); expect(c).toHaveAccessibleDescription(/«Peça|Piece» 1: /); await user.click(screen.getByLabelText('«Quantidade 1|Quantity 1»')); await user.click(within(screen.getByRole('alert')).getAllByRole('link')[0]); expect(c).toHaveFocus();", "A mensagem precisa estar ligada ao campo (`aria-describedby`), e ser um link no resumo: clicar nele leva o foco ao campo.", "The message must be linked to the field (`aria-describedby`), and be a link in the summary: clicking it moves focus to the field."),
        ("teste", "const f = vi.fn(); render(<Formulario aoEnviar={f} />); await user.click(screen.getByRole('button', { name: '«Encomendar|Order»' })); expect(within(screen.getByRole('alert')).getAllByRole('listitem')).toHaveLength(2); expect(screen.getByLabelText('«Cliente|Customer»')).toHaveFocus(); expect(screen.getByLabelText('«Cliente|Customer»')).toBeInvalid(); expect(f).not.toHaveBeenCalled();", "Enviar vazio mostra um `role=\"alert\"` com dois itens, marca o cliente e leva o foco até ele.", "Submitting empty shows a `role=\"alert\"` with two items, marks the customer and moves focus there."),
        ("teste", "render(<Mostra />); await user.type(screen.getByLabelText('«Cliente|Customer»'), 'Rosa'); await user.click(screen.getByRole('button', { name: '«Adicionar peça|Add piece»' })); await user.type(screen.getByLabelText('«Peça 1|Piece 1»'), '«Lua|Moon»'); await user.clear(screen.getByLabelText('«Quantidade 1|Quantity 1»')); await user.click(screen.getByRole('button', { name: '«Encomendar|Order»' })); expect(screen.getByLabelText('«Quantidade 1|Quantity 1»')).toHaveFocus(); expect(screen.getByLabelText('«Quantidade 1|Quantity 1»')).toBeInvalid(); expect(screen.getByLabelText('«Peça 1|Piece 1»')).not.toBeInvalid();", "Com só a quantidade errada, o foco vai para ela, e só ela fica marcada.", "With only the quantity wrong, focus goes to it, and it alone is marked."),
        ("teste", "const f = vi.fn(); render(<Formulario aoEnviar={f} />); await user.type(screen.getByLabelText('«Cliente|Customer»'), 'Rosa'); await user.click(screen.getByRole('button', { name: '«Adicionar peça|Add piece»' })); await user.type(screen.getByLabelText('«Peça 1|Piece 1»'), '«Lua|Moon»'); const q = screen.getByLabelText('«Quantidade 1|Quantity 1»'); await user.clear(q); await user.type(q, '3'); await user.click(screen.getByRole('button', { name: '«Encomendar|Order»' })); expect(f).toHaveBeenCalledWith({ cliente: 'Rosa', linhas: [{ peca: '«Lua|Moon»', quantidade: 3 }] });", "Com tudo certo, `aoEnviar` recebe o pedido convertido.", "With everything right, `onSend` receives the converted order."),
        ("teste", "const { container } = render(<Mostra />); await user.click(screen.getByRole('button', { name: '«Adicionar peça|Add piece»' })); await user.click(screen.getByRole('button', { name: '«Encomendar|Order»' })); expect(await _axe(container)).toEqual([]);", "A verificação de acessibilidade achou um problema no formulário com erros.", "The accessibility check found a problem in the form with errors.")],
           [("Faça em ordem: adicionar, remover, enviar, erros. Rode a cada passo.", "Go in order: add, remove, submit, errors. Run at each step."), ("O `alvo` de cada erro é o `id` do campo: dê os mesmos `id` aos `<input>`, e `document.getElementById(alvo)?.focus()` resolve o foco.", "Each error's `target` is the field's `id`: give the `<input>`s the same `id`s, and `document.getElementById(target)?.focus()` handles focus."), ("Linha nova: `{ id: crypto.randomUUID(), peca: '', quantidade: '1' }`, `key={l.id}` e `autoFocus` no campo da peça.", "New row: `{ id: crypto.randomUUID(), piece: '', quantity: '1' }`, `key={r.id}` and `autoFocus` on the piece field.")],
           ("Um formulário de verdade: linhas que entram e saem, erros que se leem e teclado do começo ao fim.", "A real form: rows that come and go, errors that can be read and keyboard from start to finish."), react=True, editaveis=["/Formulario.tsx"], principal="/Formulario.tsx", quem="rosa"),
    escolha(("O formulário passou em tudo, inclusive na verificação automática de acessibilidade (axe). O que ainda falta fazer antes de dizer “está acessível”?", "The form passed everything, including the automatic accessibility check (axe). What is still left to do before saying “it is accessible”?"), [
        op("Usar o formulário só com o teclado e com um leitor de tela", "Use the form with only the keyboard and with a screen reader", "Isso. A ferramenta acha rótulo que falta, mas não sabe se a ordem faz sentido nem se a mensagem ajuda.", "Yes. The tool finds a missing label, but cannot tell whether the order makes sense or the message helps.", ok=True),
        op("Nada: zero violações quer dizer que a página cumpre a WCAG inteira", "Nothing: zero violations means the page meets the whole of WCAG", "Ferramentas automáticas pegam só uma parte dos problemas. Os próprios autores do axe avisam.", "Automatic tools catch only part of the problems. axe's own authors say so."),
        op("Pôr `aria-label` em todos os elementos, para reforçar os rótulos", "Add `aria-label` to every element, to reinforce the labels", "Pode até piorar: ele **substitui** o texto visível para quem ouve.", "It may make things worse: it **replaces** the visible text for those listening."),
        op("Repetir a verificação em três navegadores, com o mesmo resultado", "Repeat the check in three browsers, with the same result", "A regra é a mesma nos três. Falta uma pessoa usando.", "The rule is the same in all three. What is missing is a person using it.")],
            [("O que uma máquina consegue conferir num rótulo? E o que não consegue?", "What can a machine check about a label? And what can it not?"), ("Ela sabe que existe. Sabe se ajuda?", "It knows it exists. Does it know if it helps?"), ("Não. Isso se descobre usando: Tab, Enter, e um leitor de tela.", "No. You find that out by using it: Tab, Enter, and a screen reader.")],
            ("O teste automático impede de piorar. Quem diz se está bom é quem usa.", "The automatic test keeps it from getting worse. Whoever uses it says whether it is good."), quem="lumen"),
], ("O pedido entra em texto, sai em tipos, e cada erro sabe em que campo mora.", "The order comes in as text, leaves as types, and every error knows which field it lives in."), quem="lumen")
