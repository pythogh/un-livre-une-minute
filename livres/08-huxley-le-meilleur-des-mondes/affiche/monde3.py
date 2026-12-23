"""Livre 8 · plans 29 à 36, en volume : le phare, la nuit des hélicoptères, le lendemain, le soleil, le comprimé."""
from figures import *
from commun import rampe, sort, douce, mix, zoom, teinte, tr, p, poly
from affiche import _f
from monde1 import rang
from monde2 import comprime_ecran, rocher
import random

# ------------------------------------------------------------ le phare : 11 m, porte vers nous ; toujours dans le même cadre
def _alt(X, Z):
    Y = .22*np.sin(X*.28+Z*.17)+.12*np.sin(X*.7-Z*.42+2)+.05*np.sin(X*2.1+Z*1.3); b = np.exp(-(X/7)**2-(Z/8)**2); return Y*(1-.92*np.exp(-(X/4.5)**2-((Z+3)/9)**2))+.55*b-.52-np.clip(Z-24, 0, 80)*.03+1.7*np.exp(-((Z-46)/12)**2)*(.6+.4*np.sin(X*.09+1))
def _lande():
    X, Z = np.meshgrid(np.sign(np.linspace(-1, 1, 110))*np.abs(np.linspace(-1, 1, 110))**1.7*70, np.linspace(0, 1, 120)**2*110-17, indexing='ij'); Y = _alt(X, Z); return grille(np.stack([X, Y, Z], -1))
LANDE = _lande()
TOUR_ = tour([(1.62, -.5), (1.55, .0), (1.50, .25), (1.40, .27), (1.02, 7.9), (1.04, 8.0), (1.45, 8.08), (1.47, 8.25), (1.0, 8.27), (.78, 8.3), (.78, 8.45), (.001, 8.46)], 60)
_LANT = tour([(.70, 8.4), (.70, 9.75)], 24); _DOME = tour([(.92, 9.72), (.95, 9.82), (.82, 10.1), (.52, 10.42), (.16, 10.60), (.08, 10.75), (.10, 10.85), (.001, 10.95)], 40)
def phare(sc, porte=0., feu=0., haut=0., ombre=True):
    """porte : ouverture, 0 à 1 ; feu : la lumière dans la porte ; haut : la petite fenêtre."""
    sc.met(TOUR_, 'chaux', None, ombre); sc.met(_LANT, 'verre29', None, False); sc.met(_DOME, 'bleu', None, ombre)
    for i in range(10): a = i*.6283; sc.met(tuyau([(.73*Co(a), 8.4, .73*S(a)), (.73*Co(a), 9.8, .73*S(a))], .03, 6), 'noir', None, False); sc.met(tuyau([(1.40*Co(a), 8.25, 1.40*S(a)), (1.40*Co(a), 8.85, 1.40*S(a))], .022, 5), 'noir', None, False)
    b = np.linspace(0, 2*np.pi, 40)
    for y in (8.55, 8.85): sc.met(tuyau(np.c_[1.40*np.cos(b), 0*b+y, 1.40*np.sin(b)], .02, 5), 'noir', None, False)
    for y, m in ((3.9, 'fen29'), (6.1, 'trou')): r = 1.40-.38*(y-.27)/7.63; sc.met(pave(.62, .98, .2, .06), 'pierre29', pose(0, y, -r+.02, rx=-2.8), ombre); sc.met(pave(.40, .74, .1, .03), m, pose(0, y, -r-.06, rx=-2.8), False)
    teindre('fen29', [teinte(NN, PC, haut)]*5); teindre('porte29', [teinte(NN, PC, feu)]*5)
    for x in (-.60, .60): sc.met(pave(.20, 2.15, .55, .05), 'pierre29', pose(x, 1.10, -1.42), ombre)
    a = np.linspace(0, np.pi, 24); sc.met(tuyau(np.c_[.60*np.cos(a), 2.13+.45*np.sin(a), 0*a-1.46], .12, 10), 'pierre29', None, ombre); sc.met(pave(1.75, .16, .8, .05), 'pierre29', pose(0, .06, -1.72), ombre)
    P = np.r_[[(.52, .12)], np.c_[.52*np.cos(a), 2.12+.40*np.sin(a)], [(-.52, .12)]]; V = np.c_[P, np.full(len(P), -1.50)].astype('float32'); T = np.array([(0, i, i+1) for i in range(1, len(P)-1)]); N = np.tile(np.float32([0, 0, -1]), (len(V), 1)); sc.met((V, N, T), 'porte29', None, False)
    D = pose(.52, 0, -1.60, 78*porte)@pose(-.52, 0, 0); F = V.copy(); F[:, 2] = 0; sc.met((F, N, T), 'bleu', D, ombre); F2 = F.copy(); F2[:, 2] = .09; sc.met((F2, N, T), 'bleuf', D, ombre); sc.met(tuyau(np.c_[P, 0*P[:, 0]+.045], .05, 6), 'bleuf', D, False)
    for x in (-.26, 0, .26): sc.met(pave(.02, 2.1, .03, .008), 'noir', D@pose(x, 1.2, -.01), False)
    sc.met(boule(.05, n=12), 'creme', D@pose(-.38, 1.15, -.06), False)
