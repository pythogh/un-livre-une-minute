"""Germinal, les planches : des affiches au fusain, vues de loin, bâties avec decor.py. Une seule craie, jaune ; verte au printemps.
    python3 livres/12-zola-germinal/affiche/planches.py [01 02 …]   → out/germinal-planches/"""
from decor import *
from decor import _g
from PIL import ImageDraw, ImageFont
yy, xx = np.mgrid[0:H*SS, 0:W*SS].astype('float32')/SS
un = lambda f, x, z: float(f(np.array([[float(x)]]), np.array([[float(z)]]))[0, 0])
bosse = lambda x, y, sx, sy: np.exp(-((xx-x)/sx)**2-((yy-y)/sy)**2)
def congeres(x, z): return .75*bruit2(x*.8+z*.5, z*2.0, 30, 1, 4)+.07*bruit2(x*.7+z*.4, z*2.6, 4.2, 2, 3)+1.3*bruit2(x, z, 120, 4, 2)+.24*bruit2(x*.5+z*.35, z*1.5, 17, 6, 2, True)
def terrils(T):
    """Des montagnes de charbon ravinées. T : [(x, z, rayon, hauteur)…]."""
    def f(x, z):
        y = np.zeros_like(x)
        for i, (cx, cz, R, h) in enumerate(T):
            dx, dz = x-cx, z-cz; r = np.hypot(dx, dz)/R; th = np.arctan2(dz, dx); a, b = bruit2(th*7+40, r*1.6, 1., 30+i, 4, True), bruit2(th*26+90, r*5, 1., 50+i, 3, True); c = np.clip(1-r, 0, 1); c = np.where(c > .95, .95+(c-.95)*.4, c); y = np.maximum(y, h*c**1.06+(a*.065+b*.019)*h*np.clip(r*4, 0, 1)*np.clip((1-r)*3, 0, 1))
        return y
    return f
def charbon_neige(t, n, p_, seuil=.5): return np.clip(.06+.86*lisse(seuil-.16, seuil+.16, n*.5+.5-.55*(p_-.55)), .05, .9)
def pas_de(route, n, prof=.13, enfonce=1., large=.075):
    """Des traces de pas creusées dans la neige, le long d'une route [(x, z)…]. Renvoie une fonction de hauteur à ajouter."""
    R = np.array(route, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(R, axis=0).T))]; Q = []
    for i in range(n):
        u = d[-1]*i/n; x, z = np.interp(u, d, R[:, 0]), np.interp(u, d, R[:, 1]); x2, z2 = np.interp(min(d[-1], u+.3), d, R[:, 0]), np.interp(min(d[-1], u+.3), d, R[:, 1]); a = math.atan2(z2-z, x2-x); s_ = .13 if i % 2 else -.13; Q.append((x-S(a)*s_, z+C(a)*s_, a))
    def f(x, z):
        y = np.zeros_like(x)
        for px, pz, a in Q:
            m = (np.abs(z-pz) < .9)
            if not m.any(): continue
            j = np.where(m.any(1))[0]; s_ = np.s_[j[0]:j[-1]+1]; dx, dz = x[s_]-px, z[s_]-pz; u, v = (dx*C(a)+dz*S(a))/.165, (-dx*S(a)+dz*C(a))/large; r2 = u*u+v*v; y[s_] += prof*enfonce*(-np.exp(-r2**1.6)+.10*np.exp(-((np.sqrt(r2)-1.5)/.35)**2))
        return y
    return f
def fumees(L, I, z, s, sources, loin, ton=.10):
    for (p_, route, e0, e1, sd, t) in sources:
        a = s.ecran(np.array([p_]))[0][:2]; m, l = panache([(a[0]+u, a[1]+v) for u, v in route], e0, e1, sd, t); m = m*((I == 0) | (z > loin)); L = L*(1-m)+(ton+.45*l)*m
    return L
def feu(I, k=1.): fe = (I == FEU).astype('float32'); return np.clip(flou(fe, 1.)+flou(fe, 8)*1.5*k+flou(fe, 26)*.9*k, 0, 1)
def poteaux(s, sol, pts, h=7.2):
    P = []
    for x, z in pts:
        y = un(sol, x, z); s.poutre((x, y-1, z), (x, y+h, z), .25, BOIS, .1); P.append((x, y+h-.45, z))
        for d, l in ((.45, 1.), (1.15, .8)): s.poutre((x-l, y+h-d, z), (x+l, y+h-d, z), .14, BOIS, .1)
    for a, b in zip(P, P[1:]):
        for d in (-.85, .85):
            f = lambda w: (a[0]+(b[0]-a[0])*w+d, a[1]+(b[1]-a[1])*w-3.0*w*(1-w), a[2]+(b[2]-a[2])*w)
            for k in range(8): s.poutre(f(k/8), f((k+1)/8), .03+.00011*a[2], FER, .15)
def main_de(x, z, y, qui, pose, tours, tourne, taille, cote='R'):
    """Où est sa main, dans le monde."""
    P, F, M = K.habille(qui, pose, tours); R, Hh, J = K.os_(qui, pose, tours); p_ = Hh[K.B[f'finger3-1.{cote}']]-[0, P[:, 1].min(), 0]; e = taille/(17.48 if qui == K.HOMME else 16.05 if qui == K.FEMME else 12.67); a = math.radians(tourne); X, Z_ = p_[0]*C(a)+p_[2]*S(a), -p_[0]*S(a)+p_[2]*C(a); return np.array([x+X*e, y+p_[1]*e, z-Z_*e])
def lampe_(s, x, y, z, k=1., allumee=True, c=(0, 0)):
    """Une lampe de mineur, 26 cm : le verre entre deux plateaux, trois tiges, l'anneau. y : la base."""
    s.tour(x, z, [(.0, y), (.075*k, y), (.075*k, y+.06*k), (.05*k, y+.065*k)], FER, .09, 12); s.tour(x, z, [(.047*k, y+.06*k), (.05*k, y+.12*k), (.045*k, y+.175*k)], FEU if allumee else VITRE, .95 if allumee else .35, 12); s.tour(x, z, [(.07*k, y+.175*k), (.07*k, y+.195*k), (.04*k, y+.24*k), (.0, y+.26*k)], FER, .09, 12)
    for i in range(4): a = i*math.pi/2+.5; s.poutre((x+.066*k*C(a), y+.05*k, z+.066*k*S(a)), (x+.066*k*C(a), y+.18*k, z+.066*k*S(a)), .010*k, FER, .08)
    for i in range(7): a, b = math.pi*i/7, math.pi*(i+1)/7; s.poutre((x+.05*k*C(a), y+.25*k+.07*k*S(a), z), (x+.05*k*C(b), y+.25*k+.07*k*S(b), z), .012*k, FER, .08)
