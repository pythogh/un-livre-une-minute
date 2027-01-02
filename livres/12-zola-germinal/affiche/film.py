"""Germinal au fusain, l'essai animé. 15 images par seconde.
O : l'ouverture (phrases 1 à 6, 11,6 s) en UN SEUL PLAN, sans aucune coupe : la caméra recule au-dessus d'Étienne, découvre la foule qui le suit, puis les quatorze croix, puis Étienne, puis la terre ouverte ; elle descend avec la cage jusqu'à Catherine.
F : le printemps (phrase 36). Un seul monde en volume : les pieds posés ne glissent pas, le grain reste accroché au papier.

    python3 livres/12-zola-germinal/affiche/film.py [O|F [image…]]   → out/germinal-film/   (sans argument : tout, puis les deux montages avec la voix)"""
import subprocess
from multiprocessing import Pool
from scipy.interpolate import PchipInterpolator
from planches import *
N = 15; O = Path('out/germinal-film'); un_ = lambda u: float(np.clip(u, 0, 1)); doux = lambda u: (lambda u: u*u*(3-2*u))(un_(u)); PLANS = {'O': 174, 'F': 50}
V_ = CYCLE/17; ZC = -13.; XC = 3.; PX = 4.4+XC                # la marche : 17 images pour deux pas ; là où la terre est coupée ; le puits
piste = lambda z: -1.6+.045*(33-z)                            # la trace de ses pas dans la neige : x selon z
DIR = math.atan(.045); CZ = V_*C(DIR)
def ou(i): z = 33+CZ*i; return piste(z), z                    # Étienne, devant la foule
def ou2(i): z = -9.6+CZ*(i-80); return piste(z), z            # Étienne, le premier jour
def cle(k): p_ = PchipInterpolator(*zip(*k)); return lambda i: float(p_(i))
z0_ = ou(0)[1]; CAM = dict(z=cle([(0, z0_-5.4), (29, ou(29)[1]-9.4), (51, ou(51)[1]-25), (80, -16.), (104, -43), (126, ZC-37), (146, ZC-27), (160, ZC-12), (170, ZC-6.2), (182, ZC-5.2)]), y=cle([(0, 2.75), (29, 3.4), (51, 5.8), (80, 8.6), (108, 9.0), (118, 7.9), (166, -22.3), (182, -22.7)]),
           x=cle([(0, piste(33)+.5), (51, -.3), (80, 0), (120, 1.6), (138, 2.2), (166, -3.65), (182, -3.15)]), hor=cle([(0, 560), (40, 540), (80, 430), (112, 300), (126, 330), (168, 740), (182, 745)]))
te1 = terrils([(112, 350, 118, 96), (-215, 560, 150, 80)]); TO = [(lambda z, i: (-1.3-.13*i-.008*i*i, z))(17.6-2.05*i, i) for i in range(14)]
def h1(x, z): return np.maximum(congeres(x, z)*lisse(ZC+2, ZC+16, z)+.1, te1(x, z)-1)
def tas(x, z):
    y = np.zeros_like(x)
    for i, (a, b) in enumerate(TO): p_, v = (x-a)/.52, (z-b)/.86; d = (p_**4+v**4)**.25; y = np.maximum(y, .40*np.clip(1.15-d, 0, 1)**.7*(1+.30*bruit2(x, z, .35, 60+i, 3)))
    return y
def traces_(i):
    """Ses pas, exactement là où ses pieds se sont posés, et derrière lui la neige que la foule a piétinée."""
    z = ou(i)[1]-.35; n = int((z-(ZC+3.5))/(C(DIR)*CYCLE/2)); za = z-n*C(DIR)*CYCLE/2; f = pas_de([(piste(v), v) for v in np.linspace(za, za+n*C(DIR)*CYCLE/2, 60)], n, .11, large=.055); zf = ou(i)[1]-6
    return lambda x, z: f(x, z)-.10*np.clip(bruit2(x, z, .55, 71, 3), 0, 1.5)*lisse(zf+.8, zf-.8, z)*lisse(16, 22, z)*lisse(10, 7, np.abs(x-piste(z)))
