"""Livre 05, plan 14 : deux propositions en images fixes, à choisir avant d'animer.
PYTHONPATH=outils python3 livres/05-ionesco-rhinoceros/affiche/pistes_14.py  →  out/pistes14/a.jpg, b.jpg"""
from commun import *
import pilotes as L0, lot2 as L2, bureau as BU

# ------------------------------------------------------------ A : la grande salle, Botard à contre-jour
VX, VY, FO, OE = 540, 610, 860, 1.75
def P(x, y, z): return VX+FO*x/z, VY+FO*(OE-y)/z
def q(*a): return poly([P(*b) for b in a])
SOL, OCU, OY, OR = 13.5, 540, 420, 272                                # fond de la salle ; l'œil-de-bœuf : centre et rayon


def ocu():
    """La fenêtre ronde : la place, son clocher, et le bois de la croisée. Même place que le rond de lumière du 13."""
    s = el(OCU, OY, OR+34, OR+34, '#1c0a06')+el(OCU, OY, OR+24, OR+24, '#8c2616')+el(OCU, OY, OR+10, OR+10, '#2b0d07'); d = rond(OCU, OY, OR); s += clip(d, BU.ville(OCU-OR, OY-OR, 2*OR, 2*OR))
    s += clip(d, ''.join(tr(f'M{OCU+92*C(a):.1f} {OY+92*S(a):.1f}L{OCU+OR*C(a):.1f} {OY+OR*S(a):.1f}', '#1c0a06', 11) for a in [i*PI/6 for i in range(12)])+el(OCU, OY, 92, 92, 'none', '#1c0a06', 11)+el(OCU, OY, 182, 182, 'none', '#1c0a06', 8))
    return s


def mur_a(sg):
    """Un mur d'archives, en fuite."""
    X = 3.5*sg; s = p(q((X, -.05, 2), (X, 6.6, 2), (X, 6.6, SOL), (X, -.05, SOL)), '#2b0d07'); r = random.Random(40+sg)
    for n in range(8):
        y0 = .12+n*.76
        z = 2.0
        while z < SOL-.05:
            w = r.uniform(.10, .24); h = r.uniform(.40, .62); u = r.random(); z1 = min(SOL, z+w); l = max(0, 1-abs(z-9.8)/7)*.30
            if u > .09:
                c = teinte(teinte(r.choice(BU.DOS), '#d9694a', l), '#1a0906', max(0, .55-(z-2)*.075)); s += p(q((X, y0, z), (X, y0+h, z), (X, y0+h, z1-.02), (X, y0, z1-.02)), c)
                if w > .14 and r.random() < .7: s += p(q((X, y0+h*.45, z+.03), (X, y0+h*.72, z+.03), (X, y0+h*.72, z1-.05), (X, y0+h*.45, z1-.05)), teinte(c, OM, .62))
            z = z1
        s += p(q((X, y0-.09, 2), (X, y0, 2), (X, y0, SOL), (X, y0-.09, SOL)), '#8c2616')+p(q((X, y0-.09, 2), (X-.16*sg, y0-.09, 2), (X-.16*sg, y0-.09, SOL), (X, y0-.09, SOL)), '#4a130b')
    for z in (2.6, 4.2, 6.1, 8.3, 10.8): s += p(q((X-.02*sg, 0, z), (X-.02*sg, 6.6, z), (X-.02*sg, 6.6, z+.16), (X-.02*sg, 0, z+.16)), '#7d2214')+p(q((X-.02*sg, 0, z), (X-.02*sg, 6.6, z), (X-.02*sg, 6.6, z+.05), (X-.02*sg, 0, z+.05)), '#c5553a')
    return s


def parquet():
    """Un damier usé ; la fenêtre y pose sa lumière."""
    s = p('M-10 640H1100V1400H-10Z', '#3a110a'); Z = [SOL*.905**i for i in range(24)]
    for i, (a, b) in enumerate(zip(Z, Z[1:])):
        for j in range(-5, 5):
            x0, x1 = j*.7, (j+1)*.7; m = (x0+x1)/2; zc = (a+b)/2; e = max(0, 1-abs(m)/(.55+.17*(SOL-zc)))**.6; c = (teinte('#5e1a0f', '#f3dfc0', e*.92) if (i+j) % 2 else teinte('#43110a', '#d2553a', e*.95)); s += p(q((x0, 0, a), (x1, 0, a), (x1, 0, b), (x0, 0, b)), c)
    return s


