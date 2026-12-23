"""Livre 8 · tout l'épisode, 0 à 79 s, en temps absolu de la voix.
PYTHONPATH=outils python3 livres/08-huxley-le-meilleur-des-mondes/affiche/episode.py [début fin] | essai <instants>"""
import sys
from commun import *
from usine import usine
from enfance import enfance
from commun import PC, fond
OUT = 'out/huxley8'
def dessin(t):
    if t < 18.17: return usine(t, fond(PC) if t > 17 else '')
    if t < 27.0: return enfance(t)
    from suite import suite
    return suite(t)
if __name__ == '__main__':
    A = sys.argv[1:]
    if A[:1] == ['essai']: rendre(dessin, OUT+'-essai', 0, 0, motifs=MOTIFS, instants=list(map(float, A[1:])))
    else: rendre(dessin, OUT, *(map(float, A[:2]) if len(A) > 1 else (0, 79)), motifs=MOTIFS)
