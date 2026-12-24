"""Armadillo.ts · peças para escrever as lições: textos bilíngues, código traduzido, cartões e exercícios.

O código é escrito uma vez, em português, e vira inglês pelo glossário (nomes de variável, tipo, arquivo e textos entre aspas).
Onde o glossário não basta: «português|english» no meio do código e, nos comentários, "// português || english".
Todo trecho de código dos cartões e das perguntas é conferido no compilador pelos testes: por padrão, tem de compilar sem
nenhum erro; `erra=[2322]` diz que o trecho mostra exatamente esses erros; `solto=True` marca pedaços que não rodam sozinhos.
"""
import json
import re

# Nomes que aparecem no código. A tradução vale para palavras inteiras; vidroAzul usa as partes (vidro + Azul), na mesma ordem,
# então nomes compostos com outra ordem em inglês entram inteiros no glossário do mundo.
GLOSSARIO = {
    "peca": "piece", "pecas": "pieces", "cor": "color", "cores": "colors", "preco": "price", "largura": "width", "altura": "height", "nome": "name",
    "etiqueta": "label", "etiquetas": "labels", "janela": "window", "janelas": "windows", "vitral": "glass", "vidro": "glass", "total": "total",
    "azul": "blue", "vermelho": "red", "verde": "green", "ambar": "amber", "violeta": "violet", "rubi": "ruby", "quantidade": "quantity",
    "pedido": "order", "pedidos": "orders", "cliente": "customer", "texto": "text", "valor": "value", "valores": "values", "lista": "list", "itens": "items", "item": "item",
    "codigo": "code", "estado": "status", "erro": "error", "erros": "errors", "dados": "data", "mostra": "demo", "resultado": "result", "titulo": "title",
}


COMUNS = dict(GLOSSARIO)


def glossario(novos):
    """Os nomes deste mundo, somados aos comuns (chame no topo do mundo, antes de qualquer codigo()).

    Um nome comum não pode mudar de tradução; os dos outros mundos não entram."""
    for k, v in novos.items():
        assert COMUNS.get(k, v) == v, f"glossário: {k!r} já traduz para {COMUNS[k]!r}, não para {v!r}"
    GLOSSARIO.clear()
    GLOSSARIO.update(COMUNS)
    GLOSSARIO.update(novos)


def P(pt, en):
    return {"pt": pt, "en": en}


def _marcas(t, k):
    return re.sub(r"«([^|»]*)\|([^»]*)»", lambda m: m.group(k), t)


def _glossar(t):
    """Traduz os nomes do código; o que veio marcado com « » fica como foi escrito."""
    partes = re.split(r"(«[^|»]*\|[^»]*»)", t)
    return "".join(_marcas(p, 2) if p.startswith("«") else re.sub(r"[A-Za-zÀ-ÿ_][A-Za-zÀ-ÿ_]*", lambda m: _nome(m.group(0)), p) for p in partes)


def _nome(w):
    if w.startswith("_"):  # nomes internos das provas
        return w
    if w in GLOSSARIO:
        return GLOSSARIO[w]
    baixo = w[0].lower() + w[1:]
    if baixo in GLOSSARIO:  # Peca, Janela
        r = GLOSSARIO[baixo]
        return r[0].upper() + r[1:]
    if w.isupper() and w.lower() in GLOSSARIO:
        return GLOSSARIO[w.lower()].upper()
    if "_" in w:
        return "_".join(_nome(x) if x else x for x in w.split("_"))
    ps = re.findall(r"[A-Z]?[a-zà-ÿ]+|[A-Z]+(?![a-z])", w)
    if len(ps) > 1 and "".join(ps) == w and any(p.lower() in GLOSSARIO for p in ps):  # precoTotal
        return "".join(_nome(p) for p in ps)
    return w


