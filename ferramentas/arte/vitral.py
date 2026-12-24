"""O material do Armadillo.ts: vitral artesanal. Vidro soprado (estrias, bolhas, borda mais escura), chumbo com brilho e pontos de solda.

Cada peça de vidro sai com um véu de sombra por cima (classe "s kN", N de 0 a 9). Na página, o véu some conforme a lição avança:
o vitral vai acendendo pedaço por pedaço.
"""
import math
import random

CH, CHL = "#17151f", "#5b5a70"  # chumbo e o brilho do chumbo
VM = ["#c4462f", "#d9583a", "#e3893a", "#b3382a", "#ef9a5a"]
AZ = ["#2f6fb0", "#4a8fd0", "#255a94", "#6fb0e0", "#3a78b8"]
VD = ["#3b9a8a", "#58b59a", "#2c7a70", "#86c98a", "#4aa58c"]
RX = ["#8e4fb0", "#a86ac8", "#743f96", "#c08ad8", "#8a52b4"]
OU = ["#f0b44a", "#f5cf7a", "#d99a2e", "#ffe0a0", "#e8a83c"]
NO = ["#1f2c5c", "#263a74", "#1a2550", "#30488a", "#22356a"]  # noite
CR = ["#fdf3dc", "#f6e6c2", "#fbeccd", "#efdcb4"]


