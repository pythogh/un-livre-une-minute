"""Livre 10 · Paris la nuit (29), le cimetière des Innocents (30 à 33), la lune et la phrase (34), le flacon (35)."""
from monde import *
from place import *
import film2 as F2
C9 = Cam(0, 1.6, 560)
EV = 1.46                                                                        # Paris et le cimetière sont dans le même monde, à la même échelle
SEUL = [0]
H29, H30 = F2.H29, F2.H30
def etoiles_(t, y): return ''.join(el(round(540+620*_al(71, i), 1), round(y-240+760*_al(72, i), 1), 1.6+1.5*abs(_al(73, i)), 1.6+1.5*abs(_al(73, i)), PEAU, op=.35+.45*abs(S(1.1*t+i))) for i in range(120))
def ciel_n(c, t, el_, r, H_, op=1.): return R(-20, -20, 1120, 1440, '#1c070d')+cercles(540, c.hy-el_, H_)+groupe(''.join(el(round(540+620*_al(71, i), 1), round(c.hy-el_-240+760*_al(72, i), 1), 1.6+1.5*abs(_al(73, i)), 1.6+1.5*abs(_al(73, i)), PEAU, op=.35+.45*abs(S(1.1*t+i))) for i in range(120)), op)+(A3.lune(540, c.hy-el_, r, CREME, PEAU))
@lru_cache(1)
def _ville29():
    L = [(0, 40, .0245, lointain(0, '#4a1418', '#8a3230', 11, 1.)), (0, 30, .0205, lointain(-10, '#3f1016', '#c4705c', 5, 1.)), (*ref(C9, 540, 726, .98)[:3], notre_dame(0, 0, 1, '#8a3230', '#4a1016', ENC))]
    for y, k, gr, q, al, n, tr_ in ((640, .42, 3, ('#5c1a1e', '#33101a', NUI), .10, 19, 0), (676, .52, 5, ('#4a1418', '#240a0f', NUI), .12, 16, 0), (740, .66, 8, ('#4a1016', '#1c070b', NUI), .12, 13, 118), (824, .86, 9, ('#3f1016', '#1c070b', NN), .13, 11, 150), (940, 1.12, 12, ('#33101a', '#160609', NN), .12, 9, 215)):
        X, Z, m, _ = ref(C9, 540, y+8*k, 1); L.append((0, Z, m, dep(-540, -y-8*k, F.toits(y-32*k, k, gr, *q, al, n, tr_))))
    for x, y, w, h, i, q, al in ((150, 1130, 300, 470, 21, ('#240a0f', NUI, NN), ((3, 1),)), (-60, 1330, 330, 760, 22, (NUI, NN, NN), ((4, 2),))):
        for sg in (-1, 1): s = maison(0, 0, w, h, *q, i, al, ca='#f0a586'); L.append((*ref(C9, 540+sg*(540-x), y, 1)[:3], s if sg < 0 else g('scale(-1 1)', s)))
    L.append((*ref(C9, 320, 1210, 1.05)[:3], dep(-101, -190, ''.join(R(x, 0, 9, 190, NN)+R(x, 0, 2.5, 190, '#8a3230') for x in (0, 202))+''.join(p(f'M{i*24} -46H{i*24+24.4}L{i*24+26} 0A13 9 0 0 1 {i*24-2} 0Z', ('#d9b0a2', '#7a1620')[i % 2]) for i in range(9))+R(-6, 100, 224, 16, '#4a1016')+R(-6, 100, 224, 3, '#c4705c')+''.join(tr(f'M{30+i*32} 4V26', '#c4705c', 2) for i in range(6))))); return L
