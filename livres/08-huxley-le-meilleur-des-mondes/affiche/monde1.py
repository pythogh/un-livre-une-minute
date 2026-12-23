"""Livre 8 · plans 1 à 12, en volume : les flacons, la place, le hall, les berceaux, la pouponnière, le dortoir."""
from figures import *
from commun import rampe, sort, douce, mix, zoom, teinte, voix
from affiche import _f
import random


# ------------------------------------------------------------ 1-2 · les flacons glissent, la vanne se ferme
def travelling(t):
    v, a = 2.9, 1.6; T = 2*(6.4-v*a)/v; u = min(max(0, t-a), T); return -6.4+v*min(t, a)+v*(u-u*u/(2*T))
def rang(t, vanne=True, ombre_=1.):
    cx = travelling(t); cam = Cam((cx, 1.55, 0), 1, 0, f=1000); sc = Scene(); lum = rampe(2.86, 3.14, t)
    sc.met(plan(cx-14, cx+14, 0, 14), 'solb', ombre=False).met(pave(30, 7, .4), 'bleuf', pose(cx, 3.4, 13.4), False)
    for x in range(-26, 20, 3): sc.met(tuyau([(x, 0, 12.6), (x, 7, 12.6)], .28, 14), 'bleuf', None, False)
    for z, pas, dec, base, n in ((10.6, 1.9, .3, .55, 1), (6.4, 1.95, .1, .45, 1), (3.3, 2.0, 0, .34, 0)):
        sc.met(pave(30, .16, 1.3, .05), 'vertf', pose(cx, base-.08, z), False); sc.met(pave(30, .10, .5, .04), 'vertf', pose(cx, base+2.75, z+.2), False)
        for i in range(-14, 15):
            x = i*pas+1+dec
            if abs(x-cx) > .60*z+1.0: continue
            sc.met(tuyau([(x, base+2.45, z), (x, base+4.6, z)], .07, 10), 'vertf', None, False); flacon(sc, pose(x, base, z), cam, 1.86, (180*(1-rampe(.55, 1.5, t)) if (i, n) == (-2, 0) else 180*(i % 2)), 1, t, i, n)
    if vanne:
        sc.met(tuyau([(0, -1, 2.35), (0, 6, 2.35)], .11, 20), 'bleu', None, False)
        for y in (.62, 2.52): sc.met(tuyau([(0, y-.07, 2.35), (0, y+.07, 2.35)], .17, 20), 'bleuf', None, False)
        sc.met(tuyau([(0, 1.55, 2.3), (0, 1.55, 1.95)], .06, 12), 'bleuf', None, False); sc.met(roue(), {}, pose(0, 1.55, 1.9, rz=-60*rampe(2.42, 2.95, t), k=.62), False)
    nuit = 1-rampe(3.2, 3.55, t); return rendu(sc, cam, [soleil((-.55, .55, -1), (.46+.20*lum)*ombre_, ombre=False), lampe((cx+.4, 3.6, 5.0), (.35+.35*lum)*nuit*ombre_, 3.5)], ((.10+.04*lum)*ombre_, .10*ombre_, 0, .16*ombre_), (3.6, 13.5, .72, NN, NN))
def roue_seule(t):
    """La vanne, seule dans le noir : elle deviendra la place."""
    sc = Scene(); sc.met(roue(), {}, pose(0, 1.55, 1.9, rz=-60, k=.62), False); return rendu(sc, Cam((0, 1.55, 0), 1, 0, f=1000), [soleil((-.55, .55, -1), .92, ombre=False)], (.2, .1, 0, .16), (50, 60, 0, NN, NN), profondeur=True)


# ------------------------------------------------------------ Londres : une place ronde, des tours ; un seul modèle (3, 20, 21)
def _tours():
    r = random.Random(21); T = []
    for R_, n in ((21, 11), (33, 17), (47, 24), (64, 30)):
        for i in range(n): a = 2*math.pi*(i+.45*r.random())/n; T.append((R_*Co(a), R_*S(a), r.uniform(2.6, 4.2), r.uniform(9, 20)*(1+R_/75), r.randrange(3), r.randrange(3)))
    return T
