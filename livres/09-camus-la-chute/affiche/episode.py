"""Livre 9, l'épisode entier : une seule fonction dessin(t), en temps de voix, raccords compris. Aucun fondu.
PYTHONPATH=outils python3 livres/09-camus-la-chute/affiche/episode.py [début fin | instants…]   →  out/chute-episode"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from jour import *
from nuit import *
from commun import _f
FIN = 77.64


def glisse(t, a, b, haut, bas, sens=1):
    """La caméra descend (sens 1) ou remonte (-1) d'une scène à l'autre : elles se suivent dans le même décor."""
    q = douce(a, b, t); return dep(0, -1360*q*sens, haut)+dep(0, 1360*(1-q)*sens, bas)
def cadre(s): return clip('M-6 -2H1086V1362H-6Z', s)


def dessin(t):
    if t < 4.0: return scene_arts(t)
    if t < 5.92: return plan3(t)
    if t < 6.42: return glisse(t, 5.92, 6.42, cadre(plan3(t)), cadre(plan4(t)))
    if t < 8.42: return plan4(t)+marches4(t, 1060)
    if t < 12.0: return scene_palais(t)[0]
    if t < 12.62:                                                     # l'auréole devient le soleil de la rue
        q = douce(12.0, 12.62, t); _, (x, y, r) = scene_palais(t); o = 1360*(1-q)
        X, Y, R, c = mix(x, 800, q), mix(y, 190, q), mix(r, 118, q), teinte(PA, RO, rampe(.15, .8, q))
        return dep(0, -1360*q, cadre(scene_palais(t, (X, Y+1360*q, R, c))[0]))+dep(0, o, cadre(scene_rue(t, (X, Y-o, R, c))))
    if t < 21.88: return scene_rue(t)
    if t < 27.15: return scene_salon(t)
    if t < 31.95: return scene_pont_loin(t)
    if t < 39.42: return scene_trottoir(t)
    if t < 39.86: return glisse(t, 39.42, 39.86, cadre(scene_trottoir(t)), cadre(scene_eau(t)))
    if t < 43.22: return scene_eau(t)
    if t < 43.72: return glisse(t, 43.22, 43.72, cadre(scene_eau(t)), cadre(scene_trottoir(t)), -1)
    if t < 48.62: return scene_trottoir(t)
    if t < 50.95: return scene_fenetre(t)
    if t < 52.95: return scene_amsterdam(t)
    if t < 57.05: return scene_bar(t)
    if t < 62.03: return scene_placard(t)
    if t < 69.22: return scene_bar(t)
    if t < 69.75:                                                     # le cône de la lampe s'ouvre : c'est le réverbère du pont
        q = _f(69.22, 69.75, t); q = q*q*(3-2*q); a = 900*q
        return scene_bar(t)+clip(f'M{418-a:.0f} {310-460*q:.0f}H{662+a:.0f}L{900+a:.0f} 1400H{180-a:.0f}Z', scene_retour(t))
    if t < 73.0: return scene_retour(t)
    if t < 73.48: return glisse(t, 73.0, 73.48, cadre(scene_retour(t)), cadre(scene_eau_lisse(t)))
    if t < 75.42: return scene_eau_lisse(t)
    if t < 75.92: return glisse(t, 75.42, 75.92, cadre(scene_eau_lisse(t)), cadre(scene_arts(t)), -1)
    return scene_arts(t)


if __name__ == '__main__':
    A = list(map(float, sys.argv[1:])); O = 'out/chute-episode'
    if len(A) == 2: rendre(dessin, O, A[0], A[1], MOTIFS)
    elif A: rendre(dessin, O, 0, 0, MOTIFS, A)
    else: rendre(dessin, O, 0, FIN+.1, MOTIFS)
