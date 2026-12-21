"""Livre 4 · essai animé des plans 1 à 3, raccords compris, calé sur la voix.
PYTHONPATH=outils python3 livres/04-dostoievski-crime-et-chatiment/recomposition/anim_1_3.py"""
import copy, io, math, sys, concurrent.futures as cf
from pathlib import Path
ICI = Path(__file__).resolve().parent
import numpy as np, resvg_py
from PIL import Image
import planches as Q, affiches as A
from matiere import matiere
from piece3d import piece3d
from affiches import L, p, el, g, clip, INK, CREAM, ET, _c

FPS, T1, T2, FIN = 15, 1.54, 4.32, 7.68
W, H = 1080, 1360
OUT = Path('out/anim-1-3')


def rampe(a, b, t):
    f = max(0., min(1., (t-a)/(b-a))); return f*f*(3-2*f)
def sort(a, b, t):
    f = max(0., min(1., (t-a)/(b-a))); return 1-(1-f)**3
S = lambda x: ET.tostring(x, encoding='unicode')
def mv(x, t): x.set('transform', t+' '+x.get('transform', ''))


SIL = (p('M724 238Q788 217 866 241L836 751L858 1480H672L712 866Z', INK, INK, 26*0+20)
       + p('M140 283Q410 408 675 327L936 307L950 615L713 634Q420 672 167 922Q60 631 140 283Z', INK, INK, 14))


def plan1(t):
    L(1, 0); z = copy.deepcopy(_c[1])
    noir = rampe(1.10, 1.40, t)
    fond = ''.join(S(x) for x in z[:144] if x.tag != 'filter' and not x.get('filter'))
    h = z[144]; o = next(x for x in h if x.tag == 'g')
    # le regard glisse vers nous, puis la paupière tombe
    gx = -46*(1-rampe(.28, .62, t))
    for i in (5, 6, 7): mv(o[i], f'translate({gx} {-.08*gx})')
    mv(o[3], f'translate(0 {16*rampe(.95, 1.16, t) - 8*rampe(.25, .6, t)*(1-rampe(.9, 1.1, t))})')
    k = 1 - .97*rampe(.98, 1.16, t)
    for i in range(4, 9): mv(o[i], f'translate(0 {590*(1-k)}) scale(1 {k})')
    bal = -3.2*(1-sort(0, .85, t))
    hache = f'<g transform="rotate({bal} 640 1500)">{S(h)}</g>'
    leve = lever(t) if t > 1.30 else ''
    return fond + p('M-10 -10H1100V1400H-10Z', INK, op=rampe(1.08, 1.36, t)) + leve + hache + g('rotate(13 778 536)', SIL, noir)


X, Y, R = 540, 664, 494            # la pièce tient entière dans le cadre
RAYON = lambda t: R*max(.001, sort(1.30, 2.05, t))
TOUR = lambda t: -70*(1-sort(1.30, 2.25, t))


def lever(t): return piece3d(X, Y, RAYON(t), 0, TOUR(t))


