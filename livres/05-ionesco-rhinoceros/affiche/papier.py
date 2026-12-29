"""Livre 05, plan 15 : la une du journal, en vrai papier. Le rhinocéros de la photo se déchire tout seul et se met debout sur le bureau.
Le papier est imprimé (points, encre qui manque), jamais brillant : `MAT` (commun.py) enlève le relief gravé là où il se trouve."""
import cv2, io, resvg_py
from commun import *
from affiche import _f

ENCRE, PAP, PAPO = '#2a211b', '#ece0c6', '#d3c29f'
TEXTE = ("un rhinocéros aurait été vu dimanche sur la place de l'église vers midi plusieurs témoins affirment que l'animal courait très vite d'autres jurent "
         "qu'il y en avait deux l'épicière a perdu son chat la mairie ne confirme rien le logicien refuse de conclure on ignore toujours s'il portait une corne ou bien deux "
         "nos lecteurs s'inquiètent un savant parle d'illusion collective le zoo le plus proche assure n'avoir rien égaré la police ouvre une enquête ").split()
serif = 'font-family="Liberation Serif, Georgia, serif"'
def T(x, y, h, m, larg=None, c=ENCRE, gras=1, anc='start', op=1, f=serif):
    m = m.replace('&', '&amp;'); l = f'textLength="{larg:.0f}" lengthAdjust="spacingAndGlyphs"' if larg else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anc}" {f} font-weight="{"bold" if gras else "normal"}" font-size="{h:.1f}" fill="{c}" opacity="{op}" {l}>{m}</text>'


