"""Livre 10, sixième version · l'épisode entier : dessin(t), en temps de voix.
PYTHONPATH=outils python3 livres/10-suskind-le-parfum/affiche/anim.py [début fin | instants…]   →  out/parfum6"""
import sys
sys.path[:0] = [__file__.rsplit('/', 1)[0], 'outils']
from lum import MOT
import base
from film import film as dessin
FIN = 87.8
def image(svg): return base.image(svg, MOT)
if __name__ == '__main__':
    from affiche import rendre
    A = list(map(float, sys.argv[1:])); O = 'out/parfum6'
    if len(A) == 2: rendre(dessin, O, A[0], A[1], MOT)
    elif A: rendre(dessin, O, 0, 0, MOT, A)
    else: rendre(dessin, O, 0, FIN+.1, MOT)