def pupitre(x, z, sg, i):
    """Un bureau de la rangée, sa lampe, sa machine, et un collègue de dos qui se retourne vers Botard."""
    k = FO/z; X, Y = P(x, 0, z); s = el(X, Y+.03*k, .95*k, .12*k, '#1a0906'); T = lambda a, y: (X+a*k, Y-y*k)
    g_ = p(carre(X-.78*k, Y-.80*k, 1.56*k, .80*k), '#1e120d')+p(carre(X-.84*k, Y-.86*k, 1.68*k, .08*k), '#a5603a')+p(carre(X-.84*k, Y-.80*k, 1.68*k, .03*k), '#0e0906')+''.join(tr(carre(X+a*k, Y-.70*k, .60*k, .26*k), '#4f3d2e', 4)+p(carre(X+(a+.2)*k, Y-.60*k, .2*k, .05*k), JF) for a in (-.70, .10))
    pi, _ = BU.pile(X-sg*.52*k, Y-.86*k, 4+i % 3, 50+i, 170, k/330); la = g(f'translate({X+sg*.42*k:.1f} {Y-.86*k:.1f}) scale({k/330:.3f}) translate(-960 -872)', BU.lampe_b()); ma = BU.machine(X-.02*k, Y-.86*k, k/420)
    return s+g_+pi+la+ma


def suspension(z, x):
    X, Y = P(x, 4.0, z); k = FO/z; return tr(f'M{X} -20V{Y:.0f}', '#1c0a06', max(3, .03*k))+p(f'M{X-.40*k:.1f} {Y+.20*k:.1f}C{X-.38*k:.1f} {Y-.12*k:.1f} {X+.38*k:.1f} {Y-.12*k:.1f} {X+.40*k:.1f} {Y+.20*k:.1f}Z', '#1c0a06')+el(X, Y+.20*k, .40*k, .055*k, CR)


def botard_a(x, y, k):
    """Botard debout, de profil, renversé de rire, le journal ouvert au bout du bras. 520 de haut."""
    s = p('M-50 0L-44 -170H-2L-10 0ZM10 0L6 -170H50L54 0Z', NO)+p('M-52 -12H0Q22 -8 26 4H-52ZM8 -12H62Q84 -8 88 4H8Z', NO)
    corps = p(lisse([(-78, -112, 1), (-74, -200), (-80, -290), (-72, -352), (-42, -388), (0, -398), (38, -384), (60, -346), (66, -280), (62, -200), (72, -112, 1)], 8), NO)
    B = [tuple(q_) for q_ in BOTARD_RIT[3:21]]; te = g('translate(-4 -352) rotate(-14) scale(.86)', p(lisse(B+[(34, -20), (-40, -20)]), NO)+el(30, -138, 13, 13, 'none', CR, 5)+tr('M17 -139L-34 -146', CR, 5)+g('translate(-2 -152) rotate(-5)', L2.beret(RO, RM)))
    jo = g('translate(214 -300) rotate(6) scale(.29)', p('M-392 -508H396V520H-392Z', NO, op=.5)+p('M-372 -497H388V508H-372Z', '#cbb98f')+L0.une()+p('M-4 -500H6V500H-4Z', NO, op=.16)+p('M6 -500H380V500H6Z', NO, op=.07))
    br = souple([([(26, -350), (72, -268), (150, -272)], (27, 23, 15))], NO, 12)             # le bras passe derrière le journal ouvert
    fl = p('M20 -384L40 -372C34 -340 30 -300 30 -262C20 -300 16 -340 20 -384Z', CR)+tr('M-79 -290C-82 -320 -74 -352 -52 -378M-76 -120C-72 -170 -72 -200 -78 -262', '#e8875f', 5)
    return g(f'translate({x} {y}) scale({k})', s+br+corps+te+fl+jo)


