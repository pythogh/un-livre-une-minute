"""Livre 9 · palette, personnages et décors uniques de l'épisode. Chaque élément récurrent n'a qu'un dessin, ici.
Lumière rouille : le regard que Clamence attire. Étain : l'eau, ce qu'il tait."""
import math, random
from affiche import *
from affiche import _f
from scene import membre, jambes
S, C, PI = math.sin, math.cos, math.pi
RO, RF, RN, RC = '#cd5218', '#8c3510', '#43190b', '#e98a57'
ET, EF, EN, EC, ED = '#66584f', '#3f3531', '#292220', '#e5d5b9', '#342c29'
PA, NO, NN = '#f8f1e3', '#1d1817', '#161211'


# ------------------------------------------------------------ encres
def _pts(i, c, pas, r, a=22): return f'<pattern id="{i}" width="{pas}" height="{pas}" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><circle cx="{pas/2}" cy="{pas/2}" r="{r}" fill="{c}"/></pattern>'
def _hac(i, c, pas, e, a): return f'<pattern id="{i}" width="{pas}" height="{pas}" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><rect width="{e}" height="{pas}" fill="{c}"/></pattern>'
MOTIFS = '<defs>'+_hac('hn', NO, 11, 4, -38)+_hac('he', EF, 12, 4, -38)+_hac('hr', RF, 12, 5, -38)+_hac('hc', EC, 12, 4, 52)+_hac('hv', NN, 10, 4, 90)+''.join(
    _pts(f'n{k}', NO, 13, r) for k, r in enumerate((1.6, 2.7, 3.9)))+''.join(_pts(f'r{k}', RF, 13, r) for k, r in enumerate((1.6, 2.7, 3.9)))+''.join(
    _pts(f'o{k}', RO, 13, r) for k, r in enumerate((1.6, 2.7, 3.9)))+''.join(_pts(f'e{k}', EF, 12, r) for k, r in enumerate((1.4, 2.4, 3.6)))+_pts('p1', PA, 12, 2.2)+'</defs>'


# ------------------------------------------------------------ outils
def dep(x, y, s): return g(f'translate({x:.1f} {y:.1f})', s)
PREC = [1]                                                            # décimales des positions : 1 suffit, sauf sous un très grand zoom (28), où l'arrondi fait trembler l'image
def mets(x, y, k, s, r=0, ky=None): return g(f'translate({x:.{PREC[0]}f} {y:.{PREC[0]}f}) rotate({r:.{PREC[0]+1}f}) scale({k:.4f} {ky if ky is not None else k:.4f})', s)
def cam(cx, cy, z, s, r=0, ox=540, oy=640): return g(f'translate({ox:.2f} {oy:.2f}) rotate({r:.2f}) scale({z:.4f}) translate({-cx:.2f} {-cy:.2f})', s)
def rect(x, y, w, h, c, **k): return p(f'M{x:.1f} {y:.1f}h{w:.1f}v{h:.1f}h{-w:.1f}Z', c, **k)
def forme(pts, n=8): return poly(lissage(pts, n))
def pair(d, c, **k): return p(d, c, **k).replace('<path ', '<path fill-rule="evenodd" ')
def lisere(d, c, lum, dx=7, dy=3): return p(d, lum)+clip(d, g(f'translate({dx} {dy})', p(d, c)))      # contre-jour : un filet de lumière sur un bord


def vers(px, py, cx, cy, z, f, v, s, ox=540, oy=640, tx=540, ty=640):
    """Caméra (cx, cy, z) qui avance d'un facteur f sur le point (px, py) ; v de 0 à 1 l'amène en (tx, ty) à l'écran."""
    X, Y = ox+(px-cx)*z, oy+(py-cy)*z; return cam(px, py, z*f, s, ox=mix(X, tx, v), oy=mix(Y, ty, v))


# ------------------------------------------------------------ Clamence : large, long manteau, chapeau. Pieds en (0, 0), environ 440 de haut
def chapeau(c=NO, ruban=RO, lum=None, dx=5):
    """Vu de dos ou de face, bord en y = 0."""
    calotte = forme([(-41, 2, 1), (-43, -22), (-36, -50), (-20, -57), (-2, -50), (18, -58), (36, -50), (43, -22), (41, 2, 1)])
    bord = forme([(-74, -3), (-66, -10), (-36, -4), (0, 0), (36, -4), (66, -10), (74, -3), (58, 9), (0, 14), (-58, 9)])
    s = (lisere(calotte, c, lum, dx, 4) if lum else p(calotte, c))+(p('M-42 -18Q0 -8 42 -18L42 0Q0 9 -42 0Z', ruban) if ruban else '')
    return s+(lisere(bord, c, lum, dx, 4) if lum else p(bord, c))