BRAS_PIOCHE = ((-14, 12, 26, -10), (8, 16, 150, -4))
@lru_cache(1200)
def corps_(qui, geste, phase, coiffe, jupe, noir, clairs=(), pioche=False, mains=False, vent=.1, tronc=0, lampe=False):
    """Un corps prêt à poser, en mètres, dans son propre repère (il regarde vers z) ; la pioche est sur l'épaule, la main refermée sur le manche."""
    q, t = K.marche_(phase, vent) if geste == 'marche' else K.pousse_(phase) if geste == 'pousse' else (K.DEBOUT, K.penche(3+tronc, 3+tronc)); c = None; e = 1.72/17.48 if qui == K.HOMME else 1.60/16.05 if qui == K.FEMME else 1.52/12.67
    if pioche: b = K.membres((0, 0, 0, 0), (0, 0, 0, 0), *BRAS_PIOCHE); q.update({n: v for n, v in b.items() if 'arm' in n or 'finger' in n or 'wrist' in n}); d = np.array((.02, .80, -.60)); q, c, _ = K.tient(qui, q, t, 'R', d)
    if lampe: b = K.membres((0, 0, 0, 0), (0, 0, 0, 0), (4, 13, 12, 3), (-14, 12, 26, -10)); q.update({n: v for n, v in b.items() if n.endswith('L') and ('arm' in n or 'wrist' in n)}); q, cl, _ = K.tient(qui, q, t, 'L', (0, .1, 1))
    P, F, M = K.habille(qui, q, t, coiffe=coiffe, jupe=jupe, mains=mains or pioche or lampe); P = P-[0, P[:, 1].min(), 0] if c is None else P; y0 = P[:, 1].min(); P = P-[0, y0, 0]; v = np.full(len(P), noir, 'float32'); tab = {K.PEAU: .42, K.VESTE: noir, K.PANTALON: noir*1.1, K.SOULIER: noir*.7, K.COIFFE: noir*.9, K.JUPE: noir, K.ECHARPE: noir*1.5}; tab.update({m: 1. for m in clairs})
    for m, b in tab.items(): v[np.unique(F[M == m])] = b
    F = F[:, ::-1]; mat = np.full(len(F), TISSU, 'uint8')
    if c is not None:
        o = Scene(); c = c-[0, y0, 0]; d = d/np.linalg.norm(d); h = c+d*6.4; o.poutre(c-d*2.2, h, .40, BOIS, noir*2.2); u = np.array((.92, .10, .38)); u = u-d*(u@d); u /= np.linalg.norm(u); g_ = [h+u*t_*3.6-d*(.75*t_*t_) for t_ in np.linspace(-1, 1, 13)]
        w = np.cross(u, d); R = []                       # le fer, d'une seule pièce : épais au milieu, effilé aux pointes
        for t_, p_ in zip(np.linspace(-1, 1, 13), g_): e_ = .07+.24*(1-abs(t_))**.8; b = d+u*1.5*.75/3.6*2*t_; b /= np.linalg.norm(b); R += [p_+e_*(i*w*.8+j*b) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        o.ajoute(R, [[4*i+j, 4*i+(j+1) % 4, 4*i+4+(j+1) % 4, 4*i+4+j] for i in range(12) for j in range(4)], FER, noir*1.1, True)
        n = len(P); P = np.concatenate([P]+o.P); v = np.concatenate([v]+o.V); F = np.concatenate([F]+[f+n for f in o.F]); mat = np.concatenate([mat]+o.M)
    if lampe:
        o = Scene(); lampe_(o, cl[0], cl[1]-y0-.33/e, cl[2], 1.15/e); n = len(P); P = np.concatenate([P]+o.P); v = np.concatenate([v]+o.V); F = np.concatenate([F]+[f+n for f in o.F]); mat = np.concatenate([mat]+o.M)
    return (P*e).astype('float32'), F, mat, v
def place(s, x, z, y, tourne, c, taille=1.):
    P, F, M, V = c; a = math.radians(tourne); s.P.append(np.c_[x+(P[:, 0]*C(a)+P[:, 2]*S(a))*taille, y+P[:, 1]*taille, z-(-P[:, 0]*S(a)+P[:, 2]*C(a))*taille]); s.F.append(F+s.n); s.M.append(M); s.V.append(V); s.n += len(P)
CYCLE = 1.72*K.avancee(K.HOMME, K.MARCHE)                     # la distance parcourue en deux pas
def marcheur(i, phase, pioche=None, n=17, lampe=False):
    """Quelqu'un de la foule, en marche. i : qui ; phase : où il en est de son pas."""
    r = random.Random(i*13+5); f = i % 4 == 1; p_ = (i % 3 == 0 and not f) if pioche is None else pioche; return corps_(K.FEMME if f else K.HOMME, 'marche', round((phase % 1)*n) % n/n, 'fichu' if f else ('casquette', 'casquette', 'cheveux')[i % 3], f, round(.07+.10*r.random(), 2), pioche=p_, lampe=lampe)
@lru_cache(None)
def figurant(i, face=True):
    """Seize personnes différentes : l'âge, le sexe, la coiffe, le pas."""
    r = random.Random(i*13+5); f = i % 4 == 1; q, t = (K.DEBOUT, K.penche(r.uniform(0, 9), r.uniform(-4, 10))) if i % 3 else K.marche_(r.random(), .1); qui = K.FEMME if f else K.HOMME; return dict(qui=qui, coiffe='fichu' if f else ('casquette', 'casquette', 'cheveux')[i % 3], jupe=f, pose=q, tours=t, mains=False, taille=(1.60 if f else 1.70)*r.uniform(.95, 1.05), noir=r.uniform(.07, .17))


def p01():
    """« Il cherchait juste du travail. »"""
    s = Scene((0, 15, 0), hor=455, f=1500); te = terrils([(112, 350, 118, 96), (-215, 560, 150, 80)]); ro = [(7.0, 13), (5.4, 17), (1.0, 21), (-4.2, 25.5), (-6.0, 30), (-4.2, 34.5), (-1.6, 37.4)]; tr_ = pas_de(ro, 60, .18); dr = lambda x, z: congeres(x, z); hh = lambda x, z: np.maximum(dr(x, z), te(x, z)-1)
    s.sol(lambda x, z: hh(x, z)+tr_(x, z), lambda x, z, p_: np.where(te(x, z) > 1.2, charbon_neige(te(x, z), bruit2(x, z, 7, 8, 4), p_), .99), nz=1700, nx=1200); s.fosse(-36, 250, 6, vit=.34); poteaux(s, hh, [(-17-i*1.0-9*S(i*.33), 30+i*21) for i in range(12)])
    q, t = K.marche_(.02, .7); s.gens(-1.4, 37.8, un(hh, -1.4, 37.8), pose=q, tours=t, mains=False, tourne=148, clairs=(K.VESTE,), taille=1.85)
    for x, z, n in ((11, 42, 8), (16, 60, 9)):               # une clôture à demi ensevelie
        for i in range(n): u, v = x+i*2.6, z+i*1.3+2*S(i); y = un(hh, u, v); s.poutre((u, y-.4, v), (u+.1*S(i*7), y+.9+.15*S(i*3), v), .12, BOIS, .14)
    L, I, z, ar, om = s.photo(soleil=(-.80, .27, .46), ciel=.47, force=1.45, brume=.00042, brume_ton=.86); ci = nuages(5, -14, .46, pas=(1100, 240), calme=.85); ci = np.clip(ci-.34*lisse(300, 0, yy)+.52*bosse(360, 400, 380, 190), 0, 1); L = np.where(I == 0, ci, L)
    L = fumees(L, I, z, s, [((-60, 46, 271), [(0, 0), (-14, -50), (-60, -96), (-190, -130), (-420, -190)], 7, 62, 3, .92), ((-51, 40, 274), [(0, 0), (-10, -40), (-50, -72), (-190, -96), (-420, -120)], 6, 50, 7, .8)], 272); return dict(L_=L, aretes=ar, craie=feu(I, .7), seed=3)


def cage_(s, px, cy, haut, r, lam, z=0.):
    """La cage et les mineurs qui descendent, au bout du câble."""
    s.poutre((px, haut, z+.6), (px, cy+3.4, z+.6), .07, FER, .7)
    for v in (cy, cy+1.5, cy+3.0): s.boite(px-1.05, px+1.05, v, v+.12, z+.2, z+1.3, FER, .4)
    for u in (-1.0, 1.0): s.poutre((px+u, cy, z+.2), (px+u, cy+3.1, z+.2), .10, FER, .4)
    for v in (cy+.12, cy+1.62):
        for u in (-.6, 0, .6): s.gens(px+u, z+.8, v, pose=K.DEBOUT, tours=K.penche(14, 12), mains=False, tourne=r.uniform(-60, 60), taille=1.30, noir=.14)
    lampe_(s, px, cy+1.0, z-.1, 1.7); lam.append((px, cy+1.6, z-1.6, 9.0))
P02 = dict(berline=True, seule=False)            # l'animation pousse la sienne
def p02():
    """« Au fond, une jeune ouvrière, Catherine, » La terre ouverte comme un livre."""
    s = Scene((0, 5.0, -62), hor=214, f=2280); te = terrils([(-112, 520, 112, 62), (150, 640, 130, 60)]); hh = lambda x, z: np.maximum(.5*congeres(x, z)*lisse(0, 14, z), te(x, z)-1); [s.boite(a, b, -.6, .12, 0, 3.4, NEIGE, .97) for a, b in (((-26, 2.85), (5.95, 26)) if P02['seule'] else ((-26, 26),))]; P02['seule'] or s.sol(lambda x, z: hh(x, z)+.1, lambda x, z, p_: np.where(te(x, z) > 1, charbon_neige(te(x, z), bruit2(x, z, 5, 8, 4), p_), .97), z0=65.2, z1=700, nz=700, nx=600); px = 4.4; P02['seule'] or s.fosse(px+22, 372, 0, vit=.5)
    G = [(-6.6, -11.4, px, 2.05), (-11.6, px, 13.4, 2.05), (-16.6, -12.2, px, 2.05), (-24.2, -11.0, px+1.7, 3.3)]; r = random.Random(4)
    # la tranche de terre : une vraie paroi, avec ses bancs
    X, Y = np.meshgrid(np.linspace(-25, 25, 1375), np.linspace(.35, -33, 1250)); li = bruit2(X, Y, 14, 3, 3); ba = np.sin((Y+1.6*li+.10*X)*2.1)+.6*np.sin((Y+1.2*li+.10*X)*5.3); re = .30*ba*.5+.55*bruit2(X*.8, Y*2.2, 2.6, 5, 5, True)+.16*bruit2(X, Y*1.6, .6, 9, 3, True); ve = lisse(.55, .95, np.sin((Y+1.6*li+.10*X)*.95+.6)); val = np.clip(.23+.06*ba*.5+.05*bruit2(X, Y, 5, 7, 3), .05, .5)*(1-.72*ve); val = np.where(Y > -.15-.25*bruit2(X, Y*0, 1.5, 2, 3), .97, val)
    tr_ = np.zeros_like(X, bool)
    for y, a, b, h in G: w = .16*bruit2(X, Y, .8, 21, 3); tr_ |= (X > a+w) & (X < b-w) & (Y > y+w*.4) & (Y < y+h+w*1.5)
    tr_ |= (np.abs(X-px) < 1.55+.10*bruit2(X*0, Y, .9, 6, 3)) & (Y > -24.2) & (Y < .6); i = np.arange(X.size).reshape(X.shape); F = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1); F = F[~(tr_[:-1, :-1] | tr_[1:, 1:] | tr_[1:, :-1] | tr_[:-1, 1:])]; s.ajoute(np.stack([X, Y, -re*.55], -1).reshape(-1, 3), F, TERRE, val.reshape(-1), True); lam = []
    def paroi(x0, x1, y0, y1, z, seed): U, V = np.meshgrid(np.linspace(x0, x1, int((x1-x0)*16)+3), np.linspace(y0, y1, int((y1-y0)*16)+3)); k = np.arange(U.size).reshape(U.shape); s.ajoute(np.stack([U, V, z+.35*bruit2(U, V*1.5, 1.4, seed, 4, True)], -1).reshape(-1, 3), np.stack([k[:-1, :-1], k[:-1, 1:], k[1:, 1:], k[1:, :-1]], -1).reshape(-1, 4), TERRE, .78, True)
    for n, (y, a, b, h) in enumerate(G):
        paroi(a-.3, b+.3, y-.1, y+h+.3, 2.6, 40+n); a2, b2 = (a-.2, b+.2) if y < -24 else (a-.2, px-1.5) if b == px else (px+1.5, b+.2); s.boite(a2, b2, y-.12, y, .1, 3, TERRE, .45); s.boite(a2, b2, y+h+.05, y+h+.3, .4, 3, TERRE, .12)
        for x in np.arange(a+1.1, b-.4, 1.9):
            if abs(x-px) < 1.9: continue
            for z in (.1, 1.9): s.poutre((x+.05*S(x*9), y, z), (x+.08*S(x*5), y+h-.12, z), .19, BOIS, .22)
            s.poutre((x-.55, y+h-.06, .1), (x+.55, y+h-.06+.04*S(x*3), .1), .20, BOIS, .22)
        for z in (.55, 1.25): s.poutre((a, y+.06, z), (b, y+.06, z), .07, FER, .5)
        for x in np.arange(a, b, .8): s.boite(x, x+.22, y, y+.05, .3, 1.5, BOIS, .2) if abs(x-px) > 1.5 or y < -24 else None
    def wagon(x, y, z=.9, k=1.): s.ajoute([(x+u*k, y+v*k, z+w*k) for u, v, w in ((-.55, .32, -.36), (.55, .32, -.36), (.55, .32, .36), (-.55, .32, .36), (-.78, 1.12, -.48), (.78, 1.12, -.48), (.78, 1.12, .48), (-.78, 1.12, .48))], [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7], [4, 5, 6, 7]], BOIS, .20); s.tour(x, z, [(.62*k, y+1.10*k), (.42*k, y+1.30*k), (.16*k, y+1.40*k), (0, y+1.42*k)], CHARBON, .10, 11); [s.poutre((x+i_*k, y+.18*k, z-.44*k), (x+i_*k, y+.18*k, z-.36*k), .32*k, FER, .1) for i_ in (-.36, .36)]; s.poutre((x-.78*k, y+1.0*k, z-.47*k), (x+.78*k, y+1.0*k, z-.47*k), .05, FER, .5)
    frappe = lambda: (K.membres((20, 34, 6, 0), (-26, 30, 6, 30), (118, 10, 150, 0), (100, 10, 136, 0), 1), K.penche(20, -10)); genou = lambda: (K.membres((78, 92, 8, 0), (4, 96, 6, 40), (86, 10, 112, 0), (74, 10, 98, 0), 1), K.penche(34, -14))
    for y, x, d, g_ in ((-6.6, -10.1, -1, 'g'), (-6.6, -6.4, -1, 'f'), (-6.6, -1.6, 1, 'p'), (-11.6, 12.0, 1, 'g'), (-11.6, 8.6, 1, 'f'), (-16.6, -10.8, -1, 'g'), (-16.6, -7.4, -1, 'f'), (-16.6, -2.6, 1, 'p')):
        q, t = genou() if g_ == 'g' else frappe() if g_ == 'f' else K.pousse_(r.random()); s.gens(x, .9, y, pose=q, tours=t, tourne=90*d, noir=.07)
        if g_ == 'p': wagon(x+1.65*d, y)
        else: m = main_de(x, .9, y, K.HOMME, q, t, 90*d, 1.72); s.poutre(m-[.35*d, -.1, 0], m+[.45*d, .25, 0], .05, BOIS, .3); u = m+[.45*d, .25, 0]; s.poutre(u+[-.16*d, .28, 0], u, .06, FER, .2); s.poutre(u, u+[.16*d, -.30, 0], .06, FER, .2)
        lx = x-.9*d; lampe_(s, lx, y+1.15, -.1, 1.7); lam.append((lx, y+1.5, -1.0, 7.5))
    y = -24.2; q, t = K.pousse_(.06); s.gens(-5.2, .9, y, qui=K.FILLE, coiffe='beguin', clairs=(K.COIFFE,), pose=q, tours=t, tourne=90, taille=1.55, noir=.13); P02['berline'] and wagon(-3.5, y, .9, 1.12); lampe_(s, -1.7, y+2.2, -.1, 2.0); lam += [(-3.4, y+2.6, -2.2, 26.0), (-7.6, y+2.2, -2.0, 12.0), (.6, y+2.2, -2.0, 9.0)]
    for u in (-1.35, 1.35): s.poutre((px+u, .5, .5), (px+u, -24, .5), .16, BOIS, .3)
    for v in np.arange(-23.4, 0, 1.15): s.poutre((px-1.5, v, 1.6), (px+1.5, v, 1.6), .13, BOIS, .26)
    paroi(px-1.8, px+1.8, -24.2, .2, 2.4, 77); cy = -20.6+6.2; P02['seule'] or cage_(s, px, cy, 30, r, lam)
    L, I, z, ar, om = s.photo(soleil=(-.55, .75, -.5), ciel=.34, force=.50, lampes=lam, ombres=False, brume=0.); ci = np.clip(nuages(11, -8, .60, pas=(900, 190), calme=.8)-.25*lisse(140, 0, yy), 0, 1); L = np.where(I == 0, ci, L); haut = ((z > 65) | (I == NEIGE)) & (I > 0); L = np.where(haut, L*1.25*(1-.18)+.16, L); L = np.where((I == TERRE) & (z < 62.6), np.minimum(L, .30)*.70, np.minimum(L, .90))
    L = fumees(L, I, z, s, [((px+22-27, 46, 396), [(0, 0), (-20, -18), (-90, -34), (-320, -40)], 4, 34, 3, .8)], 394); return dict(L_=np.clip(L, 0, 1), aretes=ar*np.where(haut, 1, .55), craie=feu(I, .8), seed=5, angle=-35)


