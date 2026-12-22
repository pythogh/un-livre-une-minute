"""Livre 7 · tout l'épisode, 0 à 79,6 s, en temps absolu de la voix.
PYTHONPATH=outils python3 livres/07-orwell-1984/affiche/episode.py [début fin]"""
import sys
from lot4 import *
if __name__ == '__main__':
    a, b = map(float, sys.argv[1:3]) if len(sys.argv) > 2 else (0, 79.6); rendre(dessin, OUT, a, b, motifs=MOT)
