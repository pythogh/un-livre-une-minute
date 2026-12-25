"""Livre 3 · la demeure blanche : un seul dessin pour 6, 7, 15, 16, 27 et 28, et la chambre derrière sa fenêtre (7).
Trois lumières : le jour, la nuit claire (nuit = 1), la nuit noire où seule sa fenêtre est allumée (soir = 1). L'origine est le seuil de la porte."""
import math, random
from functools import lru_cache
import numpy as np
from affiche import *
from affiche import _f
from pilotes import (V, VF, VN, G, GF, GN, PAP, LIL, INK, S, R, papier, tete, carafe, rideau, flamme, cypres)
C = math.cos
NUIT = '#160c2c'

LK, LY = .085, -262                                        # la lucarne : son échelle et son pied dans la maison ; dessinée en grand, on y entre au 28
TOIT, TOITC, TOITF = (VF, '#33186e'), ('#6236bd', '#43218f'), ('#3a1c7c', '#25104f')      # chaque plan du toit : jour, nuit
MUR, MURO, MURF = (PAP, '#e9def5'), ('#ddd0f3', '#b9a2ea'), ('#b79bf0', '#7f62cc')
BAIES = [(x, y, h, d) for x, d in ((-186, 19.45), (-108, 19.5), (108, 19.6), (186, 19.65)) for y, h in ((-140, 66), (-26, 72))]
FX0, FY0, FX1, FY1 = -22, -212, 22, -140                   # sa fenêtre
BX, TA, KB = 316, 566, 14/62                               # dans la chambre (440 x 720) : l'axe de la bougie, le dessus de la table, l'échelle de la bougie
LX, LY7, LR = BX+5, 252, 84                             # le rond de lumière sur le mur : il devient la lune du 9


def buisson(x, y, w, h, c, clair=None, ombre=None):
    d = f'M{x-w} {y+6}C{x-w} {y-h*.7:.1f} {x-w*.45:.1f} {y-h} {x} {y-h*.86:.1f}C{x+w*.5:.1f} {y-h*1.1:.1f} {x+w} {y-h*.55:.1f} {x+w} {y+6}Z'; s = p(d, c)
    if ombre: s += clip(d, p(f'M{x-w} {y+8}C{x-w*.4:.1f} {y-h*.10:.1f} {x+w*.2:.1f} {y-h*.2:.1f} {x+w*.55:.1f} {y-h*1.1:.1f}H{x+w*1.2:.1f}V{y+8}Z', ombre))
    if clair: s += ''.join(p(f'M{x+w*(a-.2):.1f} {y-h*v:.1f}q{w*.2:.1f} {-h*.2:.1f} {w*.4:.1f} 0q{-w*.2:.1f} {-h*.09:.1f} {-w*.4:.1f} 0Z', clair) for a, v in ((-.55, .42), (-.18, .66), (-.10, .32), (.30, .55)))
    return s
def lucarne(c, vitre, dedans=''):
    """La lucarne en grand : x de 160 à 1010, y de 190 à 1180. dedans : ce qu'on voit derrière la vitre."""
    vi = 'M330 1070V600C330 480 750 480 750 600V1070Z'; ar = 'V560C196 150 884 150 884 560V1180Z'
    s = p('M860 640L1150 1040L1080 1180H880Z', c('#3a1c7c', '#25104f'), op=.7)+p('M884 1180V560L1000 520V1130Z', c(*MURF))+p('M540 200C700 180 960 250 1010 520L884 566C860 330 720 250 540 252Z', c(*TOITF))
    s += p('M196 1180'+ar, c(*MUR))+clip('M196 1180'+ar, R(806, 150, 884, 1180, c(*MURO)))+p('M150 560C150 100 930 100 930 560H868C868 190 212 190 212 560Z', c(*TOITC))
    s += p('M290 1106V600C290 430 790 430 790 600V1106Z', c(*MURO))+clip(vi, p(vi, vitre)+dedans)+R(532, 480, 548, 1070, c(*MUR))+R(330, 752, 750, 768, c(*MUR))
    return s+R(256, 1098, 824, 1140, c(*MUR))+R(256, 1140, 824, 1158, c(*MURF))


