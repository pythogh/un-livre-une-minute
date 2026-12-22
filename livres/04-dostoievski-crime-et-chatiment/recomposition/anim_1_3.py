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
    arme = 17*rampe(2.62, 3.36, t)*(1-max(0, min(1, (t-3.44)/(coup-3.44)))**2) - 5*math.exp(-u*8)*math.sin(u*22)*bati   # elle se lève haut, s'abat, et reste plantée
    choc = 13*math.exp(-u*9)*math.sin(u*48)*bati
    recul = 1 - .17*sort(1.50, 2.05, t)                     # la hache part à la taille du plan 1, puis recule avec la pièce
    s += maree(t)
    axe = g(f'translate({X} {Y}) scale({recul:.4f}) translate({-X} {-Y}) rotate({arme} 600 1480) rotate(13 778 536)', SIL)
    r = RAYON(t)*(1+.02*math.sin(rampe(1.95, 2.35, t)*math.pi))
    q = rampe(2.15, 2.80, t); b = -900+1800*q; h = r/592
    eclat = g(f'scale({h:.4f})', clip('M0 -555A555 555 0 1 0 .1 -555Z', p(f'M{b-60} -640H{b+110}L{b-250} 640H{b-420}Z', CREAM) + p(f'M{b+140} -640H{b+176}L{b-184} 640H{b-220}Z', CREAM)), .85)
    return s + piece3d(X+choc, Y+choc*.5, r, 0, TOUR(t), eclat) + axe


# plan 3 : la hache plantée dans la pièce se transforme en menottes, qui s'ouvrent toutes seules ; elles ne serviront pas
FOND3 = '#d0142c'                                           # le rouge de la Neva, au 04
def maree(t):
    """Après le coup, le rouge monte derrière la pièce ; au 04, il redescendra et ce sera la Neva."""
    y = 1400-1480*rampe(3.66, 5.0, t)
    if y > 1385: return ''
    v = 'L'.join(f'{x} {y+16*math.sin(x/120+5*t)+9*math.sin(x/61-7*t):.1f}' for x in range(-10, 1101, 15))
    return p(f'M-10 1400L{v}L1100 1400Z', FOND3)


def disque(t):
    """Une seule forme, de la pièce au soleil de Saint-Pétersbourg : centre, rayon."""
    a, b = rampe(4.4, 6.8, t), rampe(6.98, 7.90, t); m = lambda u, v, w: u+(v-u)*w
    r = m(R, 468, a)
    return m(X, 719, b), m(Y, 404, b), m(r, 217, b)


def plan3(t, fond=True):
    from menottes import paire
    x, y, r = disque(t); k = rampe(3.98, 5.08, t); u = max(0, t-5.42)
    ouvert = 34*(1-math.exp(-u*9)*math.cos(u*17)) if u > 0 else 0          # « personne » : le déclic
    tour = 7*math.sin(1.9*(t-4.3))*rampe(4.3, 5.0, t)*(1-rampe(6.5, 6.8, t)) + 180*rampe(6.72, 7.42, t)
    s = p('M-10 -10H1100V1400H-10Z', INK) + maree(t) if fond else ''
    if tour >= 90: return s + piece3d(x, y, r, tour, 0, el(0, 0, r, r, teinte('#c49a36', '#c9a227', rampe(7.0, 7.8, t))))
    q = rampe(5.9, 6.6, t); b = -900+1800*q; h = r/592       # un reflet passe sur la pièce, sous les menottes
    eclat = g(f'scale({h:.4f})', clip('M0 -555A555 555 0 1 0 .1 -555Z', p(f'M{b-60} -640H{b+110}L{b-250} 640H{b-420}Z', CREAM) + p(f'M{b+140} -640H{b+176}L{b-184} 640H{b-220}Z', CREAM)), .5) if 0 < q < 1 else ''
    return s + piece3d(x, y, r, abs(tour), 0, eclat + g(f'scale({r/494:.4f})', paire(k, ouvert, rampe(5.08, 5.36, t))))


def image(i):
    t = i/FPS
    s = plan1(t) if t < T1 else plan2(t) if t < 4.04 else plan3(t)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{Q.riso.defs(3)}{A.TRAMES}{s}</svg>'
    im = Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg, width=W, height=H))).convert('RGB')
    Image.fromarray(matiere(np.asarray(im), i//3 % 3)).save(OUT/f'{i:04}.jpg', quality=96)


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob('*.jpg'): f.unlink()
    with cf.ProcessPoolExecutor(2) as ex: list(ex.map(image, range(int(FIN*FPS)), chunksize=8))