def clamence(marche=None, lum=RO, dx=6, c=NO, tete=0, vent=0, chap=True, souffle=0, ruban=RO, detail='#2c2523', face=False):
    """De dos ; face=True : tourné vers nous, visage dans l'ombre. marche : phase en radians, ou None. lum : couleur du filet de lumière, None pour une ombre plate."""
    m = marche is not None; a, b = (max(0, S(marche)), max(0, -S(marche))) if m else (0, 0); bal = 5*S(marche) if m else 0; s = ''
    for sg, lv in ((-1, a), (1, b)):
        x = 27*sg; s += p(f'M{x-19} -130H{x+19}L{x+15} {-14-20*lv:.1f}H{x-15}Z', c)+p(forme([(x-17, -18-22*lv), (x+17, -18-22*lv), (x+21, -4-20*lv), (x+15, -10*lv, 1), (x-15, -10*lv, 1), (x-21, -4-20*lv)]), c)
    v = vent; so = souffle
    man = forme([(-20, -372-so), (-52, -358-so), (-88, -336-so), (-103, -290), (-113, -236), (-101, -188), (-90, -178), (-92+bal+v, -98, 1), (-30+bal+v, -90), (0+bal+v, -98, 1), (30+bal+v, -90), (92+bal+v*1.4, -98, 1), (90, -178), (101, -188), (113, -236), (103, -290), (88, -336-so), (52, -358-so), (20, -372-so)])
    cou = forme([(-30, -352), (-32, -384), (0, -392), (32, -384), (30, -352)]); tt = forme([(-26, -376), (-31, -402), (-24, -424), (24, -424), (31, -402), (26, -376)] if not face else [(0, -340), (-20, -346), (-32, -372), (-34, -402), (-26, -424), (26, -424), (34, -402), (32, -372), (20, -346)])
    if face: s += mets(0, -so, 1, p('M-24 -372H24V-330H-24Z', c))
    else: s += mets(0, -so, 1, p(tt, c)+p(forme([(-31, -398), (-38, -404), (-36, -390), (-30, -386)]), c)+p(forme([(31, -398), (38, -404), (36, -390), (30, -386)]), c))
    s += (lisere(man, c, lum, dx, 3) if lum else p(man, c))
    if detail: s += tr(f'M0 -340V-226M0 -196L{bal*.6+v*.6:.1f} -102', detail, 4)+tr('M-58 -206Q0 -196 58 -206M-58 -222Q0 -212 58 -222', detail, 4)+tr('M-84 -186Q-76 -240 -82 -292M84 -186Q76 -240 82 -292', detail, 4)
    if face: s += mets(0, -so, 1, p('M-30 -350L0 -262L30 -350L0 -334Z', PA)+p('M-7 -324H7L10 -284L0 -262L-10 -284Z', RO)+p('M-34 -362L-46 -350L-14 -262L0 -226L-6 -300ZM34 -362L46 -350L14 -262L0 -226L6 -300Z', '#2c2523')+(lisere(tt, c, lum, dx, 2) if lum else p(tt, c)))
    else: s += mets(0, -so, 1, lisere(cou, c, lum, dx, 3) if lum else p(cou, c))
    return s+(mets(tete*1.2, -414-so, 1, chapeau(c, ruban, lum, dx), tete*1.6) if chap else '')


# ------------------------------------------------------------ marcheurs de profil, tournés vers la droite ; environ 1080 de haut
def chapeau_profil(c=NO, ruban=RO):
    return p(forme([(-74, 0, 1), (-82, -40), (-70, -92), (-34, -108), (10, -92), (44, -104), (66, -70), (70, 0, 1)]), c)+(p('M-80 -32Q0 -16 70 -28V0Q0 12 -78 0Z', ruban) if ruban else '')+p(forme([(-136, 4), (-120, -12), (-40, -4), (60, -6), (128, -2), (146, 12), (90, 20), (-60, 20)]), c)