# ------------------------------------------------------------ la bougie : elle s'use pendant « il ne dort plus », puis s'éteint ; dessinée en grand, la table à y = 1150
def bougie(t, X=540):
    yb, w = 1130, 62; haut = mix(300, 930, rampe(21.2, 22.7, t))
    s = p(f'M{X-190} {yb-6}H{X+190}L{X+150} {yb+44}H{X-150}Z', INK)+tr(f'M{X+176} {yb+6}C{X+280} {yb-40} {X+280} {yb+70} {X+166} {yb+34}', INK, 18)+tr(f'M{X-184} {yb-4}H{X+184}', LIL, 6)
    s += p(f'M{X-w} {haut+10:.0f}Q{X} {haut-14:.0f} {X+w} {haut+10:.0f}V{yb}H{X-w}Z', PAP)+p(f'M{X+14} {haut:.0f}Q{X+w} {haut:.0f} {X+w} {haut+10:.0f}V{yb}H{X+14}Z', LIL); f = _f(21.3, 22.8, t)
    for dx, l, ww in ((-52, 300, 17), (-20, 190, 14), (46, 380, 18)):
        y1 = min(yb-6, haut+30+l*(.3+f)); s += tr(f'M{X+dx} {haut+16:.0f}V{y1:.0f}', PAP if dx < 0 else LIL, ww*2)+el(X+dx, round(y1), ww*1.25, ww*1.5, PAP if dx < 0 else LIL)
    s += el(X, yb-4, 70+90*f, 20, PAP); fl = 1-sort(22.62, 22.85, t)
    return s+tr(f'M{X} {haut:.0f}V{haut-26:.0f}', INK, 8)+(g(f'translate({X} {haut-18:.1f}) scale({2.3*fl:.3f})', flamme(0, 0, t, 0)) if fl else '')


# ------------------------------------------------------------ sa chambre, derrière la vitre, dessinée en 440 x 720
def lisere(d, c, dx, dy, w=0):
    """La lumière de la bougie sur un bord : la forme, moins la même forme décalée."""
    return p(d, c)+clip(d, g(f'translate({dx} {dy})', p(d, INK)))