matiere('chaux', ('#28304e', '#6f7488', '#b8ab96', '#eee0c6', '#fffaf0'), doux=.15); matiere('pierre29', ('#1c2440', '#4b5a72', '#7f98a0', '#bfd2cb', '#f0f4e8')); matiere('astre29', (PC,)*5, lueur=1); matiere('fen29', (NN,)*5, lueur=1); matiere('porte29', (NN,)*5, lueur=1); matiere('verre29', ('#0d1a35', '#1f4a7a', '#3f7fae', '#8fc0cf', '#e4f0ee'), brille=.5, serre=14); matiere('herbe', ('#0a1c29', '#174450', '#357a7a', '#80bcb0', '#dcefe3')); matiere('chemin', ('#28304e', '#6d6a6e', '#a99a80', '#d9c9a8', '#f7eedb'))
def _herbes():
    r = random.Random(2); L = []
    for i in range(420):
        z = r.uniform(-12.6, 3); x = r.uniform(-7, 7)
        if abs(x) < .95 or math.hypot(x, z) < 1.9: continue
        L.append((x, z, r.uniform(.18, .46), r.uniform(-.5, .5)))
    return L
HERBES = _herbes()
def herbes(sc, t):
    V, N, T = [], [], []; o = 0
    for x, z, h, i in HERBES:
        w = .10*S(t*2.1+x*.8+z*.3)+.10+.1*i; q = np.float32([(x-.018, -.02, z), (x+.018, -.02, z), (x+w*.35+.012, h*.6, z), (x+w*.35-.012, h*.6, z), (x+w, h, z)])+np.float32([0, float(_alt(np.float64(x), np.float64(z))), 0]); V.append(q); N.append(np.tile(np.float32([.2, .8, -.55]), (5, 1))); T.append(np.array([(0, 1, 2), (0, 2, 3), (3, 2, 4)])+o); o += 5
    sc.met((np.concatenate(V), np.concatenate(N), np.concatenate(T)), 'herbe', None, False)


@functools.lru_cache(1)
def _helico():
    return [(boule(.95, .78, 1.0, 22), 'bleu'), (boule(.86, .66, .62, 18), 'verre29', (0, .06, .50)), (tuyau([(0, .15, -.6), (0, .32, -2.0), (0, .42, -3.4)], [.38, .20, .09], 12), 'bleu'), (pave(.06, .95, .5, .03), 'bleu', (0, .8, -3.4)), (tuyau([(0, .7, 0), (0, 1.15, 0)], .07, 8), 'noir'), (tuyau([(-.7, -1.02, -.9), (-.7, -1.05, .9), (-.7, -.92, 1.15)], .045, 6), 'noir'), (tuyau([(.7, -1.02, -.9), (.7, -1.05, .9), (.7, -.92, 1.15)], .045, 6), 'noir'), (tuyau([(-.7, -1.0, .4), (0, -.5, .4), (.7, -1.0, .4)], .035, 6), 'noir'), (tuyau([(-.7, -1.0, -.4), (0, -.5, -.4), (.7, -1.0, -.4)], .035, 6), 'noir'), (boule(.20, n=14), 'lampe', (0, -.55, .92))]
