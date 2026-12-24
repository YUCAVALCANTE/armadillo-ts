#!/usr/bin/env python3
"""Grava img/ a partir dos desenhos em vitral.py, bichos.py e cenas.py.

  python3 ferramentas/arte/renderizar.py          # só os SVG
  python3 ferramentas/arte/renderizar.py --png    # também os PNG (precisa de node com Playwright)
"""
import random
import re
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from bichos import bicho, dentro  # noqa: E402
from cenas import CENAS, PETALAS, andaime, janela, nave, petala, prateleira, rosacea
from cenas import icones as desenhos  # noqa: E402
from vitral import AZ, CH, CHL, CR, NO, OU, RX, VD, VM, Vitral, cor, ogiva, svg  # noqa: E402

IMG = AQUI.parent.parent / "img"
CHEIO = 'fill="currentColor" fill-opacity=".3"'
ICONES = {
    "certo": '<path d="M12 34L26 49L53 16"/>',
    "errado": '<path d="M16 16L48 48M48 16L16 48"/>',
    "cadeado": f'<path {CHEIO} d="M13 30H51V55H13Z"/><path d="M21 30V21C21 7 43 7 43 21V30M32 40V46"/>',
    "missao": f'<path {CHEIO} d="M14 56V30C14 18 24 12 32 6C40 12 50 18 50 30V56Z"/><path d="M32 6V56M14 34H50"/>',
    "vidro": f'<path {CHEIO} d="M12 14L36 9L54 30L46 54L14 48Z"/><path d="M36 9L30 33L14 48M30 33L54 30"/>',
    "livro": f'<path {CHEIO} d="M8 14C18 10 27 11 32 17V54C27 48 18 47 8 51Z"/><path {CHEIO} d="M56 14C46 10 37 11 32 17V54C37 48 46 47 56 51Z"/>',
    "baixar": '<path d="M32 8V40M18 28L32 42L46 28M10 54H54"/>',
    "volta": '<path d="M14 26C20 10 46 8 52 28C56 48 32 60 18 46"/><path d="M12 10V27H29"/>',
    "medalha": f'<circle {CHEIO} cx="32" cy="38" r="17"/><path d="M22 24L14 7M42 24L50 7M32 29V47M23 38H41"/>',
    "chama": f'<path {CHEIO} d="M33 6C36 18 50 24 50 40C50 52 41 58 32 58C22 58 14 51 14 40C14 32 20 28 22 20C28 24 28 28 28 30C33 26 35 16 33 6Z"/>',
    "som": f'<path {CHEIO} d="M8 24H19L33 11V53L19 40H8Z"/><path d="M42 23C47 28 47 36 42 41M49 15C59 25 59 39 49 49"/>',
    "mudo": f'<path {CHEIO} d="M8 24H19L33 11V53L19 40H8Z"/><path d="M43 24L57 40M57 24L43 40"/>',
    "ajustes": '<path d="M8 18H34M46 18H56M8 46H16M28 46H56"/>' + f'<circle {CHEIO} cx="40" cy="18" r="6"/><circle {CHEIO} cx="22" cy="46" r="6"/>',
    "pessoa": f'<circle {CHEIO} cx="32" cy="20" r="11"/><path {CHEIO} d="M10 56C12 40 22 36 32 36C42 36 52 40 54 56Z"/>',
    "lampada": f'<path {CHEIO} d="M32 7C18 7 12 20 18 31C22 37 24 39 24 45H40C40 39 42 37 46 31C52 20 46 7 32 7Z"/><path d="M26 54H38"/>',
    "seta": '<path d="M9 32H52M36 15L53 32L36 49"/>',
    "camadas": f'<path {CHEIO} d="M32 8L56 21L32 34L8 21Z"/><path d="M8 33L32 46L56 33M8 44L32 57L56 44"/>',
    "estrela": f'<path {CHEIO} d="M32 6L40 24L59 26L45 39L49 58L32 48L15 58L19 39L5 26L24 24Z"/>',
    "olho": f'<path {CHEIO} d="M5 32C16 14 48 14 59 32C48 50 16 50 5 32Z"/><circle cx="32" cy="32" r="8"/>',
    "teste": f'<path {CHEIO} d="M10 8H54V56H10Z"/><path d="M19 22L24 27L32 17M39 23H46M19 41L24 46L32 36M39 42H46"/>',
    "encaixe": f'<path {CHEIO} d="M8 14H30V24C40 18 40 46 30 40V50H8Z"/><path d="M38 14H56V50H38"/>',
}