def cor(c, f):
    """Clareia (f > 0) ou escurece (f < 0) uma cor."""
    a = [int(c[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + ((255 - x) if f > 0 else x) * f):02x}" for x in a)


class Vitral:
    def __init__(self, k, seed=1, veu=True, chumbo=4.2):
        self.k, self.r, self.veu, self.w = k, random.Random(seed), veu, chumbo
        self.vidro, self.linhas, self.solda, self.grads, self.n = [], [], [], {}, 0

    def grad(self, c):
        """Luz que atravessa: o meio da peça mais claro, a beirada mais funda."""
        if c not in self.grads:
            self.grads[c] = f"{self.k}g{len(self.grads)}"
        return f"url(#{self.grads[c]})"

    def peca(self, d, c, w=None, estria=None, passo=None, chumbo=True):
        """Uma peça: d é o contorno (caminho fechado), estria = (x, y, tamanho) põe uma estria e bolhas dentro dela."""
        n = passo if passo is not None else self.r.randrange(10)
        s = f'<path d="{d}" fill="{self.grad(c)}"/>'
        if estria:
            x, y, t = estria
            a = self.r.uniform(-.5, .5)
            dx, dy = math.cos(a) * t, math.sin(a) * t
            s += f'<path d="M{x - dx:.0f} {y - dy:.0f}q{dx * .9:.0f} {dy - t * .22:.0f} {dx * 1.7:.0f} {dy * 1.8:.0f}" fill="none" stroke="#fff" stroke-opacity=".26" stroke-width="{max(1.6, t * .11):.1f}" stroke-linecap="round"/>'
            if self.r.random() < .35:
                s += f'<circle cx="{x + dx * .4:.0f}" cy="{y + t * .4:.0f}" r="{max(1, t * .06):.1f}" fill="#fff" fill-opacity=".34"/>'
        if self.veu:
            s += f'<path class="s k{n}" d="{d}" fill="#0c0f24"/>'
        self.vidro.append(s)
        if chumbo:
            self.linhas.append((d, w or self.w))
        return self

    def poli(self, ps, c, w=None, passo=None):
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in ps) + "Z"
        xs, ys = [p[0] for p in ps], [p[1] for p in ps]
        t = min(max(xs) - min(xs), max(ys) - min(ys)) * .26
        return self.peca(d, c, w, (sum(xs) / len(xs), sum(ys) / len(ys), t) if t > 5 else None, passo)

    def grade(self, x0, y0, x1, y1, passo, cores, w=None, sobe=False):
        """Fundo em quadriláteros tortos."""
        r = self.r
        nx, ny = max(1, round((x1 - x0) / passo)), max(1, round((y1 - y0) / passo))
        P = [[(x0 + (x1 - x0) * i / nx + (r.uniform(-.28, .28) * passo if 0 < i < nx else 0), y0 + (y1 - y0) * j / ny + (r.uniform(-.28, .28) * passo if 0 < j < ny else 0)) for i in range(nx + 1)] for j in range(ny + 1)]
        for j in range(ny):
            for i in range(nx):
                self.poli([P[j][i], P[j][i + 1], P[j + 1][i + 1], P[j + 1][i]], r.choice(cores), w, (9 - int(9.99 * (j + r.random() * .8) / (ny + .8))) if sobe else None)
                if r.random() < .3:
                    self.solda.append(P[j][i])
        return self

    def raios(self, cx, cy, aneis, n, cores, w=None, a0=0, a1=360):
        """Fundo em leque: anéis de raios saindo de um ponto, como a glória dos vitrais. cores: uma lista por anel (ou uma só)."""
        r = self.r
        tot = n
        for k in range(len(aneis) - 1):
            r0, r1 = aneis[k], aneis[k + 1]
            cs = cores[k % len(cores)] if isinstance(cores[0], list) else cores
            fora = [(a0 + (a1 - a0) * i / tot + (r.uniform(-.22, .22) * (a1 - a0) / tot if 0 < i < tot else 0)) for i in range(tot + 1)]
            if a1 - a0 == 360:
                fora[-1] = fora[0] + 360
            p = lambda q, a: (cx + q * math.cos(math.radians(a)), cy + q * math.sin(math.radians(a)))
            for i in range(tot):
                a, b = fora[i], fora[i + 1]
                ps = [p(r0, a), p(r1, a), p(r1, b), p(r0, b)]
                q = ["%.1f %.1f" % x for x in ps]
                # arcos de verdade: o fim de um anel e o começo do seguinte são o mesmo chumbo
                d = f"M{q[0]}L{q[1]}A{r1} {r1} 0 0 1 {q[2]}L{q[3]}" + (f"A{r0} {r0} 0 0 0 {q[0]}Z" if r0 > 0 else "Z")
                xs, ys = [x for x, _ in ps], [y for _, y in ps]
                t = min(max(xs) - min(xs), max(ys) - min(ys)) * .26
                self.peca(d, r.choice(cs), w, (sum(xs) / 4, sum(ys) / 4, t) if t > 5 else None)
        return self

    def traco(self, d, w=3, c=CH, op=1):
        """Grisalha: o traço pintado sobre o vidro (olho, pena, veio)."""
        self.vidro.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')
        return self

    def solto(self, s):
        self.vidro.append(s)
        return self

    def defs(self):
        s = ""
        for c, i in self.grads.items():
            s += f'<radialGradient id="{i}" cx=".46" cy=".4" r=".78"><stop offset="0" stop-color="{cor(c, .2)}"/><stop offset=".55" stop-color="{c}"/><stop offset="1" stop-color="{cor(c, -.24)}"/></radialGradient>'
        return s

    def fecha(self):
        """Devolve o miolo: vidro embaixo, chumbo por cima, brilho do chumbo e solda."""
        s = "".join(self.vidro)
        self.vidro = []
        if self.linhas:
            por = {}
            for d, w in self.linhas:
                por.setdefault(w, []).append(d)
            for w, ds in por.items():
                d = "".join(ds)
                s += f'<path d="{d}" fill="none" stroke="{CH}" stroke-width="{w}" stroke-linejoin="round"/>'
                if w >= 3.4:
                    s += f'<path d="{d}" fill="none" stroke="{CHL}" stroke-width="{w * .2:.1f}" stroke-opacity=".75" stroke-linejoin="round" transform="translate(-{w * .16:.1f} -{w * .16:.1f})"/>'
            self.linhas = []
        s += "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{self.w * .8:.1f}" fill="#34333f"/><circle cx="{x - .8:.1f}" cy="{y - .9:.1f}" r="{self.w * .28:.1f}" fill="#8b8aa0"/>' for x, y in self.solda)
        self.solda = []
        return s


def olho(x, y, q):
    return f'<circle cx="{x}" cy="{y}" r="{q}" fill="#17151f"/><circle cx="{x - q * .34:.1f}" cy="{y - q * .38:.1f}" r="{q * .36:.1f}" fill="#fff"/>'


def ogiva(x, y, w, h):
    """Arco gótico: o bico fica em y, os pés em y + h."""
    e = w * .62
    return f"M{x} {y + h}V{y + e:.0f}C{x} {y + e * .45:.0f} {x + w * .3:.0f} {y + e * .12:.0f} {x + w / 2} {y}C{x + w * .7:.0f} {y + e * .12:.0f} {x + w} {y + e * .45:.0f} {x + w} {y + e:.0f}V{y + h}Z"


def svg(vb, miolo, defs="", extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{extra}><defs>{defs}</defs>{miolo}</svg>\n'