@lru_cache(None)
def mine_():
    """La terre ouverte de la planche 02, sans rien de ce qui bouge : bâtie une fois."""
    import planches as P_; g = dict(gens=[], lampes=[]); v = P_.Scene.photo, P_.Scene.gens, P_.lampe_
    class Fin(Exception): pass
    def photo(s, **k): g['s'] = s; g['k'] = k; raise Fin
    try: P_.P02.update(berline=False, seule=True); P_.Scene.photo = photo; P_.Scene.gens = lambda s, x, z, y=0, **k: g['gens'].append((x, z, y, k)); P_.lampe_ = lambda s, x, y, z, k=1., **q: g['lampes'].append((x, y, z, k)); P_.p02()
    except Fin: pass
    finally: P_.P02.update(berline=True, seule=False); P_.Scene.photo, P_.Scene.gens, P_.lampe_ = v
    g['P'] = np.concatenate(g['s'].P)+[XC, 0, ZC]; g['F'] = np.concatenate(g['s'].F); g['M'] = np.concatenate(g['s'].M); g['V'] = np.concatenate(g['s'].V); return g
def mine(s, i):
    g = mine_(); s.P.append(g['P']); s.F.append(g['F']+s.n); s.M.append(g['M']); s.V.append(g['V']); s.n += len(g['P']); t = i/N; lam = [(x+XC, y, z+ZC, k) for x, y, z, k in g['k']['lampes']]
    for x, z, y, k in g['gens']:
        if k.get('qui') == K.FILLE: continue
        k = dict(k); q = dict(k['pose']); w = S(t*5.2+x*2.1)
        for m in ('upperarm01.R', 'upperarm01.L', 'lowerarm01.R', 'lowerarm01.L'): p_ = np.array(q[m]); a = math.radians(7*w); q[m] = (p_[0], p_[1]*C(a)-p_[2]*S(a), p_[1]*S(a)+p_[2]*C(a))
        k['pose'] = q; s.gens(x+XC, z+ZC, y, **k)
    for x, y, z, k in g['lampes']: lampe_(s, x+XC, y, z+ZC, k)
    lampe_(s, -4.15, -22.2, ZC-.02, 1.7); lam.append((-4.15, -21.9, ZC-1.2, 5.0))      # la lampe de Catherine
    cage_(s, PX, float(np.interp(i, [0, 104, 112, 158, 174], [.2, .2, -1.2, -20, -22.6])), 14., random.Random(9), lam, ZC)
    for e in (-1.35, 1.35): s.poutre((PX+e, 0, ZC+.5), (PX+e, 14, ZC+.5), .16, BOIS, .1)
    y0, z = -24.2, ZC+.9; av = 1.55*K.avancee(K.FILLE, K.POUSSE)/20; xC = XC-10.15+av*(i-100); q, to = K.pousse_((i % 20)/20); s.gens(xC, z, y0, qui=K.FILLE, coiffe='beguin', clairs=(K.COIFFE,), pose=q, tours=to, tourne=90, taille=1.55, noir=.15); berline(s, xC+1.53, y0, z, 1.12); return lam
def berline(s, x, y, z, k):
    s.ajoute([(x+p_*k, y+v_*k, z+w*k) for p_, v_, w in ((-.55, .32, -.36), (.55, .32, -.36), (.55, .32, .36), (-.55, .32, .36), (-.78, 1.12, -.48), (.78, 1.12, -.48), (.78, 1.12, .48), (-.78, 1.12, .48))], [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7], [4, 5, 6, 7]], BOIS, .24); r = random.Random(3)
    for h_ in (.50, .72, .94): f_ = .55+.23*(h_-.32)/.8; w = z-(.36+.12*(h_-.32)/.8)*k-.02; s.poutre((x-f_*k, y+h_*k, w), (x+f_*k, y+h_*k, w), .02, BOIS, .08)
    for p_ in (-.72, 0, .72): s.poutre((x+p_*.72*k, y+.34*k, z-.385*k), (x+p_*k, y+1.12*k, z-.50*k), .05, FER, .16)
    s.poutre((x-.80*k, y+1.10*k, z-.49*k), (x+.80*k, y+1.10*k, z-.49*k), .06, FER, .5)
    for m in range(46): p_, w = r.uniform(-.66, .66), r.uniform(-.38, .38); e = r.uniform(.10, .19); h_ = 1.12+.26*(1-(p_/.75)**2)*(1-(w/.5)**2)*r.uniform(.5, 1); s.tour(x+p_*k, z+w*k, [(0, y+h_*k-e), (e*k, y+h_*k-e*.3), (e*.8*k, y+h_*k+e*.3), (0, y+h_*k+e*.55)], CHARBON, r.uniform(.05, .22), 6)
    R_ = .19*k; ro = -x/R_; cy = y+R_+.09                     # les roues tournent de la distance parcourue
    for p_ in (-.36, .36):
        for w in (-.40, .40):
            cx, cz = x+p_*k, z+w*k; pt = lambda a: (cx+R_*C(a+ro), cy+R_*S(a+ro), cz)
            for m in range(16): s.poutre(pt(math.pi*m/8), pt(math.pi*(m+1)/8), .06, FER, .12)
            for m in range(5): s.poutre((cx, cy, cz), pt(2*math.pi*m/5), .035, FER, .12)
