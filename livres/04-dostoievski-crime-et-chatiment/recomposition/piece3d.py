"""La pièce en volume : face, tranche épaisse et cannelée. lacet = 0 de face, 90 sur la tranche."""
import math
from planches import p, tr, el, g, INK, OCRE, CREAM
TRANCHE, OMBRE = '#8b6722', '#5d431b'


def face(r, debut=247, pas=12.6):
    s = el(0, 0, r, r, OCRE)
    s += f'<circle r="{r*.955:.1f}" fill="none" stroke="{INK}" stroke-width="{r*.05:.1f}" stroke-dasharray="{r*.012:.2f} {r*.0253:.2f}"/>'
    s += f'<circle r="{r*.878:.1f}" fill="none" stroke="{INK}" stroke-width="{r*.016:.1f}"/>'
    for i, c in enumerate('РУБЛЬ'):
        a = math.radians(debut-i*pas)
        s += g(f'translate({math.sin(a)*r*.735:.1f} {-math.cos(a)*r*.735:.1f}) rotate({debut-i*pas-180:.1f})',
               f'<text x="0" y="{r*.055:.0f}" text-anchor="middle" font-family="DejaVu Serif" font-weight="bold" font-size="{r*.155:.0f}" fill="{INK}">{c}</text>')
    return s


def piece3d(x, y, r, lacet=0., roule=0., dessus='', ep=.17):
    """dessus : dessin posé sur la face (reflet) ; ep : épaisseur / rayon ; roule : rotation propre, en degrés."""
    a = math.radians(lacet); c, k = max(abs(math.cos(a)), .004), abs(math.sin(a))
    e, rx = ep*r*k, r*c; xf, xb = e/2, -e/2
    s = ''
    if e > 1:
        s += p(f'M{xf:.1f} {-r:.1f}L{xb:.1f} {-r:.1f}A{rx:.1f} {r:.1f} 0 0 0 {xb:.1f} {r:.1f}L{xf:.1f} {r:.1f}Z', TRANCHE)
        # cannelures : elles défilent quand la pièce roule
        lo, li = '', ''
        for j in range(72):
            f = math.radians((j*5+roule) % 360)
            if math.cos(f) < .03: continue
            Y, X = r*math.sin(f), -rx*math.cos(f)
            lo += f'M{X+xb:.1f} {Y:.1f}L{X+xf:.1f} {Y:.1f}'
        s += p(lo, 'none', INK, max(1.2, r*.013))
        s += p(f'M{xb-rx*.98:.1f} {-r*.2:.1f}L{xf-rx*.98:.1f} {-r*.2:.1f}L{xf-rx*.7:.1f} {-r*.70:.1f}L{xb-rx*.7:.1f} {-r*.70:.1f}Z', CREAM, op=.38)
        s += p(f'M{xf:.1f} {r:.1f}L{xb:.1f} {r:.1f}L{xb-rx*.8:.1f} {r*.6:.1f}L{xf-rx*.8:.1f} {r*.6:.1f}Z', OMBRE, op=.6)
    s += g(f'translate({xf:.1f} 0) scale({c:.4f} 1)', g(f'rotate({roule:.1f})', face(r)) + dessus)
    if e > 1: s += f'<ellipse cx="{xf:.1f}" cy="0" rx="{rx:.1f}" ry="{r:.1f}" fill="none" stroke="{INK}" stroke-width="{max(1.5, r*.010):.1f}"/>'
    return g(f'translate({x:.1f} {y:.1f})', s)
