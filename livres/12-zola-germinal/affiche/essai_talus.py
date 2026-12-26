"""ESSAI du plan 2 : la route passe entre des talus de neige. La foule arrive des deux côtés, à pied, de profil, en longeant les talus (la marche validée de outils/marche.py) ; elle s'arrête au bord de la route, tournée vers Étienne. Quatorze d'entre eux portent une pioche et une lanterne.
   Au plan 3 ils se retournent et repartent par où ils sont venus ; les quatorze pioches restent plantées, lanterne au pied. Personne ne monte du sol, personne ne s'efface.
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
def femme(q, c):
    """La marcheuse : fichu noué, châle, jupe longue ; les bras de la marche."""
    return W_.manches(q, c)+S([(-3, -114), (-9, -108), (-11, -94), (-9, -76), (-14, -52), (-21, -22, 1), (13, -20, 1), (10, -52), (7.5, -76), (9, -94), (7, -107), (3, -114)], c)+S([(-7, -108), (-11, -118), (-10, -130), (-3, -137.5), (5, -136), (9, -130), (9.4, -126), (11.6, -122, 1), (9, -120.6), (8.6, -115), (3, -110), (-2, -107)], c)+S([(-8, -116), (-15, -110), (-17, -103), (-9, -108)], c)
def homme_(q, c):
    """Le marcheur de la série, avec une vraie casquette de mineur : large, plate, la visière en avant ; épaules et col d'une veste."""
    return W_.manteau(q, c)+g(f"rotate({q['tete']:.2f} 0 -112) translate({-3*q['face']:.1f} 0) scale({1-.18*q['face']:.2f} 1)", S([(-10.6, -126), (-13, -133), (-9, -140.5), (1, -143), (10, -139), (13.6, -132.6), (21, -128.6, 1), (19.6, -126, 1), (10, -127.6), (0, -126)], c))+S([(-15, -108), (-9, -113), (5, -112), (12, -106), (15, -94), (11, -80), (-14, -80), (-18, -94)], c)
@functools.lru_cache(4000)
def passant(sexe, ph, m, c, face=0.):
    """Quelqu'un de profil, tourné vers la droite, à la phase ph (sur 24) de la marche validée ; m : 1 il marche, 0 il est arrêté. Unité : 138 = debout."""
    cyc = ph/24*2 if False else ph/24; co = (lambda q: femme(q, c)) if sexe else (lambda q: homme_(q, c)); return W_.figure(W_.JOINT+cyc, co, c, 1., pose=.55*(1-m), face=face)
@functools.lru_cache(None)
def _gens(i):
    r = random.Random(700+i); Z, h, pas, PI = TALUS[i]; o = []
    for sg in (-1, 1):
        for rang in (1, 0):
            X = .92+rang*.12
            while X < .62*Z+1.6:
                x = sg*(X+r.uniform(-.07, .07))
                if crete(i, x) > .42*h and (rang or all(abs(x-q*.573*Z-(.17 if q > 0 else -.17)) > .16 for q in PI)): o.append((x, r.random() < .24, rang, r.uniform(.93, 1.05), r.random(), r.random()))
                X += pas*r.uniform(.60, .84)
    for q in PI: o.append((q*.573*Z+(.17 if q > 0 else -.17), False, 0, 1.02, .5, .45))      # celui qui la porte, juste derrière elle
    return sorted(o, key=lambda q: (-q[2], q[5]))
DEB, ARR = (.30, .60, .85, 1.15), (3.05, 3.10, 3.12, 3.15)                      # les plus loin partent les premiers
TOT = lambda i: .60*TALUS[i][0]+.35
def trajet(i, t, a, b):
    """(écart à sa place, en hauteurs ; il marche : 0 à 1 ; demi-tour : 0 à 1)"""
    t0, t1 = DEB[i]+.22*a, ARR[i]+.22*(a-.5); u = lin(t, t0, t1); pr = u if u < .75 else .75+.25*(1-(1-(u-.75)/.25)**2)*.5/.5*1. if False else (u*1.125 if u < .75 else .84375+(1-(1-(u-.75)/.25)**2)*.15625)
    f0 = 3.36+.34*b; dt_ = r_(t, f0, f0+.26); v = lin(t, f0+.12, f0+1.50); return TOT(i)*((1-pr)+v*v*(1.6-.6*v)), max(1-r_(u, .84, 1.) if u < 1 else 0, r_(t, f0+.10, f0+.3)), dt_