def cod(t):
    """Código em português -> {"pt": ..., "en": ...}."""
    t = t.strip("\n")
    pt, en = [], []
    for lin in t.split("\n"):
        c, sep, com = lin.partition("// ")
        if sep and "||" in com:
            a, b = com.split("||", 1)
            pt.append(_marcas(c, 1) + "// " + a.strip())
            en.append(_glossar(c) + "// " + b.strip())
        else:
            pt.append(_marcas(lin, 1))
            en.append(_glossar(lin))
    return {"pt": "\n".join(pt), "en": "\n".join(en)}


def _arqs(d, padrao="/main.ts"):
    """{'/nome.ts': código} ou só o código -> {"pt": {...}, "en": {...}}, com o nome dos arquivos também traduzido."""
    if isinstance(d, str):
        d = {padrao: d}
    r = {"pt": {}, "en": {}}
    for n, c in d.items():
        x = c if isinstance(c, dict) else cod(c)
        r["pt"][n], r["en"][_glossar(n)] = x["pt"], x["en"]
    return r


def _par(v):
    return {"pt": v, "en": _glossar(v)} if isinstance(v, str) else {"pt": list(v), "en": [_glossar(x) for x in v]}


def T(codigo, erra=(), solto=False, react=False, opcoes=None, arquivo=None):
    """Um trecho para ler: vira {trecho, confere}. Use com ** nos cartões e nas perguntas."""
    return {"trecho": cod(codigo), "_confere": None if solto else {"erra": sorted(erra), "react": react, "opcoes": opcoes, "arquivo": arquivo or ("/App.tsx" if react else "/main.ts")}}


# ---------- cartões e exercícios ----------
def ideia(titulo, texto, quem=None, termo=None, **mais):
    c = {"titulo": P(*titulo), "texto": [P(*t) for t in texto]}
    if quem:
        c["quem"] = quem
    if termo:
        c["termo"] = {"termo": P(*termo[0]), "def": P(*termo[1])}
    c.update(mais)
    return c


def _mais(e, quem, mais):
    if quem:
        e["quem"] = quem
    e.update(mais)
    return e


def op(pt, en, fb_pt, fb_en, ok=False):
    return {"texto": P(pt, en), "ok": ok, "fb": P(fb_pt, fb_en)}


def escolha(pergunta, opcoes, pistas, explica, quem=None, **mais):
    return _mais({"tipo": "escolha", "pergunta": P(*pergunta), "opcoes": opcoes, "pistas": [P(*p) for p in pistas], "explicacao": P(*explica)}, quem, mais)


def banca(pergunta, bancada, pistas, explica, previsao=None, quem=None, **mais):
    e = {"tipo": "bancada", "pergunta": P(*pergunta), "bancada": bancada, "pistas": [P(*p) for p in pistas], "explicacao": P(*explica)}
    if previsao:
        q, ops, certa, ex = previsao
        e["previsao"] = {"pergunta": P(*q), "opcoes": [P(*o) for o in ops], "certa": certa, "explica": P(*ex)}
    return _mais(e, quem, mais)


def encaixe(pergunta, alvo, itens, pistas, explica, antes="", quem=None, **mais):
    """alvo: o tipo (declaração inteira, com `type Moldura = ...`); itens: [(código do valor, cabe?, pt, en)]. O teste compila cada um."""
    b = {"tipo": "encaixe", "alvo": cod(alvo), "itens": [{"codigo": cod(c), "cabe": k, "fb": P(a, e)} for c, k, a, e in itens]}
    return banca(pergunta, b, pistas, explica, quem=quem, **mais)


def linha(pergunta, codigo_, certa, erro, pistas, explica, fbs=None, quem=None, rotulo=None, erra=None, opcoes=None, **mais):
    """certa: número da linha (a partir de 1); erro: a mensagem original; erra: o código TS esperado nessa linha (o teste confere)."""
    b = {"tipo": "linha", "codigo": cod(codigo_), "certa": certa, "erro": erro if isinstance(erro, dict) or erro is None else cod(erro), "fbs": {str(k): P(*v) for k, v in (fbs or {}).items()}}
    if rotulo:
        b["rotulo"] = P(*rotulo)
    b["_confere"] = {"erra": erra, "opcoes": opcoes} if erra else None
    return banca(pergunta, b, pistas, explica, quem=quem, **mais)


