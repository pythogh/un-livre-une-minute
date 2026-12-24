"""Livre 10 · l'épisode : quel lieu, à quel moment. Les raccords sont dans passages.py."""
from place import *
import paris as PR, suite10 as S10, nuit10 as N10, passages as P
FILM = [(8.02, place14), (13.7, PR.paris), (14.95, P.bebe67), (19.1, PR.cloitre), (30.6, PR.nuit), (31.85, PR.bougie13), (41.95, S10.atelier), (46.5, S10.flacons), (51.98, S10.champs), (52.95, P.flacon23), (54.0, S10.arrestation), (54.86, P.jour24),
        (57.6, S10.goutte), (58.8, P.envol25), (60.55, S10.ciel25), (61.55, P.retour26), (67.7, S10.allee), (69.6, P.nuit2829), (70.7, N10.rue29), (72.0, P.feu2930), (84.0, N10.cimetiere), (99, N10.fin)]
def film(t):
    for fin_, f in FILM:
        if t < fin_: return f(t)
