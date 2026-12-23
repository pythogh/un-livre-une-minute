"""Livre 7 · plan 24 : 101, en grand, découpé dans le mur noir. Les chiffres s'allument un à un ; on passe par le zéro."""
from commun import *
from affiche import _f
CX, CY, RX, RY, EP = 540, 452, 172, 330, 74                     # le zéro : centre, rayons, épaisseur
def ov(x, y, a, b): return f'M{x-a:.2f} {y:.2f}a{a:.2f} {b:.2f} 0 1 0 {2*a:.2f} 0a{a:.2f} {b:.2f} 0 1 0 {-2*a:.2f} 0Z'
def un(x): return poly([(x-86, CY-RY+112), (x-20, CY-RY+8), (x+46, CY-RY+3), (x+44, CY+RY-58), (x+98, CY+RY-60), (x+97, CY+RY), (x-104, CY+RY+2), (x-104, CY+RY-58), (x-42, CY+RY-60), (x-41, CY-RY+128), (x-84, CY-RY+176)])
def allume(t, a): return 0. if t < a else rampe(a, a+.05, t)*(1-.55*rampe(a+.09, a+.12, t)*(1-rampe(a+.17, a+.24, t)))
QUAND = (55.62, 55.92, 56.22)


def chiffres(t, dedans=''):
    """Chaque chiffre est une ouverture : la lumière, et l'épaisseur du mur sur le bord gauche."""
    s = ''
    for i, x in enumerate((196, CX, 884)):
        l = allume(t, QUAND[i]); d = un(x) if i != 1 else ov(CX, CY, RX, RY); f = p(d, teinte('#0a2024', TF, l))+clip(d, g('translate(15 11)', p(d, teinte('#0e2a2f', PA, l))))
        if i == 1: n = ov(CX, CY, RX-EP, RY-EP); f += p(n, '#05080b')+clip(n, g('', dedans, l) if l < 1 else dedans)+tr(n, teinte('#0a2024', TF, l), 7)
        f = g('', f, round(rampe(55.35, 55.60, t), 3)) if t < 55.6 else f
        s += (lueur(x-150, CY-RY, 300, 2*RY, 170, 'gT', .75*l) if l > 0 else '')+f
    return s
def au_sol(t, yb):
    """La lumière des chiffres, couchée sur le sol."""
    s = ''
    for i, x in enumerate((196, CX, 884)):
        l = allume(t, QUAND[i])
        if l > 0: f = lambda X, v: (540+(X-540)*(1+.62*v), yb+v*330); s += p(poly([f(x-78, .02), f(x+78, .02), f(x+92, 1), f(x-92, 1)]), TF, op=.62*l)+p(poly([f(x-34, .05), f(x+40, .05), f(x+48, .9), f(x-44, .9)]), TU, op=.5*l)
    return s
