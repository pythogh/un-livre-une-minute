"""Livre 8 · les comprimés du 25."""
from commun import *


# ------------------------------------------------------------ 25 · chaque comprimé : instant du jet, dérive, tournoiement
A25 = 55.25
def _pluie():
    """Chaque comprimé : instant du jet, dérive, tournoiement, et la place de lampe qu'il rejoindra."""
    r = random.Random(12); out = []
    for i in range(150):
        t0 = A25+.02+1.35*(i/150)**.9; out.append(dict(t0=t0-.35, x=1.55+r.uniform(-.14, .2), vx=r.gauss(-.5, .62), vz=-r.uniform(.3, 1.75), v0=r.uniform(-1.4, .6), w=r.uniform(3, 9)*r.choice((-1, 1)), a=r.uniform(0, 6), b=r.uniform(-1, 1), k=None))
    return out
PLUIE = _pluie()
