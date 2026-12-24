"""Livre 05, l'épisode entier, en temps de voix. Depuis la racine du dépôt :
PYTHONPATH=outils python3 livres/05-ionesco-rhinoceros/affiche/episode.py [début fin]  →  out/rhino-episode/0000.jpg…
Puis : python3 outils/decoupe.py rhinoceros out/rhino-episode"""
import sys
from commun import *
import lot1, lot2, lot3, lot4

def dessin(t): return next(m.dessin(t) for m, fin in ((lot1, 18.80), (lot2, 34.84), (lot3, 50.4), (lot4, 1e9)) if t < fin)

if __name__ == '__main__':
    a, b = map(float, sys.argv[1:3]) if len(sys.argv) > 2 else (0, 72.27); rendre(dessin, 'out/rhino-episode', a, b)