def p03():
    """« Pourtant, chez elle aussi, on a faim. » Le coron la nuit, des rangs de maisons éteintes qui montent vers la mine ; une seule vitre, et toute la famille autour d'une table vide."""
    s = Scene((0, 8.0, 0), hor=800, f=1220); pente = lambda z: np.clip(z-44, 0, 112)*.40; te = terrils([(-52, 330, 130, 88), (118, 420, 130, 74)]); hh = lambda x, z: np.maximum(.55*congeres(x, z)+pente(z), np.where(te(x, z) > 1, te(x, z)+pente(z)-1, -9)); r = random.Random(6)
    pa = pas_de([(9, 6), (4, 12), (-1.5, 18), (-4.6, 24), (-5.0, 29.5), (-4.6, 33.2)], 52, .13); or_ = lambda x, z: -.09*(np.exp(-((z-20.5-.04*x-.8)/.16)**2)+np.exp(-((z-20.5-.04*x+.8)/.16)**2)); s.boite(3.6, 4.6, 0, 1.15, 26.2, 27.2, BOIS, .2); s.boite(3.5, 4.7, 1.15, 1.38, 26.1, 27.3, NEIGE, .95); s.poutre((4.1, 1.3, 26.7), (4.1, 2.3, 26.7), .14, FER, .1); s.poutre((4.1, 2.2, 26.7), (5.0, 1.7, 26.5), .08, FER, .1)
    s.sol(lambda x, z: hh(x, z)+pa(x, z)+or_(x, z), lambda x, z, p_: np.where(te(x, z) > 1.5, charbon_neige(te(x, z), bruit2(x, z, 7, 8, 4), p_, .58), .97), nz=1500, nx=1000, z0=4)
    for n in range(7):                                       # les rangs : des maisons mitoyennes de 6 m, chacune sa porte, ses deux fenêtres, sa cheminée
        z = 38+n*18.0; y = float(pente(np.array(z))); i0 = len(s.P); m_ = int(.46*z/6)+2; de = 3.0*(n % 2)
        for i in range(-m_, m_+1):
            x = i*6.0+de
            if n and abs(x-(6+5*S(n*.8))) < 3.2: continue    # une ruelle
            la = n == 0 and i == -1; v = VITRE; fen = [(-1.35, .95, 1.15, 1.35, -1, v, .07), (1.5, 0., 1.0, 2.1, -1, BOIS, .13), (-1.3, 3.25, .85, .9, -1, v, .07), (1.4, 3.25, .85, .9, -1, v, .07)]; fen = [f for f in fen if not (la and f[1] == .95)]
            dh = .55*r.random(); s.maison(x, z+.25*r.random(), 6.0, 7.2, 4.6+dh*.5, 7.6+dh*1.5, 0, .15+.10*r.random(), .95, fen=fen if z < 190 else fen[:2], chem=1, hc=2.3); s.poutre((x-3, 0, z-3.62), (x-3, 4.5, z-3.62), .10, BRIQUE, .10)
            if z < 110:
                for u in np.arange(x-2.9, x+.6, .42): h_ = .85+.10*S(u*9); s.poutre((u, -.2, z-7.6), (u+.03*S(u*5), h_, z-7.6), .085, BOIS, .16)
                s.poutre((x-3, .55, z-7.56), (x+.6, .55, z-7.56), .06, BOIS, .16)
        for k in range(i0, len(s.P)): s.P[k] = s.P[k]+[0, y-.05, 0]
    X0, zf = -6.0-1.15, 38-3.6-.08; F_ = lambda x0, x1, y0, y1, d, m, v: s.ajoute([(x0, y0, zf-d), (x1, y0, zf-d), (x1, y1, zf-d), (x0, y1, zf-d)], [[0, 1, 2, 3]], m, v); F_(X0-1.50, X0+1.50, .72, 2.72, .02, BOIS, .55); F_(X0-1.36, X0+1.36, .84, 2.60, .05, FEU, .95)
    def sil(x, h, coif): a = np.linspace(0, math.pi, 11); q = [(x-.20, 1.0), (x-.20, 1.0+h*.50), (x-.14, 1.0+h*.64), (x-.05, 1.0+h*.69)]+[(x-.105*C(t)*(1.18 if coif else 1), 1.0+h*.85+.135*S(t)*(1.22 if coif else 1)-.01) for t in a]+[(x+.05, 1.0+h*.69), (x+.14, 1.0+h*.64), (x+.20, 1.0+h*.50), (x+.20, 1.0)]; n = len(q); s.ajoute([(xx_, yy_, zf-.10) for xx_, yy_ in q], [[0, i, i+1, i+1] for i in range(1, n-1)], TISSU, .05)
    for dx, h, c in ((-1.02, 1.20, 1), (-.58, .78, 0), (-.20, .62, 0), (.16, .70, 0), (.54, .86, 1), (1.02, 1.12, 1)): sil(X0+dx, h, c)
    F_(X0-1.36, X0+1.36, .84, 1.06, .13, BOIS, .05); F_(X0-.025, X0+.025, .84, 2.60, .14, BOIS, .06); F_(X0-1.36, X0+1.36, 2.12, 2.17, .14, BOIS, .06); s.boite(X0-1.6, X0+1.6, .62, .74, zf-.22, zf, NEIGE, .96)
    s.fosse(16, 262, 0, vit=.10); k = 44.8
    for i in range(len(s.P)):
        if s.P[i][:, 2].min() > 215 and s.P[i][:, 2].max() < 315 and len(s.P[i]) < 4000: s.P[i] = s.P[i]+[0, k, 0]
    lam = [(X0, 1.7, zf-1.6, 3.6), (X0, 1.0, zf-3.4, 2.4)]; L, I, z, ar, om = s.photo(soleil=(.80, .38, -.30), ciel=.24, force=1.0, lampes=lam, brume=.0012, brume_ton=.24); ci = np.clip(nuages(21, -10, .20, pas=(1000, 260), calme=.55)+.34*bosse(600, 190, 330, 190)-.1*lisse(200, 0, yy), 0, 1); L = np.where(I == 0, ci, L); p_ = s.ecran(np.array([(X0, 0, zf-1.8)]))[0]; cr = np.maximum(feu(I, .8), .42*bosse(p_[0], p_[1]+6, 120, 34)*(I == NEIGE)*lisse(.15, .8, L)*(z < 38)); r_ = _g(4); go = np.zeros((H*SS, W*SS), 'float32')
    for _ in range(520): a = r_.uniform(1.0, 4.2); cv2.circle(go, (int(r_.uniform(0, W*SS)), int(r_.uniform(0, H*SS))), max(1, int(a*SS*.55)), float(r_.uniform(.45, .95)), -1, cv2.LINE_AA)
    return dict(L_=L, aretes=ar*.8, craie=cr, gomme=flou(go, .9), seed=7, angle=-62)