def chambre(t):
    BX, TA = 316, 566; s = R(-10, -10, 450, 730, '#7a45dc')+papier(-30, 460, -60, 600, '#6a37cb', 74, .62)
    s += p(rond(LX, LY7, 212), '#8d55ea')+p(rond(LX, LY7, 146), '#a57bf6')+p(rond(LX, LY7, LR), LIL)
    # un cadre au mur, la tête du lit défait dans l'ombre
    s += tr('M168 60L196 26L224 60', VF, 4)+R(146, 60, 246, 176, VF)+R(156, 70, 236, 166, '#b797f5')+clip('M156 70H236V166H156Z', p('M150 142Q196 112 242 138V170H150Z', '#7b3fe4')+p('M186 142C178 118 190 94 194 88C200 98 208 120 202 142Z', VF)+el(218, 92, 8, 8, PAP))
    fond_, s = s, ''
    # lui : le châle sur le dos rond, la chemise, la tête lourde dans la main
    # le fauteuil : haut dossier capitonné, une oreille, un liseré du côté de la bougie
    DO = poly(lissage([(30, 640, 1), (34, 470), (40, 330), (56, 268), (92, 246), (124, 262), (136, 310), (138, 390), (160, 480), (196, 640, 1)], 8)); s += lisere(DO, '#a57bf6', 0, 0).replace(INK, VF)+clip(DO, p('M-10 640V240H84C62 330 74 470 104 640Z', '#33186e')+tr('M126 268Q142 320 138 390Q146 440 168 500', '#9a6bf2', 5))
    s += ''.join(el(x, y, 3.2, 3.2, '#8d5bec')+tr(f'M{x-12} {y-12}L{x} {y}L{x+12} {y-12}', '#33186e', 2.6) for x, y in ((104, 294), (98, 340), (102, 386), (108, 432), (120, 478)))
    # il respire : la poitrine se soulève, les épaules et la tête suivent ; court, comme dans la fièvre
    re = .5-.5*math.cos(2*math.pi*(t-20.55)/1.45); h = ''
    # lui, renversé : la chemise de nuit blanche, l'ombre du côté du dossier, le bras qui retombe derrière la table
    CO = poly(lissage([(142, 398, 1), (122, 432), (126, 500), (150, 640, 1), (290, 640, 1), (284, 548), (262, 470), (232, 424), (198, 398, 1)], 8)); h += p(CO, PAP)
    h += clip(CO, p('M110 380H158C146 440 160 540 190 650H110Z', '#c3a6f8')+p('M212 420C240 470 246 540 240 650H252C262 560 256 480 222 420Z', LIL)+p('M190 470C206 520 206 580 200 650H212C220 580 216 520 196 470Z', LIL))
    MA = poly(lissage([(136, 440), (160, 420), (186, 440), (200, 500), (208, 580), (206, 640, 1), (150, 640, 1), (138, 540)], 8)); h += p(MA, '#efe6fb')+clip(MA, p('M126 420H152C144 500 154 580 172 650H126Z', '#b797f5')+tr('M168 470Q180 520 178 590M186 520Q192 560 190 600', '#c3a6f8', 5))+tr('M186 440Q202 500 208 590', '#a98aee', 4)
    # le cou, le col ouvert, la tête en arrière et le linge mouillé, pris dans le même mouvement
    h += p(poly(lissage([(146, 372, 1), (140, 402), (168, 420), (206, 452, 1), (208, 420), (190, 392), (180, 372, 1)], 8)), INK)
    h += p(poly(lissage([(138, 390, 1), (166, 412), (206, 456, 1), (196, 470, 1), (164, 440), (130, 412, 1)], 6)), '#efe6fb')+p(poly(lissage([(206, 400, 1), (226, 420), (222, 452), (206, 458, 1), (214, 430)], 6)), PAP)+tr('M206 458Q222 510 226 590', '#a98aee', 3.4)+''.join(el(x, y, 3.2, 3.2, V) for x, y in ((219, 492), (227, 530)))
    s += g(f'translate(206 640) scale({1+.055*re:.4f} {1+.034*re:.4f}) translate(-206 -640)', h); h = ''
    h += g(f'translate(160 {336-8*re:.2f}) rotate({-27+1.6*S(1.9*t)-1.2*re:.2f}) scale(.70) translate(0 915)', g('translate(7 -1)', tete('#e9ddfb'))+tete(INK)+tr('M40 -921Q48 -914 57 -919', '#8d5bec', 4)+tr('M-60 -960C-50 -984 -34 -998 -12 -1004M-62 -930C-52 -958 -34 -976 -8 -984M-52 -906C-44 -930 -28 -948 -6 -956', VF, 5)+tr('M10 -1006Q40 -1004 58 -974', '#8d5bec', 4))
    s += h
    # la table : le journal, le bougeoir du 8, la fiole, la carafe
    s += R(-10, TA, 450, 584, '#4a2499')+R(-10, TA, 450, TA+4, '#b797f5')+R(-10, 584, 450, 830, VF)+tr('M60 604H380V700H60Z', '#6236bd', 4)
    s += p('M144 567L163 547H235L242 567Z', INK)+p('M150 566L166 552H232L236 566Z', PAP)+p('M150 566L166 552H198L196 566Z', LIL)+tr('M172 558H190M206 558H226', V, 2.4)
    s += g(f'translate({BX} {TA}) scale({KB:.5f}) translate(-540 -1150)', bougie(t))
    s += g(f'translate(382 {TA}) scale(.128)', carafe(-330, t, 1, houle=.4))
    s = fond_+g('translate(12 -58)', s)
    no = rampe(22.35, 22.85, t)                            # la bougie morte, la pièce tombe dans le noir ; seul le rond reste, et blanchit
    if no: s += R(-10, -10, 450, 830, VN, round(no, 3))+p(rond(LX, LY7, LR), teinte(LIL, PAP, no))
    return s+voilages(t)
