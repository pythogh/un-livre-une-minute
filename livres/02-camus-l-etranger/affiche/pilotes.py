"""Livre 2 · plans pilotes en affiche : 2 (l'ombre recule), 17 (face à face), 20 → 21 (le soleil percé).
PYTHONPATH=outils python3 livres/02-camus-l-etranger/affiche/pilotes.py [instants…]   sans argument : rendu complet"""
import math, random, sys
import numpy as np
from affiche import *
from affiche import _f
from corps import chemin, os_, pli
from shapely.geometry import Polygon
from shapely.ops import unary_union
from scene import membre, soulier
import marche

JA, BL, PAP, INK = '#ffb612', '#1f6fc4', '#f7ecd2', '#241e21'
JF, JO, BF, BN, SAB = '#c47e00', '#e59a00', '#154a86', '#0c1f3a', '#e6d3a6'
S, C = math.sin, math.cos
OUT = 'out/camus-pilotes'
L_ = lambda pts, c, n=8: p(poly(lissage(pts, n)), c)


# ------------------------------------------------------------ Meursault : 700 de haut, origine au sol entre les pieds, tourné vers la gauche
TETE = [(2, -58), (-25, -52), (-41, -32), (-43, -9), (-50, 7), (-43, 13), (-42, 25), (-39, 38), (-26, 48), (-8, 47), (-3, 62, 1), (-3, 104, 1), (36, 104, 1), (35, 44), (48, 18), (50, -14), (35, -46)]
CHEVEUX = [(2, -61), (-27, -55), (-43, -33, 1), (-20, -33), (6, -30), (15, -14), (16, 6, 1), (27, 12), (34, 40, 1), (49, 18), (52, -14), (37, -48)]
MAIN_ = [(-13, -8, 1), (-17, 14), (-15, 38), (-6, 52), (6, 50), (13, 32), (15, 8), (12, -8, 1)]      # pend vers le bas, pouce devant
POUCE = [(-10, 2, 1), (-24, 14), (-27, 32), (-20, 34), (-8, 20, 1)]


def lisse(F, r=9):
    """Union de pièces fondues en une seule silhouette : les jonctions s'arrondissent."""
    return chemin(unary_union(F).buffer(r).buffer(-2*r).buffer(r))


def os2(a, ra, b, rb): return os_(a, ra, b, rb)
def pied(a, lv, sens):
    w = math.radians(26*sens*lv); c, s_ = C(w), S(w); P = lissage([(-20, 0, 1), (-24, -20), (-20, -52, 1), (26, -52, 1), (34, -26), (66, -17), (74, -6), (72, 0, 1)], 6)
    return Polygon([(a[0]-2*sens+sens*x*c-y*s_, a[1]+34+sens*x*s_+y*c) for x, y in P]).buffer(0)


def main_(m, a, c, k=1, sens=1):
    """a : direction de l'avant-bras en degrés, 0 = vers le bas."""
    return g(f'translate({m[0]:.1f} {m[1]:.1f}) rotate({a:.1f}) scale({k*sens} {k})', L_(MAIN_, c)+L_(POUCE, c))


def bras(e, m, manche=BL, peau=INK, s=-1, ourlet=BF, main=True, sens=1):
    k = pli(e, m, 124, 116, s); q = p(lisse([os2(k, 19, m, 12), os2(e, 24, k, 20)], 4), peau)
    if main: q += main_(m, -math.degrees(math.atan2(m[0]-k[0], m[1]-k[1])), peau, .92, sens)
    v = .80; h = (mix(e[0], k[0], v), mix(e[1], k[1], v)); d = math.hypot(k[0]-e[0], k[1]-e[1]); nx, ny = -(k[1]-e[1])/d, (k[0]-e[0])/d
    q += p(poly([(e[0]+30*nx, e[1]+30*ny), (h[0]+30*nx, h[1]+30*ny), (h[0]-30*nx, h[1]-30*ny), (e[0]-30*nx, e[1]-30*ny)]), manche)+el(e[0], e[1], 30, 30, manche)
    if ourlet: q += tr(f'M{h[0]+27*nx:.1f} {h[1]+27*ny:.1f}L{h[0]-27*nx:.1f} {h[1]-27*ny:.1f}', ourlet, 6)
    return q


