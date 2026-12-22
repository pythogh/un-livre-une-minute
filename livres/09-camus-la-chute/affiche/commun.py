"""Livre 9 · palette, personnages et décors uniques de l'épisode. Chaque élément récurrent n'a qu'un dessin, ici.
Lumière rouille : le regard que Clamence attire. Étain : l'eau, ce qu'il tait."""
import math, random
from affiche import *
from affiche import _f
from scene import membre, jambes
S, C, PI = math.sin, math.cos, math.pi
RO, RF, RN, RC = '#cd5218', '#8c3510', '#43190b', '#e98a57'
ET, EF, EN, EC, ED = '#938e8c', '#5b504c', '#332d2b', '#c9c5c3', '#46403d'
PA, NO, NN = '#f4f2ee', '#1f1b1a', '#151211'


# ------------------------------------------------------------ encres
def _pts(i, c, pas, r, a=22): return f'<pattern id="{i}" width="{pas}" height="{pas}" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><circle cx="{pas/2}" cy="{pas/2}" r="{r}" fill="{c}"/></pattern>'
def _hac(i, c, pas, e, a): return f'<pattern id="{i}" width="{pas}" height="{pas}" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><rect width="{e}" height="{pas}" fill="{c}"/></pattern>'
def _deg(i, a, b, oa=1, ob=1, h=0): return f'<linearGradient id="{i}" x1="0" y1="0" x2="{h}" y2="{1-h}"><stop offset="0" stop-color="{a}" stop-opacity="{oa}"/><stop offset="1" stop-color="{b}" stop-opacity="{ob}"/></linearGradient>'
MOTIFS = '<defs>'+_hac('hn', NO, 11, 4, -38)+_hac('he', EF, 12, 4, -38)+_hac('hr', RF, 12, 5, -38)+_hac('hc', EC, 12, 4, 52)+_hac('hv', NN, 10, 4, 90)+''.join(
    _pts(f'n{k}', NO, 13, r) for k, r in enumerate((1.6, 2.7, 3.9)))+''.join(_pts(f'r{k}', RF, 13, r) for k, r in enumerate((1.6, 2.7, 3.9)))+''.join(
    _pts(f'o{k}', RO, 13, r) for k, r in enumerate((1.6, 2.7, 3.9)))+''.join(_pts(f'e{k}', EF, 12, r) for k, r in enumerate((1.4, 2.4, 3.6)))+_pts('p1', PA, 12, 2.2)+'</defs>'


# ------------------------------------------------------------ outils
def dep(x, y, s): return g(f'translate({x:.1f} {y:.1f})', s)
def mets(x, y, k, s, r=0, ky=None): return g(f'translate({x:.1f} {y:.1f}) rotate({r:.2f}) scale({k:.4f} {ky if ky is not None else k:.4f})', s)
def cam(cx, cy, z, s, r=0, ox=540, oy=640): return g(f'translate({ox:.2f} {oy:.2f}) rotate({r:.2f}) scale({z:.4f}) translate({-cx:.2f} {-cy:.2f})', s)
def rect(x, y, w, h, c, **k): return p(f'M{x:.1f} {y:.1f}h{w:.1f}v{h:.1f}h{-w:.1f}Z', c, **k)
def forme(pts, n=8): return poly(lissage(pts, n))
def sym(R): return R+[(-q[0],)+tuple(q[1:]) for q in R[::-1]]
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


def clamence(marche=None, lum=RO, dx=6, c=NO, tete=0, vent=0, chap=True, souffle=0, ruban=RO, detail='#3a3230', face=False):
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
    if face: s += mets(0, -so, 1, p('M-30 -350L0 -262L30 -350L0 -334Z', PA)+p('M-7 -324H7L10 -284L0 -262L-10 -284Z', RO)+p('M-34 -362L-46 -350L-14 -262L0 -226L-6 -300ZM34 -362L46 -350L14 -262L0 -226L6 -300Z', '#3a3230')+(lisere(tt, c, lum, dx, 2) if lum else p(tt, c)))
    else: s += mets(0, -so, 1, lisere(cou, c, lum, dx, 3) if lum else p(cou, c))
    return s+(mets(tete*8, -414-so, 1, chapeau(c, ruban, lum, dx), tete*4) if chap else '')


# ------------------------------------------------------------ marcheurs de profil, tournés vers la droite ; environ 1080 de haut
def chapeau_profil(c=NO, ruban=RO):
    return p(forme([(-74, 0, 1), (-82, -40), (-70, -92), (-34, -108), (10, -92), (44, -104), (66, -70), (70, 0, 1)]), c)+(p('M-80 -32Q0 -16 70 -28V0Q0 12 -78 0Z', ruban) if ruban else '')+p(forme([(-136, 4), (-120, -12), (-40, -4), (60, -6), (128, -2), (146, 12), (90, 20), (-60, 20)]), c)