def p04():
    """« Une nuit, dans la forêt, il lance à trois mille mineurs : »"""
    s = Scene((0, 4.6, 0), hor=985, f=1500); r = random.Random(4); hh = lambda x, z: .30*congeres(x, z)+.10*bruit2(x, z, 1.4, 9, 3); s.sol(hh, lambda x, z, p_: np.clip(.84-.42*lisse(.15, .7, bruit2(x, z, 2.2, 12, 4)), .1, .95), nz=800, nx=700, z1=160)
    T_ = [(sg*(6.1+.085*z+j*5.6+r.uniform(-1.1, 1.1)), z+r.uniform(-2, 2), r.uniform(.55, .95)) for z in (15, 22, 30, 39, 50, 62, 76, 92, 112) for sg in (-1, 1) for j in range(5)]
    for X, z, R in T_:
        if abs(X)-R > z*.40: continue
        a, y = np.meshgrid(np.linspace(0, 2*math.pi, 61), np.r_[np.linspace(0, 1.2, 8), np.linspace(1.6, 46, 150)]); ec = bruit2(a*R*3+X*7, y*.55+X*3, .55, int(abs(X)*9), 4, True); ra = R*(1.0-.0085*y+1.15*np.exp(-y*1.7)*(1+.35*np.sin(a*5+X)))+.10*ec+.03*np.sin(y*.7+X); k = np.arange(a.size).reshape(a.shape); s.ajoute(np.stack([X+ra*np.cos(a)+.25*np.sin(y*.09+X), y+un(hh, X, z)-.1, z+ra*np.sin(a)], -1).reshape(-1, 3), np.stack([k[:-1, :-1], k[:-1, 1:], k[1:, 1:], k[1:, :-1]], -1).reshape(-1, 4), BOIS, np.clip(.17+.10*ec, .05, .4).reshape(-1), True)
        for _ in range(7): y0 = r.uniform(13, 40); an = r.uniform(0, 6.28); l = r.uniform(1.6, 5); b_ = (X, y0, z); c_ = (X+l*C(an), y0+l*r.uniform(-.05, .5), z+l*S(an)*.6); s.poutre(b_, c_, .16, BOIS, .12); s.poutre(c_, (c_[0]+l*.5*C(an+.5), c_[1]+l*.35, c_[2]), .08, BOIS, .12); s.poutre(tuple((b_[q]+c_[q])/2 for q in range(3)), (b_[0]+l*.8*C(an-.5), b_[1]+l*.55, z), .07, BOIS, .12)
    for X, z, R in [(r.uniform(-22, 22), r.uniform(85, 150), r.uniform(.3, .6)) for _ in range(34)]:
        if abs(X) < 2.6: continue
        s.tour(X, z, [(R*1.5, 0), (R, 2), (R*.8, 30), (R*.6, 62)], BOIS, .2, 14)
        for _ in range(5): y0, an, l = r.uniform(8, 50), r.choice((-1, 1)), r.uniform(2, 5); s.poutre((X, y0, z), (X+an*l, y0+l*r.uniform(0, .6), z), .14, BOIS, .2)
    lam = []; n = 0
    for z in np.arange(25, 66, 1.45):
        for x in np.arange(-.40*z-1, .40*z+1, .98):
            tr_ = 2.3 if z < 34 else 1.2 if z < 40 else 0
            if abs(x) < tr_+r.uniform(0, .5): continue
            u, v = x+r.uniform(-.3, .3), z+r.uniform(-.4, .4); s.gens(u, v, un(hh, u, v), tourne=r.uniform(-16, 16)-math.degrees(math.atan2(u, v-17))*.8, **figurant(r.randrange(16))); n += 1
            if r.random() < .30: lampe_(s, u+.30, un(hh, u, v)+1.18, v-.34, 1.25)
    y = un(hh, 0, 20); s.tour(0, 20, [(1.15, y-.3), (.92, y+.12), (.84, y+.55), (.80, y+.60)], BOIS, .16, 30); s.tour(0, 20, [(.80, y+.60), (.5, y+.605), (.2, y+.61), (0, y+.61)], BOIS, .75, 30); s.gens(0, 20, y+.61, pose=K.DEBOUT, tours=K.penche(3, 2), mains=False, tourne=180, clairs=(K.VESTE,), taille=1.76)
    L, I, z, ar, om = s.photo(soleil=(-.16, .62, .78), ciel=.46, force=.95, brume=.0108, brume_ton=.90); fo = np.clip(.95-.62*lisse(760, 0, yy)-.22*lisse(160, 560, np.abs(xx-540)), 0, 1); L = np.where(I == 0, fo, L); a = np.arctan2(xx-700, yy+500); ray = lisse(.35, .95, np.sin(a*46+1.5*bruit(H*SS, W*SS, 900, 3)))*np.exp(-(a/.30)**2)*lisse(0, 420, yy)*lisse(1040, 760, yy); L = np.clip(L*(1-.34*lisse(560, 0, yy))+.15*ray*(z > 24), 0, 1); return dict(L_=L, aretes=ar*.8, craie=feu(I, .75)*(I != 0), seed=9, angle=84)