V29 = lambda X, Z: min(.95, .06+(abs(X)/(.36*EV+.10*Z))**1.3*.42)
V30 = lambda X, Z: min(.95, .20+math.hypot(X/2.2, (Z-DZ-2.7)/1.9)*.62)
DZ = 2.55                                                                          # le cimetière prend la suite de la rue : le même pavé, à la même place
HL = .98
def cam29(t): return camera(t, [(69.0, 0, 1.6*EV, 560), (70.7, .75, 1.6*EV, 560), (72.0, DZ, 1.6, 560)])      # une seule avancée, droit derrière lui
def lui29(t): return 4.02+(DZ+ZLU-4.02)*MA.distance(t, 69.3, 71.75, 1, .5, .5)
def pas29(t): return rampe(69.35, 69.7, t)*(1-rampe(71.4, 71.7, t))
def halo(t): k = douce(71.0, 72.2, t); return [(mix(a, b, k), teinte(p_, q, k)) for (a, p_), (b, q) in zip(H29, H30)]
def sol2930(t): return paves(cam29(t), lum_mix(V29, V30, rampe(70.95, 71.6, t)), zmax=ZCH+DZ, w=.30, pas=.22)
def rue29(t):
    from passages import astre
    c = cam29(t); L = Lieu(c); y, r, _ = astre(t)
    for X, Z, m, s in _ville29(): L.pose(X*EV, Z*EV, m*EV, s)
    L.libre(9*EV, paves(c, lum_mix(V29, V30, rampe(70.95, 71.6, t)), zmax=8.9*EV, w=.30, pas=.22)); Z = lui29(t); w = .08
    if not SEUL[0]: L.libre(Z+.02, quad(c, [(-w, 0, Z), (w, 0, Z), (w*2, 0, Z-1.9), (-w*2, 0, Z-1.9)], '#1c070b', .85)); L.pose(0, Z, HL/276, debout(1, CREME, t, marche=pas29(t), pw=PI*2.0*(t-69.35)))
    return ciel_n(c, t, c.hy-y, r, halo(t))+L.dessin()+pous(50, (200, 400, 880, 1200), t)


# ------------------------------------------------------------ 30 à 33 : la cour du cimetière. Un mur, un feu, des hommes ; tout est au sol
ZCH = ref(C9, 540, 876, 1)[1]; ZLU, ZFE = 3.55, 2.57
MH = .00325                                                                        # un homme : 300 unités, un peu moins d'un mètre dans ce petit monde
def P_(x, y): X, Z, _, _ = ref(C9, x, y, 1); return X, Z
QUI = [(0, P_(300, 1130), P_(330, 1112), (-.36, 3.10), P_(334, 1010), 73.95), (1, P_(770, 1126), P_(752, 1112), (.36, 3.10), P_(748, 1010), 74.1), (2, P_(186, 1170), P_(196, 1160), (-.72, 2.95), P_(206, 1090), 74.25), (3, P_(894, 1172), P_(884, 1160), (.72, 2.95), P_(872, 1090), 74.05), (4, P_(60, 1330), P_(84, 1240), (-.98, 2.55), P_(62, 1200), 74.4), (0, P_(1024, 1340), P_(1000, 1240), (.98, 2.55), P_(1030, 1200), 74.3)]
def _venus():
    r = random.Random(5); L = []
    for rx, rz, n in ((.42, .30, 9), (.80, .52, 13), (1.20, .74, 15)):
        for i in range(n):
            a = 2*PI*(i+.5*(n % 2))/n+r.uniform(-.09, .09); X, Z = rx*C(a), ZLU+rz*S(a)
            if Z > ZCH-.15 or abs(X) < .30 and Z < ZLU-.36: continue
            L.append((X, Z, r.randrange(5), r.uniform(.92, 1.06), r.uniform(0, .55), r.uniform(0, 6)))
    return L