def fumees_(L, I, z, s, sources, loin, phase, e=1., ton=.10):
    for (p_, route, e0, e1, sd, t) in sources: a = s.ecran(np.array([p_]))[0][:2]; m, l = panache([(a[0]+u*e, a[1]+v*e) for u, v in route], e0*e, e1*e, sd, t, phase); m = m*((I == 0) | (z > loin)); L = L*(1-m)+(ton+.45*l)*m
    return L
def foule():
    r = random.Random(8); return [(a*1.12+r.uniform(-.25, .25), b+r.uniform(-.3, .3), r.random(), r.uniform(-7, 7), .94+.11*r.random()) for b in np.arange(-7, -16, -1.45) for a in range(-9, 10)]
def ouverture(i):
    o = [CAM[k](i) for k in 'xyz']; hor = CAM['hor'](i); f = 1420; s = Scene(tuple(o), hor=hor, f=f); dehors = o[1] > -14; lam = []
    if dehors:
        tr_ = traces_(i); n0 = len(s.F); s.sol(lambda x, z: h1(x, z)+tr_(x, z)+tas(x, z), lambda x, z, p_: np.where(te1(x, z) > 1.2, charbon_neige(te1(x, z), bruit2(x, z, 7, 8, 4), p_), np.where(tas(x, z) > .05, np.clip(.13+.10*bruit2(x, z, .25, 3, 3), .04, .4), .99)), nz=1000, nx=820, z0=max(1.3, abs(o[1])*.8, ZC+2.4-o[2]))
        P = np.concatenate(s.P)
        for k in range(n0, len(s.F)): q = (P[s.F[k]][:, :, 2] > ZC+2.6).all(1); s.F[k], s.M[k] = s.F[k][q], s.M[k][q]
        s.fosse(-36, 250, 6, vit=.34); poteaux(s, h1, [(-17-k*1.0-9*S(k*.33), 30+k*21) for k in range(-1, 12)])
        for x, z, n in ((11, 42, 8), (16, 60, 9)):
            for k in range(n): u, v = x+k*2.6, z+k*1.3+2*S(k); y = un(h1, u, v); s.poutre((u, y-.4, v), (u+.1*S(k*7), y+.9+.15*S(k*3), v), .12, BOIS, .14)
        x, z = ou(i); place(s, x, z, un(h1, x, z), 180+math.degrees(DIR), corps_(K.HOMME, 'marche', (i % 17)/17, 'casquette', False, .12, clairs=(K.VESTE,), vent=.45))
        for n, (dx, dz, ph, to, ta) in enumerate(foule()):
            X, Z_ = x+dx-S(DIR)*dz, z+dz; q = Z_-o[2]
            if q < .6 or abs(X-o[0]) > .46*q+1.2: continue
            place(s, X, Z_, un(h1, X, Z_), 180+math.degrees(DIR)+to, marcheur(n % 16, i/17+ph, lampe=n % 9 == 4), ta)
        for k, (a, b) in enumerate(TO):
            if b-o[2] > 1: y = un(h1, a, b+.9); d = .05*S(k*2.7); b = b+.95; s.poutre((a, y-.2, b), (a+d, y+1.55, b), .11, BOIS, .10); s.poutre((a+d*.7-.42, y+1.10+.03*S(k*5), b), (a+d*.7+.42, y+1.10-.03*S(k*5), b), .10, BOIS, .10); s.boite(a+d*.7-.43, a+d*.7+.43, y+1.15, y+1.20, b-.05, b+.05, NEIGE, .95)
        x, z = ou2(i)
        if z-o[2] > 1: place(s, x, z, un(h1, x, z), 180+math.degrees(DIR), corps_(K.HOMME, 'marche', ((i+6) % 17)/17, 'casquette', False, .12, clairs=(K.VESTE,), vent=.45))
    if o[2] < ZC-1:
        lam = mine(s, i)
        if dehors: s.chevalement(PX, ZC+1.7, 0, .46)
    L, I, z, ar, om = s.photo(soleil=(-.80, .27, .46), ciel=.47, force=1.45, brume=.0015, brume_ton=.86, res=3600, lampes=lam, abri=lambda X: (X[..., 2] < ZC+3.3) & (X[..., 1] < -.3)); t = i/N; dy = hor-455; ci = ciel_qui_passe(-13*t, -dy, 5, -14, .46, pas=(1100, 240), calme=.85); ci = np.clip(ci-.34*lisse(300, 0, yy-dy)+.52*bosse(360-6*t, 400+dy, 380, 190), 0, 1); trou = (o[2] < ZC-1) & (yy > hor+f*(o[1]+.2)/max(1, ZC-o[2])); L = np.where(I == 0, np.where(trou, .06, ci), L)
    if dehors: L = fumees_(L, I, z, s, [((-60, 46, 271), [(0, 0), (-14, -50), (-60, -96), (-190, -130), (-420, -190)], 7, 62, 3, .92), ((-51, 40, 274), [(0, 0), (-10, -40), (-50, -72), (-190, -96), (-420, -120)], 6, 50, 7, .8)], 272-o[2]-3, t*.10, f/1500*250/max(60, 250-o[2]))
    zw = z+o[2]; L = np.where((I == TERRE) & (zw < ZC+.6), np.minimum(L, .30)*.70, L); L = np.where((I == BOIS) & (zw < ZC+.45) & (zw > ZC-.4), np.minimum(L, .30), L); so = (zw < ZC+4) & (I > 0) & (I != NEIGE); L = np.where(so, np.minimum(L, np.where(I == TERRE, .74, .92)), L); return dict(L_=L, aretes=ar*np.where(so, .6, 1), craie=feu(I, .7), seed=3)