def voilages(t):
    """Les rideaux de lin de sa fenêtre, écartés ; ils s'éteignent avec la bougie."""
    no = rampe(22.35, 22.85, t); s = ''
    # les rideaux de lin, écartés
    s += R(-10, 0, 450, 12, VN)+rideau(-6, 62, 8, 712, t, tuple(teinte(a, b, .9*no) for a, b in zip((PAP, '#d9c9f3', '#b9a0ee'), ('#6a45cc', '#5a37b8', '#4a2c9c'))), vent=5, n=3)+rideau(446, 416, 8, 712, t+1, tuple(teinte(a, b, .9*no) for a, b in zip((PAP, '#d9c9f3', '#b9a0ee'), ('#6a45cc', '#5a37b8', '#4a2c9c'))), vent=-4, n=3)
    return s


# ------------------------------------------------------------ la façade
def baie(c, x, y, w, h, vitre, volets=True, ouvre=0., dedans=''):
    """Une fenêtre : l'encadrement de pierre, la clef, l'appui, les persiennes, les rideaux de lin derrière les carreaux. ouvre : les battants rentrent dans la pièce."""
    s = R(x-w-3.2, y-h-3.4, x+w+3.2, y+1, c('#e2d6f5', '#cdbcf0', '#634ab2'))+p(f'M{x-3.4} {y-h-6.4}H{x+3.4}L{x+2.4} {y-h}H{x-2.4}Z', c(LIL, '#b9a2ea', '#7359c2'))+R(x-w, y-h, x+w, y, vitre)+(clip(f'M{x-w} {y-h}H{x+w}V{y}H{x-w}Z', dedans) if dedans else '')
    k = math.cos(ouvre*1.48); mo = c(PAP, '#e9def5', '#6a51ba') if ouvre == 0 and not dedans else teinte(c(PAP, '#e9def5', '#6a51ba'), PAP, min(1, ouvre*2)); q = ''
    if k > .3 and not dedans:
        q += ''.join(p(f'M{x+d*w} {y-h}H{x+d*w*.42:.1f}C{x+d*w*.40:.1f} {y-h*.62:.1f} {x+d*w*.62:.1f} {y-h*.36:.1f} {x+d*w*.72:.1f} {y}H{x+d*w}Z', c('#e6dbf5', '#a893de', '#5b48a4'))+tr(f'M{x+d*w*.72:.1f} {y-h}Q{x+d*w*.70:.1f} {y-h*.5:.1f} {x+d*w*.86:.1f} {y}', c('#c0abea', '#7f69c4', '#43318a'), 1) for d in (-1, 1))
        q += clip(f'M{x-w} {y-h}H{x+w}V{y}H{x-w}Z', p(f'M{x-w} {y-h*.52:.1f}L{x+w*.5:.1f} {y-h}H{x+w}L{x-w} {y-h*.30:.1f}Z', '#cdbcf5', op=.16))
    s += q
    for d in (-1, 1): xb = x+d*w-d*w*k; a, b = sorted((xb-d*1.1, xb+d*.9)); s += R(a, y-h, b, y, mo)+''.join(R(min(x+d*w, xb), y-h*e-.7, max(x+d*w, xb), y-h*e+.7, mo) for e in (.34, .67))
    s += R(x-w-5, y, x+w+5, y+3, c(LIL, '#b9a2ea', '#7359c2'))+R(x-w-4, y+3, x+w+4, y+4.4, c(*MURF, '#30206a'))
    return s+(persiennes(c, x, y, w, h) if volets else '')
def persiennes(c, x, y, w, h, l=0.):
    s = ''; f0, f1 = teinte(c('#a98aee', '#6b4cc0', '#2f1c66'), '#6a45cc', l), teinte(c('#8a66dd', '#4a2f96', '#4a3392'), '#9a7bea', l)
    for d in (-1, 1): a, b = sorted((x+d*(w+4.2), x+d*(w+16))); s += R(a, y-h-1, b, y, f0)+''.join(R(a+1.4, q, b-1.4, q+1.1, f1) for q in (*np.arange(y-h+1.6, y-h/2-2, 2.7), *np.arange(y-h/2+1.8, y-2, 2.7)))
    return s