def ordenar(pergunta, cartoes, pistas, explica, embaralho=None, quem=None, **mais):
    """cartoes na ordem certa: [(pt, en, por que ela vem aí pt, en)]."""
    return banca(pergunta, {"tipo": "ordenar", "cartoes": [{"texto": P(a, b), "fb": P(c, d)} for a, b, c, d in cartoes], **({"embaralho": embaralho} if embaralho else {})}, pistas, explica, quem=quem, **mais)


def classificar(pergunta, categorias, itens, pistas, explica, quem=None, **mais):
    """categorias: [(id, pt, en)]; itens: [(pt, en, id certo, por que pt, en)]."""
    return banca(pergunta, {"tipo": "classificar", "categorias": [{"id": i, "texto": P(a, b)} for i, a, b in categorias],
                            "itens": [{"texto": P(a, b), "certa": c, "fb": P(d, e)} for a, b, c, d, e in itens]}, pistas, explica, quem=quem, **mais)


def codigo(pergunta, base, solucao, provas, pistas, certo, pecas=(), editaveis=None, principal=None, react=False, testes=None, mutantes=(), importa=None, quem=None, **mais):
    """provas: [(tipo, código, retorno pt, retorno en)], da mais básica para a mais fina.

    tipo 'tipo': bloco de tipos que precisa compilar; 'roda': expressão que não pode dar false; 'teste': corpo com expect;
    'texto': expressão regular no que a pessoa escreveu ('!texto' = não pode aparecer); um par (pt, en) quando muda com o idioma.
    mutantes: [(arquivo, código quebrado, retorno pt, en)]: os testes da pessoa precisam reprovar cada um."""
    padrao = "/App.tsx" if react else "/main.ts"
    e = {"tipo": "codigo", "pergunta": P(*pergunta), "base": _arqs(base, padrao), "solucao": _arqs(solucao, padrao)}
    e["principal"] = _par(principal or (padrao if isinstance(base, str) else next(iter(base))))
    for k in ("pt", "en"):
        e["solucao"][k] = {**e["base"][k], **e["solucao"][k]}
    if editaveis:
        e["editaveis"] = _par(editaveis)
    v = {"pt": [], "en": []}
    for tipo, teste, a, b in provas:
        c = P(*teste) if isinstance(teste, tuple) else {"pt": teste, "en": teste} if tipo.endswith("texto") and "«" not in teste and "|" in teste else cod(teste)
        nega = {"nega": True} if tipo.startswith("!") else {}
        v["pt"].append({"tipo": tipo.lstrip("!"), "codigo": c["pt"], "fb": a, **nega})
        v["en"].append({"tipo": tipo.lstrip("!"), "codigo": c["en"], "fb": b, **nega})
    e["provas"] = v
    e["pistas"], e["certo"] = [P(*p) for p in pistas], P(*certo)
    if pecas:
        cs = [cod(p) for p in pecas]
        e["pecas"] = {"pt": [c["pt"] for c in cs], "en": [c["en"] for c in cs]}
    if react:
        e["react"] = True
        e.setdefault("mostra", True)
    if importa:
        e["provaImporta"] = cod(importa)
    if testes:
        e["testes"] = _par(testes)
    if mutantes:
        e["mutantes"] = {"pt": [], "en": []}
        for arq, c, a, b in mutantes:
            x = cod(c)
            e["mutantes"]["pt"].append({"arquivo": arq, "codigo": x["pt"], "fb": a})
            e["mutantes"]["en"].append({"arquivo": _glossar(arq), "codigo": x["en"], "fb": b})
    return _mais(e, quem, mais)


def licao(titulo, minutos, cartoes, exercicios, diario, quem="armadillo", seo=None):
    return {"titulo": P(*titulo), "minutos": minutos, "quem": quem, "cartoes": cartoes, "exercicios": exercicios, "diario": P(*diario), "seo": seo}
