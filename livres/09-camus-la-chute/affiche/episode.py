"""Livre 9, l'épisode entier : une seule fonction dessin(t), en temps de voix, raccords compris. Aucun fondu.
PYTHONPATH=outils python3 livres/09-camus-la-chute/affiche/episode.py [début fin | instants…]   →  out/chute-episode"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from jour import *
from nuit import *
import noir as X
from noir import persp
from commun import _f
FIN = 77.64


def glisse(t, a, b, haut, bas, sens=1):
    """La caméra descend (sens 1) ou remonte (-1) d'une scène à l'autre : elles se suivent dans le même décor."""
    q = douce(a, b, t); return dep(0, -1360*q*sens, haut)+dep(0, 1360*(1-q)*sens, bas)
def cadre(s): return clip('M-6 -2H1086V1362H-6Z', s)


def dessin(t):
    if t < 4.0: return scene_arts(t)
    if t < 5.92: return plan3(t)
    if t < 6.42: return glisse(t, 5.92, 6.42, cadre(plan3(t)), cadre(X.plan4(t)))
    if t < 7.75: return X.plan4(t)
    if t < 8.75: return X.pilier(t, X.plan4(t), X.enfilade(t))
    if t < 11.95: return X.enfilade(t)
    if t < 13.52: return X.scene_palais(t)
    if t < 15.40: return X.scene_traverse(t)
    if t < 20.44: return X.scene_lunettes(t)
    if t < 24.76: return X.scene_salle(t)
    if t < 28.25: return X.scene_miroir(t)
    if t < X.TV: return X.scene_pont(t)
    if t < 39.62: return X.vers_eau(t)
    if t < TR: return scene_eau(t)                                     # coupe nette sur le bruit d'eau
    if t < 49.85: return X.scene_seul(t)                             # le dernier rond devient le parapluie, l'eau devient le sol du pont
    if t < 50.15: return scene_fenetre(t)                              # même façade, même cadre : la caméra du pont vient d'y arriver
    if t < 54.4: return scene_depart(t, scene_fenetre, X.scene_bar)
    if 56.35 < t < 57.75: q = douce(56.35, 57.75, t); return fond(X.NU)+(dep(0, -1700*q, X.scene_bar(t)) if q < .85 else '')+dep(0, 1700*(1-q), cadre(scene_placard(t)))   # la caméra descend sous la table ; dans le même noir, une torche s'allume
    if t < 57.0: return X.scene_bar(t)
    if t < 62.5: return scene_placard(t)
    if t < 66.6: return X.scene_bar(t)
    if t < 69.75: return X.scene_lampe(t)
    if t < 75.2: return X.scene_seul(t, 0)
    if t < 76.1: return X.scene_aube(t, scene_arts)
    return scene_arts(t)


if __name__ == '__main__':
    A = list(map(float, sys.argv[1:])); O = 'out/chute-episode'
    if len(A) == 2: rendre(dessin, O, A[0], A[1], MOTIFS)
    elif A: rendre(dessin, O, 0, 0, MOTIFS, A)
    else: rendre(dessin, O, 0, FIN+.1, MOTIFS)
