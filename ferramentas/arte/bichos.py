"""Os três bichos, em vitral: Armadillo (tatu-bola, Tolypeutes tricinctus), Rosa (rolinha-roxa, Columbina talpacoti) e Madre Lúmen (suindara, Tyto furcata)."""
from vitral import CH, Vitral, cor, olho

QU = ["#e3a13a", "#f0c25a", "#d1862a", "#eab04a", "#c96a2a", "#f3d27a"]
FR = ["#c4462f", "#e06a3a", "#b3382a", "#d9583a", "#ef8a4a"]


def recorta(v, nome, contorno, fn, w=5.4):
    """Mosaico recortado por um contorno, com o chumbo grosso em volta."""
    guarda, v.vidro = v.vidro, []
    linhas, v.linhas = v.linhas, []
    fn()
    miolo = v.fecha()
    v.vidro, v.linhas = guarda, linhas
    v.solto(f'<clipPath id="{v.k}{nome}"><path d="{contorno}"/></clipPath><g clip-path="url(#{v.k}{nome})">{miolo}</g>'
            f'<path d="{contorno}" fill="none" stroke="{CH}" stroke-width="{w}" stroke-linejoin="round"/><path d="{contorno}" fill="none" stroke="#5b5a70" stroke-width="1.1" stroke-opacity=".8" transform="translate(-.9 -.9)"/>')
    return v


def bloco(v, classe, fn):
    """Um grupo que se mexe sozinho (cabeça, cauda, asa)."""
    guarda, v.vidro = v.vidro, []
    linhas, v.linhas = v.linhas, []
    fn()
    m = v.fecha()
    v.vidro, v.linhas = guarda, linhas
    v.solto(f'<g class="{classe}">{m}</g>')
    return v


def escudo(v, pontos, cores):
    """Placas da carapaça: fileiras de escamas que acompanham a curva."""
    v.grade(*pontos, 23, cores, 3.2)


