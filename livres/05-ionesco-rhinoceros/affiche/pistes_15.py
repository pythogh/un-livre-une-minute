"""Livre 05, plan 15 : deux propositions en images fixes, à choisir avant d'animer. Plus de pliage : du vrai papier de journal, mat et imprimé.
PYTHONPATH=outils python3 livres/05-ionesco-rhinoceros/affiche/pistes_15.py  →  out/pistes15/a0…a2.jpg, b0…b2.jpg"""
from commun import *
import cv2, io, resvg_py
import pilotes as L0, bureau as BU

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


def lignes(x, y, w, n, h, graine, vide=lambda x, y: 0, op=.88):
    """Une colonne de vrai texte, justifiée. vide(x, y) : la part des mots déjà partis."""
    r = random.Random(graine); i = r.randrange(len(TEXTE)); s = ''
    for l in range(n):
        L, c = [], 0
        while c+len(TEXTE[i % len(TEXTE)]) < w/(h*.47): L.append(TEXTE[i % len(TEXTE)]); c += len(L[-1])+1; i += 1
        if l == n-1: L = L[:max(1, len(L)//2)]
        X = x; Y = y+l*h*1.18; tot = sum(len(m) for m in L)+len(L)-1; e = w/max(tot, 1) if l < n-1 else h*.45
        for m in L:
            lg = len(m)*e
            if r.random() >= vide(X+lg/2, Y): s += T(X, Y, h, m, lg*.96, gras=0, op=op)
            X += lg+e
    return s


# ------------------------------------------------------------ A : l'encre. Les mots quittent les colonnes et deviennent la bête
RX, RY, RK = 488, 872, .97
@lru_cache(None)
def mots_bete():
    """Des lignes de mots qui épousent la silhouette : [(x, y, corps, mot, largeur, police)…], repère de `rhino`."""
    M, _ = masque(); r = random.Random(4); O = []; y = 6; i = 0; H = (22, 34, 26, 46, 24, 38, 28, 58, 24, 40, 26, 34); G = ('RHINOCÉROS', 'INVENTION', 'UNE CORNE', 'DEUX CORNES', 'TÉMOINS', 'DIMANCHE', 'À MIDI', 'RUMEUR', 'ON DIT QUE', 'LA PLACE', 'INCROYABLE', 'PANIQUE')
    ys = 398
    for l in range(60):
        h = H[l % len(H)]/2; y0, y1 = int(ys-h), ys
        if y0 < 0: break
        B = M[y0:y1].mean(0) > .55; X = np.flatnonzero(np.diff(np.r_[0, B.astype(int), 0]))
        for a, b in zip(X[::2], X[1::2]):
            a, b = a*2.-520, b*2.-520; hh = h*2; f = 'font-family="Liberation Sans Narrow, Arial Narrow, sans-serif"' if hh > 30 else serif
            if b-a < 12: continue
            x = a
            while x < b-4:
                m = r.choice(G) if hh > 30 else r.choice(TEXTE); w = len(m)*hh*(.50 if hh > 30 else .47)
                if x+w*1.45 > b: w = b-x; m = m if w > len(m)*hh*.26 else m[:max(1, int(w/(hh*.42)))]
                O.append((x, y1*2-760-hh*.06, hh*(1.30 if hh > 30 else 1.28), m, w, f)); x += w+hh*.16
        ys -= int(h)+1
    return O


def p_corne():
    """Les deux cornes, comme fenêtre : elles restent jaunes, sans mots dessus."""
    c, s_ = C(math.radians(9)), S(math.radians(9)); a, b = C(math.radians(4)), S(math.radians(4)); O = ''
    for d in ('M50 -112C62 -116 78 -132 82 -196C104 -166 112 -128 96 -100Q70 -96 50 -112Z', 'M8 -122C18 -128 24 -138 26 -160C40 -146 44 -128 38 -113Z'):
        Q = []
        for x, y in points(d): X, Y = 372+1.5*(x*c-y*s_)-240, -190+1.5*(x*s_+y*c)+330; Q.append((240+X*a-Y*b, -330+X*b+Y*a))
        O += poly(Q)
    return O


def piste_a(f):
    """f : 0, la page ; 1, la bête est faite de tous les mots. La page remplit l'image : c'est le journal du 14, dont on s'est approché."""
    s = fond(PAP)+p('M-10 -10H540V1400H-10Z', '#f1e7d0')+fibres(0, 0, 1080, 1360, 420, 3); r = random.Random(7)
    s += ''.join(T(1040-x, y, 21, m, op=.07, gras=0, anc='end') for y in range(330, 1330, 27) for x, m in ((40, ' '.join(TEXTE[(y*3) % 60:(y*3) % 60+9])), (560, ' '.join(TEXTE[(y*5) % 60:(y*5) % 60+9]))))      # le verso, par transparence
    s += T(540, 92, 92, 'LE JOURNAL', 640, anc='middle')+p('M40 116H1040V121H40ZM40 128H1040V130H40Z', ENCRE)+T(44, 160, 21, 'Lundi · édition du matin', gras=0)+T(1036, 160, 21, 'Quinze centimes', gras=0, anc='end')+p('M40 174H1040V176H40Z', ENCRE)
    s += T(540, 292, 124, 'UN RHINOCÉROS !', 1000, anc='middle')+p('M40 322H1040V325H40Z', ENCRE)
    vide = lambda x, y: min(1, f*1.25*math.exp(-(max(0, abs(x-540)-330)/220)**2)*(1 if y < 1000 else math.exp(-(y-1000)/260))+(.18*f))
    for i in range(4): s += lignes(44+i*252, 362, 232, 41, 20, 20+i, vide)
    s += ''.join(p(f'M{x} 344h1.6V1330h-1.6Z', ENCRE, op=.55) for x in (285, 537, 789))
    s += p('M0 676H1080V684H0Z', '#b9a57c', op=.45)+p('M0 684H1080V690H0Z', '#fff8e8', op=.6)+p('M536 0H544V1360H536Z', '#b9a57c', op=.38)                                   # les plis de la feuille
    B = mots_bete(); _, c = masque(); d = poly([tuple(q) for q in c[::2]])
    if f > 0:                                                          # la bête est une masse d'encre qui monte, faite de tous les mots ; ils y restent lisibles, en clair
        niveau = -760*rampe(.1, 1, f)*1.05; haut = 'M-900 60V'+f'{niveau:.0f}'+''.join(f'L{-900+i*30} {niveau+r.uniform(-26, 26)*(f < 1):.0f}' for i in range(61))+'V60Z'
        co = p(d, ENCRE)+(rhino(ENCRE, JA, 4) if f >= 1 else '')
        co += clip(d, ''.join(T(x, y, h, m, w, '#cdbd9b' if k % 5 else PAP, f=pol) for k, (x, y, h, m, w, pol) in enumerate(B) if not (x+w > 440 and y < -345) and not (x+w > 430 and y-h < -345 and x > 300)))+el(412, -326, 30, 20, ENCRE)+el(412, -326, 15, 10, PAP)+el(416, -326, 6, 7, ENCRE)
        if f >= 1: co += clip(p_corne(), p(carre(300, -760, 500, 520), JA))
        s += g(f'translate({RX} {RY}) scale({RK})', clip(haut, co)+(p('M-420 2H420V9H-420Z', ENCRE) if f >= 1 else ''))
        for i in range(70 if f < 1 else 26):                           # les mots arrivent de toute la page
            a = r.uniform(0, 6.28) if f < 1 else r.uniform(2.75, 3.6); q = r.uniform(200, 560) if f < 1 else r.uniform(450, 560); m = r.choice(TEXTE) if i % 3 else r.choice('RHINOCÉROS!'); s += g(f'translate({RX+q*C(a):.0f} {RY-240+q*S(a)*.8:.0f}) rotate({r.uniform(-65, 65):.0f})', T(0, 0, r.choice((24, 30, 40)), m, f=serif))
    return s


# ------------------------------------------------------------ B : la déchirure. La photo sort de la page
def simili(P, graine=0):
    """La photo imprimée : jaune tramé de points, l'encre qui bave un peu, les ombres en hachures de points."""
    d = poly(P); s = p(d, JA); o = ''; pas = 13
    for j in range(-60, 5):
        for i in range(-42, 64):
            x, y = i*pas+(j % 2)*pas/2, j*pas; q = max(0, min(1, (y+330)/330))*.75+.25*max(0, S(x*.012+1.1)); R = pas*.62*q
            if R > 1.6: o += el(f'{x:.0f}', f'{y:.0f}', f'{R:.1f}', f'{R:.1f}', JF)
    return s+clip(d, o)


def morceau(graine=5):
    """Le rhinocéros déchiré dans la une : la photo, une marge du fond rouge, puis la tranche blanche et fibreuse du papier."""
    _, c = masque(); P = [tuple(q) for q in c[::3]]; bl, rg = bord(P, 30, 11, graine, 11), bord(P, 13, 7, graine+1, 13); r = random.Random(graine)
    s = p(poly(bl), '#fbf5e6')+clip(poly(bl), fibres(-520, -760, 1320, 800, 900, 2, 1.3))
    s += ''.join(tr(f'M{x:.0f} {y:.0f}l{r.uniform(-9, 9):.1f} {r.uniform(-9, 9):.1f}', '#fbf5e6', 2) for x, y in bl[::2]) + p(poly(rg), RO)+clip(poly(rg), ''.join(el(i*13+(j % 2)*6.5, j*13, 3.2, 3.2, RM) for j in range(-60, 5) for i in range(-42, 64)))
    s += simili(P)+p('M399 -329Q418 -343 437 -324Q418 -309 399 -329Z', ENCRE)
    d = poly(P); s += clip(d, p('M150 -440C96 -360 100 -220 176 -110C140 -220 140 -340 190 -430Z', ENCRE)+p('M300 -410C250 -340 250 -220 300 -140C284 -220 286 -330 330 -390Z', ENCRE)+p('M-196 -400C-160 -330 -156 -270 -172 -206C-196 -262 -212 -330 -240 -400Z', ENCRE))
    # le papier a été froissé : de fines cassures, pas de volume
    gr = ''.join(el(f'{r.uniform(-500, 780):.0f}', f'{r.uniform(-740, 20):.0f}', f'{r.uniform(1, 3.4):.1f}', f'{r.uniform(1, 2.6):.1f}', PAP, op=.8) for _ in range(620))      # l'encre a mal pris : des manques
    return s+clip(poly(rg), gr+p('M-60 -760H-52V60H-60Z', '#fbf5e6', op=.5)+p('M-52 -760H-46V60H-52Z', ENCRE, op=.22))


PK = .62                                                              # taille de la photo dans la page
def page(trou=0):
    """La une, 760 × 1000, en vrai papier : bords inégaux, texte, plis. trou : le rhinocéros n'y est plus."""
    r = random.Random(3); B = [(-380+i*20, -500+r.uniform(-2, 2)) for i in range(39)]+[(380+r.uniform(-3, 2), -500+i*20) for i in range(51)]+[(380-i*20, 500+r.uniform(-5, 3)) for i in range(39)]+[(-380+r.uniform(-2, 3), 500-i*20) for i in range(51)]
    s = p(poly(B), PAP)+clip(poly(B), p('M0 -510H390V510H0Z', '#e2d4b5')+fibres(-380, -500, 760, 1000, 300, 4))
    s += T(0, -424, 74, 'LE JOURNAL', 470, anc='middle')+p('M-350 -400H350V-396H-350ZM-350 -389H350V-387H-350Z', ENCRE)+T(0, -288, 90, 'UN RHINOCÉROS !', 690, anc='middle')
    ph = 'M-350 -252H350V148H-350Z'; f = p(ph, RO)+clip(ph, ''.join(el(i*9+(j % 2)*4.5, j*9, 2.1, 2.1, RM) for j in range(-29, 18) for i in range(-40, 41))+p('M-350 148V60Q0 30 350 70V148Z', RN)); s += f
    if not trou: s += g(f'translate(-34 112) scale({PK})', simili([tuple(q) for q in masque()[1][::3]])+p('M399 -329Q418 -343 437 -324Q418 -309 399 -329Z', ENCRE))
    for c in range(4): s += lignes(-350+c*179, 184, 163, 17, 15.5, 60+c)
    return s+clip(poly(B), p('M-4 -510H3V510H-4Z', '#a8946b', op=.5)+p('M3 -510H9V510H3Z', '#fff8e8', op=.5)+p('M-390 -4H390V3H-390Z', '#a8946b', op=.42)+p('M-390 3H390V8H-390Z', '#fff8e8', op=.5))


def piste_b(f):
    """f : 0, la une ; .5, le papier se déchire tout seul autour de lui ; 1, il est debout sur le bureau, et son ombre est vraie."""
    s = BU.fond_b(33); _, c = masque(); X, Y, K = 540, 520, .98
    if f >= 1: s += g('translate(330 880) scale(1.42)', rhino('#140b08', '#140b08', 5))
    s += BU.devant_b(33)
    if f < 1:
        s += g(f'translate({X+16} {Y+20}) scale({K})', p('M-380 -500H380V500H-380Z', NO, op=.32))+g(f'translate({X} {Y}) scale({K})', page(f > 0))
        if f > 0:                                                     # le trou, bordé de blanc, où l'on voit le bureau ; le morceau s'en écarte
            P = [tuple(q) for q in c[::3]]; T_ = f'translate({X-34*K} {Y+112*K}) scale({K*PK})'; tr_ = poly(bord(P, 24, 6, 5)); ins = g(f'translate({X} {Y})', '')
            s += g(T_, p(poly(bord(P, 40, 8, 9)), '#fbf5e6')+clip(tr_, g(f'scale({1/(K*PK):.4f}) translate({-(X-34*K):.2f} {-(Y+112*K):.2f})', BU.fond_b(33)+p('M-10 -10H1100V900H-10Z', NO, op=.45))))
            s += g(f'translate({X+22} {Y+178}) rotate(-7 0 -200) scale({K*PK*1.12:.4f})', p(poly(bord(P, 26, 6, 5)), NO, op=.35))+g(f'translate({X+2} {Y+146}) rotate(-7 0 -200) scale({K*PK*1.12:.4f})', morceau())
        return s
    # la page trouée est retombée à plat sur le bureau, derrière lui
    s += el(500, 886, 330, 11, '#0e0906')+g('translate(455 872) rotate(-1.5) scale(.80)', morceau())
    r = random.Random(8); s += ''.join(g(f'translate({r.uniform(120, 900):.0f} {r.uniform(872, 890):.0f}) rotate({r.uniform(0, 360):.0f}) scale({r.uniform(.5, 1.2):.2f})', p('M-16 -8L4 -12L18 2L2 11L-14 7Z', r.choice(('#fbf5e6', PAP, RO)))) for _ in range(11))
    return s


def mate(f, papier):
    """L'image finale : le relief gravé partout, sauf sur le papier. C'est ce relief sur les bords qui lui donnait l'air d'un plastique."""
    brut = lambda q: np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1360">{q}</svg>', width=1080, height=1360))).convert('RGB'))
    a = brut(f); m = cv2.GaussianBlur(brut(fond('#000000')+papier)[..., :1].astype('float32')/255, (0, 0), 1.2)[..., None]; return (a*m+foulage(a)*(1-m)).astype('uint8')


def zone_b(f):
    P = [tuple(q) for q in masque()[1][::3]]; bl = p(poly(bord(P, 32, 11, 5, 11)), '#ffffff')
    return g('translate(455 872) rotate(-1.5) scale(.80)', bl) if f >= 1 else p('M160 24H920V1016H160Z', '#ffffff')+(g(f'translate(542 666) rotate(-7 0 -200) scale({.98*PK*1.12:.4f})', bl) if f else '')


if __name__ == '__main__':
    from pathlib import Path
    Path('out/pistes15').mkdir(parents=True, exist_ok=True)
    for n, f in (('a', piste_a), ('b', piste_b)):
        for i, u in enumerate((0, .5, 1)): Image.fromarray(mate(f(u), fond('#ffffff') if n == 'a' else zone_b(u))).save(f'out/pistes15/{n}{i}.jpg', quality=94)