def p05():
    """« les mineurs se mettent en grève. » On est dans la foule."""
    s = Scene((0, 1.62, 0), hor=640, f=1180); r = random.Random(12); s.sol(lambda x, z: .1*congeres(x, z), lambda x, z, p_: .8+0*x, nz=300, nx=300, z1=200); G = [(-1.02, 2.75, 1), (.30, 2.95, 5), (1.36, 2.7, 0), (-.34, 4.0, 3), (.98, 4.1, 2), (-1.62, 4.2, 9), (1.95, 4.3, 7)]+[(x+r.uniform(-.22, .22), z+r.uniform(-.25, .25), r.randrange(16)) for z in np.r_[np.arange(5.6, 20, 1.45), np.arange(20, 48, 1.9)] for x in np.arange(-.47*z-.5, .47*z+.5, 1.04)]
    for i, (x, z, m) in enumerate(G): place(s, x, z, 0, 180+r.uniform(-14, 14), marcheur(m if i not in (3, 4, 5) else (0, 3, 6)[i-3], r.random(), pioche=True if i in (3, 4, 5) else None, lampe=i == 2 or (i > 6 and i % 11 == 0)), r.uniform(.95, 1.05))
    s.fosse(-8, 125, 0, vit=0.)
    L, I, z, ar, om = s.photo(soleil=(-.45, .55, .70), ciel=.42, force=1.5, res=5200, brume=.052, brume_ton=.88); ci = np.clip(nuages(31, -24, .66, pas=(700, 260), calme=.95)-.34*lisse(260, 0, yy), 0, 1); L = np.where(I == 0, ci, np.where(z > 70, ci*.66, L)); return dict(L_=L, aretes=ar*.7, craie=feu(I, .45), seed=11, angle=66)


