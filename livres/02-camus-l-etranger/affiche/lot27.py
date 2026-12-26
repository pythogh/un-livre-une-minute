"""Livre 2 · 7, « et il ne pleure pas » : une pluie fine, en traits, partout sauf sur lui (idée A de plan7.py). Plus de grosses gouttes.
PYTHONPATH=outils python3 …/lot27.py [début fin | instants…]"""
from lot26 import *
import lot26 as L26, lot21 as L21, lot7 as L7
OUT = 'out/camus-lot27'
PL1, PL2 = '#8fb8ea', '#4f7fbd'
DEB, FIN = 14.98, 15.98                                      # le premier et le dernier trait qui entrent par le haut


@lru_cache(None)
def traits():
    """(loin, x, départ, longueur) : une grille un peu bousculée, pour que rien ne se colle."""
    r = random.Random(5); T = []; P = 1700
    for loin, pas, l in ((1, 44, 62), (0, 66, 112)):
        for i in range(-1, int(1080/pas)+2):
            for j in range(9): T.append((loin, i*pas+r.uniform(-.34, .34)*pas, (j+(.5 if i % 2 else 0)+r.uniform(0, .45))*P/9, l*r.uniform(.7, 1.15), r.random()))
    return T
def pluie7(t):
    X, Y, _ = L21.cadre(t); ye = min(1400, L7.eau_y7(t)); s = ''
    for loin, x, y0, L_, h in traits():
        v = 1350 if loin else 2000; y = (y0+v*t) % 1700; te = t-y/v; y -= L_; tete = y+L_
        if not DEB+.45*h < te < FIN: continue                  # chacun entre par le haut et va jusqu'en bas
        a, b = (L21.cadre(te+d)[0] for d in (0, 1))
        if min(a, b)-150 < x < max(a, b)+205: continue          # la bande où il reste au sec
        bas = Y+6 if loin else ye-4
        if y < bas: s += tr(f'M{x:.1f} {y:.1f}V{min(bas, tete):.1f}', PL2 if loin else PL1, 2.6 if loin else 4.2)
    f = rampe(15.45, 15.75, t)*(1-rampe(16.3, 16.6, t))
    if f > .02:                                                # l'eau rebondit à peine, sur le mur et sur la mer
        r = random.Random(9)
        for i in range(34):
            x, d = 14+(i % 17)*66+r.uniform(-20, 20), r.random(); q = (2.4*t+d) % 1; y = Y+3 if i < 17 else ye+16+22*d
            if not X-165 < x < X+225 and y < 1360: s += el(x, y, 4+15*q, 1.4+4*q, 'none', PL1, (3*(1-q)+.3)*f)
    return s
L21.pluie7 = pluie7


def episode(t): return L26.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, *A) if len(A) == 2 else rendre(episode, OUT, 0, 0, instants=A)
