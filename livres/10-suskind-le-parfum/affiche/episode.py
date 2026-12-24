"""Livre 10, l'épisode entier : une seule fonction dessin(t), en temps de voix, raccords compris.
PYTHONPATH=outils python3 livres/10-suskind-le-parfum/affiche/episode.py [début fin | instants…]   →  out/parfum"""
import sys
sys.path[:0] = [__file__.rsplit('/', 1)[0], 'outils']
from base import *
import acte1, acte2, acte3
FIN, MOT = 87.8, MOTIFS


def dessin(t):
    if t < acte1.T9: return acte1.acte1(t)
    if t < 54.45: return acte2.acte2(t)
    return acte3.acte3(t)


if __name__ == '__main__':
    A = list(map(float, sys.argv[1:])); O = 'out/parfum'
    if len(A) == 2: rendre(dessin, O, A[0], A[1], MOTIFS)
    elif A: rendre(dessin, O, 0, 0, MOTIFS, A)
    else: rendre(dessin, O, 0, FIN+.1, MOTIFS)