def homme(pas=None, t=0, mav=None, mar=None, tete=0, vide=None, pli_av=-1, ample=74, penche=0, main_av=True, allure=None):
    """pas : phase de marche en radians, None = debout. mav, mar : mains avant et arrière. vide : couleur unie de la silhouette sans nom."""
    n, b, f = (vide,)*3 if vide else (INK, BL, BF); pl = '#4a4448'
    if allure: H_, JJ, mar, mav, penche, tete = allure; r = H_-346; J = []
    elif pas is None: J = [((16, -346), (27, -34), 0), ((-14, -346), (-27, -34), 0)]; r = 0; sw = 0
    else:
        r = 8*abs(S(pas)); J = []; sw = C(pas)
        for ph in (pas+math.pi, pas): lv = max(0, S(ph)); J.append(((4, -338-r), (-ample*C(ph), -34-42*lv), lv))
    v = r if allure else 0; F = [Polygon([(x, y-v) for x, y in ((-47, -372), (47, -372), (54, -318), (40, -270), (-36, -270), (-50, -318))])]; plis = ''
    if allure:
        for G_, A_, d_ in JJ:
            h = (0, -H_); k = (G_[0], G_[1]-H_); a = (A_[0], A_[1]-H_); cs, s_ = C(d_), S(d_)
            sem = lissage([(-20, 34, 1), (-24, 14), (-20, -18, 1), (26, -18, 1), (34, 8), (66, 17), (74, 28), (72, 34, 1)], 6)
            F += [os2(h, 42, k, 34), os2(k, 34, a, 26), Polygon([(a[0]-x*cs-y*s_, a[1]-x*s_+y*cs) for x, y in sem]).buffer(0)]
            plis += tr(f'M{mix(h[0], k[0], .45)-12:.1f} {mix(h[1], k[1], .45):.1f}L{k[0]-12:.1f} {k[1]:.1f}L{a[0]-9:.1f} {a[1]-10:.1f}', pl, 5)
    for h, a, lv in J:
        k = pli(h, a, 156.5, 156.5, 1); F += [os2(h, 41, k, 34), os2(k, 34, (a[0], a[1]+6), 28), pied(a, lv, -1)]
        plis += tr(f'M{mix(h[0], k[0], .45)-12:.1f} {mix(h[1], k[1], .45):.1f}L{k[0]-12:.1f} {k[1]:.1f}L{a[0]-9:.1f} {a[1]-14:.1f}', pl, 5)
    so = 2.4*S(2.4*t); E = (4, -552)
    mav = mav or (-6+88*sw*(ample/74), -346-16*abs(sw)); mar = mar or (6-88*sw*(ample/74), -346-16*abs(sw))
    dos = bras(E, mar, f, n, ourlet=None)
    jb = p(lisse(F), n)+('' if vide else plis)
    o = g(f'rotate({tete:.2f} 10 -596)', g('translate(0 -664)', L_(TETE, n)+('' if vide else L_(CHEVEUX, '#1b2f52'))))
    o += L_([(-20, -606, 1), (-46, -566), (-60, -506), (-54, -424), (-49, -350, 1), (50, -350, 1), (57, -430), (62, -520), (52, -578), (40, -604, 1)], b)
    if not vide:
        o += L_([(40, -604, 1), (52, -578), (62, -520), (57, -430), (50, -350, 1), (16, -350, 1), (32, -440), (28, -530)], f)+p('M-51 -362H52V-345H-51Z', INK)+p('M-50 -360H-34V-347H-50Z', JA)
        o += tr('M-36 -560Q-46 -470 -38 -372', f, 5)
        o += p('M-22 -612L40 -610L44 -590L-2 -580L-26 -560L-40 -584Z', PAP)+tr('M-2 -580L-14 -606', SAB, 4)
    return g(f'translate(0 {-r-so:.1f}) rotate({penche:.2f} 0 -340)', dos)+jb+g(f'translate(0 {-r-so:.1f}) rotate({penche:.2f} 0 -340)', o+bras(E, mav, b, n, pli_av, None if vide else BF, main_av))