def porte(c, o, vert):
    """Deux battants sur leurs gonds, vers l'intérieur ; panneaux, tranche, heurtoir ; l'imposte en éventail."""
    s = R(-41, -114, 41, 0, c('#e2d6f5', '#cdbcf0', '#634ab2'))+R(-36, -111, 36, 0, c(*MURF, '#30206a'))+R(-31, -108, 31, 0, teinte('#120c1e', G, vert)); mo = c(PAP, '#e9def5', '#6a51ba'); a = min(1, max(0, o))*1.42; C_, S_ = math.cos(a), math.sin(a)
    if vert: s += clip('M-31 -108H31V0H-31Z', p('M-31 0L-20 -7H20L31 0Z', GF, op=round(vert, 2))+R(-20, -80, 20, -7, teinte('#120c1e', '#a9e4d6', vert)))
    s += R(-31, -108, 31, -91, teinte(c('#6a3fd0', '#2a1557', '#1a0d3d'), G, vert))+''.join(tr(f'M0 -91L{31*C(b):.1f} {-91-17*S(b):.1f}', mo, 1.2) for b in (.35, .8, 1.571, 2.34, 2.79))
    for d in (-1, 1):
        f = lambda u, v: (d*(31-31*u*C_/(1+.42*u*S_)), -40+(v+40)/(1+.42*u*S_)); q = lambda u0, v0, u1, v1: poly([f(u0, v0), f(u1, v0), f(u1, v1), f(u0, v1)])
        s += p(q(0, -89, 1, 0), teinte(c(V, '#6a34cc', '#2b1560'), VF, S_*.5))+''.join(p(q(.12, m, .88, n), c(VF, '#432094', '#1c0e40'))+p(q(.17, m+1.6, .83, n-1.6), c('#8d5bec', '#7d4fd8', '#4a2c9c'))+p(q(.26, m+4, .74, n-4), c('#7a45dc', '#6d3fc8', '#3d2286')) for m, n in ((-84, -50), (-44, -26), (-20, -4)))
        x, y0 = f(1, -89); _, y1 = f(1, 0); e = 4*S_
        if e > .2: s += p(f'M{x:.2f} {y0:.2f}L{x-d*e:.2f} {y0+.6*S_:.2f}V{y1-.6*S_:.2f}L{x:.2f} {y1:.2f}Z', LIL)
        m = f(.74 if d > 0 else .72, -47); s += (el(round(m[0], 2), round(m[1], 2), round(2*C_, 2), 2, c(PAP, PAP, LIL)) if d > 0 else tr(f'M{m[0]-2.5*C_:.2f} {m[1]:.2f}a{3.4*C_+.01:.2f} 4.200 0 1 0 {5*C_+.01:.2f} 0', c(PAP, PAP, LIL), 1.2))
    s += tr(f'M0 -89V0', c(VF, '#432094', '#1c0e40'), .8) if o <= 0 else ''
    return s+R(-31, -92, 31, -89, mo)
def marches(c): return p('M-44 0H44L52 9H-52Z', c(PAP, '#e9def5', '#6a51ba'))+R(-52, 9, 52, 13, c(*MURF, '#30206a'))+p('M-52 13H52L62 22H-62Z', c('#efe6f5', '#ddd0f3', '#5a42a8'))+R(-62, 22, 62, 27, c('#a98aee', '#6b4cc0', '#24124f'))
_TR = [bez('M-60 4C-52 -30 -64 -70 -54 -100C-48 -122 -20 -126 20 -124C60 -122 74 -132 92 -128', 60), bez('M-54 -100C-62 -130 -52 -160 -58 -190C-62 -212 -52 -226 -30 -226', 40), bez('M20 -124C44 -128 54 -150 50 -176', 24)]
@lru_cache(None)
def _glycine():
    r_ = random.Random(11); F, B = [], []
    for P, n in zip(_TR, (120, 76, 36)):
        for _ in range(n): q = P[r_.randrange(4, len(P))]; F.append((q[0]+r_.gauss(0, 5.5), q[1]+r_.gauss(0, 5.0), r_.uniform(0, 360), r_.uniform(.8, 1.35)))
        F += [(P[-1][0]+dx, P[-1][1]+dy, a, 1.3) for dx, dy, a in ((-3, 0, 20), (-2, 1, -40), (-1, 2, 75), (-5, -1, 200), (-1, -1, -5))]
        for i in range(6, len(P), 8): B.append((P[i][0]+r_.uniform(-3, 3), P[i][1]+3, r_.uniform(9, 17)))
    return [q for q in F if not (FX0-3 < q[0] < FX1+3 and FY0-4 < q[1] < FY1+4)], [q for q in B if not (FX0-4 < q[0] < FX1+4 and q[1] < FY1+3)]