def profil(pas=None, c=NO, ruban=RO, chap=True, lum=None, bras=None, detail='#2c2523', tete=0, pan=0):
    """Clamence de profil. pas : phase de marche ; None = arrêté. bras : ((coude), (main)) pour un geste."""
    if pas is None: s = ''.join(p(f'M{x-34} -430H{x+40}L{x+26} -20H{x-22}Z', c)+p(forme([(x-30, 0, 1), (x-32, -36), (x-20, -60), (x+34, -60), (x+92, -26), (x+104, 0, 1)]), c) for x in (-34, 8)); reb = 0; o = 0
    else: a, b, reb = jambes(pas, 1, hanche=-430, c=c); s = a+b; o = 26*C(pas)
    man = forme([(-34, -884), (-92, -850), (-128, -760), (-140, -620), (-134, -460), (-158-abs(o)*.9-pan, -262, 1), (-40-o*.3, -246), (104+abs(o)*.9-pan*.4, -262, 1), (92, -440), (100, -600), (104, -730), (76, -840), (40, -884)])
    cou = forme([(-66, -820), (-62, -906), (-20, -930), (40, -916), (72, -880), (60, -820)])
    tt = forme([(-58, -900), (-64, -960), (-50, -1010), (60, -1010), (62, -972), (88, -938, 1), (68, -926), (72, -904), (58, -882), (20, -872)])
    s += g(f'translate(0 {-reb:.1f})', p(tt, c)+(lisere(man, c, lum, 14, 4) if lum else p(man, c))+p(cou, c)+((tr('M-96 -470Q-30 -450 86 -474', detail, 7)+tr('M20 -800L34 -480L28 -268', detail, 7)+(tr('M-46 -800Q-70 -680 -40 -590L30 -520', detail, 7) if not bras else '')) if detail else ''))
    if bras: s += g(f'translate(0 {-reb:.1f})', membre([(-14, -800), *bras], (52, 40, 30), c))
    return s+(g(f'translate(-6 {-1000-reb:.1f}) rotate({tete})', chapeau_profil(c, ruban)) if chap else p(forme([(-62, -990), (-60, -1036), (-10, -1064), (46, -1046), (60, -1000), (40, -980)]), c))


# ------------------------------------------------------------ la jeune femme : mince, en noir, de dos. 400 de haut
def femme(t=0, c=NO, lum=EC, dx=-4):
    """Robe longue, taille serrée. Le vent vient de droite, comme la pluie : il plaque la robe sur sa jambe droite et la fait claquer à gauche."""
    raf = .62+.24*S(t*1.3)+.14*S(t*2.9+1); so = 1.5*S(t*2.2); W = lambda u, d=0: S(t*6.2-u*6.4+d)          # une rafale qui enfle ; une onde qui court de la hanche vers la pointe
    def bas(u, d=0):                                                   # l'ourlet, u de 0 (jambe droite, au vent) à 1 (pointe gauche)
        return 27-u*(84+78*raf)-7*u*W(u, d+1.2), -62-u**1.7*(30+44*raf)+(2+13*u)*W(u, d)
    def pan(d=0, n=14):
        o = [bas(i/n, d) for i in range(n+1)]; X, Y = o[-1]
        g_ = [(mix(X, -29, q**.74)+3*S(PI*q)*W(1-q*.6, d+.6), mix(Y, -200, q**1.12)+9*S(PI*q)*W(1-q*.6, d+.9)) for q in [i/8 for i in range(1, 8)]]     # le bord sous le vent, tendu puis creusé
        return [(20, -240), (31, -205), (33, -150), (*o[0], 1)]+o[1:-1]+[(X, Y, 1)]+g_+[(-29, -202), (-20, -240)]
    s = ''
    for x, k in ((-9, 0), (11, 1)):                                    # mollets et chaussures
        s += p(forme([(x-8, -120, 1), (x+8, -120, 1), (x+9, -72), (x+4.5, -24), (x+4.5, -10, 1), (x-4.5, -10, 1), (x-4.5, -24), (x-9, -72)]), c)+p(forme([(x-5, -18), (x+5, -18), (x+8, -7), (x+6, 0, 1), (x-6, 0, 1), (x-8, -7)]), c)
    s += p(forme(pan(1.5)), RN)+lisere(forme(pan()), c, lum, dx, 2)       # l'envers de la robe, puis la robe
    haut = forme([(-10, -336-so), (-31, -325-so), (-40, -302-so), (-45, -272), (-43, -252), (-33, -246), (-22, -248), (-20, -238), (-21, -226), (21, -226), (20, -238), (22, -248), (33, -246), (43, -252), (45, -272), (40, -302-so), (31, -325-so), (10, -336-so)])
    s += lisere(haut, c, lum, dx, 2)+p(poly([(-20, -239), (18, -239), (19, -231), (-21, -231)]), RN)
    s += dep(0, -so, p('M-9 -362H9V-330Q0 -322 -9 -330Z', EC)+p(forme([(-17, -358), (-23, -382), (-15, -402), (3, -407), (19, -398), (23, -378), (16, -355), (4, -346), (-8, -349)]), c))
    m = 34+22*raf; o = lambda k, d=0: 7*k*S(t*6.4-k*2.6+d)                 # les cheveux, pris à la nuque, dans le même vent
    s += p(forme([(-6, -376, 1), (-22, -368), (-18-m*.45, -357+o(.5)), (-18-m, -340+o(1), 1), (-16-m*.55, -344+o(.6)), (-14-m*.62, -333+o(.7, .5), 1), (-15-m*.2, -343+o(.3)), (-4, -346, 1)]), c)
    return s