def p06():
    """« Quatorze morts. » Quatorze tombes fraîches dans la neige."""
    s = Scene((0, 8.6, 0), hor=405, f=1330); te = terrils([(-150, 430, 150, 92), (70, 600, 170, 84)]); T_ = [(-3.5+.70*i+.020*i*i, 14.0+3.9*i+.11*i*i) for i in range(14)]; r = random.Random(3)
    def tas(x, z):
        y = np.zeros_like(x)
        for i, (a, b) in enumerate(T_): u, v = (x-a)/.62, (z-b)/1.18; d = (u**4+v**4)**.25; y = np.maximum(y, .46*np.clip(1.15-d, 0, 1)**.7*(1+.30*bruit2(x, z, .35, 60+i, 3)))
        return y
    al = [(a-1.75+.25*S(i), b-.6) for i, (a, b) in enumerate([(-4.6, 8.5)]+T_)]; tr_ = pas_de(al, 120, .11); hh = lambda x, z: np.maximum(.55*congeres(x, z), te(x, z)-1); s.sol(lambda x, z: hh(x, z)+tas(x, z)+tr_(x, z), lambda x, z, p_: np.where(te(x, z) > 1.2, charbon_neige(te(x, z), bruit2(x, z, 7, 8, 4), p_), np.where(tas(x, z) > .05, np.clip(.13+.10*bruit2(x, z, .25, 3, 3), .04, .4), .98)), nz=1900, nx=1100)
    for i, (a, b) in enumerate(T_):
        y = un(hh, a, b+1.25); d = .05*S(i*2.7); s.poutre((a, y-.2, b+1.32), (a+d, y+1.55, b+1.32), .11, BOIS, .10); s.poutre((a+d*.7-.42, y+1.10+.03*S(i*5), b+1.32), (a+d*.7+.42, y+1.10-.03*S(i*5), b+1.32), .10, BOIS, .10); s.boite(a+d*.7-.43, a+d*.7+.43, y+1.15, y+1.20, b+1.27, b+1.37, NEIGE, .95)
    a, b = T_[3]; q = K.membres((1, 3, 0, 0), (-1, 3, 0, 0), (16, 2, 58, -34), (16, 2, 58, -34)); s.gens(a-1.25, b+.2, un(hh, a-1.25, b+.2), qui=K.FEMME, coiffe='fichu', jupe=True, pose=q, tours=K.penche(12, 30), tourne=72, mains=False, taille=1.62, noir=.07); a, b = T_[1]; lampe_(s, a+.28, un(hh, a, b+1.0)+.05, b+.96, 1.9)
    s.fosse(36, 360, 0, vit=0.); L, I, z, ar, om = s.photo(soleil=(-.72, .30, .40), ciel=.46, force=1.25, brume=.0006, brume_ton=.84); ci = np.clip(nuages(44, -12, .50, pas=(1200, 260), calme=.9)-.42*lisse(260, 0, yy)+.42*bosse(560, 380, 420, 110), 0, 1); L = np.where(I == 0, ci, L); L = fumees(L, I, z, s, [((12, 46, 380), [(0, 0), (-12, -40), (-70, -90), (-260, -140), (-620, -190)], 6, 66, 5, .9), ((21, 40, 384), [(0, 0), (-10, -36), (-60, -66), (-260, -96), (-620, -120)], 5, 52, 9, .8)], 382); return dict(L_=L, aretes=ar, craie=feu(I, .9), seed=13)


