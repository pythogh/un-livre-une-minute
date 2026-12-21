"""Éléments récurrents de l'épisode : un seul dessin pour tous les plans.
bicorne() : 07, 25, 26a, 31 et tout nouveau plan. BUSTE : l'étudiant de dos (07). profil() : l'étudiant de profil (05, 31)."""
from planches import L, p, tr, el, g, poly, INK, OCRE, CREAM, _c
from affiches import lissage
RG = '#bc2332'

# l'étudiant de dos : mèches en bataille, col relevé, épaules étroites
BUSTE = [(222, 1400, 1), (232, 1250), (252, 1120), (300, 1040), (372, 998), (424, 972), (430, 930, 1), (446, 944), (452, 916), (438, 886), (430, 858), (418, 852), (411, 824), (420, 806), (430, 812),
         (426, 770), (436, 728), (462, 700), (478, 706, 1), (488, 686), (512, 692, 1), (530, 690), (552, 712), (562, 706, 1), (570, 748), (566, 790), (564, 812), (575, 806), (583, 824), (576, 852), (563, 860),
         (554, 890), (540, 918), (546, 944), (562, 928, 1), (570, 972), (622, 998), (694, 1040), (742, 1120), (762, 1250), (772, 1400, 1)]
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