def tatu(k="tb", v=None):
    """De perfil para a esquerda: escudo da frente e de trás em placas, três cintas móveis, escudo da cabeça, orelha pequena,
    focinho comprido, rabo curto em cone, pernas curtas; a carapaça desce quase até o chão."""
    v = v or Vitral(k, 5, veu=False, chumbo=4.6)

    def perna(x, c, tras=False):
        """Atrás, a planta inteira no chão; na frente, só a ponta das garras compridas, como o tatu-bola anda de verdade."""
        if tras:
            v.peca(f"M{x - 24} -58C{x - 32} -42 {x - 27} -29 {x - 15} -25C{x - 7} -21 {x - 6} -15 {x - 9} -11C{x - 14} -8 {x - 24} -9 {x - 28} -4C{x - 29} 0 {x - 24} 1 {x - 16} 1L{x + 5} 1C{x + 12} 0 {x + 12} -7 {x + 10} -13C{x + 9} -24 {x + 24} -34 {x + 26} -58Z", c)
            garras = [(x - 26, -5, -9, 7), (x - 18, -3, -8, 7), (x - 9, -2, -6, 6)]
        else:
            v.peca(f"M{x - 17} -56C{x - 15} -40 {x - 13} -32 {x - 13} -24C{x - 15} -18 {x - 20} -14 {x - 19} -8C{x - 14} -3 {x + 3} -3 {x + 9} -8C{x + 11} -18 {x + 11} -26 {x + 13} -32C{x + 17} -40 {x + 21} -46 {x + 20} -56Z", c)
            garras = [(x - 14, -8, -6, 11), (x - 5, -6, -4, 10), (x + 4, -7, -1, 10)]
        v.solto(v.fecha())
        for gx, gy, dx, dy in garras:
            v.solto(f'<path d="M{gx - 4} {gy}C{gx + dx - 4} {gy + dy * .4:.1f} {gx + dx - 3} {gy + dy * .8:.1f} {gx + dx} {gy + dy}C{gx + dx + 3} {gy + dy * .7:.1f} {gx + 4} {gy + dy * .4:.1f} {gx + 4} {gy}Z" fill="#fbeed2" stroke="{CH}" stroke-width="2.6" stroke-linejoin="round"/>')
        v.traco(f"M{x - 20} -36q9 8 22 5M{x - 4} -17q6 2 12 0" if tras else f"M{x - 7} -32q8 3 16 0M{x - 9} -24q7 3 14 0", 1.8, "#7a5a52", .7)

    v.solto('<ellipse class="chao" cx="0" cy="3" rx="122" ry="5" fill="#000" fill-opacity=".42"/>')
    perna(-50, "#94736a")
    perna(56, "#94736a", True)
    v.peca("M-104 -46C-70 -18 70 -18 104 -46Z", "#c9a598")
    v.solto(v.fecha())
    perna(-82, "#d2b0a3")
    perna(88, "#d2b0a3", True)
    bloco(v, "m-cauda", lambda: (v.peca("M110 -74C128 -68 141 -52 146 -32C134 -29 120 -32 108 -40Z", "#c58a2e", estria=(130, -46, 10)), v.traco("M120 -68l-3 32M131 -60l-4 29", 2.4)))
    recorta(v, "t", "M30 -133C76 -129 115 -103 125 -62C130 -45 119 -33 98 -27C76 -22 50 -23 30 -29Z", lambda: escudo(v, (24, -138, 130, -20), QU))
    recorta(v, "f", "M-36 -133C-80 -127 -115 -101 -125 -62C-130 -45 -119 -33 -98 -27C-76 -22 -56 -23 -36 -29Z", lambda: escudo(v, (-130, -138, -30, -20), FR))
    for i, c in enumerate(["#2f7fa8", "#3b9a8a", "#2a6f9a"]):
        x = -37 + i * 22.6
        v.peca(f"M{x:.1f} -133C{x + 7:.1f} -136 {x + 15:.1f} -136 {x + 22.6:.1f} -134L{x + 22.6:.1f} -29Q{x + 11:.1f} -25 {x:.1f} -29Z", c)
        v.traco(f"M{x + 6:.1f} -127C{x + 10:.1f} -100 {x + 10:.1f} -70 {x + 7:.1f} -44", 2.4, "#cfeeff", .6)
        v.traco("".join(f"M{x + 12:.1f} {y}h7" for y in range(-122, -44, 13)), 1.8, "#17151f", .55)
    v.solto(v.fecha())

    def cabeca():
        v.peca("M-114 -84C-126 -94 -143 -90 -153 -77C-160 -66 -169 -55 -176 -47C-179 -40 -172 -37 -164 -37C-150 -36 -138 -38 -126 -43C-114 -49 -106 -56 -104 -66Z", "#dcbcae")
        v.peca("M-112 -88C-126 -99 -143 -94 -152 -81C-156 -75 -159 -69 -163 -63C-148 -65 -128 -65 -106 -68Z", "#8e4fb0", estria=(-136, -80, 9))
        v.solto(v.fecha())
        v.traco("M-150 -81q5 8 1 16M-138 -92q8 11 5 25M-125 -92q7 11 5 24", 2.4)
        v.solto(v.fecha())
        v.peca("M-122 -90C-128 -108 -117 -117 -108 -111C-103 -100 -108 -90 -117 -85Z", "#c47a9a")
        v.solto(v.fecha())
        v.traco("M-117 -92q-3 -9 3 -13", 2, "#7a3a58", .7)
        v.solto(f'<g class="olho">{olho(-140, -59, 5)}</g><path class="palpebra" d="M-147 -59q7 -6 14 0" fill="none" stroke="{CH}" stroke-width="3" stroke-linecap="round"/>')
        v.solto(f'<ellipse cx="-174" cy="-44" rx="4.6" ry="4" fill="{CH}"/>')
        v.traco("M-166 -40C-158 -43 -148 -44 -139 -48", 2.3)
    bloco(v, "m-cabeca", cabeca)
    return v