def ombre(corps_, sx, longueur, c, op=1):
    """Ombre au sol, vers nous : le corps rabattu autour des pieds. sx : décalage latéral par unité de hauteur."""
    return g(f'matrix(1 0 {-sx:.3f} {-longueur:.3f} 0 0)', corps_, op)


@lru_cache(None)
def grains(x0, x1, y0, y1, n, seed, c):
    r = random.Random(seed); q = ''
    for _ in range(n):
        y = y0+(y1-y0)*r.random()**.8; k = .4+.9*(y-y0)/(y1-y0); x = r.uniform(x0, x1); q += tr(f'M{x:.0f} {y:.0f}q{22*k:.0f} {r.uniform(-7, 5)*k:.0f} {r.uniform(38, 74)*k:.0f} 0', c, 3+4*k)
    return q


# ------------------------------------------------------------ 2 : l'ombre recule
FX_, FY = 500, 930                                           # ses pieds, centre du cadran
KM = .74
MAIN = (-118, -470)


PINCE = L_([(-80, -460, 1), (-112, -486), (-140, -494), (-148, -484), (-128, -474), (-136, -462), (-122, -450), (-80, -432, 1)], INK)


def telegramme():
    """Le papier dans sa main ; au début du plan il remplit le cadre (fin du plan 1). 108 × 136 unités, centré."""
    q = p('M-54 -68H54V68H-54Z', '#fffaf0')+p('M-54 -68H54V-54H-54Z', BL)
    for y, s_ in ((-30, 'MÈRE DÉCÉDÉE.'), (-12, 'ENTERREMENT DEMAIN.')): q += f'<text x="-44" y="{y}" font-family="Courier New, Liberation Mono, DejaVu Sans Mono" font-weight="bold" font-size="7.6" fill="{INK}">{s_}</text>'
    return q+tr('M-44 16H20M-44 30H34', SAB, 2)+tr('M0 -54V68', SAB, .8)


@lru_cache(None)
def alger():
    q = ''
    for x, y, w, f, o in ((610, 424, 150, SAB, 'g'), (700, 352, 170, PAP, 'd'), (856, 300, 130, '#fffaf0', 'g'), (960, 396, 220, SAB, 'd'), (1090, 330, 200, PAP, 'g'), (-120, 440, 190, PAP, 'd'), (40, 476, 120, SAB, 'g'), (-160, 360, 120, '#fffaf0', 'g')):
        q += p(f'M{x} {y}H{x+w}V540H{x}Z', f)+p(f'M{x+w-26} {y}H{x+w}V540H{x+w-26}Z', '#d3bd88')+p(f'M{x-6} {y-10}H{x+w+6}V{y+4}H{x-6}Z', '#fffaf0')
        xf = x+(24 if o == 'g' else 58); q += p(f'M{xf} {y+36}H{xf+24}V{y+78}H{xf}Z', BF)
    return q


