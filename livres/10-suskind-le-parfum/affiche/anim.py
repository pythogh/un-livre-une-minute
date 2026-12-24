"""Livre 10, cinquième version · l'épisode entier : dessin(t), en temps de voix, raccords compris.
PYTHONPATH=outils python3 livres/10-suskind-le-parfum/affiche/anim.py [début fin | instants…]   →  out/parfum5"""
import sys
sys.path[:0] = [__file__.rsplit('/', 1)[0], 'outils']
from lum import MOT
import base
from film1 import film1
try: from film2 import film2
except ImportError: film2 = None
FIN = 87.8
def dessin(t): return film1(t) if t < 34.05 else film2(t)
def image(svg): return base.image(svg, MOT)
if __name__ == '__main__':
    from affiche import rendre
    A = list(map(float, sys.argv[1:])); O = 'out/parfum5'
    if len(A) == 2: rendre(dessin, O, A[0], A[1], MOT)
    elif A: rendre(dessin, O, 0, 0, MOT, A)
    else: rendre(dessin, O, 0, FIN+.1, MOT)