BOTARD_RIT = [list(a) for a in L2.BOTARD]
for i, dx, dy in ((15, -4, 10), (16, -6, 17), (17, -8, 20), (18, -4, 9)): BOTARD_RIT[i][0] += dx; BOTARD_RIT[i][1] += dy


def piste_a(t=0):
    s = p('M-10 -10H1110V1400H-10Z', '#5a160c')+p(q((-3.5, 0, SOL), (-3.5, 6.6, SOL), (3.5, 6.6, SOL), (3.5, 0, SOL)), '#6a1a10')
    for i in range(7): z = 2.4+i*1.75; s = s+p(q((-3.5, 6.0, z), (3.5, 6.0, z), (3.5, 6.0, z+.4), (-3.5, 6.0, z+.4)), '#33100a')
    s += parquet()+mur_a(-1)+mur_a(1)
    s += ocu()+p(f'M{OCU-250} {OY+80}L-60 1400H1140L{OCU+250} {OY+80}Z', '#f0a184', op=.10)
    for z in (11.0, 8.4, 6.2): s += suspension(z, -1.75)+suspension(z, 1.75)
    for i, z in enumerate((10.6, 8.0, 5.9)):
        for sg in (-1, 1): s += pupitre(2.35*sg, z, sg, i*2+(sg > 0))
    for i, (x, z, gn, ph) in enumerate(((-1.62, 9.0, 'femme', .5), (1.66, 9.2, 'melon', 2.0), (-1.72, 6.9, 'melon', 3.2), (1.80, 6.7, 'femme', 4.0))):
        X, Y = P(x, 0, z); k = FO/z; s += el(X, Y, .36*k, .05*k, '#1a0906')+p(f'M{X-.17*k:.0f} {Y:.0f}L{X-.19*k:.0f} {Y-.6*k:.0f}H{X-.01*k:.0f}L{X-.03*k:.0f} {Y:.0f}ZM{X+.03*k:.0f} {Y:.0f}L{X+.01*k:.0f} {Y-.6*k:.0f}H{X+.19*k:.0f}L{X+.17*k:.0f} {Y:.0f}Z', NO)+p(f'M{X-.34*k:.0f} {Y-(.30 if gn == 'femme' else .48)*k:.0f}C{X-.28*k:.0f} {Y-.7*k:.0f} {X-.33*k:.0f} {Y-.9*k:.0f} {X-.33*k:.0f} {Y-1.02*k:.0f}H{X+.33*k:.0f}C{X+.33*k:.0f} {Y-.9*k:.0f} {X+.28*k:.0f} {Y-.7*k:.0f} {X+.34*k:.0f} {Y-(.30 if gn == 'femme' else .48)*k:.0f}Z', NO)+g(f'translate({X:.1f} {Y-1.02*k:.1f}) scale({k/330:.3f})', L0.dos(t, gn, ph, NO)+L0.col(i))
    # son ombre, longue, vient jusqu'à nous
    s += p('M494 1004L428 1400H700L604 1004Z', '#250b06', op=.80)+el(552, 1006, 92, 13, '#1a0906')
    s += botard_a(545, 1004, .92)
    # au premier plan, une table noire : la pile de journaux du jour
    s += p('M-10 1236H1100V1400H-10Z', NO)+p('M-10 1228H1100V1244H-10Z', '#a5603a')
    s += BU.pile(120, 1230, 6, 9, 230)[0]+g('translate(900 1230)', ''.join(p(carre(-150+(i % 3)*5, -(i+1)*13, 300, 12), (CR, OM, '#efe3c8')[i % 3])+p(carre(-150+(i % 3)*5, -(i+1)*13+9, 300, 3), NO, op=.4) for i in range(8))+tr('M-60 0V-106M70 0V-106', RO, 6))
    return s


