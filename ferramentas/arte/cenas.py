"""As janelas: dez cenas em arco gótico (480 x 560), uma por mundo, a rosácea do mapa e a catedral da abertura."""
import math

from bichos import dentro
from vitral import AZ, CH, CHL, CR, NO, OU, RX, VD, VM, Vitral, cor, ogiva, svg

W, H = 480, 560
ARCO = ogiva(14, 14, W - 28, H - 28)
PEDRA, PEDRA_C, PEDRA_E = "#474e7a", "#6a73a6", "#2b3058"
C = math.cos
S = math.sin
RAD = math.radians


def moldura(k, miolo, defs, arco=ARCO, w=W, h=H, extra=""):
    """O miolo recortado pelo arco, com o batente de pedra."""
    d = defs + f'<clipPath id="{k}arco"><path d="{arco}"/></clipPath>'
    s = (f'<path d="{arco}" fill="#0b0d1c"/><g clip-path="url(#{k}arco)">{miolo}</g>'
         f'<path d="{arco}" fill="none" stroke="{PEDRA_E}" stroke-width="26" stroke-linejoin="round"/><path d="{arco}" fill="none" stroke="{PEDRA}" stroke-width="19" stroke-linejoin="round"/>'
         f'<path d="{arco}" fill="none" stroke="{PEDRA_C}" stroke-width="2.4" stroke-linejoin="round" transform="translate(-1.500 -5)"/><path d="{arco}" fill="none" stroke="{CH}" stroke-width="2.4" stroke-linejoin="round"/>')
    return svg(f"0 0 {w} {h}", s + extra, d)


def ret(x, y, w, h):
    return f"M{x} {y}H{x + w}V{y + h}H{x}Z"


def circ(x, y, q):
    return f"M{x - q} {y}a{q} {q} 0 1 0 {2 * q} 0a{q} {q} 0 1 0 {-2 * q} 0Z"


def est(cx, cy, r1, r2, n, a0=-90):
    return "M" + "L".join(f"{cx + (r1 if i % 2 == 0 else r2) * C(RAD(a0 + i * 180 / n)):.1f} {cy + (r1 if i % 2 == 0 else r2) * S(RAD(a0 + i * 180 / n)):.1f}" for i in range(2 * n)) + "Z"


def chao(v, y=452, cores=("#4a3f6b", "#5a4c7e", "#3e355c", "#6a5a90")):
    """O chão de lajotas de vidro escuro, para os bichos pisarem."""
    v.vidro = [v.fecha()]
    v.grade(-10, y, W + 10, H + 10, 62, list(cores))


def m01():
    """Casco: o tatu-bola fechado no próprio casco, numa glória de raios. Ao lado, etiquetas de vidro."""
    v = Vitral("c1", 11)
    v.raios(240, 330, [0, 150, 235, 330, 480], 18, [OU[1:4], AZ, [*AZ, *NO[3:4]], VM])
    chao(v, 470)
    s = v.fecha()
    d, b = dentro("bola", "c1b", "translate(240 480) scale(1.72)")
    return s + b, v.defs() + d


def m02():
    """Formas: três moldes de vidro no cavalete, cada um com o seu contorno."""
    v = Vitral("c2", 12)
    v.grade(-10, -10, W + 10, 420, 66, [*NO, *AZ[:2]])
    chao(v, 414)
    s = v.fecha()
    v.peca("M96 430L236 40H250L390 430H372L243 66L114 430Z", "#8a5a2b")
    s += v.fecha()
    v.peca(ret(84, 372, 318, 20), "#a8703a").peca(ret(140, 222, 206, 14), "#9a6632")  # as tábuas passam na frente das pernas
    s += v.fecha()
    v.peca(circ(243, 158, 54), OU[0], 6, estria=(228, 146, 20))
    s += v.fecha()
    v.peca(est(243, 158, 34, 17, 8), OU[3], 4)
    s += v.fecha()
    v.peca(ret(112, 262, 112, 108), "#d9583a", 6, estria=(150, 300, 24)).peca("M306 252L372 370H240Z", "#3b9a8a", 6, estria=(300, 330, 18))
    s += v.fecha()
    v.peca("M168 280C196 298 200 330 168 354C136 330 140 298 168 280Z", "#86c98a", 4).peca(circ(306, 336, 17), "#6fb0e0", 4)
    v.traco("M168 290V350M168 312l12 -10M168 312l-12 -10M168 330l14 -10M168 330l-14 -10", 2.4)
    return s + v.fecha(), v.defs()


