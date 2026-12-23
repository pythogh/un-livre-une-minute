"""Livre 8 · tout l'épisode, 0 à 81 s, en temps absolu de la voix.
PYTHONPATH=outils python3 livres/08-huxley-le-meilleur-des-mondes/affiche/episode.py [début fin] | essai <instants>"""
import sys
from commun import *
from usine import usine
from enfance import enfance
OUT = 'out/huxley8'
CLES = ((16.11, 16.11, 1), (18.0, 17.55, .6), (19.4, 18.16, .35), (20.43, 18.43, .5))
def temps(t):
    """La phrase « Et à détester tout le reste. » a été ajoutée après coup : le plan 8 dure 2 s de plus, et tous les dessins gardent leur temps d'avant (celui des fichiers usine, enfance, suite…)."""
    if t <= CLES[0][0]: return t
    if t >= CLES[-1][0]: return t-2
    for (a, u, m), (b, v, n) in zip(CLES, CLES[1:]):
        if t <= b: h = b-a; q = (t-a)/h; return u*(2*q**3-3*q*q+1)+h*m*(q**3-2*q*q+q)+v*(3*q*q-2*q**3)+h*n*(q**3-q*q)
def dessin(t):
    t = temps(t)
    if t < 18.45: return usine(t)
    if t < 25.95: return enfance(t)
    from suite import suite
    return suite(t)
if __name__ == '__main__':
    A = sys.argv[1:]
    if A[:1] == ['essai']: rendre(dessin, OUT+'-essai', 0, 0, motifs=MOTIFS, instants=list(map(float, A[1:])))
    else: rendre(dessin, OUT, *(map(float, A[:2]) if len(A) > 1 else (0, 81)), motifs=MOTIFS)
