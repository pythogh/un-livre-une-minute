"""Livre 10 · l'épisode : quel lieu, à quel moment. Les coupes franches tombent sur un même rond ou un même objet, à la même place."""
from place import *
import paris as PR, suite10 as S10, nuit10 as N10
def film(t):
    if t < 8.02: return place14(t)                                                # 1 à 4, puis on lève les yeux
    if t < 14.2: return PR.paris(t)                                               # 5, 6
    if t < 19.1: return PR.cloitre(t)                                             # 7, 8
    if t < 30.6: return PR.nuit(t)                                                # 9 à 12
    if t < 31.85: return PR.bougie13(t)                                           # 13
    if t < 41.95: return S10.atelier(t)                                           # 14 à 18
    if t < 46.5: return S10.flacons(t)                                            # 19
    if t < 52.4: return S10.champs(t)                                             # 20 à 22
    if t < 54.3: return S10.arrestation(t)                                        # 23
    if t < 58.2: return S10.goutte(t)                                             # 24
    if t < 61.0: return S10.ciel25(t)                                             # 25
    if t < 68.95: return S10.allee(t)                                             # 26 à 28, puis on lève les yeux
    if t < 71.42: return N10.rue29(t)                                             # 29, puis on les baisse
    if t < 84.0: return N10.cimetiere(t)                                          # 30 à 34
    return N10.fin(t)                                                             # 35