def bola(k="bo", simples=False):
    """O tatu enrolado: só o tatu-bola fecha assim. As cintas dão a volta por cima, os dois escudos se encontram num fecho,
    e ali o escudo da cabeça e o rabo, dois triângulos, se encaixam lado a lado."""
    v = Vitral(k, 8, veu=False, chumbo=4.2)
    v.solto('<ellipse class="chao" cx="0" cy="3" rx="66" ry="6" fill="#000" fill-opacity=".42"/><g class="m-bola"><g transform="rotate(-34 0 -76)">')
    R, Y = 77, -76
    c = f"M{-R} {Y}A{R} {R} 0 1 1 {R} {Y}A{R} {R} 0 1 1 {-R} {Y}Z"
    arco = lambda h, ida=True: f"A{R} {abs(h)} 0 0 {int((h > 0) == ida)} {R if ida else -R} {Y}"
    faixa = lambda h1, h2: f"M{-R} {Y}{arco(h1)}{arco(h2, False)}Z"

    def placas(h1, h2, n, cores):
        """Um escudo: fileiras de placas entre dois arcos, mais estreitas perto das pontas, como numa esfera."""
        import math
        g = [h1 + (h2 - h1) * j / n for j in range(n + 1)]
        M = 5  # poucas placas: a bola precisa ser lida pequena
        xs = [-R * math.cos(math.pi * min(M, max(0, i + (v.r.uniform(-.2, .2) if 0 < i < M else 0))) / M) for i in range(M + 1)]
        g = [q + (v.r.uniform(-3, 3) if 0 < j < n else 0) for j, q in enumerate(g)]
        y = lambda x, h: Y - h * math.sqrt(max(0, 1 - (x / R) ** 2))
        for j in range(n):
            for i in range(M):
                a, b = xs[i], xs[i + 1]
                v.poli([(a, y(a, g[j])), ((a + b) / 2, y((a + b) / 2, g[j])), (b, y(b, g[j])), (b, y(b, g[j + 1])), ((a + b) / 2, y((a + b) / 2, g[j + 1])), (a, y(a, g[j + 1]))], v.r.choice(cores), 3.6)

    def dentro():
        if simples:  # na barra de progresso ele tem 58 px: cada escudo é um vidro só
            v.peca(faixa(78, 60), QU[0], 6).peca(faixa(60, 46), "#2f7fa8", 6).peca(faixa(46, 32), "#3b9a8a", 6).peca(faixa(32, -10), FR[0], 6).peca(faixa(-10, -78), QU[1], 6)
            return v.solto(v.fecha())
        placas(78, 69, 1, QU)
        for i, cc in enumerate(["#2f7fa8", "#3b9a8a", "#2a6f9a"]):
            v.peca(faixa(69 - i * 12, 57 - i * 12), cc, 4)
        placas(33, -10, 2, FR)
        placas(-10, -78, 2, QU)
        v.solto(v.fecha())
        for i in range(3):
            h = 64 - i * 12
            v.solto(f'<path d="M-52 {Y - h * .72:.0f}Q0 {Y - h * 1.24:.0f} 40 {Y - h * .84:.0f}" fill="none" stroke="#e4f6ff" stroke-opacity=".5" stroke-width="2.4" stroke-linecap="round"/>')
    recorta(v, "b", c, dentro)
    # o fecho: a cabeça aponta para baixo, o rabo aponta para cima
    v.peca("M-46 -76C-30 -80 -8 -79 5 -74C2 -56 -8 -36 -21 -21C-34 -34 -44 -54 -46 -76Z", "#8e4fb0", 6.4, estria=(-24, -64, 11))
    v.peca("M26 -76C35 -62 40 -44 40 -27C24 -20 0 -18 -17 -22C-4 -36 8 -56 11 -74C15 -78 22 -79 26 -76Z", "#e0a040", 6.4)
    if not simples:
        v.traco("M-41 -62q19 6 42 1M-34 -48q13 5 29 1M-27 -35q7 3 15 1", 2.2)
        v.traco("M9 -62q11 -4 22 1M2 -46q17 -4 34 1M-6 -33q22 -3 44 0", 2.2)
    v.solto(v.fecha())
    # a orelha e o olho espiam ao lado do escudo da cabeça
    v.peca("M-62 -84C-70 -98 -58 -108 -48 -100C-42 -94 -44 -84 -48 -79Z", "#c47a9a", 4)
    v.solto(v.fecha())
    v.peca("M-46 -77C-64 -76 -72 -60 -64 -46C-54 -32 -42 -22 -29 -11C-22 -6 -14 -13 -18 -21C-32 -34 -43 -54 -46 -77Z", "#dcbcae", 5)
    v.solto(v.fecha())
    v.solto(olho(-55, -59, 7 if not simples else 9))
    v.solto(f'<ellipse cx="-22" cy="-13" rx="7.500" ry="6" fill="{CH}" transform="rotate(38 -22 -13)"/><path d="M-50 -39q7 9 15 12" fill="none" stroke="{CH}" stroke-width="2.600" stroke-linecap="round"/>')
    v.solto(v.fecha() + "</g></g>")
    return v