def plan2(t):
    j = douce(2.52, 4.02, t)-.06*rampe(4.0, 4.4, t)              # la journée repart en arrière
    a = mix(-50, 50, j)+1.5*(t-2.08)*(1-j); th = math.radians(a)    # angle du soleil, 0 = midi
    sx, sy = 540-505*S(th)*1.02, 640-470*C(th)
    ciel = teinte(BL, BF, abs(j-.5)*1.1)
    s = fond(ciel)+el(sx, sy, 128, 128, JA)+alger()
    s += p('M-200 520H1300V940H-200Z', PAP)+p('M-200 506H1300V536H-200Z', '#fffaf0')+p('M-200 536H1300V548H-200Z', SAB)
    s += p('M792 600H966V932H792Z', '#fffaf0')+p('M808 616H950V932H808Z', BL)+tr('M879 616V932', BF, 6)+''.join(tr(f'M{x} {y}H{x+46}', BF, 5) for x in (820, 892) for y in range(640, 800, 20))+el(866, 802, 7, 7, JA)
    s += p('M-200 876H1300V932H-200Z', SAB)+tr('M60 640l60 20l-14 40M250 700l44 -20M640 600l30 24', SAB, 5)+p('M792 600H966V932H792Z', '#fffaf0')+p('M808 616H950V932H808Z', BL)+tr('M879 616V932', BF, 6)+''.join(tr(f'M{x} {y}H{x+46}', BF, 5) for x in (820, 892) for y in range(640, 800, 20))+el(866, 802, 7, 7, JA)
    s += p('M-200 930H1300V1700H-200Z', JA)+p('M-200 930H1300V940H-200Z', JO)
    for i, b in enumerate(range(-75, 76, 15)):                      # les heures, gravées dans le sol
        u, v = S(math.radians(b)), C(math.radians(b)); q0, q1 = (.80, .97) if i % 5 == 0 else (.87, .97)
        s += tr(f'M{FX_+620*u*q0:.0f} {FY+20+372*v*q0:.0f}L{FX_+620*u*q1:.0f} {FY+20+372*v*q1:.0f}', JF, 15 if i % 5 == 0 else 8)
    s += tr(f'M{FX_-640} {FY+20}A640 384 0 0 0 {FX_+640} {FY+20}', JF, 7)
    kw = dict(t=t, mav=MAIN, mar=(16, -346), tete=-10+2*S(1.7*t), main_av=False)
    tele = g(f'translate({MAIN[0]-30} {MAIN[1]-34}) rotate(-9) scale(1.0)', telegramme())
    dx = math.tan(th*.88)*.62; lo = .62+.08*abs(S(th))
    s += g(f'translate({FX_} {FY}) scale({KM})', ombre(homme(vide=INK, **kw)+g(f'translate({MAIN[0]-30} {MAIN[1]-34}) rotate(-9)', p('M-54 -68H54V68H-54Z', INK)), dx, lo, INK)+homme(**kw)+tele+PINCE)
    k = 1-douce(2.0, 2.86, t); z = zoom(1+.035*_f(2.08, 4.4, t), 17.5, k); px, py = FX_+KM*(MAIN[0]-30), FY+KM*(MAIN[1]-34)
    w = (z-1)/(16.5) if z > 1 else 0; w = 1-(1/z-1/17.5)/(1-1/17.5) if z > 1.04 else w
    gx, gy = mix(540, px, w), mix(690, py, w)
    return g(f'translate(540 {mix(690, 640, w):.1f}) rotate({9*k:.2f}) scale({z:.4f}) translate({-gx:.2f} {-gy:.2f})', s)


# ------------------------------------------------------------ la plage, commune aux plans 16 à 21
def vagues(t, y0, y1, c=PAP):
    """Des rangs de vagues, plus larges et plus rapides vers nous."""
    q = ''
    for n_ in range(4):
        f = (n_+.5)/4; y = mix(y0+6, y1-10, f**1.2); pas_ = 210+90*f; l = 46+60*f
        for i in range(-3, 12): x = i*pas_+(97*n_)%pas_+((24+34*f)*t) % pas_; d = 4*S(2.2*t+1.7*i+n_); q += tr(f'M{x-300:.0f} {y+d:.0f}q{l/2:.0f} {-8-4*f:.0f} {l:.0f} 0', c, 4+3*f)
    return q


ROCHER = [(585, 1024, 1), (610, 900), (640, 790, 1), (690, 600), (742, 450, 1), (812, 330), (905, 292, 1), (985, 330), (1080, 250, 1), (1300, 180, 1), (1300, 1040, 1)]


def rocher():
    q = L_(ROCHER, INK)+p('M905 292L880 420L960 520L1010 400L985 330Z', BN)+p('M742 450L700 640L640 790L668 800L742 660L770 520Z', BN)
    return q+tr('M690 1000L712 930M1010 700L1060 640L1050 560', BN, 8)