def m03():
    """Encaixe: duas peças grandes que só fecham de um jeito, macho e fêmea, com a luz saindo da junta."""
    v = Vitral("c3", 13)
    v.raios(240, 290, [0, 40, 150, 290, 480], 16, [OU[2:], OU, [*OU, *VM[2:3]], VM])
    s = v.fecha()
    E = "M62 170H206V270C214 276 222 274 228 268A38 38 0 1 1 228 312C222 306 214 304 206 310V410H62Z"
    D = "M418 170H286V248A50 50 0 0 1 286 332V410H418Z"
    v.peca(E, "#2f6fb0", 7, estria=(120, 230, 30)).peca("M62 170H206V270L134 290Z", "#4a8fd0", 4.2, estria=(150, 205, 20)).peca("M62 410L134 290L206 310V410Z", "#255a94", 4.2)
    s += v.fecha()
    v.peca(D, "#3b9a8a", 7, estria=(360, 380, 24)).peca("M418 170H286V248A50 50 0 0 1 306 272L418 290Z", "#58b59a", 4.2, estria=(360, 214, 20))
    s += v.fecha()
    return s, v.defs()


def m04():
    """Escolhas: a Rosa diante de três portais: um aberto e aceso, um quebrado, um coberto de noite."""
    v = Vitral("c4", 14)
    v.grade(-10, -10, W + 10, 430, 60, [*RX, "#5a3f86", "#4a357a"])
    chao(v, 424, ("#2a4f86", "#356aa8", "#234274", "#4a7fc0"))
    s = v.fecha()
    for i, (x, cs) in enumerate(((52, OU), (186, AZ), (320, NO))):
        d = ogiva(x, 150, 108, 262)
        v.peca(d, cs[0], 8, estria=(x + 40, 270, 26))
        s += v.fecha()
        if i == 0:
            v.peca(circ(x + 54, 268, 26), CR[0], 4).peca(f"M{x + 6} 410L{x + 40} 290H{x + 68}L{x + 102} 410Z", OU[3], 4)
        if i == 1:
            v.peca(f"M{x + 20} 240L{x + 62} 226L{x + 50} 270L{x + 90} 292L{x + 44} 318L{x + 58} 366L{x + 18} 330L{x + 30} 286Z", "#0b0d1c", 4.4)
            v.traco(f"M{x + 62} 226l12 -34M{x + 90} 292l12 6M{x + 58} 366l10 34M{x + 18} 330l-12 12", 3.4)
        if i == 2:
            v.peca(f"M{x + 40} 262C{x + 34} 232 {x + 76} 226 {x + 76} 256C{x + 76} 276 {x + 56} 276 {x + 56} 300", NO[3], .1, chumbo=False)
            v.traco(f"M{x + 38} 260C{x + 34} 226 {x + 78} 224 {x + 76} 256C{x + 74} 276 {x + 56} 276 {x + 56} 302M{x + 56} 326v2", 13, CH)
            v.traco(f"M{x + 38} 260C{x + 34} 226 {x + 78} 224 {x + 76} 256C{x + 74} 276 {x + 56} 276 {x + 56} 302M{x + 56} 326v2", 7, "#c08ad8")
        s += v.fecha()
    d, b = dentro("rosa", "c4r", "translate(262 526) scale(1.15)")
    return s + b, v.defs() + d