def profil(pas=None, c=NO, ruban=RO, chap=True, lum=None, bras=None, detail='#3a3230', tete=0, pan=0):
    """Clamence de profil. pas : phase de marche ; None = arrêté. bras : ((coude), (main)) pour un geste."""
    if pas is None: s = ''.join(p(f'M{x-34} -430H{x+40}L{x+26} -20H{x-22}Z', c)+p(forme([(x-30, 0, 1), (x-32, -36), (x-20, -60), (x+34, -60), (x+92, -26), (x+104, 0, 1)]), c) for x in (-34, 8)); reb = 0; o = 0
    else: a, b, reb = jambes(pas, 1, hanche=-430, c=c); s = a+b; o = 26*C(pas)
    man = forme([(-34, -884), (-92, -850), (-128, -760), (-140, -620), (-134, -460), (-158-abs(o)*.9-pan, -262, 1), (-40-o*.3, -246), (104+abs(o)*.9-pan*.4, -262, 1), (92, -440), (100, -600), (104, -730), (76, -840), (40, -884)])
    cou = forme([(-66, -820), (-62, -906), (-20, -930), (40, -916), (72, -880), (60, -820)])
    tt = forme([(-58, -900), (-64, -960), (-50, -1010), (60, -1010), (62, -972), (88, -938, 1), (68, -926), (72, -904), (58, -882), (20, -872)])
    s += g(f'translate(0 {-reb:.1f})', p(tt, c)+(lisere(man, c, lum, 14, 4) if lum else p(man, c))+p(cou, c)+((tr('M-96 -470Q-30 -450 86 -474', detail, 7)+tr('M20 -800L34 -480L28 -268', detail, 7)+(tr('M-46 -800Q-70 -680 -40 -590L30 -520', detail, 7) if not bras else '')) if detail else ''))
    if bras: s += g(f'translate(0 {-reb:.1f})', membre([(-14, -800), *bras], (52, 40, 30), c))
    return s+(g(f'translate(-6 {-1000-reb:.1f}) rotate({tete})', chapeau_profil(c, ruban)) if chap else p(forme([(-62, -990), (-60, -1036), (-10, -1064), (46, -1046), (60, -1000), (40, -980)]), c))


def aveugle(pas=None, c=EF, canne=0):
    """Vieil homme courbé, casquette, lunettes noires, canne blanche tendue vers la droite."""
    if pas is None: s = ''.join(p(f'M{x-32} -400H{x+36}L{x+24} -20H{x-22}Z', c)+p(forme([(x-30, 0, 1), (x-32, -34), (x-20, -56), (x+30, -56), (x+86, -24), (x+98, 0, 1)]), c) for x in (-36, 14)); reb = 0
    else: a, b, reb = jambes(pas, 1, hanche=-400, os=182, amplitude=84, c=c); s = a+b
    s += tr(f'M196 -470L{430+canne:.0f} -8', NO, 26)+tr(f'M196 -470L{430+canne:.0f} -8', PA, 17)+tr(f'M{402+canne*.88:.0f} -64L{418+canne*.95:.0f} -30', RO, 17)
    s += g(f'translate(0 {-reb:.1f})', p(forme([(-20, -806), (-84, -780), (-120, -690), (-124, -540), (-118, -380), (-112, -330, 1), (92, -330, 1), (96, -500), (104, -640), (112, -720), (90, -796), (50, -822)]), c)
           + p(forme([(20, -800), (12, -850), (30, -900), (62, -930), (120, -926), (136, -890), (156, -862, 1), (138, -850), (138, -822), (112, -806), (70, -790)]), c)+p(forme([(8, -900), (14, -944), (60, -968), (118, -950), (134, -916), (178, -902), (168, -890), (90, -900)]), NO)
           + rect(112, -888, 34, 24, NO)+tr('M60 -884L114 -878', NO, 8)+membre([(26, -738), (74, -560), (196, -478)], (44, 34, 26), c)+tr('M-90 -520Q0 -506 84 -522', NO, 6, .5))
    return s


# ------------------------------------------------------------ la jeune femme : mince, en noir, de dos. 400 de haut
def femme(vent=0, c=NO, lum=EC, dx=-5, souffle=0):
    v = vent; s = ''.join(p(f'M{x-8} -92H{x+8}L{x+5} -10H{x-5}Z', ET)+p(forme([(x-8, -14), (x+8, -14), (x+10, 0, 1), (x-10, 0, 1)]), c) for x in (-12, 13))
    man = forme([(-12, -330-souffle), (-38, -318-souffle), (-48, -286), (-49, -232), (-39, -196), (-34, -178), (-42, -130), (-56+v*.6, -78, 1), (0+v*.8, -70), (58+v*1.5, -80, 1), (44, -130), (34, -178), (39, -196), (49, -232), (48, -286), (38, -318-souffle), (12, -330-souffle)])
    s += (lisere(man, c, lum, dx, 3) if lum else p(man, c))+tr('M-31 -212Q0 -206 31 -212', '#4a413e', 5)+tr(f'M0 -204L{v*.6:.0f} -78', '#3a3230', 3)
    s += p('M-9 -350H9V-324Q0 -318 -9 -324Z', EC)
    return s+dep(0, -souffle, p(forme([(-24, -344), (-29, -372), (-18, -396), (4, -402), (24, -392), (29, -368), (24+v*.12, -340), (8, -348), (-8, -347)]), c)+(tr('M-19 -384Q-26 -370 -21 -350', lum, 3) if lum else ''))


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