def glycine(c, lueur=0.):
    """La glycine : du pied de la porte au bandeau, puis le long de sa fenêtre ; la lampe éclaire les feuilles les plus proches."""
    F, B = _glycine(); br = c('#5a3a9c', '#33186e', '#1c0e40'); s = ''.join(fil(P, br, w) for P, w in zip(_TR, (4.2, 2.6, 2)))+fil(_TR[0]+np.array([1, 0]), c('#8d6bd6', '#5a3aa8', '#3d2a7c'), 1); lum = lambda x, y: lueur*max(0., 1-math.hypot(x, (y+172))/88)
    f3 = [c(*k) for k in (('#2f8577', '#1d5a55', '#164a49'), (GF, '#21625c', '#1c5553'), ('#1f6d63', '#164a49', '#123c40'))]; h3 = ('#4aa592', '#58b5a1', '#3ba18f'); b2 = (c('#a57bf6', '#9a7bea', '#7c62cc'), c('#8d5bec', '#7f62cc', '#5f48ae'))
    for i, (x, y, a, k) in enumerate(F): s += g(f'translate({x:.1f} {y:.1f}) rotate({a:.0f}) scale({k:.2f})', p('M0 0C1.600 -2.600 4.800 -2.800 7 0C4.800 2.200 1.600 2 0 0Z', teinte(f3[i % 3], h3[i % 3], lum(x, y))))
    for x, y, l in B:
        for j in range(int(l/1.9)): u = j/(l/1.9); s += el(round(x+(j % 3-1)*1.7*(1-u), 1), round(y+j*1.9, 1), round(1.9*(1-.5*u), 2), 1.5, teinte(b2[j % 2], ('#e6dbf5', LIL)[j % 2], lum(x, y+l/2)))
    return s
def balcon():
    s = tr('M-29 -155.500H29', INK, 1.7)+tr('M-29 -142.500H29', INK, 1)+''.join(tr(f'M{x:.1f} -155V-140.500', INK, .9) for x in np.arange(-28.5, 29, 6.33))
    return s+''.join(tr(f'M{x:.1f} -149c-2.600 -3.600 -5 .600 -2.400 2.200M{x:.1f} -149c2.600 -3.600 5 .600 2.400 2.200', INK, .8) for x in np.arange(-25.3, 27, 6.33))
