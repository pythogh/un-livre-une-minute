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
    noir = rampe(1.02, 1.20, t)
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
    return fond + p('M-10 -10H1100V1400H-10Z', FOND3, op=rampe(1.02, 1.20, t)) + hache + g('rotate(13 778 536)', SIL, noir)


X, Y, R = 540, 664, 494            # la pièce tient entière dans le cadre
RAYON = lambda t: R*max(.001, sort(1.30, 2.05, t))
TOUR = lambda t: -70*(1-sort(1.30, 2.25, t))


def lever(t): return piece3d(X, Y, RAYON(t), 0, TOUR(t))


def plan2(t):
    from ombre import scene
    return scene(t)


# plan 3 : la cellule ouverte
FOND3 = '#d0142c'                                           # le rouge de la Neva, au 04
def plan3(t): return plan2(t)


def image(i):
    t = i/FPS
    s = plan1(t) if t < 1.20 else plan2(t) if t < 4.14 else plan3(t)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{Q.riso.defs(3)}{A.TRAMES}{s}</svg>'
    im = Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg, width=W, height=H))).convert('RGB')
    Image.fromarray(matiere(np.asarray(im), i//3 % 3)).save(OUT/f'{i:04}.jpg', quality=96)


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob('*.jpg'): f.unlink()
    with cf.ProcessPoolExecutor(2) as ex: list(ex.map(image, range(int(FIN*FPS)), chunksize=8))