def plan17(t):
    k1 = sort(38.40, 40.20, t); x1 = mix(-190, 322, k1); x2 = mix(1230, 796, sort(39.30, 40.62, t))
    k = 1.0; ph = lambda d: d/(4*74*k)*2*math.pi
    s = fond(BL)
    R = mix(286, 330, _f(38.5, 41.6, t)); s += el(322, 600, R, R, JA)
    s += p('M-200 884H1300V1000H-200Z', BF)+vagues(t, 884, 984)+rocher()
    s += p('M-200 976Q300 962 640 984T1300 986V1700H-200Z', JA)+tr('M-200 976Q300 962 640 984T1300 986', '#fffaf0', 10)+grains(-60, 1140, 1010, 1420, 46, 8, JO)
    a = homme(pas=ph(x1-322), t=t); b_ = homme(pas=ph(796-x2), t=t+1, vide=PAP)
    oa = homme(pas=ph(x1-322), t=t, vide=JF); ob = homme(pas=ph(796-x2), t=t+1, vide=JF)
    # il est à contre-jour : l'ombre vient vers nous
    s += g(f'translate({x1:.1f} 1112) scale({-k} {k})', ombre(oa, -.05, .40, JF))+g(f'translate({x2:.1f} 1112) scale({k})', ombre(ob, -.42, .40, JF))
    s += g(f'translate({x2:.1f} 1112) scale({k})', b_)+g(f'translate({x1:.1f} 1112) scale({-k} {k})', a)
    z = mix(1, 1.075, rampe(38.4, 42.2, t)); return g(f'translate(540 700) scale({z:.4f}) translate(-540 -700)', s)


# ------------------------------------------------------------ 20 et 21 : le soleil percé
TIRS = [44.12, 45.05, 45.50, 45.95, 46.40]
TROUS = [(-.10, -.06, .118), (.30, -.34, .092), (-.52, .0, .098), (.36, .30, .104), (-.36, -.46, .088)]   # en rayons du soleil


def trou(i, t):
    u = t-TIRS[i]
    if u < 0: return ''
    x, y, r = (1000*v for v in TROUS[i]); rd = random.Random(20+i); f = sort(0, .13, u+.05); q = ''
    n = 15; A = [2*math.pi*j/n+rd.uniform(-.1, .1) for j in range(n)]; R = [r*rd.uniform(.88, 1.10) for _ in A]
    bord = [(x+a_*C(a)*f, y+a_*S(a)*f, 1) for a, a_ in zip(A, R)]
    for j in range(3 if i else 4):                              # éclats arrachés au bord
        a = 1.3*i+2*math.pi*j/(3 if i else 4)+rd.uniform(-.4, .4); l = r*rd.uniform(1.25, 1.55)*f; bord.append((x+l*C(a), y+l*S(a), 1))
    bord.sort(key=lambda v: math.atan2(v[1]-y, v[0]-x))
    q += p(poly([(x+1.20*(a-x)-8, y+1.20*(b-y)-10) for a, b, _ in bord]), JF)+p(poly([v[:2] for v in bord]), INK)
    for j in range(7):                                         # éclats de soleil
        a = rd.uniform(0, 6.28); v = rd.uniform(700, 1500); e = rd.uniform(22, 52); X, Y = x+C(a)*(r+v*u), y+S(a)*(r+v*u)+2300*u*u; w = a+9*u
        if u < .75: q += p(poly([(X+e*C(w), Y+e*S(w)), (X+e*.7*C(w+2.2), Y+e*.7*S(w+2.2)), (X+e*.8*C(w+4), Y+e*.8*S(w+4))]), PAP if j % 3 == 0 else JF)
    return q