def icones():
    s = "".join(f'<symbol id="{k}" viewBox="0 0 64 64"><g fill="none" stroke="currentColor" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round">{d}</g></symbol>' for k, d in ICONES.items())
    return f'<svg xmlns="http://www.w3.org/2000/svg">{s}</svg>\n'


def moldura():
    """A cercadura dos painéis: lascas de vidro tortas, de larguras diferentes, entre dois fios de chumbo (border-image de 240, fatia 24)."""
    v = Vitral("mo", 9, veu=False, chumbo=3)
    r = random.Random(5)
    T, P = [AZ[0], RX[0], AZ[4], VD[0], RX[2], AZ[1], VD[2], OU[2]], 240
    for lado in range(4):
        # as emendas: a primeira e a última são retas, para o desenho se repetir sem degrau
        larg = [r.uniform(.6, 1.5) for _ in range(8)]
        x, em = 24, [(24, 24)]
        for w in larg[:-1]:
            x += w * 192 / sum(larg)
            g = r.uniform(-6, 6)
            em.append((x + g, x - g))
        em.append((216, 216))
        for i in range(8):
            (a0, a1), (b0, b1) = em[i], em[i + 1]
            q = lambda t, d: {0: f"{t:.1f} {d}", 1: f"{t:.1f} {P - 24 + d}", 2: f"{d} {t:.1f}", 3: f"{P - 24 + d} {t:.1f}"}[lado]
            v.peca(f"M{q(a0, 3)}L{q(b0, 3)}L{q(b1, 21)}L{q(a1, 21)}Z", cor(T[(i * 3 + lado) % 8], r.uniform(-.16, .14)))
    for x, y in ((3, 3), (219, 3), (3, 219), (219, 219)):
        v.peca(f"M{x} {y}h18v18h-18Z", OU[0])
    m = v.fecha()
    for x, y in ((12, 12), (228, 12), (12, 228), (228, 228)):
        m += f'<path d="M{x} {y - 6}L{x + 6} {y}L{x} {y + 6}L{x - 6} {y}Z" fill="{VM[0]}" stroke="{CH}" stroke-width="2"/>'
    m += f'<path d="M1.500 1.500H238.500V238.500H1.500ZM22.500 22.500H217.500V217.500H22.500Z" fill="none" stroke="{CH}" stroke-width="3"/><path d="M1 1H239" stroke="{CHL}" stroke-width="1"/>'
    return svg("0 0 240 240", m, v.defs(), ' width="240" height="240"')


def friso():
    """O ornamento sob o nome de cada vão: uma roseta e losangos que diminuem, em vidro."""
    v = Vitral("fr", 4, veu=False, chumbo=3)
    for s in (-1, 1):
        for i, (x, q, c) in enumerate(((44, 15, AZ[1]), (78, 12, RX[1]), (106, 9.5, VD[1]), (129, 7.5, AZ[1]), (148, 5.5, RX[1]))):
            v.peca(f"M{s * x} {-q}L{s * x + q * 1.15:.1f} 0L{s * x} {q}L{s * x - q * 1.15:.1f} 0Z", c)
    for a in range(0, 360, 60):
        import math
        p = lambda r_, g: f"{r_ * math.cos(math.radians(g)):.1f} {r_ * math.sin(math.radians(g)):.1f}"
        v.peca(f"M{p(6, a)}Q{p(17, a - 24)} {p(22, a)}Q{p(17, a + 24)} {p(6, a)}Z", OU[0] if a % 120 else OU[2])
    v.peca("M-7 0A7 7 0 1 1 7 0A7 7 0 1 1 -7 0Z", VM[0])
    return svg("-160 -26 320 52", v.fecha(), v.defs())


