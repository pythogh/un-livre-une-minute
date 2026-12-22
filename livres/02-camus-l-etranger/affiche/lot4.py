"""Livre 2 · 11 et 12 (le cœur dans le sable), 13 (la pièce montée), 28 → 29 (les parapluies), et l'ordre de l'épisode.
PYTHONPATH=outils python3 …/lot4.py [instants…]"""
from reprises3 import *
import lot3 as L3
from affiche import _f
OUT = 'out/camus-lot4'
ROBE_B = [(JA, CR), (JO, SAB)]


# ------------------------------------------------------------ 11 et 12 : elle trace un cœur autour de lui ; il en sort ; la mer l'efface
def cp(u): a = 2*math.pi*u; x, y = 16*S(a)**3, -(13*C(a)-5*C(2*a)-2*C(3*a)-C(4*a)); return 500+23*x, 770+22*y+2.3*x
KF = .25
MA = marche.Marche(22.62, .40, 150, 14); LONG = 1.0
_U = np.linspace(.515, 1.497, 500); _P = np.array([cp(u) for u in _U]); _S = np.r_[0, np.cumsum(np.hypot(*np.diff(_P, axis=0).T))]
def tracee(t):
    """Longueur déjà tracée : elle avance au pas, donc le trait suit sa marche."""
    return min(_S[-1], _S[-1]+KF*MA.bassin(t))
DP = marche.Depart(22.62, .47, 178, 22)
PENTE = -.30
def lui(t): d = KF*1.0*DP.bassin(t); return 618+d, 806+PENTE*d


def plan1112(t):
    b = 9*S(1.7*t); s = fond(JA)+grains(-60, 1140, 20, 1400, 90, 21, JO)
    s += p(f'M-20 -20H1100V{190+b:.0f}C900 {260+b:.0f} 760 {150+b:.0f} 560 {214+b:.0f}S180 {170+b:.0f} -20 {250+b:.0f}Z', BL)+vagues(t, 10, 150, MER)+tr(f'M-20 {250+b:.0f}C180 {170+b:.0f} 360 {278+b:.0f} 560 {214+b:.0f}S900 {260+b:.0f} 1100 {190+b:.0f}', CR, 22)+tr('M-20 290C180 214 360 318 560 254S900 300 1100 232', JO, 8)
    L = tracee(t); n = int(np.searchsorted(_S, L)); Q = [tuple(q) for q in _P[:max(4, n)]]; s += ruban([(x+9, y+10) for x, y in Q], 40, 40, JF)+ruban(Q, 34, 34, JO)+ruban([(x-2, y-4) for x, y in Q], 12, 12, JF)
    for i in range(DP.n-1):                                     # ses pas, là où ils se posent
        if t > DP.T[i]+1.3*DP.P and i > 1: d = KF*(DP.X[i]+18); s += el(618+d, 806+PENTE*d+(6 if i % 2 else -5), 12, 6, '#a86a00')
    x, y = lui(t); c = DP.corps(t); re = -16*rampe(21.4, 21.8, t)*(1-rampe(22.9, 23.2, t))        # il la regarde, puis s'en va
    sens = 1 if t < 22.55 else -1; H = lambda v=None: homme(t=t, allure=c, vide=v, tete=0)
    fx, fy = _P[min(n, len(_P)-1)]; fx, fy = fx+16, fy+30; ca = MA.corps(t); f = lambda v=None: teinter(femme(t, v, 5*S(1.4*t), 0, ca, (-70, -372)), [] if v else ROBE_B)
    att = rampe(22.6, 22.9, t); baton = tr(f'M{fx-70*KF:.0f} {fy-372*KF:.0f}L{fx-20-6*att:.0f} {fy-26:.0f}', INK, 7)
    E_ = [(y, g(f'translate({x:.1f} {y:.1f}) scale({KF})', ombre(H(INK), .75, .62, INK))+g(f'translate({x:.1f} {y:.1f}) scale({sens*KF} {KF})', H())), (fy, g(f'translate({fx:.1f} {fy:.1f}) scale({KF})', ombre(f(INK), .75, .62, INK)+f())+baton)]
    s += ''.join(q for _, q in sorted(E_, key=lambda q: q[0]))
    v = rampe(25.97, 26.62, t)**1.2; z = 1+.018*(t-20.9)
    s = g(f'translate(520 800) scale({z:.4f}) translate(-520 -800)', s)
    if v > 0:                                                   # une vague monte et recouvre tout : l'écume devient le glaçage
        Y = mix(150, 1560, v); w = lambda d: f'M-40 -40H1120V{Y+d-30:.0f}C960 {Y+d+60:.0f} 860 {Y+d-70:.0f} 700 {Y+d:.0f}S470 {Y+d+70:.0f} 330 {Y+d-10:.0f}S90 {Y+d-60:.0f} -40 {Y+d+30:.0f}Z'
        s += p(w(34), JF, op=.55)+p(w(0), CR)+p(w(-120-260*v), BL if v < .55 else CR)+(p(w(-170-300*v), CR) if v < .55 else '')
    return s


