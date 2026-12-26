"""ESSAI du plan 2 : la route passe entre des talus de neige. La foule arrive de l'autre côté et franchit les crêtes : les têtes, les épaules, puis elle est là. Quatorze d'entre eux portent une pioche et une lanterne.
   Au plan 3 elle redescend derrière les crêtes ; les quatorze pioches restent plantées en haut, lanterne au pied. Personne ne sort du sol, personne ne s'efface.
   python3 livres/12-zola-germinal/affiche/essai_talus.py <dossier> [début fin]"""
import anim as A
from anim import *
from debut import pioche
# (distance, hauteur au bord de l'image, pas entre deux personnes, où sont les pioches : écart à la route en part de la largeur visible)
TALUS = [(23., 1.25, .42, ()), (14.5, 1.18, .42, (-.86, -.56, -.27, .30, .60, .88)), (8.2, .84, .42, (-.80, -.42, .46, .84)), (4.7, .44, .42, (-.78, -.44, .47, .80))]      # plus un talus est loin, plus il est haut : chaque pioche se détache sur la neige de derrière
ease = lambda u: u*u*(3-2*u)
BUSTE = .60                                                                    # ce qu'on voit de quelqu'un au-dessus de la crête, en hauteurs d'homme
def crete(i, X):
    Z, h, *_ = TALUS[i]; a = abs(X); u = max(0, a-.62)/(.20*Z); s_ = 1 if X > 0 else -1
    return h*(1-math.exp(-u*1.5))+.045*Z**.5*math.sin(X*7/Z**.8+i*2.1+s_)*min(1, u*2)+.02*math.sin(X*19/Z**.8+i)
def ecran(Z, X, Y): return 540+FO.KX*X/Z, F0+FO.KX*(FO.KY/FO.KX-Y)/Z
@functools.lru_cache(None)
def _talus(i, sg, n):
    """Un talus, d'un côté de la route : le dos à peine plus clair, le flanc, des plaques d'ombre et quelques mottes."""
    Z, h, *_ = TALUS[i]; r = random.Random(50+i*2+(sg > 0)); Xm = .66*Z+.8; X = [sg*(.56+(Xm-.56)*(k/46)**1.25) for k in range(47)]; C = [ecran(Z, x, crete(i, x)) for x in X]
    ton = lambda c: teinte(c, NUIT, .40*n); b = ecran(Z, 0, 0)[1]; bas = [(x, b+(5+16*min(1, abs(x-540)/300))*8/Z) for x, _ in C[::-1]]
    f0, f1, f2 = teinte(N[3], N[4], .15+.12*i), teinte(N[4], N[5], .10*i), FO.CLAIR; s = p(poly(C+bas), ton(f0)); H = lambda k: 943/Z*k
    if i == 3: s = p(poly(C+[(C[-1][0], 1420), (C[0][0], 1420)]), ton(f0)) if 0 else s
    s += p(poly(C+[(x, y+H(.035)+H(.05)*abs(math.sin(x/H(1.1)))) for x, y in C[::-1]]), ton(f2))
    for q in range(9):                                                         # les creux : de longues ombres qui suivent la pente
        x = sg*r.uniform(1., Xm*.95); y0 = crete(i, x); v = r.uniform(.25, .8)*y0; l = r.uniform(.25, .6)*(1+Z*.03); P0 = [(-l, 0), (-l*.3, .05), (l*.4, .03), (l, -.03), (l*.3, -.07), (-l*.5, -.05)]; s += clip(poly(C+bas), S([ecran(Z, x+u, y0-v+w+(crete(i, x+u)-y0)*.6) for u, w in P0], ton(f1), n=4))
    for q in range(int(10+Z)): x = sg*r.uniform(.8, Xm); y0 = crete(i, x); v = r.uniform(.12, .95)*y0; a = r.uniform(.012, .035); s += clip(poly(C+bas), p(FO.pli([ecran(Z, x+a*math.cos(k)*r.uniform(.8, 1.2), y0-v+a*.6*math.sin(k)) for k in (0, 1, 2, 3, 4, 5)], 3), ton(J[8])))
    return s
@functools.lru_cache(None)
def _derriere(i):
    """Ce qui est au-dessus de la crête : personne ne se voit au travers du talus."""
    Z = TALUS[i][0]; X = [-.7*Z+1.4*Z*k/160 for k in range(161)]; C = [(u, v+3) for u, v in (ecran(Z, x, crete(i, x)) for x in X)]; return poly(C+[(C[-1][0], -400), (C[0][0], -400)])