VENUS = _venus()
def cam30(t): c = camera(t, [(71.0, 0, 1.6, 560), (71.9, 0, 1.6, 560), (76.2, .30, 1.6, 560), (77.9, .30, 2.15, 470), (78.6, .30, 2.15, 470), (79.5, -.15, 1.6, 560)]); c.z += DZ; return c if t > 72 else cam29(t)
@lru_cache(4)
def _mur(pl): return dep(-540, -876, F.charnier(1, pl)+clip('M480 876V640Q480 556 540 554Q600 556 600 640V876Z', R(470, 540, 140, 340, '#6b2422')+anneaux(540, 760, 130, '#a8493d', 3, .30, 1.3)))
def fondu_(X, Z): return X, Z+DZ
def cimetiere(t):
    from passages import astre
    c = cam30(t); L = Lieu(c); pz = lambda X, Z, *a, **k: L.pose(X, Z+DZ, *a, **k); g31 = douce(74.0, 75.3, t)*(1-douce(76.2, 77.1, t)); y_, r_, _ = astre(t); lu = c.hy-y_; mm = 1/(FOC/ZCH)
    L.pose(0, 34, .0245, lointain(0, '#33101a', '#8a3230', 5, 1.)+R(-1200, 0, 2400, 200, '#33101a')); pz(0, ZCH, mm, _mur(teinte(NN, '#7a2a28', round(g31, 2)) if g31 > 0 else None))
    if g31 > .01:                                                                 # leurs ombres, sur le mur, montent avec le feu
        o = ''.join(g(f'translate({x-540} {90+640*(1-g31)+5*S(7*t+x):.1f}) rotate({r+1.2*S(2.1*t+x):.2f}) scale({e*(1+.02*S(9*t+x)):.3f})', A3.assassin(k, 1, 0, 0, a, '#1c070b', True)) for x, k, e, a, r in ((168, 1, 1.86, 1, -3), (912, 0, 1.92, 1, 3), (382, 2, 1.42, 0, -2), (712, 3, 1.46, 1, 2))); pz(0, ZCH-.01, mm, clip('M-1200 -900H1200V0H-1200Z', groupe(o, .93)))
    fe = 1+.05*S(9*t)+.04*S(15*t); L.libre(ZCH+DZ-.02, paves(c, V30, zmax=ZCH+DZ, w=.30, pas=.22))
    for x, y, k in ((110, 930, .9), (972, 940, .95), (210, 890, .55), (880, 892, .55)): X, Z, m, _ = ref(C9, x, y, k); pz(X, Z, m, F.croix_t(0, 0, 1))
    pz(0, ZCH-.12, 1.25*ZCH/900, lambda: anneaux(0, -150, 330, '#f0a586', 5, .06*fe, .9)); pz(0, ZFE-.01, 1.0*ZFE/900, lambda: feu2(0, 0, 1, t)) if not SEUL[0] else None
    si = douce(77.1, 78.0, t)
    if t < 78.4:
        def lui_():
            v, (vx, vy) = A3.verseur(t); return clip('M-600 -1200H600V8H-600Z' if si > 0 else 'M-900 -1200H900V200H-900Z', dep(0, 330*si, dep(-540, -1050, groupe(A3.cascade(t, vx, vy), .9)+v+groupe(A3.cascade_dev(t, vx, vy), .55))))
        pz(0, ZLU, .98/480, lui_)
    for i, (k, A_, B_, C_, D_, td) in enumerate(QUI):
        a, b, d = douce(73.7, 74.9, t), douce(76.5, 77.8, t), douce(78.6, 79.4, t); X, Z = (mix(mix(mix(A_[j], B_[j], a), C_[j], b), D_[j], d) for j in (0, 1)); v = 4*max(a*(1-a), b*(1-b), d*(1-d)); f32 = rampe(76.35+.08*i, 76.75+.08*i, t)*(1-rampe(78.75, 79.1, t)); fa = max(0, rampe(td, td+.40, t)-f32); ar = rampe(td+.5, td+1.2, t)*(1-rampe(76.3, 76.6, t))+rampe(79.05, 79.5, t)
        pz(X, Z, MH, homme30(k, t, fa, ar, v, i))
    if 76.2 < t < 79.9:
        for i, (X, Z, k, e, d, ph) in enumerate(VENUS):
            sg = 1 if X > 0 else -1; a = douce(76.25+.5*d, 77.6+.45*d, t)*(1-douce(78.6+.25*d, 79.6+.25*d, t)); X1 = X+sg*(1-a)*2.6
            if a > .01: pz(X1, Z, MH*e, homme30(k, t, 0, 0, 4*a*(1-a), ph, '#e2866c' if Z > ZLU-.3 else '#c4553f'))
    if t > 78.5:                                                                   # le flacon roule entre eux, jusqu'à nous
        u = MA.distance(t, 78.5, 79.5, 1, .1, .6); X, Z = mix(.30, -.01, u), mix(3.0, 2.02, u); m = .00105; an = -72-420*(1-u)
        pz(X, Z+.01, m, el(0, 0, 108, 16, '#12060a', op=.8)); pz(X, Z, m, lambda: g(f'translate(0 -62) rotate({an:.1f})', flacon(.10, t, '#5a1a1c', '#f0b9a4', CV, bouchon=False)))
    qz = douce(79.55, 80.4, t); s = ciel_n(c, t, lu, r_, [(a, teinte(q, '#1c070d', qz)) for a, q in halo(t)])+L.dessin(); W = lambda *P: [(x, y, z+DZ) for x, y, z in P]; a, b = rampe(74.2, 75.7, t), rampe(76.6, 77.6, t)
    if a > .02 and b < .98: s += fum(pousse(spline_m(W((.02, .92, ZLU-.02), (-.14, 1.2, ZLU), (.18, 1.5, ZLU), (-.1, 1.9, ZLU), (.2, 2.3, ZLU), (0, 2.8, ZLU), (.2, 3.4, ZLU)), c, 130), b*.98, max(a, b*.98+.01)), np.linspace(14, 40, 130), t, gr=4)
    if 77.2 < t < 79.1:
        for i, (x, y) in enumerate(((-.62, .95), (-.20, 1.5), (.26, 1.4), (.70, .95))): s += fum(pousse(spline_m(W((x*.2, .75, ZLU), (x*.6, .75+y*.35, ZLU), (x*.8, .75+y*.7, ZLU), (x*1.3, .75+y*1.2, ZLU)), c, 90), rampe(78.2+.05*i, 78.95, t)*.985, max(.03, rampe(77.2+.12*i, 78.1, t))), np.linspace(54, 16, 90), t, gr=i+3)
    s += pous(70, (300, 500, 780, 1100), t, '#f0a586') if t < 79.6 else ''
    q = douce(79.55, 80.5, t); yl = c.hy-lu
    return s if q <= 0 else R(-20, -20, 1120, 1440, '#1c070d')+(lambda z: g(f'translate(540 {mix(yl, 590, q):.2f}) scale({z:.4f}) translate(-540 {-yl:.2f})', s))(zoom(1, 440/118, q))+(A3.phrase(t) if t > 80.2 else '')