@lru_cache(None)
def masque():
    """La silhouette du rhinocéros en points, et en polygone. Repère de `rhino` ; 1 px = 2 unités."""
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-520 -760 1320 800">{rhino(NO, NO, 4)}</svg>'
    M = np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=s, width=660, height=400))))[..., 3] > 128
    c = max(cv2.findContours(M.astype('uint8'), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0]*2.+np.array([-520, -760]); return M, c


def bord(P, d, bruit, graine, pas=9):
    """Un bord déchiré à la main : le contour écarté de d, tremblé par fibres."""
    from shapely.geometry import Polygon
    r = random.Random(graine); Q = Polygon(P).buffer(d, join_style=1).exterior; n = int(Q.length/pas); O = []; v = 0
    for i in range(n):
        v = v*.72+r.uniform(-1, 1)*bruit; a, b = Q.interpolate(i*pas), Q.interpolate(i*pas+1); nx, ny = b.y-a.y, a.x-b.x; O.append((a.x+nx*v, a.y+ny*v))
    return O


def fibres(x, y, w, h, n, graine, k=1):
    """La pâte du papier : des poussières et des fibres, à peine plus foncées ou plus claires."""
    r = random.Random(graine); s = ''
    for i in range(n):
        a, b = x+r.random()*w, y+r.random()*h; l = r.uniform(3, 15)*k; an = r.uniform(0, 6.3); s += tr(f'M{a:.1f} {b:.1f}q{l*C(an):.1f} {l*S(an):.1f} {l*1.6*C(an+.6):.1f} {l*1.6*S(an+.6):.1f}', r.choice(('#b7a27a', '#cbb88f', '#f7efdc', '#a08c68')), r.uniform(.8, 1.9)*k, r.uniform(.3, .7))
    return s


def lignes(x, y, w, n, h, graine, op=.88):
    """Une colonne de vrai texte, justifiée."""
    r = random.Random(graine); i = r.randrange(len(TEXTE)); s = ''
    for l in range(n):
        L, c = [], 0
        while c+len(TEXTE[i % len(TEXTE)]) < w/(h*.47): L.append(TEXTE[i % len(TEXTE)]); c += len(L[-1])+1; i += 1
        if l == n-1: L = L[:max(1, len(L)//2)]
        X = x; Y = y+l*h*1.18; tot = sum(len(m) for m in L)+len(L)-1; e = w/max(tot, 1) if l < n-1 else h*.45
        for m in L:
            lg = len(m)*e
            s += T(X, Y, h, m, lg*.96, gras=0, op=op)
            X += lg+e
    return s


def simili(P, graine=0):
    """La photo imprimée : jaune tramé de points, l'encre qui bave un peu, les ombres en hachures de points."""
    d = poly(P); s = p(d, JA); o = ''; pas = 13
    for j in range(-60, 5):
        for i in range(-42, 64):
            x, y = i*pas+(j % 2)*pas/2, j*pas; q = max(0, min(1, (y+330)/330))*.75+.25*max(0, S(x*.012+1.1)); R = pas*.62*q
            if R > 1.6: o += el(f'{x:.0f}', f'{y:.0f}', f'{R:.1f}', f'{R:.1f}', JF)
    return s+clip(d, o)


def bete(P):
    """La photo du rhinocéros, la même dans la page et une fois déchirée."""
    d = poly(P); s = simili(P)+p('M399 -329Q418 -343 437 -324Q418 -309 399 -329Z', ENCRE)
    return s+clip(d, ride(168, -436, 92, -270, 172, -112, 13, ENCRE)+ride(200, -428, 132, -280, 200, -126, 6, ENCRE)+ride(308, -400, 244, -270, 306, -140, 12, ENCRE)+ride(-216, -400, -146, -300, -186, -196, 12, ENCRE)+ride(-150, -152, -20, -118, 118, -150, 6, ENCRE)+ride(-398, -284, -352, -236, -350, -172, 7, ENCRE))


@lru_cache(None)
def contour_(): return [tuple(q) for q in masque()[1][::3]]


@lru_cache(None)
def morceau(graine=5):
    """Le rhinocéros déchiré dans la une : la photo, une marge du fond rouge, puis la tranche blanche et fibreuse du papier."""
    P = contour_(); bl, rg = bord(P, 30, 11, graine, 11), bord(P, 13, 7, graine+1, 13); r = random.Random(graine)
    s = p(poly(bl), '#fbf5e6')+clip(poly(bl), fibres(-520, -760, 1320, 800, 900, 2, 1.3))
    s += ''.join(tr(f'M{x:.0f} {y:.0f}l{r.uniform(-9, 9):.1f} {r.uniform(-9, 9):.1f}', '#fbf5e6', 2) for x, y in bl[::2]) + p(poly(rg), RO)+clip(poly(rg), ''.join(el(i*13+(j % 2)*6.5, j*13, 3.2, 3.2, RM) for j in range(-60, 5) for i in range(-42, 64)))
    s += bete(P)
    # le papier a été froissé : de fines cassures, pas de volume
    gr = ''.join(el(f'{r.uniform(-500, 780):.0f}', f'{r.uniform(-740, 20):.0f}', f'{r.uniform(1, 3.4):.1f}', f'{r.uniform(1, 2.6):.1f}', PAP, op=.8) for _ in range(620))      # l'encre a mal pris : des manques
    return s+clip(poly(rg), gr+p('M49 -760H55V60H49Z', '#a8946b', op=.5)+p('M55 -760H65V60H55Z', '#fff8e8', op=.5)+p('M-520 -187H800V-176H-520Z', '#a8946b', op=.42)+p('M-520 -176H800V-168H-520Z', '#fff8e8', op=.5))


PK = .62                                                              # taille de la photo dans la page
@lru_cache(None)
def page(trou=0):
    """La une, 760 × 1000, en vrai papier : bords inégaux, texte, plis. trou : le rhinocéros n'y est plus."""
    r = random.Random(3); B = [(-380+i*20, -500+r.uniform(-2, 2)) for i in range(39)]+[(380+r.uniform(-3, 2), -500+i*20) for i in range(51)]+[(380-i*20, 500+r.uniform(-5, 3)) for i in range(39)]+[(-380+r.uniform(-2, 3), 500-i*20) for i in range(51)]
    s = p(poly(B), PAP)+clip(poly(B), p('M0 -510H390V510H0Z', '#e2d4b5')+fibres(-380, -500, 760, 1000, 300, 4))
    s += T(0, -424, 74, 'LE JOURNAL', 470, anc='middle')+p('M-350 -400H350V-396H-350ZM-350 -389H350V-387H-350Z', ENCRE)+T(0, -288, 90, 'UN RHINOCÉROS !', 690, anc='middle')
    ph = 'M-350 -252H350V148H-350Z'; f = p(ph, RO)+clip(ph, ''.join(el(i*9+(j % 2)*4.5, j*9, 2.1, 2.1, RM) for j in range(-29, 18) for i in range(-40, 41))+p('M-350 148V60Q0 30 350 70V148Z', RN)); s += f
    s += g(f'translate(-34 112) scale({PK})', bete(contour_()) if not trou else '')
    for c in range(4): s += lignes(-350+c*179, 184, 163, 17, 15.5, 60+c)
    return s+clip(poly(B), p('M-4 -510H3V510H-4Z', '#a8946b', op=.5)+p('M3 -510H9V510H3Z', '#fff8e8', op=.5)+p('M-390 -4H390V3H-390Z', '#a8946b', op=.42)+p('M-390 3H390V8H-390Z', '#fff8e8', op=.5))


@lru_cache(None)
def bords_(): P = contour_(); return bord(P, 21, 7, 5, 11), bord(P, 40, 8, 9), bord(P, 24, 6, 5), bord(P, 32, 11, 5, 11)


# ------------------------------------------------------------ l'animation, en temps de voix
D0, D1 = 32.66, 33.36                                                 # la déchirure court autour de la bête
S1, S2 = 33.36, 33.96                                                 # elle sort de la page et se pose sur le bureau
CH1, CH2 = 34.42, 34.62                                               # les deux chocs, venus d'en dessous
XP, YP, KP = 540, 520, .98                                            # la page dans l'image


def place(t):
    """Le morceau de papier dans l'image : x, y (ses pieds), angle, échelle, et de combien il se présente de biais (1 : de face)."""
    x0, y0, k0 = XP-34*KP, YP+112*KP, KP*PK; e = rampe(S1, S2, t); x, y = mix(x0, 455, e), mix(y0, 872, e)-190*S(PI*_f(S1, S2, t))**1.1; a = -9*S(PI*_f(S1, S2, t)); k = mix(k0, .80, rampe(S1, S1+.42, t)); b = 1
    u = t-S2; a += (amorti(u, 5, 5, 17) if u > 0 else 0)-1.5*e+2.2*S(15*(t-34.08))*rampe(34.05, 34.15, t)*(1-rampe(34.34, 34.42, t))      # il se balance d'une patte sur l'autre
    y -= 46*S(PI*_f(CH1, CH1+.19, t)); v = _f(CH2, 35.52, t)
    if v > 0:                                                         # le second choc l'envoie en l'air ; il retombe dans la cage de l'escalier
        q = v*v*(3-2*v); x, y = mix(x, 540, q), mix(y-190*.8, 560, q)+190*.8*(1-q)-520*v*(1-v)**1.6*1.5; a += -30*S(PI*v)-330*q; k = zoom(.80, .045, v**1.5); b = mix(1, abs(C(9*v)), rampe(0, .3, v))
    return x, y, a, k, max(.12, b)


def papier(t):
    """Le morceau, là où il est à cet instant ; sans relief."""
    x, y, a, k, b = place(t); T_ = f'translate({x:.1f} {y:.1f}) rotate({a:.2f} 0 {-200*k:.0f}) scale({k:.4f} {k*b:.4f})'; MAT.append(g(T_, p(poly(bords_()[3]), '#ffffff'))); return g(T_, morceau())


def scene(t, fond_):
    """La page et le morceau. fond_ : ce qu'on voit par le trou."""
    s = ''; X, Y, K = XP, YP, KP; d = _f(D0, D1, t); T0 = f'translate({X} {Y}) scale({K})'; blanc, large, trou, _ = bords_()
    ch = rampe(33.40, 34.0, t); f = _f(33.42, 34.12, t)               # la page, trouée, glisse et tombe devant le bureau
    chute_ = f'translate({X+60*f*S(3*f):.1f} {Y+1500*f**2.2:.1f}) rotate({11*f**1.5+1.2*S(26*t)*d*(1-f)*(d < 1):.2f}) scale({K})'
    if f < 1:
        MAT.append(g(chute_, p('M-388 -506H388V508H-388Z', '#ffffff'))); s += g(f'translate(16 20) {chute_}', p('M-380 -500H380V500H-380Z', NO, op=.30))+g(chute_, page(d >= 1))
        loc = g if True else None; dedans = f'translate(-34 112) scale({PK})'
        if d < 1:
            n = int(len(blanc)*d); L = blanc[:n]
            if n > 2: s += g(chute_, g(dedans, fil(L, '#fbf5e6', 24)+fil(L, '#3a1a10', 5+3*S(40*t))))
        else:
            a_ = math.radians(11*f**1.5); inv = f'scale({1/K:.5f}) rotate({-11*f**1.5:.3f}) translate({-(X+60*f*S(3*f)):.2f} {-(Y+1500*f**2.2):.2f})'
            s += g(chute_, g(dedans, p(poly(large), '#fbf5e6')+clip(poly(trou), g(f'scale({1/PK:.5f}) translate(34 -112)', g(inv, fond_)))))
    if d >= 1:
        x, y, a, k, b = place(t); q = rampe(S1, S1+.25, t)*(1-rampe(S2-.15, S2, t)); s += g(f'translate({x+24*q:.1f} {y+34*q:.1f}) rotate({a:.2f} 0 {-200*k:.0f}) scale({k:.4f})', p(poly(trou), NO, op=.36*q)) if q > .02 else ''
        s += papier(t)
    return s