def cone(x, k=1, y=SOL):
    """Le rond de lumière : trois paliers francs, pas de halo."""
    s = ''
    for i, (l, c, o) in enumerate(((330, RF, .55), (236, RO, .5), (140, RC, .42))): s += p(f'M{x-20} {y-600}L{x-l} {y+30}A{l} {l*.24:.0f} 0 0 0 {x+l} {y+30}L{x+20} {y-600}Z', c, op=o*k)
    return s


def pont_nuit(t, x0, x1, lampes=((700, 1),), pluv=1, ciel=NN, eaux=True, fen=(RO, RC, EC), trem=0):
    """Décor seul, du fond au trottoir ; les réverbères sont posés à part, par avant()."""
    s = rect(x0-20, -1400, x1-x0+40, 3200, '#211c1b')
    for y in (120, 230, 330): s += p(f'M{x0} {y}C{x0+500} {y-44} {x0+900} {y+36} {x1} {y-20}V{y+26}C{x1-500} {y+60} {x0+500} {y+2} {x0} {y+40}Z', '#2a2422')
    s += toits(21, x0-40, x1+40, 560, EN, None, (150, 260))+toits(22, x0-40, x1+40, 580, '#2a2423', fen, (80, 170), .16)
    s += rect(x0-20, 576, x1-x0+40, 300, '#3a3431')+rect(x0-20, 576, x1-x0+40, 10, NN)
    r = random.Random(9)
    for i in range(int((x1-x0)/70)): X = x0+i*70+r.uniform(0, 40); s += reflet(X, 596, 800, r.uniform(16, 40), t, r.choice((RF, EF, EF, RO)), i, 19, .5+trem)
    # parapet : dessus éclairé, assises de pierre
    s += rect(x0-20, 758, x1-x0+40, 250, ED)+rect(x0-20, 742, x1-x0+40, 26, EF)+rect(x0-20, 768, x1-x0+40, 9, NN)
    i0 = int(x0//150)-1
    for i in range(i0, int(x1//150)+2):
        for j, y in enumerate((777, 852, 927)): X = i*150+75*(j % 2); s += tr(f'M{X} {y}v73', NN, 4)
        s += p(f'M{i*150+20} 800h60v26h-60Z', 'url(#hn)', op=.5)
    s += ''.join(tr(f'M{x0-20} {y}H{x1+20}', NN, 4) for y in (852, 927))
    # trottoir mouillé
    s += rect(x0-20, 1000, x1-x0+40, 2700, '#2b2523')+rect(x0-20, 996, x1-x0+40, 9, NN)+tr(f'M{x0-20} 1180H{x1+20}', NN, 10)+tr(f'M{x0-20} 1192H{x1+20}', EF, 5)
    for i in range(i0, int(x1//150)+2): s += tr(f'M{i*150+40} 1006L{i*150-10} 1174', '#1d1918', 4)
    for x, k in lampes:
        if k: s += cone(x, k)+reflet(x, 1210, 1520, 170, t, RO, 3, 24, .7+trem, .8*k)+reflet(x, 1210, 1500, 80, t+1, RC, 5, 31, .7+trem, .8*k)
    return s


OMB = [(0, 40), (92, 42), (98, 92), (180, 92), (192, 104), (236, 113), (290, 103), (336, 88), (358, 52), (376, 31), (405, 31), (410, 60), (415, 74), (422, 68), (427, 43), (446, 43), (468, 37), (474, 12)]
TOQUE = [(0, 40), (92, 42), (98, 92), (180, 92), (192, 104), (236, 113), (290, 103), (336, 88), (358, 52), (376, 31), (400, 33), (404, 56), (412, 58), (428, 58), (446, 62), (470, 66), (490, 68), (492, 30)]
def ombre(f, n=OMB, m=None, k=0):
    """Contour de l'ombre de Clamence, chaque point (écart, hauteur) passant par f. m, k : mélange vers une autre silhouette."""
    P = [(mix(a[1], b[1], k), mix(a[0], b[0], k)) for a, b in zip(n, m or n)]; Q = [(-a, h) for a, h in P]+[(a, h) for a, h in P[::-1]]
    R = []
    for a, b in zip(Q, Q[1:]+Q[:1]): R += [(a[0]+(b[0]-a[0])*i/4, a[1]+(b[1]-a[1])*i/4) for i in range(4)]
    return poly([f(*q) for q in R])
def ombre_sol(x, X, y=SOL+50, c=NN, op=.94):
    """Ombre couchée sur le trottoir, des pieds x jusqu'au chapeau X."""
    e = min(1, .25+abs(X-x)/480); return p(ombre(lambda a, h: (x+(X-x)*h/474+a*.25*e, y+a*.42*e)), c, op=op) if abs(X-x) > 8 else ''