def m05():
    """Moldes: uma forma de ferro com a estrela vazada e as estrelas que saíram dela, cada uma de um vidro."""
    v = Vitral("c5", 15)
    v.raios(240, 210, [0, 90, 215, 340, 520], 18, [VD, VD, [*VD, *AZ[:2]], AZ])
    chao(v, 440)
    s = v.fecha() + '<g transform="translate(240 250) scale(.86) translate(-240 -211)">'
    v.peca("M112 92H368V330H112Z", "#59608a", 8).peca("M112 92L148 124H332L368 92Z", "#7a82b0", 4).peca("M112 330L148 298H332L368 330Z", "#474e7a", 4)
    s += v.fecha()
    e = lambda i: (240 + (84 if i % 2 == 0 else 37) * C(RAD(-90 + i * 36)), 211 + (84 if i % 2 == 0 else 37) * S(RAD(-90 + i * 36)))
    for i in range(0, 10, 2):  # a estrela vazada também é vidro: cinco lâminas de luz
        v.poli([(240, 211), e(i - 1), e(i), e(i + 1)], ("#ffe9b0", "#fff3c8", "#ffdf94", "#fff3c8", "#ffe4a4")[i // 2], 4.6, passo=6)
    s += v.fecha()
    s += '<g>' + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#2b3058" stroke="{CH}" stroke-width="3"/>' for x, y in ((130, 108), (350, 108), (130, 314), (350, 314))) + "</g></g>"
    for x, y, cs, g in ((104, 432, VM, -100), (240, 446, OU, -90), (376, 432, RX, -80)):
        a, b = 66, 29
        p = lambda i: (x + (a if i % 2 == 0 else b) * C(RAD(g + i * 36)), y + (a if i % 2 == 0 else b) * S(RAD(g + i * 36)))
        for i in range(0, 10, 2):
            v.poli([(x, y), p(i - 1), p(i), p(i + 1)], cs[(i // 2) % len(cs)], 4)
        s += v.fecha()
    return s, v.defs()


def m06():
    """Painéis: uma janela feita do mesmo painel, repetido em outras cores."""
    v = Vitral("c6", 16)
    v.grade(-10, -10, W + 10, H + 10, 64, NO)
    s = v.fecha() + '<g transform="translate(240 520) scale(.84) translate(-240 -524)">'
    pares = [(VM, OU), (OU, RX), (VD, OU), (AZ, VM), (RX, VD), (VM, AZ)]
    for i, (a, b) in enumerate(pares):
        x, y = 76 + (i % 2) * 168, 128 + (i // 2) * 134
        q = 160
        t = 126
        cx, cy = x + q / 2, y + t / 2
        for j, ps in enumerate((((x, y), (x + q, y), (cx, cy)), ((x + q, y), (x + q, y + t), (cx, cy)), ((x + q, y + t), (x, y + t), (cx, cy)), ((x, y + t), (x, y), (cx, cy)))):
            v.poli(ps, a[j], 4)
        s += v.fecha()
        v.peca(circ(cx, cy, 34), b[0], 5, estria=(cx - 8, cy - 8, 12))
        s += v.fecha()
        v.peca(est(cx, cy, 22, 10, 4), CR[0], 3.4)
        s += v.fecha() + f'<path d="{ret(x, y, q, t)}" fill="none" stroke="{CH}" stroke-width="9"/><path d="{ret(x, y, q, t)}" fill="none" stroke="{CHL}" stroke-width="1.6" transform="translate(-1.500 -1.500)"/>'
    v.peca("M98 180C116 122 176 74 240 44C304 74 364 122 382 180Z", OU[0], 6, estria=(230, 110, 26)).traco("M240 44V180M168 88L186 180M312 88L294 180", 5)
    return s + "</g>" + v.fecha(), v.defs()


def m07():
    """Luz: uma lamparina acesa, os raios e uma mariposa que veio atrás dela."""
    v = Vitral("c7", 17)
    v.raios(240, 268, [0, 96, 170, 260, 380, 520], 20, [CR, OU, [*OU, *VM[2:3]], VM, RX])
    chao(v, 476)
    s = v.fecha()
    v.traco("M240 -4V146", 8)
    v.traco("M240 -4V146", 2.6, "#c9a46a")
    v.peca("M200 176C200 132 280 132 280 176Z", "#8a5a2b", 5).peca(circ(240, 136, 11), "#c9a46a", 5).peca("M178 176H302L288 198H192Z", "#b98a4a", 5)
    s += v.fecha()
    v.peca("M194 198H286L300 350H180Z", OU[3], 6).peca("M194 198H224L218 350H180Z", OU[1], 4).peca("M256 198H286L300 350H262Z", OU[1], 4)
    s += v.fecha()
    v.peca("M240 226C262 262 272 290 262 312C254 330 226 330 218 312C208 290 226 270 240 226Z", "#e3893a", 4).peca("M240 266C250 288 252 304 240 316C228 304 230 288 240 266Z", "#fff8dc", 3)
    s += v.fecha()
    v.peca("M172 350H308L318 378H162Z", "#b98a4a", 5).peca("M186 378H294V396H186Z", "#8a5a2b", 5)
    s += v.fecha()
    # a mariposa
    s += '<g transform="translate(366 180) scale(.8) translate(-372 -180)">'
    for q in (-1, 1):
        v.peca(f"M372 170C{372 + q * 22} 128 {372 + q * 66} 126 {372 + q * 62} 158C{372 + q * 58} 180 {372 + q * 26} 190 372 182Z", "#c08ad8", 4, estria=(372 + q * 38, 152, 10)).peca(f"M372 182C{372 + q * 26} 188 {372 + q * 48} 200 {372 + q * 38} 220C{372 + q * 26} 232 {372 + q * 8} 214 372 198Z", "#8e4fb0", 4)
    s += v.fecha()
    v.solto("".join(f'<circle cx="{372 + q * 42}" cy="154" r="7" fill="#fdf3dc" stroke="{CH}" stroke-width="3"/>' for q in (-1, 1)))
    v.peca("M372 156C380 164 380 200 372 214C364 200 364 164 372 156Z", "#4a357a", 3.4)
    v.traco("M370 158C362 146 356 142 348 142M374 158C382 146 388 142 396 142", 2.6)
    return s + v.fecha() + "</g>", v.defs()


def m08():
    """Molduras: uma ficha de encomenda numa moldura de pedra: linhas preenchidas, uma marcada em vermelho, o selo e a pena."""
    v = Vitral("c8", 18)
    v.grade(-10, -10, W + 10, H + 10, 62, [*VD, "#2c7a70"])
    s = v.fecha() + '<g transform="translate(-10 0)">'
    v.peca(ret(84, 128, 312, 372), "#8a5a2b", 7).peca("M84 128L112 156H368L396 128Z", "#b07a40", 4).peca("M84 500L112 472H368L396 500Z", "#6a4420", 4)
    s += v.fecha()
    v.grade(112, 156, 368, 472, 64, CR, 2.4)
    s += v.fecha()
    for i, (cs, m) in enumerate(((VD, 1), (VD, 1), (VM, 0), (VD, 1))):
        y = 176 + i * 62
        v.peca(ret(130, y, 38, 38), cs[0], 4.4, estria=(146, y + 14, 8)).peca(ret(180, y, (164, 140, 164, 118)[i], 38), "#d9583a" if not m else "#cfe0ee", 4.4)
        s += v.fecha()
        v.traco(f"M139 {y + 20}l8 9l13 -19" if m else f"M141 {y + 11}l16 16M157 {y + 11}l-16 16", 5, "#fdf3dc")
        v.traco(f"M192 {y + 19}h{(120, 92, 60, 74)[i]}", 5, "#fdf3dc" if not m else "#2b3058", .9)
        s += v.fecha()
    v.peca(est(326, 432, 34, 27, 9), "#b3382a", 4).peca(circ(326, 432, 17), "#d9583a", 3.4)
    s += v.fecha()
    v.peca("M388 238C436 196 452 130 446 84C402 108 366 170 362 232Z", "#6fb0e0", 5, estria=(410, 160, 20)).peca("M362 232L388 238L352 316L346 312Z", "#f0b44a", 4)
    v.traco("M440 96C410 140 388 190 374 236M418 130l-22 2M406 156l-24 4M396 182l-22 6", 2.6)
    return s + v.fecha() + '</g>', v.defs()


def m09():
    """Janela: noite de lua; a Madre Lúmen espera no parapeito a carta que vem de longe pelas nuvens."""
    v = Vitral("c9", 19)
    v.raios(356, 150, [0, 60, 130, 220, 340, 520], 17, [CR, [*OU[:2], "#8a9ac8"], ["#5a6fb0", "#4a5fa4", "#6a7fc0"], NO, NO])
    s = v.fecha()
    v.peca(circ(356, 150, 56), "#fdf3dc", 6, estria=(336, 134, 20)).peca("M356 94A56 56 0 0 1 356 206A74 74 0 0 0 356 94Z", "#f5cf7a", 3.6)
    s += v.fecha()
    for x, y, q in ((330, 262, 1.1), (404, 330, .9)):
        P = lambda a, b: f"{x + a * q:.0f} {y + b * q:.0f}"
        v.peca(f"M{P(-74, 22)}C{P(-88, -6)} {P(-52, -20)} {P(-40, -10)}C{P(-34, -40)} {P(14, -42)} {P(20, -14)}C{P(46, -30)} {P(80, -8)} {P(70, 22)}Z", "#a9b8dc", 5, estria=(x - 10, y - 6, 18))
        v.linhas and v.traco(f"M{P(-40, -10)}C{P(-36, 0)} {P(-30, 6)} {P(-22, 8)}M{P(20, -14)}C{P(16, -2)} {P(12, 4)} {P(4, 8)}", 3)
        s += v.fecha()
    s += '<g transform="translate(-10 18)">'
    v.peca("M302 372L384 348L398 396L316 420Z", "#fdf3dc", 5).peca("M302 372L356 390L384 348Z", "#efdcb4", 4)
    s += v.fecha()
    v.peca(circ(355, 386, 8), "#b3382a", 3)
    v.traco("M406 370l20 -6M410 388l24 -7M404 406l16 -5", 3.4, "#fdf3dc", .8)
    s += v.fecha() + "</g>"
    v.grade(-10, 488, W + 10, H + 10, 74, ["#5d6384", "#6c7296", "#565c7c"])
    s += v.fecha()
    d, b = dentro("lumen", "c9l", "translate(142 512) scale(1.3)")
    return s + b, v.defs() + d


def m10():
    """Catedral: a fachada inteira, com as torres, a rosácea e o portal aceso, e o sol nascendo atrás."""
    v = Vitral("c0", 20)
    v.raios(240, 250, [0, 160, 230, 320, 480], 22, [OU, OU, [*OU, *VM[2:3]], VM])
    v.vidro = [v.fecha()]
    v.grade(-10, 496, W + 10, H + 10, 60, VD)
    s = v.fecha()
    PC = ["#6f78ac", "#5b6496", "#7e88bd", "#525a8a"]
    for x in (74, 320):
        v.grade(x, 210, x + 86, 500, 44, PC, 3.4)
        s += v.fecha() + f'<path d="{ret(x, 210, 86, 290)}" fill="none" stroke="{CH}" stroke-width="7"/>'
        v.peca(f"M{x - 8} 212L{x + 43} 88L{x + 94} 212Z", "#2f6fb0", 6, estria=(x + 36, 176, 16)).peca(f"M{x + 43} 88L{x + 60} 212H{x + 94}Z", "#255a94", 4)
        v.peca(ogiva(x + 26, 250, 34, 88), OU[0], 5, estria=(x + 40, 296, 8)).peca(ogiva(x + 26, 372, 34, 88), OU[2], 5)
        v.traco(f"M{x + 43} 88V62M{x + 34} 72h18", 6)
        s += v.fecha()
    v.grade(160, 270, 320, 500, 46, [*PC[:3], "#8a94c8"], 3.4)
    s += v.fecha()
    v.peca("M152 272L240 176L328 272Z", "#7e88bd", 6, estria=(230, 236, 16))
    s += v.fecha() + f'<path d="{ret(160, 270, 160, 230)}" fill="none" stroke="{CH}" stroke-width="7"/>'
    cor_ = [VM[1], VM[2], AZ[1], AZ[3], VD[1], VD[3], RX[1], RX[3]]
    for i in range(8):
        p = lambda q, a: (240 + q * C(RAD(a)), 316 + q * S(RAD(a)))
        a = i * 45
        v.poli([p(14, a), p(46, a), p(50, a + 22), p(46, a + 45), p(14, a + 45)], cor_[i], 3.6)
    s += v.fecha()
    v.peca(circ(240, 316, 15), OU[3], 4)
    s += v.fecha() + f'<path d="{circ(240, 316, 52)}" fill="none" stroke="{CH}" stroke-width="6"/>'
    v.peca(ogiva(204, 392, 72, 108), OU[0], 6).peca("M240 392V500H204V437C206 416 224 404 240 392Z", OU[1], 4)
    s += v.fecha()
    return s, v.defs()


CENAS = {f"m{i:02d}": f for i, f in enumerate((m01, m02, m03, m04, m05, m06, m07, m08, m09, m10), 1)}
NOMES = {n: f"c{(i + 1) % 10}" for i, n in enumerate(CENAS)}


def janela(nome):
    s, d = CENAS[nome]()
    return moldura(NOMES[nome], s, d)


# ---------- a rosácea: o mapa ----------
PETALAS = [VM, VM, VM, AZ, AZ, VD, VD, VD, RX, OU]
ICONES = {}


def icones():
    """O desenho de cada mundo no medalhão da pétala (100 x 100)."""
    w = 4
    g = lambda d, c: f'<path d="{d}" fill="{c}" stroke="{CH}" stroke-width="{w}" stroke-linejoin="round"/>'
    ln = lambda d, c=CH, q=4: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{q}" stroke-linecap="round" stroke-linejoin="round"/>'
    ci = lambda x, y, q, c: f'<circle cx="{x}" cy="{y}" r="{q}" fill="{c}" stroke="{CH}" stroke-width="{w}"/>'
    vm, ab, az, vd, rx = VM[0], OU[0], AZ[0], VD[0], RX[0]
    raio = "".join(ln(f"M{50 + 31 * C(a):.0f} {44 + 31 * S(a):.0f}L{50 + 41 * C(a):.0f} {44 + 41 * S(a):.0f}", vm, 6) for a in (math.pi * k / 4 for k in range(-4, 1)))
    return [
        g("M16 68C16 34 36 20 50 20C64 20 84 34 84 68Z", ab) + ln("M37 25V68M50 20V68M63 25V68") + g("M12 68H88V79H12Z", vm),
        g("M50 12L71 46H29Z", vm) + ci(31, 68, 16, az) + g("M54 52H85V84H54Z", vd),
        g("M14 30H45V43C60 36 60 64 45 57V72H14Z", az) + g("M86 30H56V41C68 38 70 62 56 59V72H86Z", ab),
        ln("M50 86V56L26 32M50 56L74 32", CH, 13) + ln("M50 86V56L26 32M50 56L74 32", ab, 6) + ci(24, 28, 14, vd) + ci(76, 28, 14, vm),
        g("M14 22H86V82H14Z", az) + g(est(50, 53, 26, 11, 5), "#fff3c8"),
        g("M16 14H48V48H16Z", vm) + g("M52 14H84V48H52Z", ab) + g("M16 52H48V86H16Z", vd) + g("M52 52H84V86H52Z", az),
        raio + g("M50 18C30 18 23 36 31 50C36 57 41 60 41 67H59C59 60 64 57 69 50C77 36 70 18 50 18Z", ab) + g("M40 69H60V84H40Z", PEDRA),
        g("M16 14H84V86H16Z", CR[0]) + "".join(g(ret(25, y, 13, 13), c) + ln(f"M48 {y + 7}H74", CH, 6) for y, c in ((23, vd), (43, ab), (63, vm))),
        g(ogiva(24, 8, 52, 78), az) + ln("M50 8V86M24 52H76") + ci(50, 52, 13, ab),
        g("M12 86V48L26 20L40 48V86Z", az) + g("M88 86V48L74 20L60 48V86Z", az) + g("M34 86V46C34 32 44 24 50 18C56 24 66 32 66 46V86Z", ab) + ci(50, 50, 9, vm),
    ]


def petala(i, R=478):
    """O contorno da pétala i, com a ponta estreita no miolo da rosácea."""
    f = lambda q, a: f"{q * C(RAD(a)):.1f} {q * S(RAD(a)):.1f}"
    a = -90 + i * 40
    r0, r1, m = R * .345, R * .735, 18.6
    return f"M{f(r0, a - m)}L{f(r1, a - m)}C{f(r1 * 1.2, a - m * .9)} {f(r1 * 1.29, a - m * .35)} {f(r1 * 1.29, a)}C{f(r1 * 1.29, a + m * .35)} {f(r1 * 1.2, a + m * .9)} {f(r1, a + m)}L{f(r0, a + m)}A{r0:.1f} {r0:.1f} 0 0 0 {f(r0, a - m)}Z"


def rosacea(k="rz", R=478, passo=62, medalhas=True, falta=None):
    """Nove pétalas e o miolo dourado. Cada uma é um grupo pN com véus de 0 a 9: o jogo acende conforme as lições."""
    v = Vitral(k, 31, chumbo=4)
    pol = lambda q, a: (q * C(RAD(a)), q * S(RAD(a)))
    s = f'<circle r="{R}" fill="#0b0d1c" stroke="{PEDRA}" stroke-width="26"/><circle r="{R + 13}" fill="none" stroke="{PEDRA_C}" stroke-width="4"/><circle r="{R - 12}" fill="none" stroke="{PEDRA_E}" stroke-width="5"/>'
    ic = icones()
    d = ""
    for i in range(10):
        if i < 9:
            a = -90 + i * 40
            c = petala(i, R)
            x, y = pol(R * .65, a)
            mx, my = pol(R * .7, a)
            q = R * .37
        else:
            q = R * .305
            c, x, y, mx, my = circ(0, 0, round(q, 1)), 0, 0, 0, 0
        v.grade(x - q, y - q, x + q, y + q, passo, PETALAS[i])
        miolo = v.fecha()
        d += f'<clipPath id="{k}{i}"><path d="{c}"/></clipPath>'
        if i == falta:  # a peça que caiu: só o vão, com a marca de onde ela vai
            s += f'<path d="{c}" fill="#0b0d1c" stroke="{PEDRA_C}" stroke-width="5" stroke-dasharray="16 13"/>'
        else:
            s += (f'<g class="petala p{i + 1}" data-m="{i + 1:02d}"><g clip-path="url(#{k}{i})">{miolo}</g><path class="aro" d="{c}" fill="none" stroke="{CH}" stroke-width="7" stroke-linejoin="round"/><path d="{c}" fill="none" stroke="{CHL}" stroke-width="1.4" transform="translate(-1.200 -1.200)"/>'
                  + (f'<g class="medalha" transform="translate({mx:.1f} {my - 26:.1f})"><circle r="54" fill="{CR[0]}" stroke="{CH}" stroke-width="6"/><path d="M-41 -13C-35 -32 -20 -43 -4 -45" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/><g transform="translate(-39 -39) scale(.78)">{ic[i]}</g></g>' if medalhas else '') + '</g>')
        if i < 9:
            x, y = pol(R * .905, a + 20)
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R * .043:.0f}" fill="{OU[0]}" stroke="{CH}" stroke-width="5"/><circle cx="{x - 5:.1f}" cy="{y - 6:.1f}" r="5" fill="#fff" fill-opacity=".6"/>'
    return svg(f"-{R + 18} -{R + 18} {2 * R + 36} {2 * R + 36}", s, d + v.defs(), ' class="rosacea"')


# ---------- a catedral por dentro: paredes, colunas, chão e o andaime ----------
def nave(w=1600, h=940, cel=False):
    import random
    r = random.Random(3)
    s = f'<rect width="{w}" height="{h}" fill="#10132a"/>'
    bw, bh = (92, 50) if not cel else (74, 42)
    for j, y in enumerate(range(0, h - 170, bh)):
        for x in range(-bw, w + bw, bw):
            t = r.choice(["#1d2246", "#1a1f40", "#20264d", "#1b2043"])
            xx = x + (bw // 2 if j % 2 else 0)
            s += f'<rect x="{xx}" y="{y}" width="{bw - 4}" height="{bh - 4}" rx="3" fill="{t}"/>'
            if r.random() < .16:
                s += f'<path d="M{xx + 14} {y + 12}h{r.randrange(14, 40)}" stroke="#2c3464" stroke-width="3" stroke-linecap="round"/>'
    y = h - 170
    s += f'<rect y="{y}" width="{w}" height="170" fill="#232848"/><rect y="{y}" width="{w}" height="7" fill="#5a628f"/>'
    s += "".join(f'<path d="M{x} {y + 7}L{w / 2 + (x - w / 2) * 1.35:.0f} {h}" stroke="#12152c" stroke-width="5"/>' for x in range(-200, w + 260, 130)) + f'<path d="M0 {y + 58}H{w}M0 {y + 118}H{w}" stroke="#12152c" stroke-width="5"/>'
    return svg(f"0 0 {w} {h}", s, "", ' preserveAspectRatio="xMidYMax slice"')


def prateleira():
    """Onde os bichos do jogo ficam: uma prancha sobre duas mísulas de pedra, presa na parede (não há chão ali)."""
    s = '<path d="M20 38H740L700 62H60Z" fill="#000" fill-opacity=".32"/>'
    for x in (150, 610):
        s += (f'<path d="M{x - 52} 38H{x + 52}V56C{x + 52} 72 {x + 34} 74 {x + 30} 90C{x + 26} 112 {x + 14} 126 {x} 130C{x - 14} 126 {x - 26} 112 {x - 30} 90C{x - 34} 74 {x - 52} 72 {x - 52} 56Z" fill="{PEDRA}" stroke="{CH}" stroke-width="5" stroke-linejoin="round"/>'
              f'<path d="M{x - 46} 58H{x + 46}M{x - 14} 74C{x - 14} 96 {x - 8} 108 {x} 114C{x + 8} 108 {x + 14} 96 {x + 14} 74" fill="none" stroke="{PEDRA_E}" stroke-width="4" stroke-linecap="round"/><path d="M{x - 44} 46H{x + 30}" stroke="{PEDRA_C}" stroke-width="3" stroke-linecap="round"/>')
    s += f'<rect x="8" y="8" width="744" height="30" rx="4" fill="#8a5a2b" stroke="{CH}" stroke-width="5"/><path d="M40 18H300M360 26H640M120 28H200" stroke="#b98a4a" stroke-width="3" stroke-linecap="round"/>' + "".join(f'<circle cx="{x}" cy="23" r="4" fill="{CH}"/>' for x in (24, 736))
    return svg("0 0 760 142", s)


def andaime():
    """A prancha onde o Armadillo trabalha."""
    m = lambda x, y, w, h, c="#8a5a2b": f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}" stroke="{CH}" stroke-width="5"/>'
    s = '<ellipse cx="380" cy="128" rx="370" ry="12" fill="#000" fill-opacity=".4"/>' + m(70, 30, 30, 96, "#6a4420") + m(660, 30, 30, 96, "#6a4420") + m(86, 66, 588, 16, "#75501f") + m(8, 8, 744, 30)
    s += '<path d="M40 18H300M360 26H640M120 28H200" stroke="#b98a4a" stroke-width="3" stroke-linecap="round"/>' + "".join(f'<circle cx="{x}" cy="23" r="4" fill="{CH}"/>' for x in (24, 736))
    return svg("0 0 760 142", s)