def rolinha(k="rl"):
    """Rolinha-roxa, de perfil para a esquerda: cabeça cinza-azulada, corpo ferrugem, pintas pretas na asa, bico fino, cauda escura, pés rosados com dedos."""
    v = Vitral(k, 4, veu=False, chumbo=4.2)
    v.solto('<ellipse class="chao" cx="0" cy="4" rx="58" ry="7" fill="#000" fill-opacity=".34"/>')
    PES = "M-12 -22L-15 -4L-30 1M-15 -4L-21 4M-15 -4L-4 1M10 -22L8 -4L-6 3M8 -4L3 5M8 -4L20 1"
    v.traco(PES, 7.4, CH)
    v.traco(PES, 4, "#e39a9a")

    def cauda():
        v.peca("M38 -72L98 -50L95 -42L36 -58Z", "#a58bb8")
        v.peca("M36 -58L95 -42L88 -33L30 -47Z", "#8a6f9e")
    bloco(v, "m-cauda", cauda)
    recorta(v, "c", "M-66 -74C-68 -102 -42 -117 -6 -113C30 -109 56 -88 52 -58C48 -32 22 -17 -10 -18C-44 -19 -64 -44 -66 -74Z", lambda: v.grade(-72, -120, 58, -14, 25, ["#b8582e", "#a94c28", "#cf7440", "#c4643a", "#dd8a58"], 3))

    def asa():
        v.peca("M-28 -100C0 -109 26 -98 40 -80C24 -76 0 -78 -20 -84Z", "#d98a54", estria=(4, -92, 9))
        v.peca("M-20 -84C0 -78 24 -76 40 -80C48 -72 54 -64 58 -54C36 -56 6 -58 -12 -68Z", "#c4703e")
        v.peca("M-12 -68C6 -58 36 -56 58 -54C52 -46 34 -44 14 -48C2 -51 -8 -58 -12 -68Z", "#7d4530")
        v.solto(v.fecha())
        v.solto("".join(f'<ellipse cx="{x}" cy="{y}" rx="4.2" ry="3" fill="#17151f"/>' for x, y in [(2, -91), (18, -86), (10, -70), (28, -67), (42, -64)]))
        v.traco("M8 -56l24 4M20 -53l24 1", 1.8)
    bloco(v, "m-asa", asa)

    def cabeca():
        v.peca("M-60 -104C-71 -88 -72 -68 -62 -48C-40 -46 -20 -72 -10 -108C-20 -118 -46 -118 -60 -104Z", "#c29aae", estria=(-44, -80, 12))
        v.peca("M-72 -116C-74 -131 -63 -141 -49 -140C-34 -139 -22 -128 -8 -109C-22 -104 -32 -99 -41 -95C-50 -93 -58 -95 -64 -99C-69 -103 -71 -109 -72 -116Z", "#8a9ac8", estria=(-42, -125, 8))
        v.peca("M-71 -121C-79 -120 -85 -117 -89 -112C-83 -112 -76 -110 -71 -110Z", "#6a566a", 3)
        v.solto(v.fecha())
        v.solto(f'<circle cx="-55" cy="-119" r="7" fill="#e8c9b0"/><g class="olho">{olho(-55, -119, 4.8)}</g><path class="palpebra" d="M-62 -119q7 -6 14 0" fill="none" stroke="{CH}" stroke-width="3" stroke-linecap="round"/>')
        v.traco("M-54 -92q-6 12 -3 26M-42 -94q-4 13 -2 28", 1.8, "#7a4a62", .6)
    bloco(v, "m-cabeca", cabeca)
    return v


