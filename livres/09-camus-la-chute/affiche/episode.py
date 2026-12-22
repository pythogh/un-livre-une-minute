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
    if t < 8.35: return X.plan4(t)
    if t < 12.0: return X.scene_enfilade(t)
    if t < 12.75: return passage(t)
    if t < 21.62: return X.scene_phares(t)
    if t < 27.42: return X.scene_chambre(t)
    if t < 28.1: return souvenir(t)
    if t < 39.52: return X.scene_pont(t)
    if t < 39.92: return glisse(t, 39.52, 39.92, cadre(X.scene_pont(t)), cadre(scene_eau(t)))
    if t < 43.22: return scene_eau(t)
    if t < 43.72: return glisse(t, 43.22, 43.72, cadre(scene_eau(t)), cadre(X.scene_seul(t)), -1)
    if t < 48.45: return X.scene_seul(t)
    if t < 50.95: return scene_fenetre(t)
    if t < 52.95: return scene_amsterdam(t)
    if t < 57.05: return X.scene_bar(t)
    if t < 62.45: return scene_placard(t)
    if t < 66.6: return X.scene_bar(t)
    if t < 69.75: return X.scene_lampe(t)
    if t < 73.0: return X.scene_seul(t, 0)
    if t < 73.48: return glisse(t, 73.0, 73.48, cadre(X.scene_seul(t, 0)), cadre(scene_eau_lisse(t)))
    if t < 75.42: return scene_eau_lisse(t)
    if t < 75.92: return glisse(t, 75.42, 75.92, cadre(scene_eau_lisse(t)), cadre(scene_arts(t)), -1)
    return scene_arts(t)


def passage(t):
    """6 → 7 : il ne bouge pas. Le soir tombe, le soleil derrière lui s'écarte en deux phares."""
    q = douce(12.0, 12.75, t); n = rampe(12.0, 12.32, t); s = X.enfilade(t, 1, n)
    if n >= 1: s = X.phares(t, rampe(.42, 1, q))
    x, y = 540, X.HOR; r = mix(150, 42, q)
    s += clip('M-20 -20H1100V%.0fH-20Z' % mix(persp(760, X.HOR, 1.72)(0, 0, 23.4-1.25*3.65-2.6*rampe(10.8, 12.3, 12.0))[1], 1500, rampe(0, .4, q)), ''.join(el(x+sg*178*q, mix(y, 640, q), r*mix(1, 1.35, rampe(.6, 1, q)), r*mix(1, 1.35, rampe(.6, 1, q)), RO if q > .6 else PA)+el(x+sg*178*q, mix(y, 640, q), r, r, PA) for sg in (-1, 1)))
    return s+X.lui_phares(t, q)


def souvenir(t):
    """13 → 14 : le double rouille devient le cône de lumière du réverbère, puis la nuit s'éclaire autour."""
    q = douce(27.42, 27.98, t); k = rampe(27.7, 28.1, t); s = X.scene_pont(t, k) if k > 0 else fond(X.NU)
    if k < 1:
        F, cz = 900, X.marche(t); b, _ = X.bobs(t); P0 = persp(F, 520+b, 1.62); z = X.ZELLE+.9-cz; e = F/z*4/700; Xl, Y = P0(2.55, 1.02, z); A = P0(-.54, 0, z); B = P0(2.3, 0, z)
        cone_ = contour([(Xl-14*e, Y-600*e), (Xl+14*e, Y-600*e), (B[0], B[1]), (A[0], A[1])], 60)
        S_ = 2.2*1.03*2.15; bu = contour([(540+a*S_, 640+2.2*1.03*930-h*S_) for a, h in [(-w, h) for h, w in OMB]+[(w, h) for h, w in OMB[::-1]]], 60); s += p(poly(mix(bu, cone_, q)), RO, op=1-rampe(.6, 1, k)*.7)
    return s


if __name__ == '__main__':
    A = list(map(float, sys.argv[1:])); O = 'out/chute-episode'
    if len(A) == 2: rendre(dessin, O, A[0], A[1], MOTIFS)
    elif A: rendre(dessin, O, 0, 0, MOTIFS, A)
    else: rendre(dessin, O, 0, FIN+.1, MOTIFS)