def parapluie(c=PA, c2=EC, c3='#b99f78'):
    """Vu de dos, manche vers le bas ; le bord de la toile est à y = 0, le sommet à -104."""
    B = [(-150, 6), (-92, 0), (-32, -4), (32, -4), (92, 0), (150, 6)]
    s = 'M-150 6C-140 -58 -78 -104 0 -106C78 -104 140 -58 150 6'
    for (a, b), (u, v) in zip(B[::-1], B[::-1][1:]): s += f'Q{(a+u)/2} {(b+v)/2-17} {u} {v}'
    t_ = p(s+'Z', c)+clip(s+'Z', p('M20 -110C100 -100 150 -50 160 20H60C70 -40 50 -90 20 -110Z', c2))
    return tr('M0 -100V-122', NN, 6)+t_+''.join(tr(f'M0 -106C{u*.55:.0f} -92 {u*.92:.0f} -50 {u} {v}', c3, 3) for u, v in B[1:-1])


# ------------------------------------------------------------ mouettes de la couverture
def mouette(k, c=NO, dessous=None):
    """En vol, vue de trois quarts. k : ailes de 0 (hautes) à 1 (basses). Envergure 300."""
    a, b = mix(-104, 58, k), mix(-88, 46, k); m = mix(-46, -4, k)
    s = p(f'M-150 {a:.0f}C-120 {a-16:.0f} -84 {m-24:.0f} -56 {m-14:.0f}C-36 {m*.6-6:.0f} -20 -8 -4 -10L8 14C-20 18 -40 {m*.4+16:.0f} -58 {m+16:.0f}C-90 {m+4:.0f} -120 {a+12:.0f} -150 {a:.0f}Z', dessous or c)
    s += p('M-44 22L-28 6C-10 -12 24 -16 44 -8C52 -12 62 -8 66 -2L80 4L64 8C46 22 -8 26 -28 20L-46 32Z', c)
    return s+p(f'M4 -10C18 {m*.6-14:.0f} 40 {m-22:.0f} 62 {m-16:.0f}C92 {m-22:.0f} 126 {b-14:.0f} 158 {b:.0f}C124 {b+14:.0f} 96 {m+6:.0f} 66 {m+14:.0f}C48 {m*.4+18:.0f} 30 16 14 16Z', c)
def bat(t, j=0, v=1): return .5-.5*C(t*(11+1.7*(j % 3))*v+j*1.9)
def posee(c=NO, q=0):
    """Posée, tournée à droite, 60 de haut, pattes en (0, 0). q : hochement."""
    return tr('M-4 -18V0M6 -18V0', c, 3)+p(f'M-52 -20L-30 -34C-14 -48 4 -48 14 -44C16 -58 24 {-66+q:.0f} 34 {-64+q:.0f}C40 {-62+q:.0f} 42 {-58+q:.0f} 42 {-55+q:.0f}L56 {-51+q:.0f}L42 {-48+q:.0f}C38 -30 24 -16 0 -16C-16 -14 -30 -16 -52 -20Z', c)
