"""Livre 3 · l'épisode entier : c'est lui qu'on lance.
PYTHONPATH=outils python3 livres/03-maupassant-le-horla/affiche/episode.py [début fin]   (environ 6 min pour tout)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lot3 import *
from lot4 import dessin4
import lot1
FIN = 80.5


def dessin(t):
    for a, b in ((3.8, 12.6), (30.02, 31.5), (56.08, 59.7), (65.26, 69.02), (70.42, 78.0)):
        if a <= t < b: return dessin4(t)
    for a, b, f in ((20.07, 23.24, dessin2), (27.24, 30.02, dessin2), (38.92, 47.46, dessin2), (47.46, 62.16, dessin3), (65.26, 99, dessin3)):
        if a <= t < b: return f(t)
    return lot1.dessin(t)


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]] or [0, FIN]; rendre(dessin, 'out/horla-episode', *A)
