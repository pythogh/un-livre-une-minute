"""Livre 7 · plans 4 → 5 et 5 : le journal se déroule devant l'écran ; ensuite, il reste de face (page5, dans lot1.py).
Unités : les pixels de la page vue de face ; y vers le haut dans l'espace."""
from volume import *
from affiche import _f, W as LW, H as LH


DEFS = '<defs><linearGradient id="pliH" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14171f" stop-opacity="0"/><stop offset=".49" stop-color="#14171f" stop-opacity=".15"/><stop offset=".51" stop-color="#fff" stop-opacity=".10"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><linearGradient id="pliV" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#14171f" stop-opacity="0"/><stop offset=".49" stop-color="#14171f" stop-opacity=".13"/><stop offset=".51" stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><linearGradient id="jour" x1="0" y1="0" x2="1" y2=".9"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".55" stop-color="#14171f" stop-opacity="0"/><stop offset="1" stop-color="#14171f" stop-opacity=".30"/></linearGradient></defs>'
def plis():
    """La page a été pliée : trois plis marqués, et la lumière vient d'en haut à gauche."""
    r = lambda x, y, w, h, c, o=1.: p(f'M{x} {y}h{w}v{h}h{-w}Z', f'url(#{c})', op=o)
    return r(-400, 390, 2000, 180, 'pliH')+r(-400, 1010, 2000, 180, 'pliH', .8)+r(430, -400, 200, 2300, 'pliV')+r(-400, -400, 2000, 2300, 'jour')


def deroule(t, a, b, chambre, page):
    """Le papier descend devant l'écran, encore en rouleau ; le rouleau maigrit, touche le bas et s'en va."""
    k = _f(a, b, t); e = k*k*(3-2*k)*.55+k*.45; R = mix(150, 62, e); yr = mix(-190, 1360+260, e)
    f = lambda y0, y1, c, **q: p(f'M-200 {y0:.1f}H1300V{y1:.1f}H-200Z', c, **q); s = chambre+f(yr, yr+R*3.2, 'url(#ombreR)', op=min(1, k*6))
    q = clip(f'M-200 -500H1300V{yr:.1f}H-200Z', page+f(yr-420, yr, 'url(#creuxR)', op=1-_f(.72, 1, k)))
    T = (('#5d6562', 1), ('#8b938f', .90), ('#b9bfb8', .76), ('#d3d6cc', .56), (PA, .34), ('#ffffff', .12)); o = -.18
    q += f(yr-R, yr+R, T[0][0])+''.join(f(yr+R*(o*(1-w)*1.6-w), yr+R*(o*(1-w)*1.6+w), c) for c, w in T[1:])
    q += ''.join(f(yr+R*math.sin(h+t*9)-1.2, yr+R*math.sin(h+t*9)+1.6, '#8b938f', op=.55*max(0, math.cos(h+t*9))) for h in np.linspace(0, math.tau, 9)[:-1])      # les lignes imprimées défilent sur le rouleau
    return s+q                                                  # bien droit du début à la fin : arrivée, la page est déjà celle du plan 5
DEFS += '<defs><linearGradient id="ombreR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05080b" stop-opacity=".78"/><stop offset="1" stop-color="#05080b" stop-opacity="0"/></linearGradient><linearGradient id="creuxR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14171f" stop-opacity="0"/><stop offset=".7" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#14171f" stop-opacity=".45"/></linearGradient></defs>'