def trinca():
    """O vidro da resposta errada: uma pancada no canto, com rachaduras que vão até o chumbo e poucas pontas curtas para dentro."""
    d = "M66 34L90 22M66 34L74 12L72 0M66 34L90 50M66 34L72 58L64 80L68 100M66 34L48 24L40 8L42 0M66 34L46 46L34 44M72 58L90 72M46 46L42 58"
    cacos = f'<path d="M66 34L74 12L90 22Z" fill="#fff" fill-opacity=".5"/><path d="M66 34L90 50L72 58Z" fill="#7a1c10" fill-opacity=".28"/>'
    return svg("0 0 90 100", cacos + f'<path d="{d}" fill="none" stroke="{CH}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="66" cy="34" r="3.200" fill="{CH}"/>', "", ' preserveAspectRatio="none"')


def pedra():
    """A parede: blocos de pedra que se repetem sem emenda (368 x 208)."""
    r, s = random.Random(4), '<rect width="368" height="208" fill="#0f1228"/>'
    for j in range(4):
        for i in range(-1, 4):
            t = r.choice(["#191e3f", "#171b39", "#1b2145", "#181c3c"]) if i >= 0 else None
            x = i * 92 + (46 if j % 2 else 0)
            if i < 0 or x + 88 > 368:  # o bloco da beirada continua do outro lado
                if i == 3:
                    s += f'<rect x="{x}" y="{j * 52}" width="88" height="48" rx="3" fill="#181c3c"/><rect x="{x - 368}" y="{j * 52}" width="88" height="48" rx="3" fill="#181c3c"/>'
                continue
            s += f'<rect x="{x}" y="{j * 52}" width="88" height="48" rx="3" fill="{t}"/>'
            if r.random() < .3:
                s += f'<path d="M{x + 14} {j * 52 + 12}h{r.randrange(14, 40)}" stroke="#262d58" stroke-width="3" stroke-linecap="round"/>'
    return svg("0 0 368 208", s, "", ' width="368" height="208"')


def marca():
    """O ícone: a cabeça e a carapaça do Armadillo numa rosácea pequena."""
    v = Vitral("ic", 5, veu=False, chumbo=7)
    v.raios(256, 256, [0, 150, 236], 12, [AZ, VM[:3] + OU[:1]], 7)
    d, b = dentro("bola", "icb", "translate(256 372) scale(1.55)")
    return svg("0 0 512 512", f'<rect width="512" height="512" rx="96" fill="#14172f"/><circle cx="256" cy="256" r="236" fill="{CH}"/>{v.fecha()}<circle cx="256" cy="256" r="236" fill="none" stroke="#5a628f" stroke-width="12"/>{b}', v.defs() + d)


def selo():
    """O vidro dos selos que não são de um mundo: um leque de âmbar e azul com o miolo claro, onde vai o ícone."""
    v = Vitral("sl", 8, veu=False, chumbo=4)
    v.raios(60, 60, [38, 74], 10, [*AZ, *OU[:2], VD[1]], 4)
    v.peca("M22 60a38 38 0 1 0 76 0a38 38 0 1 0 -76 0Z", CR[0], 5, estria=(44, 42, 12))
    return svg("0 0 120 120", v.fecha(), v.defs())


def quieto(t):
    """Fora da página não há CSS: a pálpebra (piscada) sai fechada e o véu de sombra não aparece."""
    return re.sub(r'class="(palpebra|s k\d)"', r'class="\1" opacity="0"', t)