def tablette(c): return R(-31, FY1, 31, FY1+3.4, c(LIL, '#b9a2ea', '#7359c2'))+R(-29, FY1+3.4, 29, FY1+5.4, c(*MURF, '#4a3392'))
def couleurs(nuit, soir=0.): return lambda a, b, n: teinte(teinte(a, b, nuit), n, soir)
@lru_cache(8)
def murs(nuit, soir=0., halo=0.):
    """Tout ce qui ne bouge pas : l'ombre au sol, le toit d'ardoise, les cheminées, la pierre, la corniche et ses modillons, le bandeau."""
    c = couleurs(nuit, soir); W = 236; mu, mo, mf = c(*MUR, '#523a9c'), c(*MURO, '#432c84'), c(*MURF, '#30206a'); to, tc, tf = c(*TOIT, '#200f47'), c(*TOITC, '#2d1a5e'), c(*TOITF, '#170b36')
    s = p(f'M-{W} 4H{W}L420 10L330 30H-{W-20}Z', c(GN, '#0a2224', '#0a2224'), op=.45)+p(f'M{W} 0V-236L316 -224V-8Z', mf)+R(-W, -236, W, 0, mu)
    for x, w, h in ((-150, 30, 92), (128, 34, 104)):
        s += p(f'M{x} -360V{-360-h}H{x+w}V-360Z', mu)+p(f'M{x+w} -360V{-360-h}l12 -5V-364Z', mf)+R(x-4, -366-h, x+w+12, -358-h, tf)+''.join(tr(f'M{x} {y:.1f}H{x+w}', mo, .9) for y in np.arange(-354-h, -392, 8.4))+R(x+w*.18, -374-h, x+w*.42, -366-h, tc)+R(x+w*.62, -374-h, x+w*.86, -366-h, tc)
    s += p('M262 -232L190 -392L338 -222Z', tf); r_ = random.Random(5); q = p('M-262 -232L-168 -392H190L262 -232Z', to)
    T4 = [c(*k) for k in ((VF, '#33186e', '#24124f'), ('#5029a2', '#3a1d7a', '#291657'), ('#44218f', '#2d1563', '#200f47'), ('#552eaa', '#3f2184', '#2d1a5e'))]
    for j, y in enumerate(np.arange(-388, -230, 7.2)): q += ''.join(p(f'M{x:.1f} {y:.1f}v4.200q5.200 4.600 10.400 0v-4.200Z', r_.choice(T4)) for x in np.arange(-268+(j % 2)*5.2, 268, 10.4))
    s += clip('M-262 -232L-168 -392H190L262 -232Z', q+p('M-262 -232L-168 -392H-96L-150 -232Z', tc, op=.45)+R(-300, -236, 300, -232, tf))+R(-168, -394, 190, -390, tc)
    B3 = [c(*k) for k in (('#f1e8dc', '#e2d5f3', '#4d3695'), ('#fbf6ec', '#efe6fa', '#573fa3'), ('#efe5e4', '#ddcff1', '#4a3391'))]; jo = c('#e9deea', '#d5c6ef', '#46308d'); r_ = random.Random(9); q = ''
    for j, y in enumerate(np.arange(-214, 0, 12.6)):
        for x in np.arange(-250+(j % 2)*15, 240, 30): q += (R(x, y, x+30, y+12.6, r_.choice(B3)) if r_.random() < .30 else '')+tr(f'M{x:.1f} {y:.1f}v12.600', jo, .9)
        q += tr(f'M-240 {y:.1f}H240', jo, .9)
    s += clip('M-236 -214H236V0H-236Z', q+p('M70 0L236 -214V0Z', mo, op=.62)+(p(rond(0, -176, 62), V, op=round(.45*halo, 3)) if halo else ''))
    cl = c('#e6dbf5', '#cdbcf0', '#634ab2'); md = c('#cdb9f3', '#a98aee', '#5a42a8')
    s += R(-240, -236, 240, -230, cl)+R(-238, -230, 238, -224, mo)+''.join(R(x, -224, x+5, -217, md)+R(x+5, -224, x+6.4, -217, mf) for x in np.arange(-236, 236, 12))+R(-238, -217, 238, -214.5, md)
    return s+R(-236, -124, 236, -121, cl)+R(-236, -121, 236, -115, mo)+R(-236, -115, 236, -113.6, mf)
