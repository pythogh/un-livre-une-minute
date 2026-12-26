"""Livre 2 · 28 → 29 : un seul mouvement. La caméra va vers la fenêtre ; sa lumière déborde et devient la flaque. Autour, les parapluies s'ouvrent
par-dessus la prison jusqu'à la cacher, puis reprennent leur taille : la place mouillée est dessous. La lumière reste visible tout du long ; aucune transparence.
PYTHONPATH=outils python3 …/lot24.py [début fin | instants…]"""
from lot23 import *
import lot23 as L23, lot14 as L14
from affiche import _f
from lot4 import foule, parapluie
OUT = 'out/camus-lot24'
CACHE, FIN29 = 68.46, 68.97                                   # tout est couvert ; le plan 29 reprend


def raccord2829(t):
    k = douce(L14.FLAQUE, 68.62, t); X0, Y0, z0 = L14.vue27(t); z = zoom(z0, 3.5, k); X, Y = mix(X0, 560, k), mix(Y0, 690, k); r_ = rampe(68.50, 68.90, t); q = rampe(68.92, 69.30, t)
    if t < CACHE: s = fond(BN)+L14.ciel_loin(t)+L14.cam(X, Y, z, L14.rivage(t)+L14.prison(t))
    else: s = fond(BF)+pave29()
    f, e = rampe(68.08, 68.34, t), rampe(68.08, 68.46, t); P = []
    for a in np.linspace(0, 2*math.pi, 97)[:-1]:
        re = z*min(20/max(1e-6, abs(C(a))), 22.8/max(1e-6, abs(S(a)))); fl = 238*(1+.07*S(3*a+1+.6*t)+.05*S(5*a-.8*t)); q_ = mix(re, mix(z*24, fl, e)*(1 if e > 0 else 0)+(re if e <= 0 else 0), max(f, e)); P.append((X+q_*C(a), Y+q_*S(a)))
    s += p(poly(P), JA)
    if t < CACHE: s += L14.cam(X, Y, z, L14.petit(L14.fenetre27(t)))
    else:
        s += g('translate(548 790) scale(.29)', ombre(homme(t=t, vide=INK), .75, .62, INK))+g('translate(548 790) scale(-.29 .29)', homme(t=t, tete=2*S(2*t)))
    for i, (px, py, rr, a0, ph) in enumerate(foule()):
        d = math.hypot(px-560, py-690); u = 68.04+.16*(1-min(1, d/760))+.03*S(ph*3); s += parapluie(px+5*S(1.7*t+ph), py+5*C(1.4*t+ph), rr*mix(1.95, 1, r_), a0, sort(u, u+.24, t), INK if i % 5 else '#33405c', i, .10*S(1.1*t+ph))
    s += parapluie(mix(X-12, 800, q), mix(Y+26, 500, q), 128*mix(1, .82, q)*mix(1.12, 1, r_), .2, sort(68.20, 68.44, t), INK, 0, .5*q); r = random.Random(3)
    if t > 68.3:
        for i in range(120):
            a, b, w = r.uniform(0, 1080), r.uniform(0, 1360), (t*2.3+r.random()) % 1
            if math.hypot(a-560, b-690) > 262 and w < .8: s += goutte(a, b-26*(1-w), 9*(1.3-w), MER) if w < .6 else el(a, b, 26*(w-.6)*5, 26*(w-.6)*4, 'none', MER, 3)
    return s


def episode(t): return raccord2829(t) if L14.FLAQUE <= t < FIN29 else L23.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, *A) if len(A) == 2 else rendre(episode, OUT, 0, 0, instants=A)