def homme30(k, t, face, arme, v, ph, rim=None):
    def f():
        q = A3.assassin(k, t, .95, 1. if face > .5 else 0., arme if face > .5 else 0., NN, face <= .5); q = q.replace(teinte(NN, '#c4553f', .95), rim) if rim else q; return g(f'translate(0 {-9*abs(S(5.5*t+ph))*v:.1f}) rotate({2.6*S(5.5*t+ph)*v:.2f}) scale({max(.52, abs(C(PI*face))):.3f} 1)', q)
    return f


# ------------------------------------------------------------ 34, 35 : la lune ne quitte pas l'image. L'œil redescend jusqu'au flacon ; à la fin, elle est exactement à la place du soleil du plan 1
def fin(t):
    k = cle(t, [(84.0, 440/250), (85.4, 1.16), (87.75, 1.0)]); y = cle(t, [(84.0, 590), (85.4, 540), (87.75, 613.4)]); c = Cam(0, cle(t, [(84.0, 2.1), (85.5, .60), (87.8, .56)]), 1058); yl = c.hy-444; L = Lieu(c)
    H_ = [(700, '#1c070d'), (600, '#240a0f'), (480, '#33101a'), (390, '#4a1418'), (318, '#6b1f22')]; h = douce(84.0, 85.2, t); H_ = [(a, teinte('#1c070d', q, h)) for a, q in H_]; H_[-1] = (mix(283, 318, h), teinte('#4a2c2f', '#6b1f22', h))
    s = R(-400, -900, 1900, 3200, '#1c070d')+cercles(540, yl, H_)+''.join(el(round(540+760*_al(71, i), 1), round(yl-200+900*_al(72, i), 1), 1.6+1.5*abs(_al(73, i)), 1.6+1.5*abs(_al(73, i)), PEAU, op=.35+.45*abs(S(1.1*t+i))) for i in range(120))+A3.lune(540, yl, 250, CREME, PEAU)
    Zf = 2.55; a = rampe(85.2, 86.3, t)
    L.libre(20, R(-400, c(0, 0, 14)[1], 1900, 1600, '#1c070d')+paves(c, lambda X, Z: min(.94, .16+(abs(X)/(.30+.07*Z))**1.3*.55), zmax=13.5, w=.22, pas=.17)); m = 1.62*Zf/900
    L.libre(Zf+.02, quad(c, [(-.17, 0, Zf), (.17, 0, Zf), (.62, 0, Zf-1.6), (-.62, 0, Zf-1.6)], '#e4604a', .45*a)+quad(c, [(-.075, 0, Zf), (.075, 0, Zf), (.26, 0, Zf-1.6), (-.26, 0, Zf-1.6)], '#f7a79c', .60*a)); L.pose(0, Zf, m, el(0, 0, 92, 10, '#12060a', op=.85))
    g_ = rampe(85.0, 86.6, t); w = S(2.2*t); yb = -112+31*g_
    L.pose(0, Zf-.01, m, lambda: dep(0, -93, flacon(.13, t, '#8a2b2c', '#f5d3c4', CV, bouchon=False)+('' if g_ < .03 else p(f'M22 -140Q29 -143 32 -138Q36 {yb-10:.1f} {36+w*.2:.1f} {yb:.1f}Q{35+w*.3:.1f} {yb+10*g_:.1f} {28+w*.3:.1f} {yb+10*g_:.1f}Q{20+w*.3:.1f} {yb+9*g_:.1f} 20.5 {yb:.1f}Q20 {yb-10:.1f} 24 -136Z', '#ef8f86')+el(30+w*.3, yb+1, 2*g_, 3.3*g_, IVO))))
    s += L.dessin(); return g(f'translate(540 {y:.2f}) scale({k:.4f}) translate(-540 {-yl:.2f})', s)+(A3.phrase(t) if t < 84.4 else pous(50, (300, 600, 780, 1300), t, IVO))
