"""Livre 8 · plans 13 à 28, en volume : l'ascenseur, la réserve, l'orage, la maison, Londres, l'hôpital, la fenêtre, le bureau."""
from figures import *
from commun import rampe, sort, douce, mix, zoom, teinte, tr, p, poly, el
from affiche import _f
from monde1 import place
from monde1 import FOULE, arche
import random


# ------------------------------------------------------------ 13-14 · l'ascenseur aux dos identiques ; le comprimé descend, puis devient le soleil
def ascenseur(t):
    al = rampe(27.05, 27.45, t); ob = rampe(29.7, 30.4, t); cam = Cam((0, 2.02, 0), 7, 0, f=1000); sc = Scene(); dy = 1.35*(t-27); teindre('nuitv', [teinte(VE, NN, ob*.9)]*5)
    for i in range(-3, 6):                                      # la façade d'en face, qui défile derrière la vitre
        y = i*2.1-(dy % 2.1); sc.met(pave(16, .55, .6, .06), 'bleu', pose(0, y, 9.6), False)
        for j in range(-4, 5): sc.met(pave(.95, 1.15, .1, .05), 'nuitv' if (i-int(dy//2.1)*-1+j*3) % 4 else 'bleuf', pose(j*1.45, y+1.05, 9.8), False)
    sc.met(pave(20, 26, .3), 'bleuf', pose(0, 2, 10.2), False)
    for x in (-1.9, -.64, .64, 1.9): sc.met(tuyau([(x, -1, 3.7), (x, 6, 3.7)], .055, 12), 'vert', None, False)
    for y in (1.0, 3.35): sc.met(tuyau([(-3, y, 3.7), (3, y, 3.7)], .05, 10), 'vert', None, False)
    b = rampe(27.75, 28.3, t)*(1-rampe(29.75, 30.25, t))
    for z, X, h in ((3.15, (-1.5, -.9, -.3, .32, .95, 1.55), 0), (2.45, (-1.18, -.55, .08, .72, 1.3), 1), (1.72, (-.86, -.12, .60), 2)):
        for i, x in enumerate(X): lui = h == 1 and i == 2; sc.met(habitant(0), TON[(i+h) % 2], pose(x, 0, z), False); sc.met(tete_h(0), {}, pose(x, 1.43-.02*b*lui+.004*S(t*2+i+h), z, 0, rx=34*b if lui else 0, rz=2*S(t*.8+i+h)), False)
    f_ = al*(1-.86*ob); return rendu(sc, cam, [soleil((-.5, .75, -.75), .52*f_, ombre=False), soleil((.3, .5, .9), .30*f_, ombre=False)], (.12*f_, .10*f_, 0, .20*f_), (5, 14, .35, NN, NN), creux=(.18, 2.4))
def comprime_ecran(im, x, y, R, rx=0., ry=0., rz=0., plat=0., al=1.):
    """Le comprimé, tenu devant nous. plat : 1, il n'est plus qu'un disque de lumière."""
    if R <= 0: return im
    d = 5.; r = R/1000*d; cam = Cam((0, 0, 0), 0, 0, f=1000, cx=x, cy=y); sc = Scene(); teindre('astre', [teinte(a, PC, plat) for a in ('#28304e', '#77717d', '#c0a888', '#eee0c6', '#fffaf0')]); teindre('rainure', [teinte(a, PC, plat) for a in ('#2a2a40', '#6d5c50', '#a98f6c', '#d3bd97', '#f7eedb')])
    M = pose(0, 0, d, ry, rx=-90+rx, rz=rz, k=r); sc.met(comprime(), 'astre', M, False); sc.met(pave(1.12, .05, .085, .02), 'rainure', M@pose(0, .375, 0), False)
    c, m = rendu(sc, cam, [soleil((-.5, .7, -.75), .66*al, ombre=False)], (.24*al, .10, 0, .05), (50, 60, 0, NN, NN), profondeur=True); k = m[..., None]/255.; return (im*(1-k)+c*k).astype('uint8')
matiere('astre', ('#28304e', '#77717d', '#c0a888', '#eee0c6', '#fffaf0')); matiere('rainure', ('#2a2a40', '#6d5c50', '#a98f6c', '#d3bd97', '#f7eedb'))
SX, SY, SR = 632, 372, 165
def plan14(t):
    q = sort(28.70, 29.75, t); g_ = douce(30.05, 30.86, t); y = mix(-260, 600, q)+9*S(t*2); return comprime_ecran(ascenseur(t), mix(540, SX, g_), mix(y, SY, g_), mix(178, SR, g_), 62*(1-rampe(28.8, 30.4, t)), 34*(1-rampe(28.8, 30.5, t)), 130*(1-rampe(28.8, 30.4, t)), g_)


# ------------------------------------------------------------ 15-16 · la réserve : on passe par-dessus la clôture ; l'ombre de l'enfant devient celle d'un homme
def _sable():
    X, Z = np.meshgrid(np.linspace(-1, 1, 90)**3*60+np.linspace(-1, 1, 90)*12, np.linspace(0, 1, 120)**2*78-2, indexing='ij'); Y = .10*np.sin(X*.55+Z*.32)+.07*np.sin(X*.21-Z*.75+1)+.05*np.sin(Z*1.7+X*.25); plat = np.exp(-((X-.6)/2.6)**2)*np.exp(-((Z-9)/6)**2); return grille(np.stack([X, Y*(1-plat*.85), Z], -1))
SABLE = _sable()
@functools.lru_cache(8)
def mesa(seed, w, h):
    r = random.Random(seed); a = np.linspace(0, 2*np.pi, 49); Y = np.array([0, .12, .30, .34, .62, .66, .93, 1.0, 1.0]); R = np.array([1.35, 1.18, 1.10, 1.02, .98, .92, .90, .86, .0]); n = np.array([1+.07*math.sin(7*q+seed)+.05*math.sin(13*q+2*seed) for q in a]); n[-1] = n[0]; return grille(np.stack([np.outer(R, n*np.cos(a))*w, np.repeat(Y[:, None]*h, 49, 1), np.outer(R, n*np.sin(a))*w], -1))
@functools.lru_cache(8)
def rocher(seed): V, N, T = boule(1, .7, .9, 14); r = np.random.default_rng(seed); d = r.normal(size=(9, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); V = V.copy(); [V.__isub__((np.maximum(0, V@q-.52)[:, None]*q).astype('float32')) for q in d]; return V, normales_sans_couture(V, T), T
XJ, ZJ = .72, 8.6
def reserve(t):
    k = douce(30.6, 33.3, t); fin = _f(33.3, 36.7, t); bas = douce(33.2, 36.5, t); h = rampe(34.95, 36.0, t); cam = Cam((0, mix(1.25, 3.35, k), mix(-2.6, 1.2, k)+1.1*fin), mix(-1, 9.0, k), 0, f=1000); sc = Scene()
    al = rampe(30.86, 31.35, t); nu = 1-rampe(36.2, 36.6, t); sc.met(SABLE, 'sable', None, False)
    for sd, x, z, w, hh, m in ((3, -13, 34, 6.5, 6.6, 'terre'), (4, 17, 38, 6.5, 5.6, 'terre'), (8, -4.6, 52, 3.4, 4.2, 'vertf'), (9, 30, 56, 8, 9, 'vertf'), (11, -30, 60, 9, 10, 'vertf')): sc.met(mesa(sd, w, hh), m, pose(x, -.2, z), False)
    for x, w, hh in ((-16.0, 2.2, 1.0), (-14.0, 1.8, 2.0), (-12.2, 2.0, 1.2), (-10.4, 1.3, 2.9)): sc.met(pave(w, hh, 1.8, .06), 'creme', pose(x, 6.35+hh/2, 31.5), False); sc.met(pave(.30, .5, .1, .02), 'noir', pose(x+.2, 6.35+hh*.45, 30.6), False)
    for x, z, s_, sd in ((3.5, 8.6, .75, 1), (-3.2, 12.8, .55, 2), (-1.9, 6.2, .22, 3), (5.4, 13, .9, 4), (-6.5, 9.5, .5, 5)): sc.met(rocher(sd), 'terre', pose(x, .02, z, 40*sd, k=s_), True)
    # la clôture : elle passe vraiment sous nous
    for i in range(-3, 4):
        x = i*2.3+.5; sc.met(tuyau([(x, -.2, 1.1), (x+.03, 1.75, 1.1)], .065, 12), 'noir', None, True)
        for y in (.55, 1.05, 1.55):
            P = [(x+2.3*q, y-.10*4*q*(1-q)+.012*S(t*3+i), 1.1) for q in np.linspace(0, 1, 9)]; sc.met(tuyau(P, .010, 5), 'noir', None, False)
            for q in (2, 4, 6): a = P[q]; sc.met(tuyau([(a[0]-.035, a[1]-.035, 1.08), (a[0]+.035, a[1]+.035, 1.12)], .007, 4), 'noir', None, False); sc.met(tuyau([(a[0]-.035, a[1]+.035, 1.12), (a[0]+.035, a[1]-.035, 1.08)], .007, 4), 'noir', None, False)
    M = lambda s_: pose(XJ, .02, ZJ, 0, k=s_); sc.met(john('debout'), {}, M(.66), False); sc.met(john('debout'), {}, M(mix(.66, 1.02, h)), True, False)
    # le soleil, là où était le comprimé
    ang = math.radians(mix(17.5, 13.0, bas)); d = np.array([.0, S(ang), Co(ang)]); u = cam.R.T@np.array([(SX-540)/1000, (680-mix(SY, 455, bas))/1000, 1.]); u /= np.linalg.norm(u); D = 200.; Mo = np.eye(4); Mo[:3, :3] = cam.R.T*np.array([1, 1, 1])*(SR/1000*D*u@cam.k*1.0); Mo[:3, 3] = cam.o+u*D; sc.met(boule(1, 1, .01, 30), 'lampe', Mo, False)
    ls = np.array([(XJ-.35)*-0-.13, math.tan(math.radians(mix(27, 14.5, bas))), 1.]); f_ = al*nu
    im = rendu(sc, cam, [soleil(ls, 1.15*f_, (0, 0, 7), 11, 2.0), soleil((-.6, .6, -.5), .16*f_, ombre=False)], (.13*f_, .16*f_, 0, .10*f_), (18, 85, .50*f_, teinte(NN, teinte(BL, BF, bas), al), teinte(NN, teinte('#a5c8dd', BC, bas), al)), creux=(.25, 2.0)); return fondu(im, max(0, 1-nu))
def plan15(t):
    im = reserve(t); return comprime_ecran(im, SX, SY, SR, plat=1) if t < 31.0 else im


# ------------------------------------------------------------ 17 · l'orage, la solitude
_ra = random.Random(6); NUAGES = [(_ra.uniform(-20, 20), _ra.uniform(7.5, 16)+0, _ra.uniform(17, 30), _ra.uniform(2.6, 5.2)) for _ in range(90)]
def orage(t):
    E = [(37.42, -2.6, 1), (37.62, -2.4, 2), (38.28, 3.6, 3)]; F = max([0]+[math.exp(-(t-a)*6) for a, _, _ in E if t >= a]); al = rampe(36.55, 36.85, t); sc = Scene(); cam = Cam((0, 1.30, -3.6+.25*(t-36.6)), -9, 0, f=1000)
    for x, y, z, r in NUAGES: sc.met(boule(1, .5, 1, 14), 'orage', pose((x+1.1*(t-36)+20) % 40-20, y, z, k=r), False)
    X, Z = np.meshgrid(np.linspace(-9, 9, 40), np.linspace(-4, 12, 40), indexing='ij'); sc.met(grille(np.stack([X, -.02+.10*np.sin(X*.9)*np.exp(-Z**2*.0)-.045*np.clip(Z-.6, 0, 9)**1.5-.10*np.abs(X-.2)**1.2*.25, Z], -1)), 'roche', None, False)
    for sd, x, z, w, h in ((4, -9, 22, 3.5, 2.6), (3, 10, 20, 4, 3.4), (9, 2, 30, 5, 2.4)): sc.met(mesa(sd, w, h), 'roche', pose(x, -2.2, z), False)
    sc.met(john('fier'), {}, pose(.25, -.02, 0, 6), False); L = [soleil((-.3, .6, -.7), .16*al, ombre=False)]
    for a, x, sd in E:
        u = t-a
        if 0 <= u < .30:
            q = random.Random(sd); P = [(x, 11.5, 15.)]; 
            while P[-1][1] > .2: P.append((P[-1][0]+q.uniform(-.75, .7), P[-1][1]-q.uniform(.7, 1.3), 15.))
            sc.met(tuyau(P, .10*(1-u/.34), 6), 'lampe', None, False); L += [soleil((x*.10, -.10, -.9), .62*(1-u/.34), ombre=False), soleil((x*.12, .5, 1), .7*(1-u/.34), ombre=False)]
    im = rendu(sc, cam, L[:4], (.15*al+.12*F, .10*al, 0, .30*al), (12, 48, .35, NN, teinte(BN, BC, F)), creux=(.3, 2.)); r_ = ''.join(f'M{(i*97+t*520) % 1240-80:.0f} {(i*211+t*1700) % 1500-80:.0f}l-18 70' for i in range(70)); return pose_sur(im, tr(r_, teinte('#31507f', PC, F), 3))
matiere('orage', ('#090e1c', '#101c38', '#1c325c', '#38619a', '#a9c8dc'), doux=.6); matiere('roche', ('#080c18', '#0f1a30', '#1b2e4a', '#355a73', '#9cc3c0'))


# ------------------------------------------------------------ 18-19 · la maison : le livre près du feu, puis la mère et l'enfant
def _texte():
    """Les deux pages, imprimées : le titre à gauche, des lignes à droite."""
    import io, resvg_py; from PIL import Image; from commun import mots, g
    s = g('translate(300 210)', mots('SHAKESPEARE', 70, NO))+''.join(p(f'M{120 if i else 200} {300+i*52}H{480 if i % 3 != 2 else 380}', 'none', PN, 9) for i in range(9)); return np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 870">{s}</svg>', width=600, height=870))).convert('RGBA'))
TEXTE = functools.lru_cache(1)(_texte)
def foyer(t):
    k = douce(39.0, 40.35, t); fin = rampe(41.35, 41.72, t); v = .86+.10*S(t*9.1)+.07*S(t*15.7); al = rampe(38.55, 38.72, t)*(1-fin); o = np.array([mix(.62, .10, k), mix(.92, 1.18, k), mix(-.62, -1.35+.08*(t-40), k)]); cam = vise(o, (mix(.56, .04, k), mix(.02, .66, k), mix(.10, 1.2, k)), 1000); sc = Scene()
    sc.met(plan(-4, 4, -4, 5), 'terre', ombre=False); a = np.linspace(-.25, math.pi+.25, 50); Y = np.linspace(0, 1, 16); R = 3.0*np.cos(Y*1.25)**.55; sc.met(grille(np.stack([np.outer(R, np.cos(a)), np.repeat(Y[:, None]*3.3, 50, 1), 1.0+np.outer(R, np.sin(a))], -1)), 'terre', None, False)
    # le foyer, au fond ; elle et lui, de dos
    for i in range(9): b = i*.698; sc.met(rocher(i % 5+1), 'terre', pose(.0+.42*Co(b), .06, 2.35+.36*S(b), i*50, k=.13), True)
    for ry in (20, 85, 150): sc.met(tuyau([(-.30, .05, 0), (.30, .16, 0)], .045, 10), 'noir', pose(0, .05, 2.35, ry), True)
    for i in range(7):
        x = -.21+.07*i; h_ = (.62-.12*abs(i-3))*(.75+.25*S(t*8.3+i*1.9)); sc.met(tour([(.001, 0), (.075, .05), (.085, .16), (.055, .34), (.02, .50), (.001, .56)], 12), 'feu' if i % 2 else 'braise', pose(x, .10, 2.35+.06*S(i*2.4), 0, rx=5*S(t*5+i), rz=8*S(t*4.1+i*1.3), k=(1.25, max(.2, h_*2.5), 1.25)), False)
    sc.met(mere(), {}, pose(-.26, 0, 1.05, 4), True); sc.met(enfant(), {}, pose(.20, 0, 1.00, -6), True)
    ML = pose(.62, .0, -.06, 14); livre(sc, ML, t, vent=.32, images=False)
    sc.met(tour([(.001, 0), (.10, .0), (.15, .08), (.155, .18), (.10, .27), (.085, .30), (.10, .33), (.085, .325), (.07, .28)], 26), 'cuivreb', pose(-1.15, 0, .75), True)
    im = rendu(sc, cam, [lampe((.0, .62, 2.25), 1.75*v*al, 1.5, (0, .30, .6), 150, 5), lampe((1.2, 1.7, -1.6), 1.15*al*(1-.8*k), 1.3), soleil((.2, .8, -.7), .05*al, ombre=False)], (.06*al, .05*al, 0, .06*al), (3, 9, .15, NN, NN), creux=(.14, 2.4))
    if al > .3 and k < .97:                                     # le texte est imprimé sur la page de gauche
        c = [cam.pt((ML@np.r_[q, 1])[:3]) for q in ((-.192, .062, .285), (-.012, .056, .285), (-.012, .056, .010), (-.192, .062, .010))]; tx = TEXTE().copy(); tx[..., 3] = (tx[..., 3]*al*(1-rampe(.75, .97, k))).astype('uint8'); im = colle(im, tx, c)
    return im
matiere('braise', ('#f7e7c0',)*5, lueur=1); matiere('cuivreb', ('#14303c', '#1f5663', '#3f8582', '#80bcb0', '#dcefe3'), brille=.4)


# ------------------------------------------------------------ 20-21 · la même mère et le même enfant, sur la place de Londres ; la foule se détourne ; puis lui, seul au milieu
MAMAN = 43.35
def _rangs():
    r = random.Random(4); L = []
    for j, z in enumerate((3.1, 2.15, 1.15, .1, -.95)):
        for i in range(-5, 6):
            x = i*.86+(.43 if j % 2 else 0)
            if abs(x) < (1.30, 1.18, 1.10, 1.0, .86)[j] or abs(x) > 4.4: continue
            L.append((x, z, j, r.randrange(3)))
    return L
RANGS = _rangs()
def londres(t):
    al = rampe(41.70, 42.35, t); k = douce(44.35, 46.1, t); q = douce(45.3, 48.0, t); o = np.array([mix(0, 1.6, k)*(1-.3*q), mix(1.55, 9.5, k)-1.5*q, mix(-3.4+.26*(min(t, 44.4)-41.7), -9.6, k)+1.2*q]); cam = vise(o, (0, mix(.86, .55, k), mix(1.2, .3, k)), 1000); sc = Scene(); place(sc, 62 if k < .2 else 80); ap = t > 45.05
    teindre('pierre', ('#28304e', '#77717d', '#c0a888', '#eee0c6', '#fffaf0'))
    if not ap: sc.met(mere(), {}, pose(-.26, .26, 1.05, 4), True); sc.met(enfant(), {}, pose(.20, .26, 1.00, -6), True)
    else: sc.met(john('fier'), {}, pose(0, .26, .6, 8*S(t*.8)), True)
    for x, z, j, c in RANGS:
        sg = 1 if x > 0 else -1; d = MAMAN+.09*(4-j)+.03*abs(x); to = 128*rampe(d, d+.30, t)*(1-rampe(45.4, 46.1, t)); s_ = .30*rampe(46.0, 47.4, t)*(abs(x)-.8)
        if math.hypot(x-o[0], z-o[2]) < .8 and o[1] < 2.3: continue
        cible = -math.degrees(math.atan2(x, .6-z))*rampe(45.5, 46.6, t); sc.met(habitant(0), TON[c], pose(x-sg*s_, .13 if math.hypot(x, z) > 2.75 else .26, z, sg*to*.35+cible), False); sc.met(tete_h(0), {}, pose(x-sg*s_, (.13 if math.hypot(x, z) > 2.75 else .26)+1.43, z, sg*to+cible, rz=2*S(t*.9+x*3)), False)
    if k > 0:
        for i, (x, z, c, r_) in enumerate(FOULE):
            if r_ > 5 and not (abs(x) < 5 and -1.6 < z < 3.8): pose_habitant(sc, x, z, -math.degrees(math.atan2(x, .6-z)), 4*S(t+i), ton=c, n=1, y=.13)
    if 44.2 < t < 45.7: Q = o+cam.R.T@np.array([mix(1.1, -1.4, _f(44.55, 45.6, t)), -1.62+.05, .82]); sc.met(habitant(0), TON[2], pose(*Q), False); sc.met(tete_h(0), {}, pose(Q[0], Q[1]+1.43, Q[2]), False)       # quelqu'un passe tout près : c'est là que tout change
    return fondu(rendu(sc, cam, [soleil((.42, .62, .85), .62*al, (0, 0, .5), 6, 2.2), soleil((-.5, .7, -.7), .20*al, ombre=False)], (.10*al, .12*al, 0, .14*al), (12, 70, .55*al, teinte(NN, VE, al), teinte(NN, VC, al)), creux=(.22, 2.5)), rampe(47.62, 47.98, t))


# ------------------------------------------------------------ 22-23 · la salle ; au bout, son lit ; il est à genoux
def lit_h(sc, x, z, vide=False, ecran=1., t=0., i=0, ry=0.):
    M = pose(x, 0, z, ry)
    for X in (-.42, .42):
        for Z in (-.95, .95): sc.met(tuyau([(X, 0, Z), (X, .45, Z)], .025, 8), 'vertf', M, True)
    sc.met(pave(.98, .14, 2.06, .05), 'vert', M@pose(0, .46, 0), True); sc.met(pave(.94, .20, 2.0, .08), 'menthe', M@pose(0, .62, 0), True)
    u, v = np.meshgrid(np.linspace(-1, 1, 30), np.linspace(0, 1, 26), indexing='ij'); b = 0 if vide else .16*np.exp(-(u/.42)**2)*(1-.35*v); Y = .735+b+.012*np.sin(9*v+3*u)-.22*np.clip(np.abs(u)-.88, 0, 1)*8*(1); sc.met(grille(np.stack([.53*u, Y, -1.0+1.35*v], -1)), 'laine' if vide else 'bleu', M, True)
    P = boule(.36, .10, .24, 22, .6); V = P[0].copy()
    if vide: V[:, 1] -= .085*np.exp(-((V[:, 0]/.15)**2+(V[:, 2]/.11)**2))*(V[:, 1] > 0)
    sc.met((V, normales_sans_couture(V, P[2]), P[2]), 'creme', M@pose(0, .80, .72), True)
    if not vide: sc.met(tete_h(0 if i < 3 else 1), {}, M@pose(0, .86, .42, rx=88), False)
    for y in (.75, 1.10): sc.met(tuyau([(-.48, y, 1.06), (.48, y, 1.06)], .028, 8), 'vert', M, True)
    for X in (-.48, .48): sc.met(tuyau([(X, .3, 1.06), (X, 1.10, 1.06)], .032, 8), 'vert', M, True)
    sc.met(tuyau([(.0, 1.1, 1.10), (0, 1.55, 1.10)], .03, 8), 'vertf', M, True); sc.met(pave(.86, .58, .12, .06), 'noir', M@pose(0, 1.82, 1.08, rx=-8), True); teindre('ecran', [teinte(NN, (BC, '#a5d0c3', PC, VE)[int(t*3.3) % 4], ecran)]*5) if vide else None; sc.met(pave(.74, .46, .02, .01), 'ecran' if vide else ('ecran1', 'ecran2')[(int(t*2.6)+i) % 2], M@pose(0, 1.82, 1.008, rx=-8), False)
matiere('ecran', (BC,)*5, lueur=1); matiere('ecran1', (BC,)*5, lueur=1); matiere('ecran2', ('#a5d0c3',)*5, lueur=1); matiere('jour', ('#e4f0ee',)*5, lueur=1)
FL = 13.0
def salle(t):
    k = douce(47.7, 50.6, t); j = douce(50.7, 52.4, t); off = rampe(49.35, 49.65, t); al = rampe(47.95, 48.4, t); o = np.array([mix(mix(-.35, -.55, k), -1.75, j), mix(mix(2.0, 1.95, k), 2.15, j), mix(mix(-1.2, 8.7, k), 8.9, j)]); cam = vise(o, (mix(.05, -.12, k)+.0*j, mix(mix(1.1, .95, k), .62, j), mix(mix(9, FL, k), FL-.45, j)), 1000); sc = Scene(); L = 3.3
    sc.met(plan(-L, L, -3, 16), 'sol', ombre=False); sc.met(pave(2*L+.6, 5, .3), 'vert', pose(0, 2.5, 15.6), False)
    for i in range(20): sc.met(pave(2*L, .006, .02, .002), 'vertf', pose(0, .002, -3+i), False)
    for sg in (-1, 1):
        sc.met(pave(.3, 5, 19), 'vert', pose(sg*(L+.15), 2.5, 6.2), False); sc.met(pave(.10, 1.05, 19, .03), 'vertf', pose(sg*L, .52, 6.2), False)
        for i in range(9): z = -1.6+i*2.0; sc.met(pave(.06, 1.75, .95, .03), 'jour', pose(sg*(L-.01), 2.75, z), False); sc.met(pave(.12, .07, .97, .02), 'bleuf', pose(sg*(L-.04), 2.75, z), False); sc.met(pave(.12, 1.8, .06, .02), 'bleuf', pose(sg*(L-.04), 2.75, z), False); sc.met(pave(.24, .08, 1.15, .03), 'creme', pose(sg*(L-.08), 1.82, z), False)
        for i in range(6): z = -.3+i*2.05; (lit_h(sc, sg*2.12, z, False, 1, t, i, ry=sg*90) if z > o[2]-1.5 else None)
    for i in range(8): z = -1+i*2.0; sc.met(tuyau([(0, 5, z), (0, 3.75, z)], .015, 6), 'noir', None, False); sc.met(boule(.20, .14, .20, 16), 'lampe', pose(0, 3.65, z), False)
    lit_h(sc, .0, FL, True, 1-off, t); sg_ = .012*S(t*13)*rampe(49.6, 50.0, t); sc.met(john('genoux'), {}, pose(-.80, 0+sg_*.4, FL+.02, 88, rx=1.5*S(t*6.5)*rampe(49.6, 50., t)), True)
    for i, (x, z) in enumerate(((.95, FL-1.25), (.42, FL-1.62), (1.25, FL-.55), (1.42, FL+.18), (-.15, FL-1.85))):          # les jumeaux, venus regarder
        e = sort(50.55+.05*i, 51.15+.05*i, t); X, Z = x+(1-e)*1.7, z-(1-e)*.5
        if e > 0: a = math.degrees(math.atan2(-.8-X, FL-Z)); inc = 17*rampe(51.55, 51.85, t)-30*rampe(52.0, 52.3, t); M = pose(X, .018*abs(S(t*9+i))*(1-e), Z, a, k=.70); sc.met(habitant(0), TON[1], M, False); sc.met(tete_h(0), {}, M@pose(0, 1.43, 0, 0, rz=inc), False)
    f_ = al*(1-.42*off); return fondu(rendu(sc, cam, [soleil((-.85, .75, -.30), .50*f_, (0, .4, FL-.4), 3.2, 2.6), lampe((.2, 3.4, FL-1.6), .62*al*(.4+.6*off), 2.6, ombre=False), soleil((.6, .7, -.5), .18*f_, ombre=False)], (.14*f_, .12*f_, 0, .10*f_), (6, 24, .30*f_, VC, VE), creux=(.20, 2.6)), rampe(52.38, 52.62, t))


# ------------------------------------------------------------ 24 · une marée de têtes, les boîtes de comprimés
@functools.lru_cache(1)
def boite(): return [(pave(.44, .22, .30, .02), 'creme'), (pave(.446, .07, .306, .02), 'vert'), (pave(.45, .03, .31, .012), 'menthe')]
def met_boite(sc, M, ombre=True): a, b, c = boite(); sc.met(*a, M@pose(0, .11, 0), ombre); sc.met(*b, M@pose(0, .10, 0), ombre); sc.met(*c, M@pose(0, .225, 0), ombre); sc.met(comprime(), 'creme', M@pose(-.10, .10, -.150, rx=-90, k=.045), False)
def maree(t):
    al = rampe(52.62, 53.0, t); g_ = douce(54.25, 55.2, t); av = .5*_f(52.6, 55.2, t); cam = Cam((0, 2.95, .15), 15, 0, f=1080); sc = Scene(); sc.met(plan(-9, 9, 0, 18), 'solb', ombre=False)
    sc.met(pave(20, 8, .4), 'vert', pose(0, 4, 17.5), False)
    for x in (-3.6, 0, 3.6): a = np.linspace(0, np.pi, 24); P = np.r_[[(1.35, 0)], np.c_[1.35*np.cos(a), 4.2+1.35*np.sin(a)], [(-1.35, 0)]]; V = np.c_[P[:, 0]+x, P[:, 1], np.full(len(P), 17.2)].astype('float32'); sc.met((V, np.tile(np.float32([0, 0, -1]), (len(V), 1)), np.array([(0, i, i+1) for i in range(1, len(P)-1)])), 'jour', None, False); sc.met(tuyau(np.c_[P[:, 0]+x, P[:, 1], np.full(len(P), 17.1)], .12, 10), 'menthe', None, False)
    r = random.Random(3)
    for j in range(15):
        z = 2.75+j*.92-av*1.1
        for i in range(-8, 9):
            x = i*.72+(.36 if j % 2 else 0)+r.uniform(-.06, .06)+.045*S(t*3.0+j*.9); y = .035*abs(S(t*4.4+i*1.7+j))
            if abs(x)/z > .66: continue
            sc.met(habitant(1), TON[(i*5+j*3) % 3], pose(x, y, z, 180), False); sc.met(tete_h(0 if j < 4 else 1), {}, pose(x, y+1.43, z, 180+8*S(t+i*2+j), rz=5*S(t*2.2+i+j)), False)
    sc.met(pave(6, .12, .9, .04), 'vert', pose(0, 1.60, 1.75), True); sc.met(pave(6, 1.6, .7, .03), 'vertf', pose(0, .8, 1.75), True)
    for x, y, ry in ((-.98, 1.66, 4), (-.49, 1.66, -3), (.98, 1.66, 5), (-.72, 1.90, 8), (1.10, 1.90, -6), (-1.2, 1.90, -4)): met_boite(sc, pose(x, y, 1.66, ry))
    o = cam.o+cam.R.T@np.array([0, -.10, .30]); a, b = np.array([.30, 1.66, 1.66]), o; q = mix(a, b, g_)+np.array([0, .16*S(math.pi*g_), 0]); met_boite(sc, pose(*q, -8*(1-g_)+20*g_, rx=70*g_))
    im = rendu(sc, cam, [soleil((-.5, .8, .25), .22*al, (0, 1.7, 1.5), 3, 2.5), soleil((0, .42, 1), .95*al, ombre=False), lampe((-.6, 3.1, .5), .55*al, .75, ombre=False)], (.015*al, .06*al, 0, .55*al), (6, 24, .42*al, VC, VE), creux=(.2, 2.6)); return fondu(im, rampe(55.02, 55.22, t))


# ------------------------------------------------------------ 25 · John à la fenêtre, les comprimés tombent vers nous
def _pluie():
    r = random.Random(12); return [dict(t0=54.95+1.5*(i/150)**.9, x=.70+r.uniform(-.10, .12), vx=r.gauss(-.20, .40), vz=-r.uniform(1.2, 6.4), v0=r.uniform(-.2, 1.5), w=r.uniform(140, 520)*r.choice((-1, 1)), a=r.uniform(0, 360), b=r.uniform(0, 360)) for i in range(150)]
PLUIE = _pluie(); ZF, PAS25 = 4.0, 3.3
def fenetre(t):
    al = rampe(55.20, 55.45, t); k = _f(55.2, 57.2, t); gros = rampe(56.72, 57.08, t); cam = vise((mix(-.9, -.35, k), 1.35, mix(-3.3, -2.9, k)), (mix(.10, .16, k), mix(4.35, 4.10, k), ZF), 2050, roulis=mix(-4, 1.5, k)); sc = Scene()
    for e in range(-1, 6):                                     # un mur épais, percé de hautes fenêtres
        y0 = 3.05+e*PAS25; sc.met(pave(24, .16, .62, .06), 'vert', pose(0, y0-.16, ZF-.08), True); sc.met(pave(24, .10, .40, .04), 'vert', pose(0, y0-.30, ZF+.0), True)
        for i in range(-4, 5):
            x = i*2.5; ici = i == 0 and e == 0
            for sg in (-1, 1): sc.met(pave(.56, PAS25, .7, .03), 'bleu', pose(x+sg*1.0, y0+1.5, ZF+.35), True)
            sc.met(pave(1.6, .62, .7, .03), 'bleu', pose(x, y0+.12, ZF+.35), True); sc.met(pave(1.6, .95, .7, .03), 'bleu', pose(x, y0+2.90, ZF+.35), True); sc.met(pave(1.62, .09, .95, .03), 'vert', pose(x, y0+.45, ZF+.18), True)
            sc.met(pave(1.6, 2.2, .05, .01), 'jour25' if ici else ('vitren', 'vitreb')[(i*3+e*5) % 4 == 0], pose(x, y0+1.45, ZF+(1.5 if ici else .55)), False)
            if not ici: sc.met(pave(.07, 2.1, .10, .02), 'vert', pose(x, y0+1.45, ZF+.48), True); sc.met(pave(1.5, .07, .10, .02), 'vert', pose(x, y0+1.55, ZF+.48), True)
    b = rampe(54.9, 55.5, t); bal = 3*S(t*8.5); sc.met(john('fenetre'), {}, pose(-.34, 2.66, ZF+.34, 118, k=1.14)@pose(0, 0, 0, bal*.4), True)
    met_boite(sc, pose(.50, 4.02, ZF-.06, 20, rz=-30-95*b+bal, k=1.05), True)
    for c in PLUIE:
        u = t-c['t0']
        if u < 0: continue
        q = np.array([c['x']+c['vx']*u, 3.92+c['v0']*u-3.4*u*u, ZF-.12+c['vz']*u])
        if q[1] < .15 or cam.z(q) < .5: continue
        pilule(sc, pose(*q, c['a']+c['w']*u, rx=c['b']+c['w']*.7*u, k=.072), rainure=cam.z(q) < 5)
    if gros > 0:                                                # le dernier vient tout près
        q = cam.o+cam.R.T@np.array([mix(.25, 0, gros), mix(.55, 0, gros), mix(2.6, .80, gros)]); a, bb = 300*(1-gros), 260*(1-gros); Mo = np.eye(4); Mo[:3, :3] = cam.R.T@pose(rx=-90+bb, ry=a)[:3, :3]*mix(.10, .30, gros); Mo[:3, 3] = q; pilule(sc, Mo, mat='astreb', ombre=False)
    return rendu(sc, cam, [soleil((-.85, .70, -.55), .74*al, (0, 5, ZF), 6, 1.8), lampe((0, 4.5, ZF+.9), .55*al, 1.6, ombre=False), soleil((.6, -.1, -.8), .16*al, ombre=False)], (.12*al, .05*al, 0, .12*al), (12, 40, .4*al, teinte(NN, BC, al), teinte(NN, VC, al)), creux=(.22, 2.6))
matiere('vitren', (BN,)*5, lueur=1); matiere('vitreb', ('#2a5c96',)*5, lueur=1); matiere('jour25', ('#a5d0c3',)*5, lueur=1); matiere('astreb', ('#77717d', '#c0a888', '#eee0c6', '#fbf3e2', '#fffdf6'))


# ------------------------------------------------------------ 26-28 · le comprimé roule jusqu'à la porte ; on entre ; son ombre monte
ZP, ZB = 5.2, 14.0
def bureau(t):
    """Une seule pièce, un seul mouvement : l'antichambre, la porte, le bureau."""
    r_ = rampe(56.95, 58.45, t); ou = douce(57.75, 58.95, t); e = douce(58.35, 61.2, t); j = douce(61.2, 64.3, t); om = douce(61.9, 64.2, t); al = 1.
    o = np.array([mix(.0, -.10, e), mix(.62, 1.86, max(e, .75*rampe(57.3, 58.5, t))), mix(mix(-1.5, 5.75, e), 6.35, j)]); cam = vise(o, (0, mix(mix(.75, 1.35, rampe(57.3, 58.5, t)), 1.62, e)+.25*j, mix(ZP, ZB, e)), 1000); sc = Scene()
    # antichambre
    sc.met(plan(-4, 4, -4, ZP), 'solb', ombre=False); mur = 'bleu'
    for sg in (-1, 1): sc.met(pave(3.0, 7, .5, .04), mur, pose(sg*2.75, 3.5, ZP), True); sc.met(pave(.24, 3.7, .75, .05), 'vert', pose(sg*1.30, 1.85, ZP), True)
    sc.met(pave(9, 3.4, .5, .04), mur, pose(0, 5.35, ZP), True); sc.met(pave(2.84, .28, .75, .05), 'vert', pose(0, 3.72, ZP), True)
    for sg in (-1, 1):
        x = sg*(.60+1.12*ou); sc.met(pave(1.18, 3.55, .20, .03), 'bleuf', pose(x, 1.78, ZP+.05), True)
        for y, h in ((.75, 1.15), (2.45, 1.75)): sc.met(pave(.86, h, .07, .05), 'bleu', pose(x, y+.05, ZP-.06), False)
        sc.met(tuyau([(x-sg*.44, 1.35, ZP-.16), (x-sg*.44, 2.05, ZP-.16)], .035, 12), 'creme', None, False); sc.met(pave(.3, 7, 10), mur, pose(sg*3.9, 3.5, 0), False)
        z = 3.55; sc.met(habitant(0), TON[0], pose(sg*.72, 0, z, 0), False); sc.met(tete_h(0), {}, pose(sg*.72, 1.43, z, -sg*8*S(t*.9)), False)
    # le bureau : tapis, table, haut fauteuil ; au mur, la roue de l'État
    sc.met(plan(-7, 7, ZP, ZB+4.4), 'sol', ombre=False); sc.met(pave(2.4, .03, 8.2, .01), 'tapis', pose(0, .015, ZP+4.4), False)
    sc.met(pave(3.8, .11, 1.3, .04), 'creme', pose(0, .98, ZB-.9), True); sc.met(pave(3.4, .95, .9, .05), 'bleu', pose(0, .47, ZB-.75), True); sc.met(pave(.30, .06, .22, .02), 'noir', pose(-1.2, 1.07, ZB-1.1), True); sc.met(tuyau([(1.45, 1.03, ZB-1.0), (1.45, 1.45, ZB-1.0)], .02, 8), 'noir', None, True); sc.met(tour([(.001, .22), (.07, .20), (.20, .0), (.18, .0)], 22), 'vert', pose(1.45, 1.42, ZB-1.0), True)
    a = 14*S((t-59)*.9)*rampe(59.2, 60.2, t); M = pose(.0, 0, ZB+.45, a); sc.met(pave(1.25, 1.75, .26, .12), 'cuir', M@pose(0, 1.62, 0, rx=5), True)
    for x in (-.36, 0, .36): sc.met(pave(.30, 1.5, .12, .055), 'cuir', M@pose(x, 1.62, -.13, rx=5), True)
    for x in (-.72, .72): sc.met(pave(.16, .5, .7, .07), 'cuir', M@pose(x, .95, .35), True)
    sc.met(tuyau([(0, 0, 0), (0, .8, 0)], .06, 12), 'noir', M, True)
    W0 = ZB+2.6; sc.met(pave(14, 9, .4, .04), 'mur28', pose(0, 4.5, W0), True); sc.met(roue(), {'rouge': 'mur28'}, pose(0, 3.75, W0-.24, rz=0, k=1.55), True); sc.met(pave(14, 1.0, .12, .03), 'vertf', pose(0, .5, W0-.24), True)
    for x in (-3.6, 3.6): sc.met(tuyau([(x, 0, W0-.25), (x, 9, W0-.25)], .30, 18), 'mur28', None, True)
    for sg in (-1, 1): sc.met(pave(.4, 9, 14), 'mur28', pose(sg*5.2, 4.5, ZP+6), True); [sc.met(pave(.5, 2.6, 1.2, .05), 'bibli', pose(sg*4.85, 1.6, ZP+2.5+i*1.7), True) for i in range(5)]
    sc.met(pave(14, .3, 14), 'vertf', pose(0, 8.2, ZP+6), False)
    # le comprimé qui roule ; lui, toujours de dos
    if t < 60:
        x, z = mix(.0, .16, r_), mix(-1.18, 3.0, r_); R = mix(.24, .15, r_); tombe = rampe(58.25, 58.5, t); M = pose(x, mix(R, .06, tombe), z, 90*0+12*r_, rx=0)@pose(rz=mix(90, 0, tombe))@pose(ry=-math.degrees((z+1.18)/R))
        if t < 57.62: q = 1-rampe(57.08, 57.62, t); c = cam.o+cam.R.T@np.array([0, 0, .80]); M[:3, 3] = mix(M[:3, 3], c, q); Mo = cam.R.T@pose(rx=-90)[:3, :3]*.30; M[:3, :3] = M[:3, :3]*R*(1-q)+Mo*q if q < 1 else Mo; 
        else: M[:3, :3] *= R
        pilule(sc, M, mat='astreb', ombre=True)
    zj = mix(3.55, 9.2, douce(58.7, 61.0, t)); sc.met(john('fier' if t > 60 else 'debout'), {}, pose(-.55*rampe(59.6, 61.4, t), .03 if zj > ZP else 0, zj, 3*S(t*.7)), True)
    # derrière lui, une lumière basse se lève : l'ombre court au sol, grimpe sur la table, le fauteuil, la vitre
    ch = rampe(59.2, 60.2, t); L = [lampe((mix(-.6, -1.02, om), mix(3.4, .50, om), mix(ZP+.6, 7.75, om)), mix(.62, 1.75, om)*ch, 7.5, (mix(0, .5, om), mix(.9, 2.2, om), ZB), 128, 2.0), soleil((-.45, .8, -.5), .40*(1-.80*om), ombre=False), soleil((.3, .35, 1), .12, ombre=False)]
    if t < 59.6: L.append(lampe((0, 4.6, 2.0), .62*(1-ch), 5, (0, 0, 3.4), 120, 4)); L.append(lampe((.0, 1.6, -1.4), .5*(1-ch), 2.2, ombre=False))
    return rendu(sc, cam, L, (.12*(1-.80*om), .11*(1-.75*om), 0, .14), (15, 55, .3, NN, NN), creux=(.22, 2.5))
matiere('mur28', ('#0a1c29', '#174450', '#2f6f72', '#6aa79c', '#c3ded2'))
matiere('cuir', ('#070c18', '#0f1c3c', '#17386e', '#2f6cae', '#a5c8e0'), brille=.30, serre=18); matiere('tapis', ('#0d2733', '#17424f', '#2a6a6c', '#4f9691', '#9ccbbd')); matiere('bibli', ('#0d1426', '#16263f', '#22456a', '#3a6d93', '#8fb8cc')); matiere('villeA', ('#5f87ad', '#8fb0cf', '#a5c8dd', '#c6dfe2', '#e4f0ee'), doux=.6); matiere('villeB', ('#3f8582', '#6fb0a6', '#9ccbbd', '#c2ded2', '#eaf5ee'), doux=.6); matiere('ciel27', (PC,)*5, lueur=1)


def suite(t):
    if t < 28.60: return ascenseur(t)
    if t < 30.88: return plan14(t)
    if t < 36.60: return plan15(t)
    if t < 38.55: return fondu(orage(t), rampe(38.42, 38.55, t))
    if t < 41.74: return foyer(t)
    if t < 47.98: return londres(t)
    if t < 52.62: return salle(t)
    if t < 55.22: return maree(t)
    if t < 57.12: return fenetre(t)
    if t < 64.40: return fondu(bureau(t), rampe(63.95, 64.38, t))
    from monde3 import suite as s3; return s3(t)