def plan2(t):
    s = p('M-10 -10H1100V1400H-10Z', INK) + g('', L(2, 1), .35*rampe(1.7, 2.2, t)*(1-rampe(3.7, 4.1, t)))
    coup = 3.62                                             # « idée » : la hache s'abat
    u = max(0, t-coup); bati = t >= coup
    arme = 9*rampe(2.75, 3.42, t)*(1-rampe(3.50, coup, t)) - 2.4*math.exp(-u*11)*math.cos(u*38)*bati
    choc = 13*math.exp(-u*9)*math.sin(u*48)*bati
    recul = 1 - .17*sort(1.50, 2.05, t)                     # la hache part à la taille du plan 1, puis recule avec la pièce
    axe = g(f'translate({X} {Y}) scale({recul:.4f}) translate({-X} {-Y}) rotate({arme} 600 1480) rotate(13 778 536)', SIL)
    bascule = 90*rampe(3.66, 3.98, t)
    if t < 3.90:
        r = RAYON(t)*(1+.02*math.sin(rampe(1.95, 2.35, t)*math.pi))
        q = rampe(2.15, 2.80, t); b = -900+1800*q; k = r/592
        eclat = g(f'scale({k:.4f})', clip('M0 -555A555 555 0 1 0 .1 -555Z', p(f'M{b-60} -640H{b+110}L{b-250} 640H{b-420}Z', CREAM) + p(f'M{b+140} -640H{b+176}L{b-184} 640H{b-220}Z', CREAM)), .85)
        # l'ombre de la hache est sur la face : elle se tourne avec elle
        return s + piece3d(X+choc, Y+choc*.5, r, bascule, TOUR(t), eclat) + axe
    # sur la tranche, la pièce part en roulant dans le couloir qui s'allume
    v = min(1, (t-3.90)/(T2-3.90)); f = v*v*(3-2*v)
    s += g('', couloir(T2), rampe(3.96, 4.28, t))
    r = R + (R3-R)*f
    return s + ombre3(X+(X3-X)*f, Y+(Y3-Y)*f + r, r, f) + piece3d(X+(X3-X)*f, Y+(Y3-Y)*f, r, bascule-7*f, 420*v*v)


# plan 3 : la pièce remonte tout le couloir et disparaît dans la porte, sur « l'arrêter »
HZ = 735; X3, SOL3, R3 = 560, 1330, 150; Y3 = SOL3-R3
XP, SOLP = 566, 902                                         # seuil de la porte
def ombre3(x, sol, r, op): return p(f'M{x-r*.13:.1f} {sol-r*.05:.1f}H{x+r*.13:.1f}L{x+r*.34:.1f} {sol+r*.95:.1f}H{x-r*.22:.1f}Z', INK, op=.42*op)


def couloir(t, piece=False):
    L(3, 0); z = copy.deepcopy(_c[3]); u = t-T2
    a = 7*math.sin(6.283*u/1.9)*math.exp(-u*.22)
    for x in z[89:]: mv(x, f'rotate({a} 541 0)')
    z[90].set('opacity', str(.88+.10*math.sin(t*17)*math.sin(t*5.3)))
    s = ''.join(S(x) for x in z if x.tag != 'filter')
    if not piece: return s
    entre = 6.42                                            # la pièce franchit le seuil
    # vitesse constante au sol : la perspective la ralentit à l'image
    n = min(1, u/(entre-T2)); z0, z1 = 1/(SOL3-HZ), 1/(SOLP-HZ)
    sol = HZ + 1/(z0+(z1-z0)*n**.92); k = (sol-HZ)/(SOL3-HZ)
    x = X3+(XP-X3)*n + 5*math.sin(n*11)*(1-n)
    r = R3*k; dans = rampe(entre-.10, entre+.34, t)
    r *= 1-.38*dans; sol -= 14*dans
    lueur = rampe(entre-.05, entre+.22, t)*(1-rampe(entre+.25, entre+1.0, t))
    # halo : la lumière de la porte avale la pièce
    piece_ = g('', ombre3(x, sol, r, 1) + piece3d(x, sol-r, r, 83+5*math.sin(n*9), 420+1500*n), 1-dans)
    s += piece_ + p('M519 598H614V894H519Z', '#fffaf0', op=.9*lueur) + p('M519 894H614L820 1400H300Z', CREAM, op=.38*lueur)
    q = 1 + .20*rampe(T2+.1, FIN+.6, t)
    return g(f'translate({XP} 860) scale({q:.4f}) translate({-XP} -860)', s)


plan3 = lambda t: couloir(t, True)


def image(i):
    t = i/FPS
    s = plan1(t) if t < T1 else plan2(t) if t < T2 else plan3(t)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{Q.riso.defs(3)}{A.TRAMES}{s}</svg>'
    im = Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg, width=W, height=H))).convert('RGB')
    Image.fromarray(matiere(np.asarray(im), i//3 % 3)).save(OUT/f'{i:04}.jpg', quality=96)


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob('*.jpg'): f.unlink()
    with cf.ProcessPoolExecutor(2) as ex: list(ex.map(image, range(int(FIN*FPS)), chunksize=8))
