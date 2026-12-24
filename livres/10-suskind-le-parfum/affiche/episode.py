"""Livre 10, l'épisode entier : une seule fonction dessin(t), en temps de voix, raccords compris. Un seul fondu : la lumière.
PYTHONPATH=outils python3 livres/10-suskind-le-parfum/affiche/episode.py [début fin | instants…]   →  out/parfum"""
import sys
sys.path[:0] = [__file__.rsplit('/', 1)[0], 'outils']
from base import *
import place, paris, nuit, grasse, fin as F
FIN, MOT = 87.8, MOTIFS


def dessin(t):
    if t < 8.95: return place.scene_place(t)
    if t < 14.3: return paris.scene_marche(t)
    if t < 34.42: return nuit.scene_nuit(t)
    if t < 54.32: return grasse.scene_grasse(t)
    return F.scene_fin(t)


if __name__ == '__main__':
    A = list(map(float, sys.argv[1:])); O = 'out/parfum'
    if len(A) == 2: rendre(dessin, O, A[0], A[1], MOTIFS)
    elif A: rendre(dessin, O, 0, 0, MOTIFS, A)
    else: rendre(dessin, O, 0, FIN+.1, MOTIFS)