def maison(t, ouverte=0., vert=0., luc=None, nuit=0., clos=False, soir=0., lueur=0., vitres=None, ouvre=0., dedans='', vue=1., mort=0.):
    """« Ma demeure blanche ». clos : persiennes, glycine, balcon et jardin se posent à part, par devant (27). vitres(x, y) : la part de vert dans une fenêtre. lueur, ouvre, dedans, vue : sa fenêtre à lui, ce qu'on y voit et combien (7) ; mort : la bougie s'est éteinte."""
    c = couleurs(nuit, soir); eteint = c('#6a3fd0', '#2a1557', '#1a0d3d'); vt = lambda x, y: teinte(eteint, G, vitres(x, y)) if vitres else eteint
    s = murs(round(nuit, 3), round(soir, 3), round(lueur, 3))+g(f'translate(0 {LY}) scale({LK}) translate(-540 -1180)', lucarne(lambda a, b: teinte(teinte(a, b, nuit), {PAP: '#523a9c', '#ddd0f3': '#432c84', '#b79bf0': '#30206a', '#6236bd': '#2d1a5e', '#3a1c7c': '#170b36'}.get(a, b), soir), *(luc or (vt(0, -300),))))
    for x, y, h, _ in BAIES: s += baie(c, x, y, 17, h, vt(x, y), not clos)
    s += baie(c, 0, -140, 22, 72, vt(0, -140), False, ouvre)
    if dedans: s += g('', R(-26, -216, 26, -140, teinte('#a98aee', '#634ab2', mort))+p('M-4 -219H4L2.800 -212H-2.800Z', teinte(LIL, '#7359c2', mort))+R(-23.6, -213.6, 23.6, -140, teinte(PAP, '#7359c2', mort))+clip('M-22 -212H22V-140H-22Z', g('translate(-22 -212) scale(.1)', dedans)), round(vue, 3))+baie_ouverte(ouvre, teinte(PAP, '#7359c2', mort))
    if not clos: s += persiennes(c, 0, -140, 22, 72, lueur)
    s += porte(c, ouverte, vert)+marches(c)+tablette(c)
    return s if clos else s+glycine(c, lueur)+balcon()+jardin(nuit, soir)
def baie_ouverte(o, c):
    """Les deux battants vitrés de sa fenêtre, qui rentrent dans la pièce."""
    k = math.cos(o*1.48); s = ''
    for d in (-1, 1): xb = d*22*(1-k); a, b = sorted((xb-d*1.1, xb+d*.9)); s += R(a, -212, b, -140, c)+''.join(R(min(d*22, xb), -140-72*e-.7, max(d*22, xb), -140-72*e+.7, c) for e in (.34, .67))
    return s
@lru_cache(None)
def _feuilles():
    r_ = random.Random(4); F, B = [], []
    for x, y, w, h in ((-214, 6, 62, 58), (-150, 10, 44, 34), (86, 10, 26, 22), (196, 8, 54, 46)):
        for _ in range(int(w*1.5)): u = r_.uniform(-.86, .86); v = r_.uniform(.06, .92)*math.sqrt(1-u*u)*.92; F.append((x+w*u, y-h*v, r_.uniform(0, 360), r_.randrange(4)))
        for _ in range(w//11): u, v = r_.uniform(-.7, .7), r_.uniform(.25, .75); B.append((x+w*u, y-h*v*math.sqrt(1-u*u)))
    return F, B
def jardin(nuit, soir=0.):
    """Les cyprès, les buissons et leurs roses, devant les murs."""
    c = couleurs(nuit, soir); f1, f2, cl, om = c('#1f6d63', '#164a49', '#133f40'), c(GF, '#1c5553', '#184a48'), c('#378c7e', '#21625c', '#1c5553'), c('#175a53', '#0d3032', '#0d3032'); F, B = _feuilles(); q = (cl, f2, om, c('#4aa592', '#2a7a70', '#21625c'))
    s = buisson(-214, 6, 62, 58, f1, None, om)+buisson(-150, 10, 44, 34, f2, None, om)+buisson(86, 10, 26, 22, f2, None, om)+buisson(196, 8, 54, 46, f1, None, om)
    s += ''.join(g(f'translate({x:.1f} {y:.1f}) rotate({a:.0f})', p('M0 0C1.600 -2.400 4.600 -2.600 6.600 0C4.600 2 1.600 1.800 0 0Z', q[i])) for x, y, a, i in F)
    s += ''.join(el(round(a, 1), round(b, 1), 3.4, 3.1, c(PAP, LIL, '#8d78d0'))+tr(f'M{a-1.6:.1f} {b:.1f}q1.600 -2.400 3.200 0q-1.200 2 -2.400 .400', c('#b79bf0', '#7f62cc', '#4a3392'), .8) for a, b in B)
    return s+cypres(-262, 14, 300, f1, om, cl)+cypres(292, 12, 250, f1, om, cl)