def helico(sc, M, t, i=0):
    for m in _helico(): sc.met(m[0], m[1], M@pose(*m[2]) if len(m) > 2 else M, False)
    for j in range(2): sc.met(pave(6.0, .03, .17, .01), 'pale', M@pose(0, 1.16, 0, (t*1310+90*j+37*i) % 360), False)
matiere('pale', ('#1a2a4e', '#2b4a80', '#5b84b5', '#8fb0cf', '#cfe0ea'))
HEL = ((-6.2, 9.6, -1.6, 62), (6.0, 10.6, .2, -66), (-3.6, 12.6, 5.5, 140), (5.8, 7.2, -3.6, -50))


ZC = -14.2
def cam29(t):
    a = douce(73.2, 74.6, t); z = ZC+.10*(t-64.4)*(1 if t < 73.2 else 0)+(.88 if t >= 73.2 else 0); return np.array([0, mix(2.35, 1.95, a), mix(z, -9.6, a)]), np.array([0, mix(4.25, 2.05, a), 0])
SOL_D = np.array([-.235, .118, 1.])                               # le soleil, à gauche du phare, juste au-dessus de l'horizon
def soir(t):
    """29 : le soir. 30-31 : la nuit. 32-34 : le lendemain, même cadre. 35 : le soleil."""
    al = rampe(64.40, 65.0, t); j2 = t > 71.1; n = rampe(66.9, 67.9, t)*(1-rampe(70.95, 71.9, t)); pj = rampe(69.10, 69.45, t)*(1-rampe(70.80, 71.10, t)); o, v = cam29(t); f = 1000
    pan = douce(74.80, 75.75, t); d1 = v-o; d1 = d1/np.linalg.norm(d1); sd = SOL_D*(1, (mix(1, .62, rampe(71.5, 75.6, t)) if j2 else 1)-2.6*n, 1); d2 = sd/np.linalg.norm(sd); d = d1*(1-pan)+d2*pan; f = zoom(1000, 1650, pan); cam = vise(o, o+d, f, cy=mix(680, 640, pan)); sc = Scene(); sc.met(LANDE, 'herbe', None, False)
    u, w = np.meshgrid(np.linspace(0, 1, 40), np.linspace(-1, 1, 9), indexing='ij'); zc = mix(-1.95, -15.5, u); xc = w*mix(.62, 1.0, u)*(1+.05*np.sin(zc*2.3)); V_ = np.stack([xc, _alt(xc, zc)+.035-.02*w**2, zc], -1); sc.met(grille(V_), 'chemin', None, False); herbes(sc, t)
    for x, z, k, sd_ in ((-2.6, -5.2, .42, 1), (3.3, -3.0, .6, 2), (2.4, -8.2, .28, 3), (-4.4, -1.0, .8, 4)): sc.met(rocher(sd_), 'pierre29', pose(x, float(_alt(np.float64(x), np.float64(z)))+.05, z, 60*sd_, k=k), True)
    ch = rampe(65.0, 65.35, t)*(1-rampe(66.75, 67.15, t)) if not j2 else 0; phare(sc, ch if not j2 else .55, ch, rampe(65.05, 65.3, t)*(1-rampe(70.75, 71.08, t)) if not j2 else 0)
    Mo = np.eye(4); Mo[:3, :3] = cam.R.T*(np.array([1, 1, 1])*.105*170*np.linalg.norm(d2)/1.); Mo[:3, 3] = o+d2*170; teindre('astre29', [PC]*5); (sc.met(boule(1, 1, .01, 34), 'astre29', Mo, False) if n < .97 else None)
    L = [soleil((-.62, .50, -.55), .50*al*(1-n), (0, 3, -3), 9, 2.0), soleil((-.30, .22, 1), .42*al*(1-n), ombre=False)]
    if ch > 0: L.append(lampe((0, 1.55, -1.52+.0), .80*ch, 4.0, (0, .4, -4), 150, 2.5)); sc.met(john('fier'), {}, pose(0, .14, -2.15, 180 if False else 0), True)
    if n > 0:                                                   # les hélicoptères, et les projecteurs
        for i, (x, y, z, ry) in enumerate(HEL):
            a = sort(67.1+.15*i, 69.0+.12*i, t); b = rampe(70.85, 71.7, t); q = np.array([mix(x*2.6, x, a)+x*1.6*b, mix(y+7, y, a)+.12*S(t*2.1+i)+6*b, mix(60, z, a)]); helico(sc, pose(*q, ry, rz=4*S(t*1.6+i), rx=8*(1-a), k=.62 if i != 2 else .55), t, i)
        if pj > 0: sc.met(john('fier'), {}, pose(0, float(_alt(np.float64(0), np.float64(-3.0)))+.03, -3.0, 0, rz=1.3*S(t*6)), True); L += [lampe((.10, .24, -3.92), 1.5*pj, 4.2, (0, 2.4, -1.4), 140, 1.6), lampe((-5, 8, -7), .28*pj, 9, ombre=False)]
        L.append(soleil((.4, .8, -.4), .13*n*al, ombre=False))
    # la foule : elle arrive des deux côtés, de dos ; au mot « Trop tard », elle se fige, puis baisse la tête
    m = rampe(68.0, 69.5, t)*(1-rampe(70.9, 71.35, t)) if t < 71.36 else sort(71.45, 72.75, t); bouge = 1-rampe(73.30, 73.42, t); inc = 30*rampe(74.25, 74.75, t)
    if m > 0:
        r = random.Random(5)
        for j, (z, X) in enumerate(((-5.2, (-3.0, -2.2, -1.45, 1.4, 2.15, 2.95)), (-6.6, (-2.75, -1.95, -1.2, 1.15, 1.9, 2.7)), (-8.0, (-2.45, -1.55, 1.5, 2.4)))):
            for i, x in enumerate(X):
                sg = 1 if x > 0 else -1; q = np.clip(m*1.35-.06*((i*5+j*3) % 6), 0, 1); X_ = x+sg*(1-q)*5.5; y = .05*abs(S(t*6.4+i*1.9+j))*bouge*(1 if q > .02 else 0); M = pose(X_, y+float(_alt(np.float64(X_), np.float64(z)))-.02, z, -sg*8); sc.met(habitant(0), TON[(i+j) % 3], M, False); sc.met(tete_h(0), {}, M@pose(0, 1.43, 0, 5*S(t*1.3+i)*bouge, rx=inc), False)
    im = rendu(sc, cam, L[:5], ((.15*(1-n)+.05*n)*al, (.13*(1-n)+.05*n)*al, 0, (.12+.10*n)*al), (18, 105, .62*al, teinte(NN, teinte(BL, NN, n), al), teinte(NN, teinte('#cfe0d8', '#14264a', n), al)), creux=(.24, 2.3))
    if pj > 0:                                                  # les faisceaux
        s = ''
        for i, (x, y, z, ry) in enumerate(HEL[:2]+HEL[3:]): a = cam.pt((x, y-.35, z)); b, c = cam.pt((.1*(1 if x > 0 else -1), 7.0, -1.2)), cam.pt((-.5*(1 if x > 0 else -1), .6, -1.6)); s += p(poly([a, b, c]), '#a5c8dd', op=round(.09*pj, 3))
        im = pose_sur(im, s)
    return im, cam.pt(o+d2*170), .105*170/170*f
def fin29(t):
    im, (x, y), R = soir(t)
    if t < 75.6: return im
    g_ = douce(75.6, 76.35, t); return comprime_ecran(fondu(im, rampe(75.65, 76.25, t)), mix(x, 540, g_), mix(y, 640, g_), mix(R, 182, g_), plat=1)


# ------------------------------------------------------------ 36 · le comprimé, tenu devant nous ; il tombe, et les flacons du début reviennent : la boucle est parfaite
def offre(t):
    q = rampe(76.25, 77.1, t); u = t-76.3; k = rampe(76.5, 77.6, t); ch = max(0, t-77.95); lum = mix(0, .40, k)+.60*rampe(77.95, 78.7, t); im = fondu(rang(t-79, ombre_=1), 1-lum) if k > 0 else np.full((H, W, 3), rgb(NN), 'uint8'); y = 640+9*S(u*2)*q-26*rampe(77.65, 77.95, t)+2300*ch*ch
    return comprime_ecran(im, 540, y, mix(182, 200, q), (24*S(u*1.5)+14)*q+260*ch, 26*S(u*1.1+.5)*q, 18*q, 1-q) if y < 1700 else im


def suite(t): return fin29(t) if t < 76.3 else offre(t)