def gisant(c):
    """La silhouette vide, sur le dos, tête à droite. Même longueur que debout. Origine : le sol sous le bassin."""
    F = [os_((-10, -44), 42, (-136, -166), 34), os_((-136, -166), 34, (-190, -24), 27), Polygon([(-170, 0), (-258, 0), (-264, -14), (-214, -38), (-176, -40)])]
    F += [os_((-10, -42), 42, (-165, -36), 35), os_((-165, -36), 35, (-312, -30), 26), Polygon([(-296, -2), (-338, -2), (-346, -22), (-338, -84), (-322, -98), (-310, -88), (-304, -44)])]
    F += [Polygon(lissage([(-46, -80), (40, -88), (150, -104), (222, -92), (256, -60), (250, -8, 1), (60, -2, 1), (-40, -4, 1), (-62, -42)])).buffer(0)]
    F += [os_((214, -62), 27, (150, -8), 21), os_((150, -8), 20, (52, 14), 13), Polygon(lissage([(60, 2), (30, 2), (4, 12), (8, 24), (36, 28), (62, 26)])).buffer(0)]
    return p(lisse(F, 6), c)+g('translate(318 -52) rotate(82)', L_(TETE, c))


def revolver(): return p('M-6 -14H-92V4H-40L-30 10L-18 40H8L-2 0Z', INK)


NUIT = '#123a70'                                            # le jour détruit : assez clair pour y lire Meursault
SOL21 = 2.86                                                # hauteur de la plage, en rayons du soleil
def plan2021(t):
    c = douce(46.44, 47.44, t); z = zoom(640, 312, c)*(1+.09*_f(43.9, 46.4, t))*(1-.03*rampe(47.2, 48.2, t))
    X, Y = mix(540, 480, c), mix(640, 440, c); n = sum(rampe(u, u+.12, t) for u in TIRS)/5
    dx = sum(amorti(t-u, 30*(1 if i == 0 else .7), 9, 46) for i, u in enumerate(TIRS))*(1-c); dy = sum(amorti(t-u, -22, 9, 38) for u in TIRS)*(1-c)
    s = fond(teinte(BL, NUIT, n))
    choc = sum(amorti(t-u, .035, 10, 40) for u in TIRS)
    sol = el(0, 0, 1000, 1000, JA)+''.join(trou(i, t) for i in range(5))
    s += g(f'translate({X+dx:.1f} {Y+dy:.1f}) rotate({1.4*(t-44):.2f}) scale({z*(1+choc)/1000:.4f})', sol)
    k = z/312; yh = Y+SOL21*.60*z                                  # la mer et le sable montent avec le recul de la caméra
    if yh < 1500:
        q = p('M-2600 0H2600V120H-2600Z', '#1b5aa6')+vagues(t, 0, 110, '#6f9fd8')+vagues(t, 0, 110, '#6f9fd8').replace('<path', '<path transform="translate(-900 0)"')
        q += p('M-2600 104Q-200 88 300 110T2600 104V2600H-2600Z', JF)+tr('M-2600 104Q-200 88 300 110T2600 104', PAP, 7)+grains(-560, 560, 140, 520, 34, 5, '#9c6400')
        q += g('translate(-148 -499) scale(.62)', rocher())
        corps_ = gisant(PAP); q += g('translate(196 236) scale(.90)', g('translate(-10 16)', gisant('#5c3b00'))+corps_)
        b = 40*S(1.2*t); fu = ''
        for i in range(9): u = i/9; fu += el(-232+190+22*S(3.2*t-6*u)*u-0, -196-190*u, 5+13*u, 7+13*u, '#7f8aa0', op=.55*(1-u))
        kw = dict(t=t, mav=(-150, -436), mar=(16, -334), tete=-7, penche=0, pli_av=-1)
        q += g('translate(-232 226) scale(-.92 .92)', ombre(homme(vide='#5c3b00', **kw), -.1, .34, 0)+homme(**kw)+g('translate(-158 -440) rotate(-14) scale(.75)', revolver()))
        s += g(f'translate({X:.1f} {yh:.1f}) scale({k:.4f})', q)
    return s


def dessin(t):
    if t < 10: return plan2(t)
    return plan17(t) if t < 43 else plan2021(t)


PASSAGES = [(2.08, 4.28), (38.56, 41.56), (43.98, 47.94)]
if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    if A: rendre(dessin, OUT, 0, 0, instants=A)
    else:
        for a, b in PASSAGES: rendre(dessin, OUT, a, b)