TOURS = _tours()
@functools.lru_cache(64)
def immeuble(w, h, g_):
    """Tour ronde à nervures, en retraits ; une grande horloge pour l'une d'elles."""
    e = [(w, 0), (w, h*.62), (w*.93, h*.625), (w*.80, h*.63), (w*.80, h*.86), (w*.74, h*.865), (w*.55, h*.87), (w*.55, h*.96), (w*.30, h), (.001, h*1.02)]; L = [(tour(e, 28), 'mur')]
    for i in range(14): a = 2*math.pi*i/14; L.append((tuyau([(w*1.0*Co(a), 0, w*S(a)), (w*Co(a), h*.61, w*S(a))], w*.075, 6), 'mur'))
    for k in range(1, int(h*.60/1.9)): L.append((tour([(w*1.0, k*1.9), (w*1.035, k*1.9+.08), (w*1.035, k*1.9+.42), (w, k*1.9+.5)], 28), 'vitre'))
    return L
MURS = [dict(mur='bleu', vitre='bleuf'), dict(mur='vert', vitre='vertf'), dict(mur='ciel', vitre='bleu')]
FOULE = [(r_*Co(a), r_*S(a), i % 3, r_) for r_, n in ((4.6, 13), (6.0, 18), (7.4, 24), (8.8, 28), (12.6, 30), (14.2, 34)) for i in range(n) for a in [2*math.pi*(i+.22*S(i*7))/n]]
def place(sc, loin=70.):
    """Sol, anneau et rayons en léger relief, tours."""
    sc.met(plan(-120, 120, -120, 120), 'menthe', ombre=False); sc.met(tour([(15.6, 0), (15.6, .06), (.001, .061)], 72), 'vert', None, False)
    a = np.linspace(0, 2*np.pi, 97); sc.met(tour([(11.0, .06), (11.0, .20), (8.8, .20), (8.8, .06)], 96), 'pierre', None, False)
    for i in range(6): sc.met(pave(1.75, .20, 6.8, .04), 'pierre', pose(0, .11, 0, 90-(90+i*60))@pose(0, 0, 5.6), False)
    sc.met(tour([(2.75, .06), (2.75, .26), (.001, .261)], 48), 'pierre', None, False)
    for x, z, w, h, c, g_ in TOURS:
        if math.hypot(x, z) < loin: sc.met(immeuble(round(w, 1), round(h, 0), g_), MURS[c], pose(x, 0, z), False)
matiere('pierre', ('#28304e', '#77717d', '#c0a888', '#eee0c6', '#fffaf0'))
def plan3(t):
    """Du ciel jusque derrière lui : le seul qui porte une ombre."""
    q = rampe(3.55, 4.05, t); k = douce(3.75, 6.0, t); el_ = math.radians(mix(90, 15, k)); d = zoom(33.9, 4.3, k**1.0); az = math.radians(mix(0, 24, k)); c = np.array([0, mix(.2, 1.25, k), 0]); o = c+d*np.array([S(az)*Co(el_)*-1, S(el_), -Co(az)*Co(el_)]); cam = Cam(o, math.degrees(el_), math.degrees(az), f=1000)
    ro, cr = ('#3a1620', '#7c3322', '#c3593b', '#d97a57', '#f2b496'), ('#28304e', '#77717d', '#c0a888', '#eee0c6', '#fffaf0'); teindre('pierre', [teinte(a, b, rampe(3.62, 4.15, t)) for a, b in zip(ro, cr)])
    sc = Scene(); place(sc, 70); sc.met(john('fier'), {}, pose(0, .26, 0, 4))
    for i, (x, z, c_, r_) in enumerate(FOULE):
        if math.hypot(x-o[0], z-o[2]) < 1.5 and o[1] < 3: continue
        if o[1] < 9 and abs(x) < 1.6 and z < 0: continue                            # on laisse le passage jusqu'à lui
        pose_habitant(sc, x, z, 3*S(t*1.1+i), 6*S(t*.7+i*2), ton=c_, n=1 if k < .55 or math.hypot(x-o[0], z-o[2]) > 7 else 0, y=.13)
    im = rendu(sc, cam, [soleil((.42, mix(.95, .42, k), .85), .60*q, (0, 0, -1), 9, 2.2), soleil((-.5, .8, -.6), .12*q, ombre=False)], (.13*q, .10*q, 0, .10*q), (14, 75, .55*q, teinte(NN, VE, q), teinte(NN, VC, q)), creux=(.35, 2.4)); return fondu(im, rampe(5.62, 5.95, t))


