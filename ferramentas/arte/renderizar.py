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
from cenas import CENAS, andaime, janela, nave, rosacea  # noqa: E402
from vitral import AZ, CH, CHL, CR, OU, RX, VD, VM, Vitral, cor, ogiva, svg  # noqa: E402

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
    """O vidro da resposta errada: rachaduras que nascem no chumbo e se abrem para dentro, longe do texto."""
    d = "M0 74L26 78L44 92M26 78L34 70L54 72M0 58L18 66L26 78M300 20L272 26L258 12L246 0M272 26L262 38L238 30M300 44L284 38L272 26M250 100L262 84L284 80L300 84M262 84L252 74"
    return svg("0 0 300 100", f'<path d="{d}" fill="none" stroke="{CH}" stroke-width="2.6" stroke-linejoin="round" vector-effect="non-scaling-stroke"/>', "", ' preserveAspectRatio="none"')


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


def quieto(t):
    """Fora da página não há CSS: a pálpebra (piscada) sai fechada e o véu de sombra não aparece."""
    return re.sub(r'class="(palpebra|s k\d)"', r'class="\1" opacity="0"', t)


def grava(nome, txt):
    p = IMG / nome
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(txt, encoding="utf-8")


def main():
    for n in CENAS:
        grava(f"cenas/{n}.svg", quieto(janela(n)))
    grava("cenas/rosacea.svg", quieto(rosacea()))
    grava("cenas/nave.svg", nave())
    grava("cenas/andaime.svg", andaime())
    for n, arq in (("armadillo", "armadillo"), ("rosa", "rosa"), ("lumen", "lumen"), ("bola", "bola")):
        grava(f"bichos/{arq}.svg", quieto(bicho(n)))
    grava("ui/icones.svg", icones())
    grava("ui/moldura.svg", moldura())
    grava("ui/pedra.svg", pedra())
    grava("ui/friso.svg", friso())
    grava("ui/trinca.svg", trinca())
    grava("icone.svg", marca())
    if "--png" in sys.argv:
        subprocess.run(["node", str(AQUI / "png.mjs")], check=True)
    print("img/ gravada")


if __name__ == "__main__":
    main()