def suindara(k="sd"):
    """Suindara de frente, pousada num parapeito: disco facial claro em coração, olhos escuros, asas douradas com manchas cinza, peito claro pintado, pernas compridas."""
    v = Vitral(k, 9, veu=False, chumbo=4.4)
    v.solto('<ellipse class="chao" cx="0" cy="5" rx="92" ry="7" fill="#000" fill-opacity=".34"/>')
    v.peca("M-92 -24H-30V2H-92Z", "#5d6384").peca("M-30 -24H34V2H-30Z", "#6c7296").peca("M34 -24H92V2H34Z", "#565c7c")
    v.solto(v.fecha())
    for s in (-1, 1):
        f = lambda *a: " ".join(f"{s * x} {y}" for x, y in a)
        v.peca(f"M{f((1, -76))}C{f((1, -52), (4, -40), (9, -30))}L{f((29, -30))}C{f((38, -38), (46, -52), (46, -84))}Z", "#f3e6cc")
        v.solto(v.fecha())
        v.traco("".join(f"M{s * x} {y}q{s * 3} 5 {s * 6} 0" for x, y in ((10, -58), (20, -60), (12, -46), (21, -47), (15, -36))), 1.8, "#a8875e", .8)
        for gx, dx in ((9, -5), (19, 0), (29, 5)):
            v.solto(f'<path d="M{s * (gx - 5)} -31C{s * (gx + dx - 6)} -24 {s * (gx + dx - 4)} -17 {s * (gx + dx)} -11C{s * (gx + dx + 5)} -17 {s * (gx + 6)} -24 {s * (gx + 5)} -31Z" fill="#e2c592" stroke="{CH}" stroke-width="3" stroke-linejoin="round"/>')
    recorta(v, "p", "M-46 -176C-54 -130 -42 -76 -12 -50C-4 -44 4 -44 12 -50C42 -76 54 -130 46 -176Z", lambda: v.grade(-56, -182, 56, -40, 30, ["#fbf4e6", "#f3e6cc", "#efdcc0", "#f8edd8"], 2.8))
    v.solto("".join(f'<path d="M{x} {y}q3 5 0 8q-3 -3 0 -8Z" fill="#8a6a48"/>' for x, y in [(-22, -128), (-4, -118), (18, -130), (8, -104), (-14, -98), (24, -108), (-26, -108), (2, -84), (-10, -72), (14, -78)]))
    OA = ["#d9a24a", "#c8913c", "#e8b860", "#b8863c", "#a8a4b4"]

    def asa(s, nome):
        f = lambda *a: " ".join(f"{s * x} {y}" for x, y in a)
        recorta(v, nome, f"M{f((40, -186))}C{f((82, -176), (90, -128), (76, -78))}C{f((70, -56), (60, -42), (46, -33))}C{f((37, -50), (36, -84), (40, -120))}C{f((44, -146), (44, -166), (40, -186))}Z", lambda: v.grade(*((28, -192, 92, -28) if s > 0 else (-92, -192, -28, -28)), 21, OA, 2.8))
    bloco(v, "m-asa-e", lambda: asa(-1, "e"))
    bloco(v, "m-asa", lambda: asa(1, "d"))

    def cabeca():
        v.peca("M-66 -210C-72 -252 -38 -272 0 -262C38 -272 72 -252 66 -210C60 -172 30 -152 0 -152C-30 -152 -60 -172 -66 -210Z", "#d29a42")
        v.peca("M0 -249C-14 -262 -54 -258 -55 -224C-55 -192 -28 -170 0 -161Z", "#fdf7ea", 3.4, estria=(-34, -232, 11))
        v.peca("M0 -249C14 -262 54 -258 55 -224C55 -192 28 -170 0 -161Z", "#f4e8d2", 3.4, estria=(26, -232, 11))
        v.solto(v.fecha())
        v.traco("M-46 -200q-4 -20 6 -38M46 -200q4 -20 -6 -38", 1.6, "#b89a78", .7)
        for x in (-24, 24):
            v.solto(f'<ellipse cx="{x}" cy="-216" rx="12" ry="11" fill="#d8b48c" fill-opacity=".7"/>')
        v.solto(f'<g class="olho">{olho(-24, -216, 8.4)}{olho(24, -216, 8.4)}</g><path class="palpebra" d="M-34 -216q10 -8 20 0M14 -216q10 -8 20 0" fill="none" stroke="{CH}" stroke-width="3.4" stroke-linecap="round"/>')
        v.peca("M0 -210C-7 -200 -7 -188 0 -178C7 -188 7 -200 0 -210Z", "#e6b8a0", 3)
        v.solto(v.fecha())
    bloco(v, "m-cabeca", cabeca)
    return v


VB = {"armadillo": "-190 -152 344 170", "bola": "-92 -160 184 176", "bolinha": "-86 -162 172 172", "rosa": "-112 -154 224 172", "lumen": "-100 -282 200 296"}
FAZ = {"armadillo": lambda k: tatu(k), "bola": bola, "bolinha": lambda k: bola(k, True), "rosa": rolinha, "lumen": suindara}


def bicho(nome, k=None):
    from vitral import svg
    v = FAZ[nome](k or nome[:2])
    m = v.fecha()
    return svg(VB[nome], f'<g class="m-corpo">{m}</g>', v.defs())


def dentro(nome, k, transform):
    """O bicho para pôr dentro de uma cena: (defs, miolo)."""
    v = FAZ[nome](k)
    m = v.fecha()
    return v.defs(), f'<g transform="{transform}">{m}</g>'