def grava(nome, txt):
    p = IMG / nome
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(txt, encoding="utf-8")


def ementa():
    """A arte da página da ementa: as mesmas peças do jogo, montadas de outro jeito."""
    pasta = AQUI.parent.parent / "ementa/arte"
    sai = lambda nome, t: (pasta / f"{nome}.svg").write_text(quieto(t), encoding="utf-8")
    miolo = lambda t: (re.search(r"<defs>(.*?)</defs>", t, re.S)[1], re.sub(r"^<svg[^>]*>\s*<defs>.*?</defs>|</svg>\s*$", "", t, flags=re.S))
    # a cena do topo
    d1, m1 = miolo(nave(1440, 860))
    d2, m2 = miolo(rosacea("ea", medalhas=False, falta=6))
    d3, m3 = miolo(andaime())
    d4, m4 = dentro("armadillo", "eb", "translate(1092 722) scale(1.62)")
    v = Vitral("ec", 5, veu=False)
    v.grade(-500, -20, -60, 440, 62, VD)  # a peça que falta: o mesmo contorno do vão, na mesma escala, só girada
    corda = f'<path d="M812 0V344" stroke="{CH}" stroke-width="7"/><path d="M812 0V344" stroke="#d99a2e" stroke-width="3"/>'
    peca = f'<clipPath id="ecp"><path d="{petala(6)}"/></clipPath><linearGradient id="ecl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f0b44a" stop-opacity=".22"/><stop offset="1" stop-color="#f0b44a" stop-opacity="0"/></linearGradient>'
    pend = f'<g transform="translate(812 340) rotate(-236) scale(.47) translate(392 -227)"><g clip-path="url(#ecp)">{v.fecha()}</g><path d="{petala(6)}" fill="none" stroke="{CH}" stroke-width="9" stroke-linejoin="round"/></g>'
    luz = '<path d="M946 440L820 716H1400L1246 440Z" fill="url(#ecl)"/>'
    alt = '<title id="ac-t">Dentro da catedral: a rosácea de vitral perdeu um vidro, e o tatu-bola Armadillo, em cima do andaime, espera a peça que desce pela corda.</title>'
    sai("cena", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 860" preserveAspectRatio="xMidYMid slice" role="img" aria-labelledby="ac-t">{alt}<defs>{d1}{d2}{d3}{d4}{v.defs()}{peca}</defs>{m1}'
        f'{luz}<g transform="translate(1096 262) scale(.47)">{m2}</g><g transform="translate(742 706) scale(.9)">{m3}</g>{corda}{pend}<circle cx="812" cy="340" r="9" fill="none" stroke="{CH}" stroke-width="10"/><circle cx="812" cy="340" r="9" fill="none" stroke="#8a8aa6" stroke-width="4"/>{m4}</svg>\n')
    # os mapas: a rosácea no computador, uma janela alta no celular
    d2, m2 = miolo(rosacea("em", R=471, medalhas=False))
    sai("mapa", svg("0 0 1112 1010", f'<g transform="translate(556 509)">{m2}</g>', d2))
    v = Vitral("el", 12, veu=False, chumbo=3.6)
    arco = ogiva(18, 24, 354, 1744)
    v.raios(195, 170, [0, 46, 110, 190, 300], 14, [OU, OU, [*OU[:2], *AZ], AZ], 3.6)
    gloria = f'<g clip-path="url(#elg)">{v.fecha()}</g>'  # os raios param na linha onde começa a faixa azul
    v.grade(0, 170, 390, 1776, 60, NO, 3.6)
    fundo, quadros = v.fecha() + gloria + f'<path d="M0 170H390" stroke="{CH}" stroke-width="9"/>', ""
    for k, (x, y, larg) in enumerate(((112.5, 328, 160), (277.5, 328, 160), (195, 512, 325), (112.5, 764, 160), (277.5, 764, 160), (112.5, 1016, 160), (277.5, 1016, 160), (195, 1200, 325), (195, 1452, 325), (195, 1636, 325))):
        x0, y0, alto = x - larg / 2, y - 86, 172
        v.grade(x0, y0, x0 + larg, y0 + alto, 46, PETALAS[k], 3.6)
        quadros += f'{v.fecha()}<rect x="{x0}" y="{y0}" width="{larg}" height="{alto}" fill="none" stroke="{CH}" stroke-width="9"/>'
    quadros += "".join(f'<path d="M28 {y}H362" stroke="{CH}" stroke-width="12"/>' for y in (420, 1108, 1544))  # chumbo entre fileiras vizinhas
    borda = "".join(f'<path d="{arco}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>' for c, w in (("#232848", 30), ("#3a4170", 22), (CH, 3)))
    sai("mapa-celular", svg("0 0 390 1776", f'<g clip-path="url(#ela)">{fundo}{quadros}</g>{borda}', f'<clipPath id="ela"><path d="{arco}"/></clipPath><clipPath id="elg"><path d="M0 0H390V170H0Z"/></clipPath>{v.defs()}'))
    # os bichos, os medalhões e as janelas de cada um
    for n, arq in (("armadillo", "p-armadillo"), ("rosa", "p-aprendiz"), ("lumen", "p-mentor")):
        sai(arq, bicho(n, "e" + n[:2]).replace("<svg ", '<svg aria-hidden="true" ', 1))
    for i, t in enumerate(desenhos(), 1):
        sai(f"lugar-{i:02d}", f'<svg class="lugar" viewBox="-6 -7 112 112" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false"><circle cx="50" cy="49" r="53" fill="{CR[0]}" stroke="{CH}" stroke-width="5"/><path d="M10 38C15 20 29 9 45 7" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>{t}</svg>\n')
    for i, cores in enumerate(((OU[1], OU[3], CR[2], "#f7dfa6"), ("#bfe0d3", "#d5ecdf", "#a9d6c8", CR[1]), ("#b9cdea", "#cddcf2", "#a7bfe2", "#dfe6f5")), 1):
        v = Vitral(f"ej{i}", 20 + i, veu=False, chumbo=3.6)
        v.raios(165, 150, [0, 58, 112, 270], 13, list(cores))
        sai(f"janela-{i}", svg("0 0 330 330", v.fecha(), v.defs(), ' preserveAspectRatio="xMidYMid slice"'))
    v = Vitral("ep", 27, veu=False, chumbo=4)
    v.grade(0, 0, 330, 50, 50, ["#5d6384", "#6c7296", "#565c7c", "#777da2"])
    sai("piso", svg("0 0 330 50", v.fecha() + f'<path d="M0 3H330" stroke="{CH}" stroke-width="7"/>', v.defs(), ' preserveAspectRatio="none"'))
    sai("janela-inteira", janela("m10"))


def main():
    for n in CENAS:
        grava(f"cenas/{n}.svg", quieto(janela(n)))
    grava("cenas/rosacea.svg", quieto(rosacea()))
    grava("cenas/nave.svg", nave())
    grava("cenas/prateleira.svg", prateleira())
    for n, arq in (("armadillo", "armadillo"), ("rosa", "rosa"), ("lumen", "lumen"), ("bola", "bola"), ("bolinha", "bolinha")):
        grava(f"bichos/{arq}.svg", quieto(bicho(n)))
    grava("ui/icones.svg", icones())
    grava("ui/moldura.svg", moldura())
    grava("ui/pedra.svg", pedra())
    grava("ui/friso.svg", friso())
    grava("ui/trinca.svg", trinca())
    grava("ui/selo.svg", selo())
    grava("icone.svg", marca())
    ementa()
    if "--png" in sys.argv:
        subprocess.run(["node", str(AQUI / "png.mjs")], check=True)
    print("img/ gravada")


if __name__ == "__main__":
    main()