# ------------------------------------------------------------ 13 : la pièce montée
@lru_cache(None)
def gateau():
    y = 1330; s = ''
    for w, h in ((470, 230), (360, 200), (260, 180), (165, 150)):
        s += p(f'M{540-w} {y-h}V{y}Q540 {y+w*.26:.0f} {540+w} {y}V{y-h}Z', CR)+p(f'M{540+w*.45:.0f} {y-h}V{y+w*.115:.0f}Q{540+w*.8:.0f} {y+w*.075:.0f} {540+w} {y}V{y-h}Z', SAB)
        n = int(w/38); yb = lambda x: y-h+w*.13*math.sqrt(max(0, 1-((x-540)/w)**2)); X = [540-w*C(math.pi*i/(2*n)) for i in range(2*n+1)]
        fe = f'M{540-w} {y-h}'+''.join(f'Q{(a+b)/2:.0f} {yb((a+b)/2)+62:.0f} {b:.0f} {yb(b)+10:.0f}' for a, b in zip(X, X[1:]))+'Z'
        s += p(fe, '#ffffff')+tr(fe[:-1], SAB, 5)+el(540, y-h, w, w*.13, '#ffffff', SAB, 5)
        for i in range(n+1): a = math.pi*(i+.5)/(n+1); s += el(540-w*.96*C(a), y+w*.125*S(a)-16, 13, 13, JA if i % 2 else BL)
        y -= h
    return s, y


def plan13(t):
    d, y = gateau(); s = fond(BL)+el(540, 400-10*(t-27), 330, 330, JA)
    for i, (x, yy, l) in enumerate(((120, 180, 130), (930, 120, 160), (985, 620, 120), (70, 700, 110))): X = x+16*(t-27); s += p(poly(lissage([(X-l, yy, 1), (X-l*.6, yy-34), (X-l*.1, yy-28), (X+l*.2, yy-58), (X+l*.62, yy-34), (X+l, yy, 1)], 6)), '#5b97de')
    tour = rampe(27.62, 27.92, t); sx = (1 if tour < .5 else -1)*(abs(1-2*tour)*.5+.5); b = rampe(26.9, 27.2, t)*(1-rampe(27.35, 27.6, t)); m = (mix(-100, -62, b), mix(-500, -566, b))
    H = homme(t=t, mav=m, tete=-3-6*tour+2*S(1.5*t))+g(f'translate({m[0]-26:.0f} {m[1]-8:.0f}) rotate(180) scale(.9)', cigarette(t, 100)); vo = 16*S(2.3*t)
    F = teinter(femme(t, None, -6*rampe(26.5, 27.0, t)+10*rampe(27.9, 28.3, t)), [(JA, '#ffffff'), (JO, SAB)])+p(poly(lissage([(10, -704, 1), (60, -660), (96+vo*.3, -520), (120+vo*.7, -330), (150+vo, -60, 1), (60+vo*.5, -90), (50, -400), (36, -600)], 8)), '#ffffff')+tr(f'M70 -560Q{94+vo*.6:.0f} -340 {112+vo:.0f} -110', SAB, 7)
    s += d+el(476, y+8, 34, 7, SAB)+el(612, y+8, 38, 7, SAB)+g(f'translate(612 {y+6}) scale(.32)', F)+g(f'translate(476 {y+6}) scale({sx*.34:.4f} .34)', H)+fumee(476+sx*.34*(m[0]-124), y+.34*(m[1]-4), t, 170, CR, .8)
    if t < 27.4: return g(L1.vers(t, 26.30, 27.30, (7.0, 330, 1190), (1.0, 540, 640)), s)
    return g(f'translate(540 440) scale({1+.05*(t-27.4):.4f}) translate(-540 -440)', s)


# ------------------------------------------------------------ 28 → 29 : le soleil devient une flaque de lumière, les parapluies s'ouvrent
@lru_cache(None)
def foule():
    r = random.Random(14); P = []
    for _ in range(5000):
        x, y, R = r.uniform(-40, 1120), r.uniform(-40, 1400), r.uniform(80, 108)
        if math.hypot(x-560, y-690) > 236+R*.78 and all(math.hypot(x-a, y-b) > (R+c)*.88 for a, b, c, *_ in P): P.append((x, y, R, r.uniform(0, 1), r.uniform(0, 6)))
    return P