# ------------------------------------------------------------ B : derrière le journal
def piste_b(t=0):
    s = BU.fond_b(t)
    # la lampe éclaire par en dessous : son ombre au mur, énorme, rit
    O = '#250a06'; k = 4.5; s += p('M960 700L-20 -10H1100V700Z', '#e07a52', op=.16)
    B = [tuple(a) for a in BOTARD_RIT]; s += g(f'translate(350 850) rotate(-9) scale({-k} {k})', p(lisse([(a[0]*(1.35 if a[1] > -60 else 1), a[1])+tuple(a[2:]) for a in B]), O)+g('translate(-2 -152) rotate(-5)', L2.beret(O, O)))
    # lui : épaules, tête, béret ; seules ses lunettes dépassent du journal
    s += p(lisse([(170, 905, 1), (178, 760), (236, 640), (360, 580), (470, 556), (610, 556), (720, 580), (844, 640), (902, 760), (910, 905, 1)]), NO)+p('M430 610L540 700L650 610L620 584H460Z', CR)+p('M520 640H560L580 760H500Z', RO)
    s += g('translate(540 560)', p(lisse([(-106, 0), (-122, -120), (-116, -230), (-60, -300), (0, -312), (60, -300), (116, -230), (122, -120), (106, 0)]), NO)+el(-124, -140, 17, 32, NO)+el(124, -140, 17, 32, NO))
    s += g('translate(540 560)', p('M-138 -214C-196 -300 -110 -392 26 -384C150 -376 204 -292 144 -206C70 -240 -70 -242 -138 -214Z', RO)+p('M26 -384C150 -376 204 -292 144 -206C122 -216 100 -222 78 -226C120 -276 100 -346 26 -384Z', RM)+tr('M-134 -210C-70 -238 70 -236 142 -202', RF, 13)+el(20, -390, 14, 14, RM))
    L = ''
    for sg in (-1, 1):                                                 # le verre renvoie la une : il n'a d'yeux que pour elle
        L += el(540+sg*58, 500, 47, 47, '#120b08')+clip(rond(540+sg*58, 500, 41), p(carre(440, 440, 200, 120), CR)+g(f'translate({540+sg*58-6} 520) scale(.075)', rhino(JF))+p(f'M{540+sg*58-50} 545L{540+sg*58+10} 455h20L{540+sg*58-30} 545Z', '#fffaf0', op=.8))+el(540+sg*58, 500, 44, 44, 'none', OM, 7)
        L += tr(f'M{540+sg*102} 492L{540+sg*122} 482', OM, 7)+tr(f'M{540+sg*26} 440Q{540+sg*62} {418} {540+sg*100} 436', OM, 9)
    L += tr('M529 496Q540 486 551 496', OM, 7)
    s += g('translate(0 -84)', L)
    s += BU.devant_b(t, 0, ('pile', 'encrier'))
    # les tours de dossiers, de part et d'autre
    s += BU.pile(70, 868, 7, 21, 190)[0]+BU.pile(212, 868, 3, 5, 150)[0]
    s += g('translate(822 868)', p('M-34 0V-52H34V0Z', RO)+p('M10 0V-52H34V0Z', RM)+tr('M34 -42q26 2 22 20q-4 14 -22 14', RM, 8)+el(0, -52, 34, 7, '#3a1a10'))
    # le journal, face à nous, posé sur le bureau : il est déjà là où il se pliera au 15
    j = g('translate(540 818) scale(.66)', p('M-372 -478H404V524H-372Z', NO, op=.45)+p('M-366 -494H392V508H-366Z', '#cbb98f')+p('M-372 -497H386V504H-372Z', '#e6d9bd')+L0.une()+p('M-4 -500H6V500H-4Z', NO, op=.16)+p('M6 -500H380V500H6Z', NO, op=.07))
    s += el(545, 1152, 262, 12, '#0a0604')+j
    # la fumée de sa cigarette
    s += g('translate(700 868)', p('M-48 0Q-46 -16 0 -16Q46 -16 48 0Z', '#8f8412')+tr('M14 -18L56 -36', CR, 9)+el(58, -37, 6, 6, RO)) if False else ''
    return s


if __name__ == '__main__':
    import sys
    from pathlib import Path
    Path('out/pistes14').mkdir(parents=True, exist_ok=True)
    for n, f in (('a', piste_a), ('b', piste_b)): Image.fromarray(image(f(30.5))).save(f'out/pistes14/{n}.jpg', quality=94)
