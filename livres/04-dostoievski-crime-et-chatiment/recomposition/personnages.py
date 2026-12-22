"""Éléments récurrents de l'épisode : un seul dessin pour tous les plans.
bicorne() : 07, 25, 26a, 31 et tout nouveau plan. profil() : l'étudiant de profil (05, 06, 07, 31)."""
from planches import L, p, tr, el, g, poly, INK, OCRE, CREAM, _c
from affiches import lissage
RG = '#bc2332'

# bicorne porté « en bataille » : aile avant basse, sommet en dôme, cornes à hauteur des tempes ; (0, 0) = milieu du front
CORPS = [(-296, 34, 1), (-262, -4), (-206, -52), (-138, -116), (-66, -160), (0, -172), (66, -160), (138, -116), (206, -52), (262, -4), (296, 34, 1), (262, 44), (196, 26), (110, 6), (0, 0), (-110, 6), (-196, 26), (-262, 44)]


def bicorne():
    s = p(poly(lissage(CORPS)), INK)
    s += tr('M-262 8C-206 -36 -150 -92 -74 -122C-26 -138 26 -138 74 -122C150 -92 206 -36 262 8', OCRE, 5, .75)
    s += tr('M52 -126L70 -34', OCRE, 11) + el(76, -26, 29, 29, RG) + el(76, -26, 19, 19, CREAM) + el(76, -26, 9, 9, INK)
    return s


def profil(x, y, k):
    """La silhouette du 05 ; (x, y) = haut du crâne, k = agrandissement."""
    L(5, 0); d = _c[5][87][0].get('d')
    return g(f'translate({x} {y}) scale({k}) translate(-481 -714)', p(d, INK))