@functools.lru_cache(None)
def _pio(i):
    r = random.Random(90+i); o = []
    for q in TALUS[i][3]: pioche(r); a = r.uniform(-7, 7); o.append((q*.573*TALUS[i][0], [scale(rotate(F, a, origin=(0, 0)), .66/140, .66/140, origin=(0, 0)) for F in pioche.formes], r.random()))
    return o
def groupe(i, t):
    Z = TALUS[i][0]; e = FO.KX/Z; s = ''
    for x, fe, rang, k, a, b in _gens(i):
        dx, m, tour = trajet(i, t, a, b); sg = 1 if x > 0 else -1; X_ = x+sg*dx; u, v = ecran(Z, X_, crete(i, X_)+BUSTE*k-k+.07*rang)
        if not -.35*e < u < 1080+.35*e: continue
        ph = int((dx*1.62+a*2)*24)%48; fc = round(math.sin(math.pi*tour), 1); c = (1 if tour < .5 else -1)*(1-.22*fc*fe); q = lambda col: passant(fe, ph if m > .02 else int(a*48), round(m, 1), col, fc); kk = e*k/138; bal = .5*math.sin(t*1.5+b*9)*(1-m)
        s += g(f'translate({u:.1f} {v:.1f}) rotate({bal:.2f}) scale({-sg*c*kk*1.10:.4f} {kk:.4f})', g(f'translate(0 {-max(1.2, .015*e)/kk:.2f})', q(J[3] if i else J[4]))+q(NUIT))
    return s
def outils_(i, t, n):
    """Les pioches et les lanternes : elles arrivent avec ceux qui les portent, se plantent dans la neige, et restent."""
    Z = TALUS[i][0]; e = FO.KX/Z; s = ''
    for x, (M_, F), a in _pio(i):
        dx, m, _ = trajet(i, min(t, 3.35), .5, .45); sg = 1 if x > 0 else -1; X_ = x+sg*dx; w = r_(t, 3.12, 3.40); u, v = ecran(Z, X_, crete(i, X_)+.12*(1-w)-.02+.012*math.sin(dx*10)*m)
        if not -.6*e < u < 1080+.6*e: continue
        q = lambda G, c: G_(translate(scale(G, e, e, origin=(0, 0)), u, v), c); k = e*.0031; lx, ly = u-sg*e*mix(.16, .13, w), v-70*k+e*.02-(1-w)*e*.10; R = e*.20*(1+.03*math.sin(t*5+a*9))
        s += g('', halo(round(lx, 1), round(ly+34*k, 1), (R, R*.7), (J[5], J[3]), i), .34)+q(M_, '#2b2a22')+q(F, '#11181b')+lampe(round(lx, 1), round(ly, 1), round(k, 3), False)
    return s
def talus(t):
    d = avance(t); n = r_(t, T5-.8, T5+.8); s = ''
    for i, (Z, *_) in enumerate(TALUS):
        if Z-d < .75: continue
        q = (clip(_derriere(i), (groupe(i, t) if t < 5.4 else '')+outils_(i, t, n)) if t > DEB[i] else '')+_talus(i, -1, round(n, 2))+_talus(i, 1, round(n, 2)); s += FO.vers(q, Z, d)
    return s
A.foule = talus; A.foule_et_lui = lambda t: talus(t)+lui(t)
if __name__ == '__main__':
    a = sys.argv[1:]; rendre(A.dessin, a[0], *(map(float, a[1:3]) if len(a) > 2 else (0, FIN)))