# ------------------------------------------------------------ 4-7 · le hall : un seul mouvement de caméra, du plafond jusqu'aux deux flacons
FOND = 30.
def camhall(t):
    k = douce(5.7, 9.1, t); z = mix(-4.5, 24.55, rampe(5.5, 11.9, t))+.10*max(0, t-11.4); return Cam((0, mix(15.0, 1.72, k), z), mix(33, 0, k), 0, f=1000)
def etageres(sc, z0, z1, larg=2.25, niv=3.0, etages=6, sol=True):
    L = z1-z0; zc = (z0+z1)/2; (sc.met(plan(-larg-1.2, larg+1.2, z0, z1), 'sol', ombre=False), sc.met(pave(1.5, .05, L, .02), 'vert', pose(0, .02, zc), False)) if sol else None
    for sg in (-1, 1):
        sc.met(pave(.2, 24, L), 'bleuf', pose(sg*(larg+1.35), 12, zc), False)
        for n in range(etages+1): sc.met(pave(1.25, .14, L, .04), 'vertf', pose(sg*(larg+.62), n*niv-.02, zc), False); sc.met(tuyau([(sg*larg, n*niv+.04, z0), (sg*larg, n*niv+.04, z1)], .045, 8), 'vert', None, False)
        for i in range(int(z0//3.5), int(z1//3.5)+1):
            z = i*3.5+.02
            if z0 < z < z1: sc.met(pave(.14, 19, .14, .03), 'vertf', pose(sg*(larg+.02), 9.4, z), False)
    for i in range(int(z0//3.5), int(z1//3.5)+1) if sol else (): sc.met(pave(2*larg+2.6, .03, .05, .01), 'vertf', pose(0, .012, i*3.5), False)
def arche(sc, z, o=0., large=1.35, h=2.25):
    """Porte ronde, épaisse, au fond du hall. o : la lumière derrière."""
    for r, e, m in ((large+.26, .34, 'vertf'), (large+.10, .50, 'vert')):
        a = np.linspace(0, np.pi, 40); P = np.r_[[(r, 0, z)], np.c_[r*np.cos(a), h+r*np.sin(a), 0*a+z], [(-r, 0, z)]]; sc.met(tuyau(P, .13 if m == 'vertf' else .08, 10), m, pose(0, 0, -e*.3), False)
def hall(t):
    cam = camhall(t); sc = Scene(); z0 = cam.o[2]-1.; etageres(sc, max(-8, z0), FOND+.4); sc.met(pave(9, 26, .4), 'bleuf', pose(0, 12, FOND+.7), False)
    for n in range(1, 7): sc.met(pave(7, .14, .3, .03), 'vertf', pose(0, n*3-.02, FOND+.45), False)
    arche(sc, FOND+.45)
    for sg in (-1, 1):
        for n in range(6):
            for i in range(17):
                z = .9+i*1.75; q = cam.loc((sg*2.87, n*3+1.3, z))
                if q[2] < .3 or abs(q[0])/q[2] > .70 or abs(q[1])/q[2] > .88: continue
                tr_ = 180*(1-rampe(3.0, 6.0, z-cam.o[2])) if t > 7.6 else 0; flacon(sc, pose(sg*2.87, n*3+.05, z), cam, 1.86, (0 if sg < 0 else 180)+tr_*(1 if sg < 0 else -1), 1, t, i*3+n, 0 if q[2] < 5 else 1)
    deux(sc, cam, t); al = rampe(5.95, 6.5, t); return rendu(sc, cam, [soleil((-.35, .7, -.9), .46*al, ombre=False), lampe((0, 4.4, cam.o[2]+4), .30*al, 6)], (.13*al, .10*al, 0, .14*al), (5, 30, .62, NN, BN), creux=(.3, 2.2))
ZD, XD = FOND-2.5, .66
def deux(sc, cam, t, seule=False):
    """Les deux derniers flacons, et la vanne entre eux."""
    ba = rampe(14.35, 15.55, t); g_ = rampe(14.0, 14.7, t)
    for sg in (-1, 1) if not seule else ():
        sc.met(pave(1.2, .36, 1.2, .05), 'vertf', pose(sg*XD, .18, ZD), False); sc.met(pave(1.24, .06, 1.24, .02), 'vert', pose(sg*XD, .37, ZD), False); M = pose(sg*XD, .40, ZD, k=.94); flacon(sc, M, cam, 1.90 if sg < 0 else mix(1.90, 1.02, ba), 0 if sg < 0 else 180, mix(1, 1.18, g_) if sg < 0 else mix(1, .56, ba), t, 1+sg)
        if sg < 0:
            for j, r in enumerate((.075, .045, .030)):
                u = _f(11.72+.12*j, 13.0+.12*j, t)
                if 0 < u < 1: sc.met(boule(r, n=14), 'bulle', M@pose(-.14+.06*j+.03*S(u*9+j), mix(.5, 1.80, u), .20), False)
    sc.met(tuyau([(-.24, 1.40, ZD), (.24, 1.40, ZD)], .06, 12), 'bleuf', None, False); sc.met(roue(), {}, pose(0, 1.40, ZD-.28, rz=-90*rampe(13.55, 14.25, t), k=.25), False)
matiere('bulle', ('#6fa9d4', '#a5d0e0', '#d5ebe2', '#f4faf2', '#ffffff'), brille=.5, serre=20)


# ------------------------------------------------------------ 8 · les flacons se couchent sur les tapis et partent vers la lumière
def plan8(t):
    u = t-15.95; c = rampe(15.95, 16.95, t); av = zoom(1, 1/.075, _f(16.5, 18.42, t)**1.15); D0 = 17.0; zc = 25.0+D0-D0/av-.0; pz = 25.0+D0                 # la porte, tout au bout
    cam = Cam((0, mix(1.72, 1.9, c), zc), mix(0, 5, c*(1-_f(17.2, 18.3, t))), 0, f=1000); sc = Scene(); o = rampe(16.2, 17.0, t); lv = 15*rampe(15.62, 16.75, t)**1.2
    if lv < 14.5:
        sc.base = pose(0, lv, 0); etageres(sc, 24, FOND+.4, sol=False); sc.met(pave(9, 26, .4), 'bleuf', pose(0, 13, FOND+.7), False); arche(sc, FOND+.45); deux(sc, cam, t, True)
        for n in range(1, 7): sc.met(pave(7, .14, .3, .03), 'vertf', pose(0, n*3-.02, FOND+.45), False)
        sc.base = None
    for sg in (-1, 1): sc.met(pave(1.2, .36, 1.2, .05), 'vertf', pose(sg*XD, .18, ZD), False); sc.met(pave(1.24, .06, 1.24, .02), 'vert', pose(sg*XD, .37, ZD), False)
    sc.met(plan(-4, 4, zc-1, pz), 'sol', ombre=False); sc.met(pave(9, 24, .4), 'bleuf', pose(0, 12, pz+.9), False)
    for sg in (-1, 1):
        sc.met(pave(.9, .36, 22, .05), 'vertf', pose(sg*.76, .18, 25+9), False); sc.met(pave(.82, .05, 22, .02), 'noir', pose(sg*.76, .350, 25+9), False); sc.met(pave(.3, 22, 30), 'bleuf', pose(sg*3.4, 11, 36), False)
        for i in range(12): sc.met(tuyau([(sg*3.05, 0, 24+i*1.9), (sg*3.05, 20, 24+i*1.9)], .26, 16), 'bleu', None, False)
    arche(sc, pz, o); a = np.linspace(0, np.pi, 30); P = np.r_[[(1.35, .0)], np.c_[1.35*np.cos(a), 2.25+1.35*np.sin(a)], [(-1.35, .0)]]; V = np.c_[P, np.full(len(P), pz+.1)].astype('float32'); T = np.array([(0, i, i+1) for i in range(1, len(P)-1)]); teindre('jourp', [teinte(NN, PC, o)]*5); sc.met((V, np.tile(np.float32([0, 0, -1]), (len(V), 1)), T), 'jourp', None, False)
    z1 = ZD-25.0+.0
    for i in range(7):
        for sg in (-1, 1):
            z = 25.0+mix(2.5, 3.6, c)+i*2.35+2.2*_f(16.7, 18.4, t)**1.6+(0 if i == 0 else 0)
            if z > pz or z < zc+.4 or (i and t < 16.25): continue
            M = pose(sg*mix(XD, .76, c), mix(.40, .82, c), z, rx=-86*c)@pose(0, mix(0, -.95, c), 0, k=mix(.94, .72, c))
            if c < 1 and i == 0: n0 = 1.90 if sg < 0 else 1.02; tq = 1.18 if sg < 0 else .56; flacon(sc, M, cam, mix(n0, .18, rampe(15.75, 16.25, t)), 0 if sg < 0 else 180, tq*(1-rampe(.55, .85, c)), t, 1+sg, yb=min(1.0, n0-.52*tq))
            if i or c > .55: berceau(sc, pose(sg*mix(XD, .76, c), .40, z, k=1. if i else rampe(.55, .95, c)))
    al = 1; im = rendu(sc, cam, [lampe((0, 2.2, pz-.4), 1.15*o, 7.0), soleil((-.35, .7, -.9), mix(.46, .30, o), ombre=False), lampe((0, 4.4, zc+4), .30*(1-o), 6, ombre=False)], (.13, .10, 0, .14), (5, 30, mix(.62, .35, c), NN, BN), creux=(.3, 2.4)); return fondu(im, rampe(18.02, 18.24, t), PC)
matiere('jourp', (PC,)*5, lueur=1)
@functools.lru_cache(1)
def _berceau():
    """Une coque ronde, une couverture bombée, une tête."""
    u, v = np.meshgrid(np.linspace(0, 1, 18), np.linspace(-1.35, 1.35, 22), indexing='ij'); R = .34; w = np.sin(np.pi*np.clip(u, .0, 1))**.32; co = grille(np.stack([R*w*np.sin(v*1.16), .40-R*w*np.cos(v*1.16)*.95, (u-.5)*1.25], -1))
    return [(co, 'vert'), (boule(.27, .16, .44, 18, .8), 'creme'), (modele([((0, .47, -.42), (0, .45, -.36), .105, .085)], .012, .01), 'peau'), (modele([((0, .505, -.44), (0, .47, -.47), .098, .085)], .012, .01), 'cheveu')]
def berceau(sc, M):
    for m, c in _berceau(): sc.met(m, c, M@(pose(0, .37, .10) if c == 'creme' else np.eye(4)), False)


# ------------------------------------------------------------ 9-11 · la pouponnière : une seule pièce, un seul mouvement
SIR = 21.03
BB = [(-.62, 1.15), (.30, 1.00), (-.12, 1.75), (.82, 1.70), (-.98, 2.05), (.42, 2.45), (-.45, 2.62)]
matiere('cuivre', ('#14303c', '#2a5c66', '#6fa39a', '#bfdccf', '#fbf3e2'), brille=.35, serre=18)
def pouponniere(t):
    s_ = rampe(SIR, SIR+.22, t); seul = douce(21.95, 23.1, t); ex = 1-rampe(18.22, 18.80, t); u = t-18.1; av = FOULEE/CYCLE*min(u, SIR-18.1); rec = sort(SIR+.05, SIR+.55, t); fuite = 2.6*_f(SIR+.35, 22.35, t)**1.4
    o = np.array([mix(.28, .30, seul), mix(1.62-.05*u, 1.18, seul), mix(-1.15+.16*u, 2.05, seul)]); v = np.array([mix(.02, .34, seul), mix(.62, .82, seul), mix(3.2, 4.3, seul)])
    tr_ = .010*S(t*61)*s_*(1-rampe(21.8, 22.2, t)); cam = vise(o+(tr_, tr_*.6, 0), v, 900); sc = Scene()
    sc.met(plan(-7, 7, -2, 11, n=2), 'sol', ombre=False)
    for i in range(-6, 7): sc.met(pave(.022, .006, 13, .002), 'vertf', pose(i*1.05, .002, 4.5), False)
    for i in range(12): sc.met(pave(14, .006, .022, .002), 'vertf', pose(0, .002, -1.5+i*1.05), False)
    a = np.linspace(math.radians(205), math.radians(-25), 60); mur = lambda r, y0, y1: grille(np.stack([np.stack([r*np.cos(a), 0*a+y, 5.0+r*np.sin(a)], -1) for y in (y0, y1)])); teindre('jourp', [teinte(teinte(VC, '#2a5c96', s_), PC, .35*(1-s_))]*5)
    sc.met(mur(5.2, 0, 1.0), 'bleu', None, False); sc.met(mur(5.35, 1.0, 5.4), 'jourp', None, False); sc.met(mur(5.2, 5.4, 9), 'bleuf', None, False)
    for y in (1.0, 3.2, 5.4): sc.met(tuyau(np.c_[5.15*np.cos(a), 0*a+y, 5+5.15*np.sin(a)], .06, 8), 'bleuf', None, False)
    for b in np.linspace(.12, math.pi-.12, 9): sc.met(tuyau([(5.1*Co(b), 0, 5+5.1*S(b)), (5.1*Co(b), 9, 5+5.1*S(b))], .13, 14), 'bleu', None, False)
    # les roses et les livres, posés par terre
    for i, (x, z, k, h) in enumerate(((.72, 4.30, 2.5, .56), (-1.15, 4.75, 2.3, .60), (2.35, 4.9, 2.3, .58), (-2.75, 4.2, 2.1, .55))): tete = rose(sc, x, z, h, k, t, i, perdus=0 if i or t < 22.2 else min(5, int((t-22.2)/.34)+1)); (setattr(pouponniere, 'fleur', tete) if i == 0 else None)
    for x, z, ry, k in ((-.28, 3.95, -12, 2.5), (1.55, 4.15, 20, 2.2), (-1.95, 3.9, -26, 2.2)): livre(sc, pose(x, 0, z, ry, k=k), t+x, vent=.45+.6*s_)
    # les bébés : une seule marche pour tous
    if fuite < 2.5:
        for i, (x, z) in enumerate(BB): r = min(1, max(0, rec*1.25-.05*i)); sc.met(bebe(u if t < SIR else SIR-18.1, round(r, 2)), {}, pose(x, 0, z+av-.22*r-fuite, (x*-7)+180*0), True)
    # les pétales qui tombent
    if t > 22.2:
        for i in range(5):
            t0 = 22.2+.34*i; q = _f(t0, t0+1.15, t)
            if q > 0: a_ = i*2.1+.6; f_ = pouponniere.fleur; sc.met(petale3(), 'creme', pose(mix(f_[0], f_[0]+.62*Co(a_), q)+.10*S(q*7)*(1-q), max(.02, mix(f_[1], .0, q**1.4)), mix(f_[2], f_[2]-.75+.45*S(a_), q), 50*i+240*q, rx=mix(20, 88, q), rz=60*S(q*6)*(1-q), k=1.75), True)
    # le pavillon de la sirène, tout près de nous
    M = pose(-.80, 1.92, 1.45, 148, rx=108, k=1.55*(1+.018*S(t*72)*s_*(1-rampe(21.8, 22.2, t)))); 
    if True: sc.met(pavillon(), 'cuivre', M, False); sc.met(boule(.075, n=14), 'creme', M@pose(0, .20, 0), False); sc.met(tuyau([(-3.4, 2.5, 2.4), (-1.6, 2.25, 1.95), (-.82, 1.93, 1.48)], .045, 10), 'vertf', None, False)
    fl = 1-.40*s_+.24*s_*max(0, S(t*19))*(1-rampe(21.8, 22.2, t)); spot = rampe(22.0, 22.9, t); L = [soleil((.35, .85, .95), .46*fl*(1-.75*seul), (0, 0, 3.4), 4.6, 3.0), lampe((-.5, 3.6, 2.3), 2.9*spot, 2.8, (.5, .2, 4.3), 62, 4) if spot > 0 else soleil((-.5, .55, -.9), .42*fl, ombre=False)]
    im = rendu(sc, cam, L, (.15*fl*(1-.45*seul), .13*fl*(1-.4*seul), 0, .12), (5, 14, .30, NN, NN), creux=(.16, 2.6)); return fondu(im, ex, PC)


# ------------------------------------------------------------ 11-12 · le pétale, puis le dortoir
@functools.lru_cache(1)
def _lit():
    u, v = np.meshgrid(np.linspace(-1, 1, 26), np.linspace(-1, 1, 30), indexing='ij'); y = .70+.13*np.exp(-(v/.36)**2)*(1-np.clip(u, 0, 1)**4*.8)-.10*np.clip(np.abs(v)-.86, 0, 1)*7; return [(pave(1.95, .30, .92, .06), 'vertf'), (pave(1.98, .17, .96, .07), 'menthe'), (grille(np.stack([.30+.74*u, y+.10*np.exp(-((u+1)/.22)**2)*np.exp(-(v/.42)**2), .50*v], -1)), 'laine'), (pave(.07, .75, 1.0, .03), 'vert')]
def dortoir(t):
    k = douce(24.55, 26.7, t); v = voix(t); on = rampe(24.6, 25.1, t)*(.30+.70*v); L_ = 1.02; h_ = np.array([-L_, .80, 1.6]); o = np.array([mix(-L_+.06, 0, k), mix(1.80, 2.35, k), mix(1.10, -1.5+.10*(t-26), k)]); cam = vise(o, (mix(-L_+.02, 0, k), mix(.78, .45, k), mix(1.55, 4.0, k)), 1000); sc = Scene()
    sc.met(plan(-4, 4, -3, 34), 'solb', ombre=False)
    for sg in (-1, 1):
        sc.met(pave(.3, 7, 40), 'bleuf', pose(sg*3.5, 3.5, 16), False)
        for i in range(12): sc.met(pave(.1, 2.0, .95, .04), 'nuitv', pose(sg*3.33, 2.8, 1.6+i*1.75), False)
    teindre('lueur', [teinte(BF, PC, on)]*5); teindre('nuitv', [BF]*5)
    for i in range(14):
        z = 1.6+(i-1)*1.75
        for sg in (-1, 1):
            if z < o[2]+.2: continue
            M = pose(sg*(1.02+.72), 0, z, 0 if sg > 0 else 180)
            for m, c in _lit(): sc.met(m, c, M@(pose(0, .33, 0) if m is _lit()[0][0] else pose(0, .56, 0) if m is _lit()[1][0] else pose(.98, .55, 0) if c == 'vert' else np.eye(4)), False)
            sc.met(boule(.35, .035, .46, 16, .6), 'lueur', M@pose(-.70, .665, 0), False); sc.met(boule(.27, .085, .37, 18, .62), 'creme', M@pose(-.70, .735, 0), False)
            sc.met(tete_h(0 if i < 4 else 1), {}, M@pose(-.44, .865, 0, rz=92)@pose(0, 0, 0, ry=165+20*S(i*3+sg), k=1.0), False)
    if t < 26.9:
        q = _f(23.75, 24.62, t); P = h_+np.array([.07, mix(.62, .085, q), -.16]); sc.met(petale3(), 'creme', pose(P[0]+.10*S(q*6)*(1-q), P[1], P[2], 30+120*(1-q), rx=mix(30, 86, q), rz=50*S(q*7)*(1-q), k=1.25), False)
    l0 = lampe((-L_+.1, 1.05, 1.6), .55*on, 1.2); l1 = lampe((L_-.1, 1.05, 1.6), .55*on, 1.2) if k > .4 else lampe((-.2, 1.9, .6), .30, 1.6); al = rampe(24.1, 24.45, t)
    im = rendu(sc, cam, [l0, l1, soleil((.4, .9, -.7), .26*al, ombre=False)], (.10*al, .10*al, 0, .12*al), (3, 26, .66, NN, NN), creux=(.18, 2.6)); return fondu(im, max(1-al, rampe(26.72, 27.05, t)))
matiere('nuitv', (BF,)*5, lueur=1)


def debut(t):
    if t < 3.42: return rang(t)
    if t < 3.72:                                               # tout s'éteint, sauf la roue ; la roue devient la place
        im, m = roue_seule(t); k = rampe(3.36, 3.62, t); fd = fondu(rang(t, True), k); a = (m[..., None]/255.)*rampe(3.40, 3.55, t); r = (fd*(1-a)+im*a).astype('uint8'); q = rampe(3.62, 3.74, t); return r if q == 0 else cv2.addWeighted(r, 1-q, plan3(t), q, 0)
    if t < 5.95: return plan3(t)
    if t < 15.62: return hall(t)
    if t < 18.22: return plan8(t)
    if t < 24.12: return fondu(pouponniere(t), rampe(23.72, 24.12, t))
    return dortoir(t)