@functools.lru_cache(None)
def _gens(i):
    r = random.Random(700+i); Z, h, pas, PI = TALUS[i]; o = []
    for rang in (1, 0):                                                        # deux rangs : celui de derrière, un peu plus haut et en quinconce
        X = -.62*Z
        while X < .62*Z:
            x = X+r.uniform(-.09, .09)+rang*pas*.5
            if crete(i, x) > .42*h and abs(x) > .92 and (rang or all(abs(x-q*.573*Z) > .15 for q in PI)):
                T_, C_ = ouvrier(r.choice(GENRES[:9]), r); F = place(unary_union([C_, T_]).buffer(.6).simplify(.4), 0, 0, 1/190); o.append((x, F, rang, r.uniform(.94, 1.07), r.random(), r.random()))
            X += pas*r.uniform(.84, 1.02)
    for q in PI:                                                               # celui qui porte la pioche et la lanterne, juste à côté d'elle, du côté de la route
        T_, C_ = ouvrier(r.choice(GENRES[:6]), r); F = place(unary_union([C_, T_]).buffer(.6).simplify(.4), 0, 0, 1/190); o.append((q*.573*Z+(.20 if q < 0 else -.20), F, 0, 1.03, .3, .2))
    return o
@functools.lru_cache(None)
def _pio(i):
    r = random.Random(90+i); o = []
    for q in TALUS[i][3]: pioche(r); a = r.uniform(-7, 7); o.append((q*.573*TALUS[i][0], [scale(rotate(F, a, origin=(0, 0)), .66/140, .66/140, origin=(0, 0)) for F in pioche.formes], r.random()))
    return o
def monte(i, t, a): return ease(lin(t, 1.55+.20*i+.32*a, 2.50+.20*i+.32*a))      # la vague vient de la mine vers nous
def descend(i, t, b): return ease(lin(t, 3.34+.12*(3-i)+.26*b, 4.10+.12*(3-i)+.26*b))
def groupe(i, t):
    Z = TALUS[i][0]; e = FO.KX/Z; s = ''
    for x, F, rang, k, a, b in _gens(i):
        m = monte(i, t, a)*(1-descend(i, t, b))
        if m <= 0: continue
        pas_ = math.sin(t*9.2+a*40); y = crete(i, x)+(BUSTE+.10*rang)*m-BUSTE*(1-m)*.12+.012*pas_*(1 if m < 1 else .35); X_ = x+.10*(1-m)*(1 if x > 0 else -1); u, v = ecran(Z, X_, y)
        G = rotate(translate(scale(F, e*k, e*k, origin=(0, 0)), u, v+26/190*e*k), 1.6*pas_*(1-m)+1.1*math.sin(t*1.6+b*9), origin=(u, v+e)); s += G_(G, teinte(NUIT, N[7], .10+.05*rang) if i == 0 else NUIT)+lisere(G, 0, -max(1.1, .017*e), J[3] if i else J[4])
    return s
def outils_(i, t, n):
    """Les pioches et les lanternes : elles montent avec ceux qui les portent, et ne redescendent pas."""
    Z = TALUS[i][0]; e = FO.KX/Z; s = ''
    for x, (M_, F), a in _pio(i):
        m = monte(i, t, .3)
        if m <= 0: continue
        w = descend(i, t, .2); u, v = ecran(Z, x, crete(i, x)-.80*(1-m)+.10*(1-w)*m-.02); q = lambda G, c: G_(translate(scale(G, e, e, origin=(0, 0)), u, v), c); sg = 1 if x < 0 else -1; k = e*.0031*(1+.10*(1-w)); lx, ly = u+sg*e*mix(.17, .13, w), v-70*k+e*.02-(1-w)*e*.16; R = e*.20*(1+.03*math.sin(t*5+a*9))
        s += g('', halo(round(lx, 1), round(ly+34*k, 1), (R, R*.7), (J[5], J[3]), i), .34*m)+q(M_, '#2b2a22')+q(F, '#11181b')+lampe(round(lx, 1), round(ly, 1), round(k, 3), False)
    return s
def talus(t):
    d = avance(t); n = r_(t, T5-.8, T5+.8); s = ''
    for i, (Z, *_) in enumerate(TALUS):
        if Z-d < .75: continue
        q = (clip(_derriere(i), (groupe(i, t) if 1.5 < t < 4.8 else '')+outils_(i, t, n)) if t > 1.5 else '')+_talus(i, -1, round(n, 2))+_talus(i, 1, round(n, 2)); s += FO.vers(q, Z, d)
    return s
A.foule = talus; A.foule_et_lui = lambda t: talus(t)+lui(t)
if __name__ == '__main__':
    a = sys.argv[1:]; rendre(A.dessin, a[0], *(map(float, a[1:3]) if len(a) > 2 else (0, FIN)))