def p07():
    """« Catherine et lui restent enfermés des jours, dans le noir. » Une salle noyée ; une seule lampe."""
    s = Scene((0, 2.2, 0), hor=640, f=1180); a, z = np.meshgrid(np.linspace(-.16*math.pi, 1.16*math.pi, 420), np.geomspace(2.2, 60, 420)); b_ = bruit2(a*6, z*1.1, 2.0, 5, 5, True)+.45*bruit2(a*18, z*3, 1.4, 8, 4, True); R = 7.4-.075*np.maximum(z-20, 0)*1.6+1.1*b_; k = np.arange(a.size).reshape(a.shape); Fa = np.stack([k[:-1, :-1], k[:-1, 1:], k[1:, 1:], k[1:, :-1]], -1).reshape(-1, 4); va = np.clip(.40+.16*b_, .1, .7).reshape(-1); P = np.stack([R*np.cos(a)*1.02, R*np.sin(a)*.98, z], -1).reshape(-1, 3); zb = 15.0
    def deux(f, *q, **o):                                    # chaque chose, et son reflet
        i0 = len(s.P); f(*q, **o)
        for i in range(i0, len(s.P)): s.ajoute(s.P[i]*[1, -1, 1], s.F[i]-(s.F[i].min()-0), s.M[i], s.V[i]*.80, True)
    deux(s.ajoute, P, Fa, TERRE, va, True); X, Z_ = np.meshgrid(np.linspace(-8.5, 3.9, 420), np.linspace(zb-2.6, zb+4, 220)); bo = .7*bruit2(X, Z_, 1.6, 16, 4); e = np.clip(np.minimum((2.9+bo*1.3-X)/1.1, (Z_-zb+1.35+.10*(X+1)*(X < -1)+bo)/.9), 0, 1); Yr = .60*lisse(0, 1, e)+(.34*bruit2(X, Z_, .9, 6, 4, True)+.55*bruit2(X, Z_, 2.4, 26, 3, True))*e*lisse(1.7, 3.2, np.abs(X+.1))+.035*bruit2(X, Z_, .5, 8, 3)*e-.3*(e <= 0); k = np.arange(X.size).reshape(X.shape); deux(s.ajoute, np.stack([X, Yr, Z_], -1).reshape(-1, 3), np.stack([k[:-1, :-1], k[:-1, 1:], k[1:, 1:], k[1:, :-1]], -1).reshape(-1, 4), TERRE, .40, True); yb = .66; q, t = K.blotti()
    deux(s.gens, -1.02, zb, yb, pose=q, tours=t, tourne=90, clairs=(K.VESTE,), coiffe='cheveux', noir=.2); deux(s.gens, 1.02, zb, yb, qui=K.FILLE, coiffe='beguin', clairs=(K.COIFFE,), pose=q, tours=t, tourne=-90, taille=1.52, noir=.2); deux(lampe_, s, 0, yb, zb-.1, 1.7)
    for x, zz, d in ((-4.9, 10, .5), (-4.6, 19, .3), (4.7, 12.5, -.5), (4.4, 22, -.3), (-3.9, 30, .2), (3.8, 33, -.2)): deux(s.poutre, (x, -1, zz), (x+d, 5.9, zz), .34, BOIS, .34)
    for zz in (19.5, 32): deux(s.poutre, (-4.6, 5.7, zz), (4.6, 5.8, zz), .36, BOIS, .34)
    deux(s.poutre, (-4.4, .05, 8.2), (-1.6, .12, 9.4), .26, BOIS, .4); deux(s.poutre, (2.6, .05, 7.2), (4.4, .2, 8.6), .22, BOIS, .4)
    L, I, z, ar, om = s.photo(soleil=(0, 1, 0), ciel=.018, force=0, lampes=[(0, yb+2.2, zb-2.6, 15.0), (0, yb+1.0, zb+2.6, 13.0), (0, -yb-2.2, zb-2.6, 13.0)], ombres=False); L = np.where(I == 0, .03, np.minimum(L, .93)); u = (xx-W/2)/s.f*z; Y = s.o[1]-(yy-s.hor)/s.f*z; eau_ = (Y < 0)
    d = np.clip(yy-s.hor-20, 1, None); on = bruit(H*SS, W*SS, (150, 9), 3, 3)*lisse(0, 260, d)+.6*bruit(H*SS, W*SS, (46, 5), 4, 2)*lisse(-50, 200, d); dx, dy = on*9*SS, on*16*SS; X0, Y0 = xx*SS, yy*SS; re = lambda m: cv2.remap(m.astype('float32'), (X0+dx).astype('float32'), np.maximum((Y0+dy).astype('float32'), 0), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); ma = re(eau_) > .5; Lr = np.where(ma, re(L), L*.7); L = np.where(eau_, np.clip(Lr*.85+.06*np.clip(on, 0, 1)*lisse(900, 200, np.hypot(xx-540, yy-860)), 0, 1), L); fe = (I == FEU).astype('float32'); fe = np.where(eau_, re(fe), fe); cr = np.clip(flou(fe, 1.2)+flou(fe, 10)*1.6+flou(fe, 34)*1.3, 0, 1); L = np.clip(L, 0, 1)**.82; return dict(L_=L, aretes=ar*.5*(~eau_), craie=cr, seed=15, angle=12)


