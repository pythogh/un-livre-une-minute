"""Les menottes du 03 : pendues à un clou, ouvertes, vides. Repère : (0, 0) = le clou."""
import math
from affiches import p, tr, el, g, INK, CREAM


def anneau(ouvert):
    """Une menotte, suspendue par (0, 0) : le boîtier, la branche fixe à gauche, la mâchoire à droite, ouverte autour de la charnière du bas."""
    cy, r = 208, 122; P = lambda a, q=r: (q*math.sin(math.radians(a)), cy-q*math.cos(math.radians(a)))
    arc = lambda a, b, q=r, sens=0: 'M%.1f %.1fA%d %d 0 0 %d %.1f %.1f' % (*P(a, q), q, q, sens, *P(b, q))
    s = tr('M0 -8V40', INK, 20) + el(0, -4, 17, 17, 'none', INK, 11)
    dents = ''.join(p('M%.1f %.1fL%.1f %.1fL%.1f %.1fZ' % (*P(a, r+12), *P(a+3, r+27), *P(a+8, r+12)), INK) for a in range(24, 88, 8))
    mach = tr(arc(180, 24), INK, 30) + dents + tr(arc(160, 100, r-3), CREAM, 5)
    s += g(f'rotate({ouvert:.1f} 0 {cy+r})', mach)
    s += tr(arc(-14, -180), INK, 42) + tr(arc(-62, -128, r+4), CREAM, 6)
    s += p('M-62 58Q-62 34 -40 34H40Q58 34 62 52L70 92Q72 112 52 114L-22 122Q-78 142 -84 128Q-62 108 -62 58Z', INK)
    s += el(-4, 68, 10, 10, CREAM) + p('M-8 70H0L4 94H-12Z', CREAM)
    return s + el(0, cy+r, 27, 27, INK) + el(0, cy+r, 8, 8, CREAM)


def chaine(x0, y0, x1, y1, n=4):
    s = ''; a = math.degrees(math.atan2(y1-y0, x1-x0)); d = math.hypot(x1-x0, y1-y0)/n
    for i in range(n):
        u = (i+.5)/n; X, Y = x0+(x1-x0)*u, y0+(y1-y0)*u
        s += g(f'translate({X:.1f} {Y:.1f}) rotate({a:.1f})', f'<rect x="{-d*.66:.1f}" y="-13" width="{d*1.32:.1f}" height="26" rx="13" fill="none" stroke="{INK}" stroke-width="10"/>' if i % 2 == 0 else tr(f'M{-d*.62:.1f} 0H{d*.62:.1f}', INK, 13))
    return s


def menottes(a, b, ouvert=(40, 34)):
    """a, b : balancement de chaque côté, en degrés."""
    s = ''
    for sg, bal, h, o in ((-1, a, 196, ouvert[0]), (1, b, 150, ouvert[1])):
        w = math.radians(sg*35-bal); x, y = h*math.sin(w)*1.18, h*math.cos(w)
        s += chaine(sg*6, 4, x, y) + g(f'translate({x:.1f} {y:.1f}) rotate({bal*1.5-sg*5:.2f}) scale({-sg*-1} 1)', anneau(o))
    return s + el(0, 0, 25, 25, INK) + el(-6, -7, 7, 7, CREAM)