def parapluie(x, y, R, a0, k, c, i, tour=0):
    """Vu de dessus. k : ouverture."""
    if k <= .02: return ''
    A = [a0+tour+2*math.pi*j/8 for j in range(8)]; R1 = R*k; d = ''
    for j in range(8): a, b = A[j], A[j]+math.pi/4; m = (a+b)/2; d += ('M' if j == 0 else 'L')+f'{x+R1*C(a):.1f} {y+R1*S(a):.1f}Q{x+R1*.80*C(m):.1f} {y+R1*.80*S(m):.1f} {x+R1*C(b):.1f} {y+R1*S(b):.1f}'
    return g(f'translate({14*k:.0f} {18*k:.0f})', p(d+'Z', BN))+p(d+'Z', c)+''.join(tr(f'M{x:.1f} {y:.1f}L{x+R1*C(a):.1f} {y+R1*S(a):.1f}', '#5a5560', 4) for a in A)+el(x, y, 6, 6, JA if i % 3 == 0 else CR)


def plan29(t):
    k = douce(68.02, 68.62, t); z28 = 1+.03*(t-65.7); s = fond(teinte(BL, BF, k)); Y0 = 470-9*(t-67); x, y, R = mix(400+300*z28, 560, k), mix(900+(Y0-900)*z28, 690, k), mix(270*z28, 238, k)
    s += p(poly(lissage([(x+R*(1+k*(.07*S(3*a+1+.6*t)+.05*S(5*a-.8*t)))*C(a), y+R*(1+k*(.07*S(3*a+1+.6*t)+.05*S(5*a-.8*t)))*S(a)) for a in np.linspace(0, 6.2832, 25)[:-1]], 6)), JA)
    fe = 1-rampe(.05, .55, k)
    if fe > .02: s += ''.join(g(f'translate({x+TROUS[i][0]*R:.1f} {y+TROUS[i][1]*R:.1f}) scale({R/1000*fe:.4f}) translate({-TROUS[i][0]*1000:.0f} {-TROUS[i][1]*1000:.0f})', trou(i, 90)) for i in range(5))
    if k < 1:
        ch = 1300*rampe(0, .8, k)**1.4; m = 26*S(1.5*(t-65.6)); f = lambda d: f'M-40 {930+d+m:.1f}C160 {900+d+m*.8:.1f} 380 {884+d+m:.1f} 600 {900+d+m*1.2:.1f}S960 {868+d+m:.1f} 1140 {850+d+m*.7:.1f}'; v = homme(t=t, vide=PAP)
        s += g(f'translate(0 {ch:.0f})', g(f'translate(400 900) scale({z28:.4f}) translate(-400 -900)', p('M-60 690H1140V1000H-60Z', BF)+vagues(t, 700, 880)+p(f(0)+'V1700H-40Z', JF)+p(f(26-m*.3)+'V1700H-40Z', JA)+tr(f(0), CR, 18)+grains(-60, 1140, 1010, 1400, 34, 6, JO)+pose_(300, 1030, .44, v, v, -.62, 1.05*.85, '#fff4d6')))
    q = rampe(68.92, 69.30, t)
    if t > 68.62: s += g('translate(548 790) scale(.29)', ombre(homme(t=t, vide=INK), .75, .62, INK))+g('translate(548 790) scale(-.29 .29)', homme(t=t, tete=-10*rampe(69.2, 69.5, t)+2*S(2*t)))
    for i, (px, py, r_, a0, ph) in enumerate(foule()):
        d = math.hypot(px-560, py-690); u = 68.12+.50*(1-min(1, d/760))+.05*S(ph*3); o = sort(u, u+.26, t)*(1+amorti(t-u-.12, .10, 9, 26)); dx, dy = 5*S(1.7*t+ph), 5*C(1.4*t+ph)
        s += parapluie(px+dx, py+dy, r_, a0, o, INK if i % 5 else '#33405c', i, .10*S(1.1*t+ph))
    o = sort(68.42, 68.66, t)                                  # celui qui le cachait s'écarte et rejoint les autres
    s += parapluie(mix(548, 800, q), mix(716, 500, q), 128*mix(1, .82, q), .2, o, INK, 0, .5*q)
    r = random.Random(3)
    if t > 68.3:
        for i in range(120):
            a, b, w = r.uniform(0, 1080), r.uniform(0, 1360), (t*2.3+r.random()) % 1
            if math.hypot(a-560, b-690) > 262 and w < .8: s += goutte(a, b-26*(1-w), 9*(1.3-w), MER) if w < .6 else el(a, b, 26*(w-.6)*5, 26*(w-.6)*4, 'none', MER, 3)
    return s


def episode(t):
    if 20.72 <= t < 21.12:                                      # l'écran devient la plage
        k = douce(20.72, 21.12, t); a, b, c, d = mix(150, -20, k), mix(110, -20, k), mix(930, 1100, k), mix(600, 1400, k); q = mix(780/1080, 1, k)
        return L1.plan10(t, 1)+clip(f'M{a} {b}H{c}V{d}H{a}Z', g(f'translate({mix(150, 0, k):.1f} {mix(-40, 0, k):.1f}) scale({q:.4f})', plan1112(t)))
    if 21.12 <= t < 26.50: return plan1112(t)
    if 26.50 <= t < 28.62: return plan13(t)
    return plan29(t) if t >= 68.02 else L3.episode(t)


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
