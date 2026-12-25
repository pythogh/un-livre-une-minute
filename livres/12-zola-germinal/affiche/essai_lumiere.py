"""ESSAI du plan 2 : la grève se propage comme un feu. Étienne passe, et autour de lui les lanternes s'allument de proche en proche ; chaque flamme éclaire celui qui la tient. Puis elles s'éteignent toutes, posées dans la neige, sauf quatorze, au pied des quatorze pioches, là depuis le plan 1. Rien ne sort du sol.
   python3 livres/12-zola-germinal/affiche/essai_lumiere.py <dossier> [début fin]"""
import anim as A
from anim import *
_pioches = A._pioches

@functools.lru_cache(None)
def _gens():
    """La foule, plus clairsemée que celle du plan 2 d'avant : chacun sa lanterne, à hauteur de main. L'instant où sa flamme prend dépend de sa distance à Étienne."""
    r = random.Random(91); o = []; Z = 2.0; P = [(FO.KY/(q['y']-F0), (q['x']-540)/FO.KX*FO.KY/(q['y']-F0)) for q in _pioches()]
    while Z < 30:
        pas = .50*(1+Z*.035); X = .74+r.uniform(0, .3)*pas
        while X < Z*.62+.5:
            for sg in (-1, 1):
                x, z = sg*(X+r.uniform(-.12, .12)*pas), Z+r.uniform(-.16, .16)*pas
                if all(abs(x-b)+abs(z-a)*.6 > .30 for a, b in P):
                    g_ = r.choice(GENRES[:9]); T_, C_ = ouvrier(g_, r); d = math.hypot(x*1.25, z-9.1); o.append((z, x, unary_union([C_, T_]).buffer(.4), r.choice((-1, 1)), d, r.random(), r.uniform(.93, 1.06)))
            X += pas
        Z += .40*(1+Z*.050)
    return sorted(o, key=lambda q: -q[0])
def allume(q, t):
    """(la flamme, le corps) : la flamme prend d'abord et l'éclaire ; à la fin le corps retourne à l'ombre d'abord, sa flamme lui survit un instant."""
    d = min(1, q[4]/12); t0 = 1.58+.98*d**.8+.10*q[5]; t1 = 3.30+.22*q[5]+.12*(1-d); t2 = 3.62+.62*q[5]
    return r_(t, t0, t0+.20)*(1-r_(t, t2, t2+.16)), r_(t, t0+.10, t0+.34)*(1-r_(t, t1, t1+.30))
def gens(t):
    if t < 1.5 or t > 4.6: return []
    L = []
    for q in _gens():
        z, x, F, sg, d, a, h = q; w, wc = allume(q, t)
        if w <= 0: continue
        X, Y = FO.P_(x, z); e = FO.KX/z*h/190; G = place(F, X, Y-164*e, e); lx, ly = X+sg*27*e, Y-mix(96, 13, r_(t, 3.30+.22*a, 3.72+.22*a))*e; v = 1+.05*math.sin(t*6+a*9); c = max(1., 7.5*e)
        R = 58*e*v*(.35+.65*w); s = g('', el(round(X+sg*20*e, 1), round(Y, 1), round(66*e*w, 1), round(13*e*w, 1), J[5])+el(round(X+sg*24*e, 1), round(Y, 1), round(36*e*w, 1), round(7*e*w, 1), J[3]), .50)
        s += g('', el(round(lx, 1), round(ly, 1), round(R, 1), round(R, 1), J[4])+el(round(lx, 1), round(ly, 1), round(R*.58, 1), round(R*.58, 1), J[3]), .28)          # la lumière est derrière lui : son corps reste noir
        co = G_(G, NUIT)+lisere(G, sg*max(1., 2.4*e), 0, J[3])+lisere(G, 0, -max(.8, 1.8*e), J[4])
        co = g('', co, wc) if 0 < wc < 1 else co if wc else ''
        c *= min(1, w*2.2); s += co+p(f'M{lx-c*.85:.1f} {ly-c*1.2:.1f}h{c*1.7:.1f}v{c*2.4:.1f}h{-c*1.7:.1f}Z', J[2])+el(round(lx, 1), round(ly+c*.2, 1), round(c*.42, 1), round(c*.80, 1), J[0])+(p(f'M{lx-c*1.05:.1f} {ly+c*1.1:.1f}h{c*2.1:.1f}v{c*.7:.1f}h{-c*2.1:.1f}ZM{lx-c:.1f} {ly-c*1.1:.1f}l{c*.5:.1f} {-c*.9:.1f}h{c:.1f}l{c*.5:.1f} {c*.9:.1f}Z', NUIT) if c > 2 else ''); L.append((z, s))
    return L

def lampe_(x, y, k, a):
    """La lanterne, éteinte (a = 0) ou allumée (a = 1)."""
    c = lampe(x, y, k, False); return c.replace(J[2], teinte('#2b3438', J[2], a)).replace(J[0], teinte('#354045', J[0], a)).replace(J[4], teinte('#2b3438', J[4], a))
def lanterne14(j, t):
    q = _pioches()[j]; sg = 1 if q['x'] < 540 else -1; H = q['h']/1.12; k = H*.0040; o_ = [6, 1, 11, 4, 9, 13, 2, 8, 0, 12, 5, 10, 3, 7][j]; Zq = FO.KY/(q['y']-F0); t0 = 1.62+.98*min(1, math.hypot((q['x']-540)/FO.KX*Zq*1.25, Zq-9.1)/12)**.8; a = r_(t, t0, t0+.28)
    x, y = round(q['x']+sg*H*.13, 1), round(q['y']+H*.035-70*k, 1); cy = round(y+34*k, 1); R = H*.20*(1+.03*math.sin(t*5+j*2))*(.4+.6*a)*(1+.5*a*(1-r_(t, t0+.15, t0+.7)))
    s = (g('', halo(x, cy, (R, R*.62), (J[5], J[3]), j), .34*a) if a > 0 else '')+lampe_(x, y, round(k, 3), a)
    sol_ = g('', el(x, round(q['y']+H*.03, 1), round(H*.30, 1), round(H*.062, 1), J[5])+el(x, round(q['y']+H*.03, 1), round(H*.18, 1), round(H*.037, 1), J[3]), .42*a) if a > 0 else ''
    return s, sol_
def foule(t):
    d = avance(t); L = gens(t)
    for j, q in enumerate(_pioches()):
        Z = FO.KY/(q['y']-F0)
        if Z-d > .9: s, l = lanterne14(j, t); L.append((Z, FO.vers(g('', q['ombre'], .26)+l+q['svg']+q['motte']+s, Z, d)))
    return ''.join(x for _, x in sorted(L, key=lambda q: -q[0]))
A.foule = foule
if __name__ == '__main__':
    a = sys.argv[1:]; rendre(A.dessin, a[0], *(map(float, a[1:3]) if len(a) > 2 else (0, FIN)))