def plume(k=1, c=PA): return g(f'scale({k})', p('M-70 26C-40 -10 10 -34 66 -30C44 0 -10 30 -52 30L-84 44Z', c)+tr('M-86 46C-40 24 10 0 58 -26', ET, 4)+tr('M-10 -20L-2 8M18 -28L22 -4', ET, 3))


# ------------------------------------------------------------ villes, eau, pluie
def toits(seed, x0, x1, y, c, fen=None, h=(120, 210), dens=.3, clair=None):
    """Rang d'immeubles parisiens ; fen : couleur des fenêtres allumées."""
    r = random.Random(seed); s = ''; x = x0
    while x < x1:
        l = r.uniform(70, 130); H_ = r.uniform(*h); m = r.uniform(26, 44)
        s += p(f'M{x:.0f} {y+4}V{y-H_:.0f}L{x+9:.0f} {y-H_-m:.0f}H{x+l-9:.0f}L{x+l+1:.0f} {y-H_:.0f}V{y+4}Z', c)
        for _ in range(r.randint(1, 3)): u = x+r.uniform(14, l-24); s += rect(u, y-H_-m-r.uniform(14, 28), 11, 40, c)
        if clair: s += tr(f'M{x+3:.0f} {y-H_:.0f}H{x+l-3:.0f}', clair, 3)
        n = int(l//25); w = l/n
        for i in range(n):
            for j in range(int(H_//38)):
                if fen and r.random() < dens: s += rect(x+i*w+w*.3, y-H_+12+j*38, w*.4, 20, fen if isinstance(fen, str) else r.choice(fen))
                elif clair: s += rect(x+i*w+w*.3, y-H_+12+j*38, w*.4, 20, clair, op=.55)
        x += l
    return s


def dome(x, y, k, c, c2):
    """La coupole de l'Institut : tambour, côtes, lanternon."""
    return mets(x, y, k, rect(-92, -70, 184, 74, c)+rect(-100, -78, 200, 10, c2)+''.join(rect(-80+i*34, -60, 14, 44, c2) for i in range(5))+p('M-84 -78C-84 -150 -44 -190 0 -194C44 -190 84 -150 84 -78Z', c)+tr('M-52 -80C-50 -140 -24 -180 0 -192M52 -80C50 -140 24 -180 0 -192M0 -80V-192', c2, 4)+rect(-15, -222, 30, 32, c)+p('M-19 -220Q0 -250 19 -220Z', c)+tr('M0 -236V-268', c, 5))
def ville(y, loin, pres, trait, fen):
    """La même ville dans tout l'épisode : un rang lointain, la coupole, un rang proche aux fenêtres allumées. y : le pied des maisons."""
    return toits(51, -260, 1340, y, loin, None, (30, 96))+dome(300, y, .72, loin, trait)+toits(52, -260, 1340, y+2, pres, fen, (18, 60), .13)
VLOIN, VPRES, VTRAIT = '#a8410f', '#5e2410', '#7c2f0d'                   # la ville contre le soleil
def eau(y0, y1, t, coul, seed=1, n=90, x0=-60, x1=1140, amp=9, w=(3, 8), l=(30, 150)):
    """Traits d'eau couchés, plus grands vers le bas ; ils dérivent sans jamais sauter."""
    r = random.Random(seed); s = ''
    for i in range(n):
        f = ((i+r.random())/n)**1.35; y = mix(y0, y1, f); L = mix(l[0], l[1], f)*r.uniform(.5, 1.2); x = r.uniform(x0, x1)+amp*(1+f)*S(t*r.uniform(.7, 1.4)+r.uniform(0, 6)); h = 3+5*f; c = coul[i % len(coul)]; q = S(t*1.3+i)
        s += tr(f'M{x-L/2:.1f} {y:.1f}q{L/4:.1f} {-h*q:.1f} {L/2:.1f} 0t{L/2:.1f} 0', c, mix(w[0], w[1], f))
    return s


def reflet(x, y0, y1, l, t, c, seed=1, pas=17, force=1, op=1):
    """Lumière verticale brisée sur l'eau."""
    s = ''; y = y0; i = 0; r = random.Random(seed)
    while y < y1:
        f = (y-y0)/(y1-y0); L = l*(1+.7*f)*r.uniform(.55, 1.1); d = (4+13*f)*S(t*2.1+i*1.7)*force; e = mix(5, 11, f)
        s += p(f'M{x-L/2+d:.1f} {y:.1f}Q{x+d:.1f} {y-e:.1f} {x+L/2+d:.1f} {y:.1f}Q{x+d:.1f} {y+e:.1f} {x-L/2+d:.1f} {y:.1f}Z', c, op=op); y += pas*(1+.5*f); i += 1
    return s


def pluie(t, c=EC, n=70, op=.6, x0=-60, x1=1200, y0=-60, y1=1400, seed=4, l=54, w=3):
    r = random.Random(seed); s = ''; H_ = y1-y0
    for i in range(n):
        v = r.uniform(1150, 1700); x = r.uniform(x0, x1); y = y0+(r.uniform(0, H_)+v*t) % H_; k = r.uniform(.6, 1.2)
        s += f'M{x-(y-y0)*.10:.1f} {y:.1f}l{-l*k*.10:.1f} {l*k:.1f}'
    return tr(s, c, w, op)


# ------------------------------------------------------------ le pont de la nuit : trottoir, parapet de pierre, fleuve, réverbères. Coordonnées du monde, sol à y = 960
SOL, LX = 1000, (700, 1900, 3100)
def reverbere(x, allume=1, y=SOL):
    s = p(f'M{x-34} {y+6}L{x-26} {y-40}H{x+26}L{x+34} {y+6}Z', NN)+rect(x-20, y-86, 40, 50, NN)+p(f'M{x-12} {y-80}L{x-7} {y-560}H{x+7}L{x+12} {y-80}Z', NN)+rect(x-17, y-330, 34, 12, NN)+rect(x-15, y-568, 30, 12, NN)+tr(f'M{x-52} {y-548}H{x+52}', NN, 7)
    v = f'M{x-26} {y-572}L{x-42} {y-668}H{x+42}L{x+26} {y-572}Z'; s += p(v, PA if allume > .5 else ED)
    if allume > .5: s += p(f'M{x-13} {y-572}L{x-17} {y-640}Q{x} {y-664} {x+17} {y-640}L{x+13} {y-572}Z', RC)
    return s+tr(v+f'M{x} {y-572}V{y-668}', NN, 6)+p(f'M{x-52} {y-664}L{x-20} {y-704}H{x+20}L{x+52} {y-664}Z', NN)+el(x, y-714, 9, 12, NN)


OMB = [(0, 40), (92, 42), (98, 92), (180, 92), (192, 104), (236, 113), (290, 103), (336, 88), (358, 52), (376, 31), (405, 31), (410, 60), (415, 74), (422, 68), (427, 43), (446, 43), (468, 37), (474, 12)]
TOQUE = [(0, 40), (92, 42), (98, 92), (180, 92), (192, 104), (236, 113), (290, 103), (336, 88), (358, 52), (376, 31), (400, 33), (404, 56), (412, 58), (428, 58), (446, 62), (470, 66), (490, 68), (492, 30)]
def ombre(f, n=OMB, m=None, k=0):
    """Contour de l'ombre de Clamence, chaque point (écart, hauteur) passant par f. m, k : mélange vers une autre silhouette."""
    P = [(mix(a[1], b[1], k), mix(a[0], b[0], k)) for a, b in zip(n, m or n)]; Q = [(-a, h) for a, h in P]+[(a, h) for a, h in P[::-1]]
    R = []
    for a, b in zip(Q, Q[1:]+Q[:1]): R += [(a[0]+(b[0]-a[0])*i/4, a[1]+(b[1]-a[1])*i/4) for i in range(4)]
    return poly([f(*q) for q in R])
def nuages(t, c):
    """Les deux nuages du pont des Arts, au soir (1) comme à l'aube (31, 32)."""
    s = ''
    for x, y, w, h in ((120, 150, 420, 22), (900, 262, 360, 18)): X = x+9*S(t*.3+y); s += p(f'M{X-w:.1f} {y}C{X-w*.4:.1f} {y-h*1.6:.0f} {X+w*.1:.1f} {y-h*.3:.0f} {X+w*.4:.1f} {y-h:.0f}C{X+w*.7:.1f} {y-h*1.4:.0f} {X+w*.9:.1f} {y-h*.2:.0f} {X+w:.1f} {y}C{X+w*.4:.1f} {y+h*.7:.0f} {X-w*.5:.1f} {y+h*.5:.0f} {X-w:.1f} {y}Z', c)
    return s
