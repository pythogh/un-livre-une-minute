"""Livre 7 · la chambre de Winston : un seul plan, pour les plans 3, 4 et 7.
Dos à la fenêtre, face à l'écran : le bureau est à gauche, dans le noir ; le lit de fer est à droite, la tête vers l'écran. La fenêtre est en face de l'écran.
Au 3, on regarde l'écran ; au 4, c'est l'écran qui regarde : tout est inversé. Au 7, vue du ciel, l'écran en haut (regard.py, mêmes meubles, mêmes couleurs).
x : à droite quand on fait face à l'écran ; h : hauteur ; d : distance au mur de l'écran, en mètres."""
from commun import *
LIT = (1.25, 2.30, 2.7, 4.6)                                   # x0, x1, tête, pied
BUREAU = (-2.90, -1.55, 2.6, 3.8)


def lit(P, face_ecran, dx=0.):
    """P(x, h, d) → point de l'image. face_ecran : on regarde vers l'écran, le pied du lit est devant nous."""
    x0, x1, a, b = LIT; x0 += dx; x1 += dx; q = lambda L, c, **k: p(poly([P(*m) for m in L]), c, **k); e = abs(P(1, 0, b)[0]-P(0, 0, b)[0])/170
    def barreaux(d, h):
        f = abs(P(1, 0, d)[0]-P(0, 0, d)[0])/170; t = lambda A, B, w: tr('M%.1f %.1fL%.1f %.1f' % (*P(*A), *P(*B)), NO, w*f)
        s = ''.join(t((x, 0, d), (x, h, d), 9) for x in (x0, x1))+t((x0, h, d), (x1, h, d), 9)+t((x0, .34, d), (x1, .34, d), 7)+''.join(t((mix(x0, x1, u), .34, d), (mix(x0, x1, u), h, d), 4) for u in (.25, .5, .75))
        return s+''.join(el(*(round(v, 1) for v in P(x, h+.03, d)), round(10*f, 1), round(10*f, 1), NO) for x in (x0, x1))
    tete, pied = barreaux(a, 1.02), barreaux(b, .80); c = x0                    # le côté que l'on voit : celui du milieu de la pièce
    s = q([(x0-.05, 0, a), (x1, 0, a), (x1, 0, b), (x0-.05, 0, b)], NO, op=.75)+(tete if face_ecran else pied)
    s += q([(c, .22, a), (c, .50, a), (c, .50, b), (c, .22, b)], PO)+q([(x0, .50, a), (x1, .50, a), (x1, .50, b), (x0, .50, b)], PA)
    m = mix(a, b, .34); n = mix(a, b, .43); s += q([(x0, .52, m), (x1, .52, m), (x1, .52, b), (x0, .52, b)], TF)+q([(c, .52, m), (c, .52, b), (c, .20, b), (c, .20, m)], TN)+q([(x0, .53, m), (x1, .53, m), (x1, .53, n), (x0, .53, n)], TC)+q([(c, .53, m), (c, .53, n), (c, .24, n), (c, .24, m)], '#7fbdbb')
    o = [(x0+.14, a+.12), (x1-.14, a+.12), (x1-.14, a+.50), (x0+.14, a+.50)]; s += q([(x, .53, d) for x, d in o], PO)+q([(x, .60, d) for x, d in o], '#ffffff')
    z = b if face_ecran else a; s += q([(x0, .22, z), (x1, .22, z), (x1, .51, z), (x0, .51, z)], TN if face_ecran else PO)
    return s+(pied if face_ecran else tete)


def bureau(P, face_ecran, dx=0.):
    """La table de bois noir, l'encrier et la chaise : une masse sombre, un seul filet de lumière sur l'arête. Le cahier n'y est pas : l'écran ne doit pas le voir."""
    x0, x1, a, b = BUREAU; x0 += dx; x1 += dx; q = lambda L, c, **k: p(poly([P(*m) for m in L]), c, **k); f = abs(P(1, 0, b)[0]-P(0, 0, b)[0])/170; t = lambda A, B, c, w: tr('M%.1f %.1fL%.1f %.1f' % (*P(*A), *P(*B)), c, w*f)
    xc = mix(x0, x1, .5); H = .76
    def chaise():
        d = b+.32; return ''.join(t((x, 0, e), (x, .46, e), '#07090d', 7) for x in (xc-.2, xc+.2) for e in (d-.2, d+.2))+q([(xc-.23, .47, d-.22), (xc+.23, .47, d-.22), (xc+.23, .47, d+.22), (xc-.23, .47, d+.22)], '#1b212c')+''.join(t((x, .46, d+.2), (x, 1.0, d+.2), '#07090d', 7) for x in (xc-.2, xc+.2))+q([(xc-.23, .80, d+.2), (xc+.23, .80, d+.2), (xc+.23, 1.0, d+.2), (xc-.23, 1.0, d+.2)], '#1b212c')
    z = b if face_ecran else a; s = '' if face_ecran else chaise()
    s += q([(x0, 0, a), (x1, 0, a), (x1, 0, b), (x0, 0, b)], '#05070a', op=.8)+q([(x1, 0, a), (x1, H, a), (x1, H, b), (x1, 0, b)], '#07090d')+q([(x0, 0, z), (x1, 0, z), (x1, H, z), (x0, H, z)], '#0b0d12')
    s += q([(x0, H, a), (x1, H, a), (x1, H, b), (x0, H, b)], '#161b25')+''.join(t((x0, H, mix(a, b, u)), (x1, H, mix(a, b, u)), '#232a36', 2) for u in (.25, .5, .75))+t((x1, H, a), (x1, H, b), TF, 4)+t((x0, H, z), (x1, H, z), '#39404d', 3)
    e = (x1-.28, mix(a, b, .35)); s += q([(e[0]-.06, H, e[1]), (e[0]+.06, H, e[1]), (e[0]+.06, H+.13, e[1]), (e[0]-.06, H+.13, e[1])], '#39404d')
    return s+(chaise() if face_ecran else '')