# ------------------------------------------------------------ le printemps
def F(j):
    import planches as P_; n = PLANS['F']; t = j/N; u = doux(j/n); vrai = Scene; zE = 21+V_*j; po = [None]
    class S2(Scene):
        def __init__(s, oeil, hor, f): super().__init__((0, 9.0+.5*u, 0), hor=hor, f=f)
    v_pose, v_nu, v_geo = K.marche_, P_.nuages, np.geomspace
    try: P_.Scene, K.marche_, P_.nuages = S2, (lambda f, v=0., *a, **k: v_pose((j % 17)/17, 0.)), (lambda seed, a, haut, pas, calme, lum: ciel_qui_passe(12*t, 0, seed, a, haut, lum, pas, calme)); P_.P08.update(zE=zE, pousse=.12+.88*doux((j-4)/(n-12)), oiseaux=t, phase=t*.06); return P_.p08()
    finally: P_.Scene, K.marche_, P_.nuages = vrai, v_pose, v_nu


FAIRE = dict(O=ouverture, F=F)
def une(a):
    q, i = a; p_ = O/f'{q}{i:03}.png'
    if not p_.exists(): Image.fromarray(dessine(**FAIRE[q](i))).save(p_)
    return a
def montage(q, nom, a, b):
    d = PLANS[q]/N; subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(N), '-i', str(O/f'{q}%03d.png'), '-i', 'voix/12-zola-germinal.mp3', '-filter_complex', f'[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,apad,atrim=0:{d}[a]', '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '21', '-c:a', 'aac', '-b:a', '192k', '-t', str(d), str(O/nom)], check=True)
if __name__ == '__main__':
    O.mkdir(parents=True, exist_ok=True); cv2.setNumThreads(1); a = sys.argv[1:]
    if len(a) > 1: [une((a[0], int(i))) for i in a[1:]]
    else:
        with Pool(2, maxtasksperchild=20) as p_: list(p_.imap(une, [(q, i) for q in (a or 'OF') for i in range(PLANS[q])]))
        montage('O', 'germinal-ouverture.mp4', 0, 11.55); montage('F', 'germinal-printemps.mp4', 73.86, 75.72)
