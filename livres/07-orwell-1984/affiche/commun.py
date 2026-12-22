"""Livre 7 · palette et dessins uniques de l'épisode."""
import random, math
from affiche import *
TU, VE, NO, PA = '#35b3b5', '#d8371f', '#14171f', '#eef0ea'
TF, TN, TC, VF = '#1f7f84', '#10474d', '#a9dcda', '#96230f'
VN, PO = '#4a140c', '#d3d6cc'                                  # vermillon nuit, papier à l'ombre


def sym(R): return R+[(-q[0],)+tuple(q[1:]) for q in R[::-1]]


def winston(ruban=False, c=NO, cheveux=PA):
    """ruban : le ruban rouge de Julia noué au poignet. De dos, voûté, combinaison, cheveux très clairs. Pieds en (0, 0), 400 de haut."""
    corps = [(16, -330), (50, -318), (74, -286), (82, -215), (80, -158), (68, -146), (60, -160), (58, -140), (60, -70), (56, -12, 1), (62, 0, 1), (10, 0, 1), (8, -70), (0, -140)]
    s = p(poly(lissage(sym(corps[:-1])[:13]+[(0, -146, 1)]+sym(corps[:-1])[13:], 8)), c)
    s += p('M-13 -336H13V-312H-13Z', c)+el(-29, -350, 6, 10, c)+el(27, -350, 6, 10, c)
    s += p('M-28 -352C-34 -386 -16 -400 2 -398L12 -404L14 -395C28 -390 31 -372 26 -350C24 -338 20 -330 14 -326Q0 -318 -15 -326C-22 -330 -26 -338 -28 -352Z', cheveux)
    s += tr('M-54 -196Q0 -188 54 -196', TF if c == NO else c, 4)                 # ceinture de la combinaison
    s = s+(p('M57 -186L88 -190L89 -168L57 -166Z', VE)+p('M74 -172C96 -150 80 -122 98 -92L84 -98L76 -84C66 -118 78 -140 64 -168Z', VE) if ruban else '')
    return g('scale(.9 1)', s)                                          # frêle


def oiseau(k=0, c=VE):
    """Trait de plume qui vole ; k = position des ailes, de 0 (hautes) à 1 (basses)."""
    a = mix(-128, 40, k); b = mix(-104, 62, k)
    return p(f'M-190 {a+20:.0f}C-150 {a-14:.0f} -70 {a*.35-20:.0f} -22 -8C-8 -26 14 -30 30 -20L62 -10L32 0C70 {b*.3:.0f} 130 {b*.75:.0f} 178 {b:.0f}C140 {b*.62+30:.0f} 84 46 26 34C6 44 -24 46 -58 66C-46 44 -44 34 -36 24C-84 14 -140 {a*.5+10:.0f} -190 {a+20:.0f}Z', c)


# ------------------------------------------------------------ encres : trames de points et hachures
def _pts(i, c, pas, r, a=22): return f'<pattern id="{i}" width="{pas}" height="{pas}" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><circle cx="{pas/2}" cy="{pas/2}" r="{r}" fill="{c}"/></pattern>'
def _hac(i, c, pas, e, a): return f'<pattern id="{i}" width="{pas}" height="{pas}" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><rect width="{e}" height="{pas}" fill="{c}"/></pattern>'
MOTIFS = trames(NO)+'<defs>'+''.join(_pts(f'c{k}', TF, 13, r) for k, r in enumerate((1.6, 2.6, 3.7, 4.9, 6.0)))+''.join(_pts(f'l{k}', TC, 12, r) for k, r in enumerate((1.4, 2.3, 3.3)))+_hac('hn', NO, 10, 4.5, -38)+_hac('hf', '#0a0c11', 9, 4, 52)+_hac('ht', TN, 10, 4, -38)+_hac('hr', VF, 9, 4, -38)+_pts('pr', VE, 11, 3.1)+_pts('lh', TU, 11, 2.7)+'</defs>'


def carre(x, y, w, h, c, **k): return p(f'M{x} {y}h{w}v{h}h{-w}Z', c, **k)