P08 = dict(zE=27., pousse=1., oiseaux=0., phase=0.)            # ce qui bouge dans la planche, pour l'animation
def p08():
    """« Au printemps, Étienne s'en va. »"""
    s = Scene((0, 12.5, 0), hor=470, f=1350); te = terrils([(-118, 560, 84, 50)]); ro = lambda z: 3.2*np.sin(z*.030+.5)+.020*z-1.2+6*np.sin(z*.0085); co = lambda x, z: 1.7*bruit2(x, z, 150, 4, 2)+.28*bruit2(x, z, 30, 7, 3); ch = lambda x, z: np.abs(x-ro(z)) < 1.35
    sil = lambda x, z: .13*np.cos((x+.9*np.sin(z*.02))*2*math.pi/.95)*lisse(190, 60, z)*(1-np.exp(-((x-ro(z))/2.0)**6)); hh = lambda x, z: np.maximum(co(x, z), te(x, z)-1)
    def val(x, z, p_): n = bruit2(x, z, .7, 5, 4); return np.where(te(x, z) > 1.2, .20+.10*n, np.where(ch(x, z), np.clip(.80+.14*n-.18*np.exp(-((np.abs(x-ro(z))-.62)/.14)**2), 0, 1), np.clip(.36+.14*n+.22*lisse(40, 200, z), .1, .9)))
    s.sol(lambda x, z: hh(x, z)+sil(x, z)+np.where(ch(x, z), .03*bruit2(x, z, .5, 2, 3)-.06, 0), val, mat=TERRE, nz=1700, nx=1300); s.fosse(-66, 545, 0, vit=0.); r = random.Random(5); q, t = K.marche_(.02, 0); zE = P08['zE']; s.gens(ro(zE), zE, un(hh, ro(zE), zE), pose=q, tours=t, mains=False, tourne=172, clairs=(K.VESTE,), noir=.12)
    def arbre(x, z, h):
        y = un(hh, x, z)
        def br(a, d, l, e, n):
            b = a+d*l; s.poutre(a, b, e, BOIS, .12)
            if n:
                for _ in range(2 if n < 4 else 3): v = d+np.array([r.uniform(-.62, .62), r.uniform(-.1, .35), r.uniform(-.5, .5)]); br(b, v/np.linalg.norm(v), l*r.uniform(.62, .84), e*.62, n-1)
        br(np.array((x, y-.2, z)), np.array((r.uniform(-.05, .05), 1., 0)), h*.27, h*.035, 6)
    for i in range(8): z = 96+i*30; arbre(ro(z)+(4.2 if i % 2 else -4.2), z, r.uniform(8, 10))
    for x, z in ((40, 175), (48, 182), (57, 178), (66, 190), (-34, 205)): arbre(x, z, 11)
    L, I, z, ar, om = s.photo(soleil=(.70, .46, .30), ciel=.48, force=1.0, brume=.0011, brume_ton=.92); ci = np.clip(nuages(52, 10, .80, pas=(800, 300), calme=.62, lum=(-.5, -.5))-.16*lisse(300, 0, yy), 0, 1); L = np.where(I == 0, ci, L); L = fumees(L, I, z, s, [((-90, 46, 569), [(0, 0), (20, -16), (90, -30), (300, -40)], 2.5, 22, 3, .5)], 566, .35)
    v = np.zeros((H*SS, W*SS), 'float32'); rg = _g(8)                                             # le blé qui lève, planté sur les sillons
    for z_ in np.geomspace(8.5, 330, 330):
        xs = (np.arange(-int(.46*z_/.95)-2, int(.46*z_/.95)+3)+.0)*.95-.9*math.sin(z_*.02)
        if z_ > 120: xs = xs[rg.random(len(xs)) < .5]
        xs = xs+rg.uniform(-.10, .10, len(xs)); zz = z_+rg.uniform(-.25, .25, len(xs))*z_*.011; ok = np.abs(xs-ro(zz)) > 1.7; xs, zz = xs[ok], zz[ok]; yy_ = hh(xs[None], zz[None])[0]+.11; P = s.ecran(np.stack([xs, yy_, zz], -1)); k = s.f/z_*SS*.30*lisse(0, .45, P08['pousse']*1.45-min(1., z_/150))
        for (px, py, _), w in zip(P, rg.uniform(.7, 1.25, len(xs))):
            px, py, kk = px*SS, py*SS, k*w
            if not (0 <= px < W*SS and 0 <= py < H*SS+40): continue
            e = max(1, int(round(kk*.10)))
            if kk < 5: cv2.line(v, (int(px), int(py)), (int(px), int(py-max(2, kk))), .8, 1, cv2.LINE_AA); continue
            for dx, dy, c in ((-.55, -.62, .9), (.06, -1.0, 1.), (.60, -.52, .85), (-.22, -.90, .8), (.34, -.84, .95)): m_ = (int(px+dx*kk*.45), int(py+dy*kk*.72)); cv2.line(v, (int(px), int(py)), m_, c, e, cv2.LINE_AA); cv2.line(v, m_, (int(px+dx*kk), int(py+dy*kk)), c, max(1, e-1), cv2.LINE_AA)
    loin = (I == TERRE)*lisse(70, 240, z)*.55*lisse(.55, 1., P08['pousse'])*(.7+.3*bruit(H*SS, W*SS, (160, 14), 3, 3))*(te(u_ := (xx-W/2)/s.f*z, z) < 1.2)*(np.abs(u_-ro(z)) > 1.5); ho = (I == TISSU); cr = np.clip(np.maximum(v, loin), 0, 1)*(~ho)*(I != BOIS); oi = svg(''.join(f'<path d="M{x-20*k} {y-8*k}q{10*k} {-8*k} {20*k} {8*k}q{10*k} {-16*k} {22*k} {-8*k}" fill="none" stroke="#fff" stroke-width="{3.4*k}" stroke-linecap="round"/>' for x, y, k in ((740+46*P08['oiseaux'], 250-20*P08['oiseaux'], .9), (806+42*P08['oiseaux'], 214-16*P08['oiseaux'], .66), (858+38*P08['oiseaux'], 250-18*P08['oiseaux'], .5), (690+40*P08['oiseaux'], 214-15*P08['oiseaux'], .5), (914+34*P08['oiseaux'], 196-12*P08['oiseaux'], .4)))); return dict(L_=L*(1-oi), aretes=ar*.8, craie=cr*.92, ccol='#6f9a45', seed=17, angle=-58)


def p09():
    """Les gens : Étienne de trois quarts, de profil, de dos ; Catherine ; sa mère."""
    s = Scene((0, 1.25, 0), hor=400, f=1720); ba = K.membres((2, 3, 0, 0), (-2, 3, 0, 0), (-6, 9, 20, -14), (-6, 9, 20, -14)); q, t = K.marche_(.02, .5)
    s.gens(-1.02, 5.6, pose=q, tours=t, tourne=78, mains=False, clairs=(K.VESTE,), noir=.2); s.gens(0, 5.6, pose=K.DEBOUT, tours=K.penche(3, 3), tourne=28, mains=False, clairs=(K.VESTE,), noir=.2); s.gens(.98, 5.6, pose=K.DEBOUT, tours=K.penche(3, 2), tourne=196, mains=False, clairs=(K.VESTE,), noir=.2); s.boite(-9, 9, -.05, 0, 4.6, 9, NEIGE, 1.0)
    L, I, z, ar, om = s.photo(soleil=(-.62, .62, -.55), ciel=.40, force=1.05); L1 = np.where(I == 0, 1., np.where(I == NEIGE, 1-.55*(1-om)*lisse(1.6, .2, np.abs(z-5.9)), L)); a1 = ar*(I != NEIGE)*(I != 0)
    s = Scene((0, 1.25, 0), hor=930, f=1330); s.gens(-1.66, 5.9, qui=K.FILLE, coiffe='beguin', clairs=(K.COIFFE,), pose=ba, tours=K.penche(3, 4), tourne=30, mains=True, taille=1.52, noir=.22); s.gens(-.78, 5.9, qui=K.FEMME, coiffe='fichu', jupe=True, pose=ba, tours=K.penche(6, 8), tourne=26, taille=1.62, noir=.14); q, t = K.blotti(); s.gens(.16, 5.9, pose=q, tours=t, tourne=60, clairs=(K.VESTE,), noir=.2); q, t = K.pousse_(.06); s.gens(1.42, 5.9, qui=K.FILLE, coiffe='beguin', clairs=(K.COIFFE,), pose=q, tours=t, tourne=80, taille=1.52, noir=.22); s.boite(-9, 9, -.05, 0, 4.6, 9, NEIGE, 1.0)
    L, I, z, ar, om = s.photo(soleil=(-.62, .62, -.55), ciel=.40, force=1.05); L2 = np.where(I == 0, 1., np.where(I == NEIGE, 1-.55*(1-om)*lisse(1.6, .2, np.abs(z-6.2)), L)); ha = yy < 838; return dict(L_=np.where(ha, L1, L2), aretes=np.where(ha, a1, ar*(I != NEIGE)*(I != 0)), seed=19)


I_ = {'01': ('01 · Il arrive', p01), '02': ('02 · Au fond', p02), '03': ('03 · La faim', p03), '04': ('04 · La forêt', p04), '05': ('05 · La grève', p05), '06': ('06 · Quatorze morts', p06), '07': ("07 · Dans l'eau", p07), '08': ('08 · Le printemps', p08), '09': ('09 · Les gens', p09)}
if __name__ == '__main__':
    O = Path('out/germinal-planches'); O.mkdir(parents=True, exist_ok=True)
    for k in sys.argv[1:] or I_: Image.fromarray(dessine(**I_[k][1]())).save(O/f'{k}.png'); print(k, flush=True)
    F_ = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 23); w, h = 440, 554; im = Image.new('RGB', (5*(w+14)+14, 2*(h+54)+14), '#f4efe4'); d = ImageDraw.Draw(im)
    for i, k in enumerate(I_):
        x, y = 14+i % 5*(w+14), 14+i//5*(h+54); d.text((x, y), I_[k][0], '#241e21', font=F_)
        if (O/f'{k}.png').exists(): im.paste(Image.open(O/f'{k}.png').resize((w, h), Image.LANCZOS), (x, y+36))
    im.save(O/'feuille.jpg', quality=93)
