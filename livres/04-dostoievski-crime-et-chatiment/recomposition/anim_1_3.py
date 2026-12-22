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
OUT = Path(__import__("os").environ.get("SORTIE", "out/anim-1-3"))


def rampe(a, b, t):
    f = max(0., min(1., (t-a)/(b-a))); return f*f*(3-2*f)
def sort(a, b, t):
    f = max(0., min(1., (t-a)/(b-a))); return 1-(1-f)**3
S = lambda x: ET.tostring(x, encoding='unicode')
def teinte(a, b, k): return '#%02x%02x%02x' % tuple(round(int(a[i:i+2], 16)*(1-k)+int(b[i:i+2], 16)*k) for i in (1, 3, 5))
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
    s = p('M-10 -10H1100V1400H-10Z', INK) + g('', L(2, 1), .35*rampe(1.7, 2.2, t)*(1-rampe(3.55, 3.75, t)))
    coup = 3.62                                             # « idée » : la hache s'abat
    u = max(0, t-coup); bati = t >= coup
    arme = 9*rampe(2.75, 3.42, t)*(1-rampe(3.50, coup, t)) - 2.4*math.exp(-u*11)*math.cos(u*38)*bati
    choc = 13*math.exp(-u*9)*math.sin(u*48)*bati
    recul = 1 - .17*sort(1.50, 2.05, t)                     # la hache part à la taille du plan 1, puis recule avec la pièce
    k = rampe(3.84, 4.30, t)**1.5                           # puis elle s'en va par la droite ; derrière elle, tout est rouge
    if k > 0: s += p(f'M-10 -10H{-420+1900*k:.0f}L{-760+1900*k:.0f} 1400H-10Z', FOND3)
    axe = g(f'translate({1500*k:.1f} {-120*k:.1f}) rotate({24*k:.1f} 600 1480) translate({X} {Y}) scale({recul:.4f}) translate({-X} {-Y}) rotate({arme} 600 1480) rotate(13 778 536)', SIL)
    r = RAYON(t)*(1+.02*math.sin(rampe(1.95, 2.35, t)*math.pi))
    q = rampe(2.15, 2.80, t); b = -900+1800*q; h = r/592
    eclat = g(f'scale({h:.4f})', clip('M0 -555A555 555 0 1 0 .1 -555Z', p(f'M{b-60} -640H{b+110}L{b-250} 640H{b-420}Z', CREAM) + p(f'M{b+140} -640H{b+176}L{b-184} 640H{b-220}Z', CREAM)), .85)
    tour = 180*rampe(4.02, 4.52, t)                         # la pièce se retourne : son autre face est nue
    if tour < 90: return s + piece3d(X+choc, Y+choc*.5, r, tour, TOUR(t), eclat) + (axe if k < 1 else '')
    return s + piece3d(X, Y, r, tour, 0, el(0, 0, r, r, '#c49a36'))


# plan 3 : le disque de la pièce, et des menottes au clou, qui ne serviront pas
FOND3 = '#d0142c'                                           # le rouge de la Neva, au 04
def disque(t):
    """Une seule forme, de la pièce au soleil de Saint-Pétersbourg : centre, rayon."""
    a, b = rampe(4.40, 5.40, t), rampe(6.86, 7.86, t); m = lambda u, v, w: u+(v-u)*w
    x, y, r = 540, m(Y, 596, a), m(R, 418, a)-10*rampe(5.4, 6.9, t)
    return m(x, 719, b), m(y, 404, b), m(r, 217, b)


def pendues(t):
    """Les menottes tombent, la chaîne se prend au clou, elles se balancent, ouvertes et vides ; à la fin elles tombent hors de l'image."""
    from menottes import menottes
    if t < 4.42: return ''
    u = max(0, t-4.86); y = 318-1000*(1-min(1, (t-4.42)/.44)**2) + 26*math.exp(-u*7)*math.sin(u*24)
    y += 1500*max(0, (t-6.84)/.56)**2
    a = 1+7*math.exp(-u*1.3)*math.cos(u*4.6)+2.5*math.sin(2.2*t); b = -1+6*math.exp(-u*1.3)*math.cos(u*4.6-.35)+2.5*math.sin(2.2*t-.4)
    return g(f'translate(540 {y:.1f}) scale(1.04)', menottes(a, b)) if y < 1500 else ''


def plan3(t):
    x, y, r = disque(t)
    if t < 4.52: return plan2(t) + pendues(t)
    return p('M-10 -10H1100V1400H-10Z', FOND3) + el(x, y, r, r, '#c49a36') + pendues(t)


def image(i):
    t = i/FPS
    s = plan1(t) if t < T1 else plan2(t) if t < 4.32 else plan3(t)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{Q.riso.defs(3)}{A.TRAMES}{s}</svg>'
    im = Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg, width=W, height=H))).convert('RGB')
    Image.fromarray(matiere(np.asarray(im), i//3 % 3)).save(OUT/f'{i:04}.jpg', quality=96)


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob('*.jpg'): f.unlink()
    with cf.ProcessPoolExecutor(2) as ex: list(ex.map(image, range(int(FIN*FPS)), chunksize=8))
