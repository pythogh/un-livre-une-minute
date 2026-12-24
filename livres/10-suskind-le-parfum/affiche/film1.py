"""Livre 10, cinquième version, animée · outils du mouvement, puis plans 1 à 14. t : le temps de la voix, en secondes."""
from lum import *
import fixes as F
from fixes import cour11, mur7, AR7, FT, grasse
from affiche import _f


# ------------------------------------------------------------ mouvement
def cle(t, K):
    """Passe par des repères (temps, valeur) sans jamais s'arrêter net ni dépasser : la caméra."""
    if t <= K[0][0]: return K[0][1]
    if t >= K[-1][0]: return K[-1][1]
    d = [(K[i+1][1]-K[i][1])/(K[i+1][0]-K[i][0]) for i in range(len(K)-1)]; m = [0]+[0 if d[i-1]*d[i] <= 0 else 2*d[i-1]*d[i]/(d[i-1]+d[i]) for i in range(1, len(d))]+[0]
    i = max(j for j in range(len(d)) if K[j][0] <= t); h = K[i+1][0]-K[i][0]; u = (t-K[i][0])/h
    return (2*u**3-3*u*u+1)*K[i][1]+(u**3-2*u*u+u)*h*m[i]+(-2*u**3+3*u*u)*K[i+1][1]+(u**3-u*u)*h*m[i+1]
def pano(a, b, t, el=.35, fr=.45): return MA.distance(t, a, b, 1, el, fr)
def mc(A, B, k): return [teinte(a, b, k) for a, b in zip(A, B)]
def mp(A, B, k): return [tuple(mix(p_, q, k) for p_, q in zip(a, b)) for a, b in zip(A, B)]
def pous(n, zone, t, c=PEAU, gr=2, r=(1.4, 3.8), op=.75):
    R_ = random.Random(gr); a, b, d, e = zone; s = ''
    for i in range(n): x, y, q, o = R_.uniform(a, d), R_.uniform(b, e), R_.uniform(*r), R_.uniform(.35, 1); u = ((y-b-9*t*(1+.5*o)) % (e-b))/(e-b); s += el(round(x+16*S(.6*t+i), 1), round(b+u*(e-b), 1), round(q, 1), round(q, 1), c, op=op*o*min(1, 6*u, 6*(1-u)))
    return s
def pv(hy, val, cam=0., f=900, h=1.6, z0=1.5, z1=9., w=.40, pas=.30, joint='#160609', gr=1, vx=540, y0=None, tons=TONS, bas=1420, larg=7.5):
    """Le pavé, ancré au sol : la caméra avance de cam mètres, les pierres défilent, chacune garde sa forme."""
    B = {}; n = len(tons)-1; yh = hy+f*h/z1 if y0 is None else y0; zmin = max(.55, f*h/max(1, bas-hy)-pas)
    for j in range(int((zmin+cam)/pas), int((z1+cam)/pas)+1):
        z = j*pas-cam
        if z < zmin or hy+f*h/(z+pas*.05) < yh-6: continue
        r = random.Random(gr*999+j); X = 620*z/f+w; x = -larg-w*(.5 if j % 2 else 0)
        while x < larg:
            l = w*r.uniform(.78, 1.22); jit = [r.uniform(-1, 1) for _ in range(5)]
            if x+l > -X and x < X:
                v = min(1, max(0, val(x+l/2, z+pas/2)+.10*jit[4])); u = round(v*n*3)/3; i = min(n-1, int(u)); c = teinte(tons[i], tons[i+1], u-i)
                q = [(x+.03, z+.02), (x+l-.02, z+.02), (x+l-.02, z+pas*.92), (x+.03, z+pas*.92)]; q = [(vx+f*(a+.025*jit[m])/b, hy+f*h/b) for m, (a, b) in enumerate(q)]; M = [((q[m][0]+q[(m+1) % 4][0])/2, (q[m][1]+q[(m+1) % 4][1])/2) for m in range(4)]; s = 'M'
                for m in range(4): P0, Q0, P1 = M[m-1], q[m], M[m]; s += f'{"L" if m else ""}{mix(P0[0], Q0[0], .72):.1f} {mix(P0[1], Q0[1], .72):.1f}Q{Q0[0]:.1f} {Q0[1]:.1f} {mix(P1[0], Q0[0], .72):.1f} {mix(P1[1], Q0[1], .72):.1f}'
                B.setdefault(c, []).append(s+'Z')
            x += l
    s = R(-20, yh, 1120, bas-yh+20, joint)+''.join(p(''.join(v), c) for c, v in B.items()); return clip(f'M-20 {yh:.1f}H1100V{bas+20}H-20Z', s)
_COR = ('M-60 2600V900C-60 200 -58 70', 'M-66 330C-62 200 -58 70'), ('58 70 60 200 60 2600H-60Z', '58 70 62 200 66 330Q0 345 -66 330Z')
@lru_cache(4000)
def _tete(ty, c, l): q = tete(0, 0, 1, ty, c, l); return q.replace(*_COR[0]).replace(*_COR[1])
def gens(L, t, gap=None, penche=0., lum=PEAU, coul=NUI, coul2=BOR, gr=5, pas=66, W=660, dy=0.):
    """La foule : L = [(y, échelle, teinte)], du fond vers nous, chaque rang garde ses gens. gap(k, y) : demi-ouverture au centre, ils se poussent."""
    s = ''
    for j, (y, k, f) in enumerate(L):
        c, l = teinte(coul, coul2, f), teinte(lum, coul2, .22+f*.35); n = int(1240/(pas*k))+4; h = gap(k, y) if gap else 0
        for i in range(-n//2, n//2+1):
            d = (i+(.5 if j % 2 else 0))*pas*k+11*k*_al(gr+j, i)
            if h > 0: d = (1 if d >= 0 else -1)*(h+abs(d)*max(.78, (W-h)/W))
            x = AX+d; kk = k*(1+.10*_al(gr+9, i+j)); q = i*7+j*3
            if not -80*k < x < 1080+80*k: continue
            a = penche*(12+8*_al(gr+3, i+j))+2.2*S(1.1*t+q)*.6; yy = y+dy+15*k*_al(gr+j+40, i)+3.0*k*S(1.5*t+q)
            if yy-70*k < 1380: s += g(f'translate({x+a*k*.8+2*k*S(.9*t+q):.1f} {yy:.1f}) rotate({a+3.5*_al(gr+13, i*3+j):.1f}) scale({kk:.3f})', _tete((0, 0, 2, 0, 3, 1, 0)[int(3.5+3.49*_al(gr+j+70, i))], c, l))
    return s
def feu2(x, y, k, t, gr=1, vif=1.):
    s = ''.join(g(f'rotate({a})', R(-62, -9, 124, 18, '#2a0b10')+R(-62, -9, 124, 5, '#a8584b')) for a in (18, -16, 4))
    for n, (w, h, c) in enumerate(((58, 176, '#a8392f'), (46, 142, '#d9674a'), (33, 106, '#f0a586'), (18, 66, IVO))):
        h *= (1+.07*S(9*t+n*1.7)+.04*S(15*t+n))*vif; a, b, d = 9*S(6.1*t+n), 8*S(7.3*t+n*2), 9*S(5.3*t+n*3); s += p(forme([(-w, -4), (-w*1.05, -h*.24), (-w*.62, -h*.42), (-w*.70+a, -h*.68-a, 1), (-w*.22, -h*.56), (w*.10+b, -h, 1), (w*.34, -h*.58), (w*.80+d, -h*.70+d, 1), (w*.72, -h*.36), (w*1.06, -h*.20), (w, -4), (0, 6)]), c)
    for i in range(18): u = (.35*t*(1+.3*_al(gr+5, i))+.5+.5*_al(gr, i)) % 1; s += el(round(70*_al(gr+1, i)*(1+u)+14*S(3*t+i), 1), round(-120-330*u, 1), 2.8, 3.6, '#f0a586', op=min(1, 5*(1-u)))
    return g(f'translate({x:.1f} {y:.1f}) scale({k:.3f})', s)


# ------------------------------------------------------------ le flacon, redessiné : du papier découpé, sombre, un seul filet de lumière. Le même partout
def flacon(plein=0., t=0, verre='#5a1a1c', trait=PEAU, liquide=CV, bouchon=True, op=1., cou=None, reflet=None, fort=1., det=1.):
    """Mêmes réglages que l'ancien. Plus de cerne blanc ni de reflets : la lumière entre par la droite, traverse et sort à gauche."""
    re = reflet or trait; pal = int(verre[1:3], 16) > 190; so = teinte(verre, '#b9705f' if pal else NN, .40); mi = teinte(verre, re, .10); cl = teinte(verre, re, .34)
    V = 'M-23 -90Q-19 -104 -19 -120V-142H19V-120Q19 -104 23 -90A93 93 0 1 1 -23 -90Z'; q = 2.0*S(2.4*t)
    s = p(V, so, op=op)+clip(V, p(rond(10, -6, 88), verre)+p('M-19 -150H40V-92Q92 -60 78 10Q64 66 6 90Q58 40 50 -14Q40 -66 2 -84Q-2 -110 0 -150Z', mi if not pal else IVO))
    if plein > .004: y = 84-160*plein; s += clip('M-21 -84A86 86 0 1 0 21 -84Z', p(f'M-110 {y+q:.1f}L110 {y-q:.1f}V120H-110Z', teinte(liquide, CN, .34))+p(f'M12 {y-q*.1:.1f}L110 {y-q:.1f}V120H0Q58 60 12 {y-q*.1:.1f}Z', liquide)+p(f'M-110 {y+q:.1f}L110 {y-q:.1f}V{y-q+4.5:.1f}L-110 {y+q+4.5:.1f}Z', teinte(liquide, re, .50)))
    s += p('M19 -142V-120Q19 -104 23 -90A93 93 0 0 1 44 82Q80 48 82 0Q80 -58 14 -84Q12 -104 12 -142Z', re, op=.92*op*fort)+p('M-76 -22Q-82 22 -52 56Q-70 18 -66 -20Z', cl, op=fort)
    s += p('M-30 -154Q0 -160 30 -154V-141Q0 -136 -30 -141Z', teinte(so, re, .40))+p('M10 -157Q22 -156 30 -154V-141Q22 -139 10 -138Z', re, op=fort)
    return s+(p('M-14 -155L-18 -186Q0 -197 18 -186L14 -155Z', so)+p('M6 -156L8 -192Q14 -190 18 -186L14 -155Z', re, op=.85*fort) if bouchon else '')
import plat, lum
for _m in (A1, A2, A3, plat, lum, F): _m.flacon = flacon


# ------------------------------------------------------------ les chapeaux : le tricorne des têtes, vu en l'air, qui tourne sur lui-même
def chapeau(x, y, k, r, bascule, c, l, ty=0):
    q = .86+.14*S(bascule); s = ''
    w, h = ((62, 48), (72, 40), (56, 56), (66, 34))[ty]                       # chapeaux ronds, plus ou moins hauts, au bord plus ou moins large
    s = p(f'M-{w} 2Q-34 -14 -28 -12Q-30 -{h} 0 -{h+2}Q30 -{h} 28 -12Q34 -14 {w} 2Q0 26 -{w} 2Z', c)+p(f'M-{w} 2Q0 26 {w} 2L{w-3} 7Q0 32 -{w-3} 7Z', l)+p('M-29 -18Q0 -8 29 -18L29 -12Q0 -2 -29 -12Z', l, op=.55)
    return g(f'translate({x:.1f} {y:.1f}) rotate({r:.1f}) scale({k:.3f} {k*q:.3f})', s)
def _lancers():
    r = random.Random(21); L = []
    for i in range(44): L.append((r.uniform(20, 1060), r.uniform(6.12, 7.35), r.uniform(330, 1010), r.uniform(-60, 60), mix(.7, 1.5, r.random()**1.4), r.uniform(-140, 140), r.uniform(3.5, 6.5), r.uniform(0, 6), i % 4))
    return sorted(L, key=lambda q: q[4])
LANCERS = _lancers()
def lancer(t):
    s = ''
    for i, (x, t0, H_, vx, k, vr, vb, b0, ty) in enumerate(LANCERS):
        for u in (t-t0, t-t0-1.7):
            if 0 < u < 1.7: v = 1-u/.85; y = 1130+90*(k-1)-H_*(1-v*v); s += chapeau(x+vx*u, y, k, .35*vr*(u-.85), b0+vb*u*.6, (NN, NUI, '#3a0f14')[i % 3], (PEAU, CREME, RV)[i % 3], ty) if y < 1120 else ''
    return s


# ------------------------------------------------------------ 1 à 4 : la place. Une seule avancée, de la foule au pied de l'échafaud
CB1 = ['#7a2326', '#8f2d27', '#a53a2d', '#ba4d3b', '#cc6b56']
@lru_cache(60)
def cotes2(cols, dx=0):
    """Les maisons des bords. cols : sept teintes, de la plus proche de la lumière à la plus noire."""
    a, b, c, d, e, n, v = cols; return sym(maison(196-dx*.4, 930, 176, 420, a, b, c, 3)+maison(62-dx*.6, 960, 190, 600, d, c, e, 4, ((1, 2),), ca=v))+sym(maison(-34-dx, 1080, 236, 900, n, e, NN, 5, ((2, 4),), ca=v))
CJ = ('#6b1c20', BOR, '#3a0f14', '#4a1418', NUI, ENC, '#cc6b56'); CS = ('#4a1016', '#3a0f14', NUI, '#33101a', NUI, NUI, NUI); CNU = ('#1c070b', '#160609', NN, '#14060a', NN, NN, NN)
def berl(x, y, k, rot):
    s = F.berline(0, 0, 1); i0 = s.index('>')+1; s = s[i0:-4]
    roues = ''.join(el(X, -78, 78, 78, 'none', NN, 13)+el(X, -78, 70, 70, 'none', '#8a3230', 2.4)+''.join(tr(f'M{X} -78L{X+72*C(a*PI/6+rot):.1f} {-78+72*S(a*PI/6+rot):.1f}', NN, 6) for a in range(12))+el(X, -78, 15, 15, NN)+el(X, -78, 6, 6, RD) for X in (-182, 182))
    j = s.index(tr('M-240 -92Q0 -60 240 -92', NN, 11)); return g(f'translate({x:.1f} {y:.1f}) scale({k:.3f})', roues+s[j:])
P_2 = [(540, 985), (400, 960), (210, 930), (70, 800), (120, 560), (190, 300), (380, 140), (620, 120), (830, 230), (905, 430), (850, 600), (770, 690)]
def place(t, sol_seul=False):
    """t < 9 ; sol_seul : sans le ciel ni le soleil (raccords)."""
    q = douce(4.0, 5.35, t); e = cle(t, [(-.6, .53), (2.2, .60), (4.0, .645), (5.35, .94), (6.2, .95), (8.9, .90)]); ye = cle(t, [(-.6, 858), (4.0, 862), (5.35, 905), (8.9, 905)]); r = cle(t, [(-.6, 200), (2.2, 218), (4.0, 236), (5.35, 292), (7.7, 296)]); sy = cle(t, [(-.6, 622), (2.2, 606), (4.0, 588), (5.35, 500), (7.7, 500)])
    s = '' if sol_seul else ciel_place(t, sy, r)
    zc = cle(t, [(-.6, .97), (4.0, 1.04), (5.35, 1.13), (8.9, 1.13)]); s += pres(r/215, grasse(852, '#8f2d27', '#7a2326'), 540, 856)+pres(zc, cotes2(CJ), 540, 880)
    if t < 5.6:                                                              # le pavé, que la foule découvre en s'écartant
        o = rampe(1.6, 2.9, t); sh = dep(0, 900*q, pv(620, lambda X, Z: min(1, max(0, .10+min(abs(X-c) for c in (-.95, 0, .95))/.62-.10)) if abs(X) < 1.75 else 1, z0=1.8, z1=5.1, w=.32, joint='#2a0b10', y0=912)) if o > .01 or q > 0 else ''
    else: sh = ''
    B = mp([(mix(893, 965, u), mix(.30, .47, u), mix(.6, .3, u)) for u in [i/6 for i in range(7)]], [(mix(990, 1420, u**1.35), mix(.62, 1.45, u**1.2), mix(.5, 0, u)) for u in [i/6 for i in range(7)]], q)
    s += g(f'translate(540 {ye:.1f}) scale({e:.4f}) translate(-540 -905)', A1.supplice(min(max(t, .01), 6.3)))
    s += clip(f'M-20 {mix(905, 1500, q):.0f}H1100V1500H-20Z', sh) if sh and q < .98 else ''
    s += gens(B, t)
    a = rampe(2.75, 5.3, t); a = _f(2.75, 5.35, t); a = a*a*(3-2*a)*.5+a*.5
    if t > 2.7: P = np.array(spline([(x, y+(900*q if i < 1 else 380*q if i < 2 else 140*q if i < 3 else 0)) for i, (x, y) in enumerate(P_2)], 190)); V = fum(pousse(P, 0, max(.02, a)), np.interp(np.linspace(0, 1, 60), [0, .12, .4, 1], [10, 34, 66, 40]), t, gr=1, tours=1.7, a=8)
    else: V = ''
    if t < 5.6:
        z = zoom(1, 1.7, q); D = lambda c: dep(0, 1250*q, pres(z, c, 540, 960)); X = mix(-420, 540, 1-(1-_f(1.35, 2.75, t))**2.2); w = _f(1.95, 3.35, t); w = 1-(1-w)**1.8; h = mix(470, 300, w); y = mix(1560, 1112, w); pas_ = rampe(1.9, 2.1, t)*(1-rampe(3.0, 3.35, t))
        s += D(berl(X, 1000, .98, (X-540)/78) if t > 1.3 else '')
        o = rampe(1.55, 2.75, t); A = [(mix(1000, 1410, u**1.2), mix(.55, 1.32, u), mix(.26, 0, u)) for u in [i/7 for i in range(8)]]
        s += V+D((ombre(540, y-6, 26*h/300, 340*w, op=.88*w) if w > .02 else '')+(lui(540, y, h, CREME, t, marche=pas_, pw=PI*1.7*(t-1.9)) if t > 1.95 else '')+gens(A, t, (lambda k, yy: o*(430 if yy < 1200 else mix(430, 265, _f(1200, 1330, yy)))) if o > 0 else None))
    else: s += V+(lancer(t) if t > 6.1 else '')
    l = mix(1, 1.0, q); om = mix(46, 110, q); s += ''.join(pg((540+sg*om, ye), (540+sg*om*1.6, ye), (540+sg*560, 1420), (540+sg*330, 1420), c=NN, op=.40*(1-.85*rampe(1.7, 2.7, t)*(1-rampe(4.4, 5.3, t)))) for sg in (-1, 1))
    s += ''.join(rai(540+a_*.3, ye-150, 24, 540+a_*1.5, 1420, 130, RAI, (.10+.02*S(.8*t+a_))*(1-.75*rampe(1.7, 2.3, t)*(1-rampe(4.6, 5.2, t)))) for a_ in (-330, 0, 330))
    return s+pous(80, (150, 300, 930, 1100), t)
def ciel_place(t, sy=500, r=292):
    k = douce(7.75, 8.75, t); C1 = mc(CB1, [PEAU, CREME, '#f3dccf', '#f5e2d6', '#f7e8dd'], k); x = 6*t
    s = soleil(540, mix(sy, 330, k), mix(r, 210, k), C1, mix(.42, .50, k), teinte('#66191d', PEAU, k))
    return s+nuees(((240+x, 200, 300, 20), (860-x, 300, 270, 17), (700+x, 110, 240, 14)), teinte('#a53a2d', CREME, k))


# ------------------------------------------------------------ 5, 6 : une seule descente, de Notre-Dame jusque sous la table
@lru_cache(4)
def _nd5(): return lointain(520, '#d6978a', PEAU, 7, .8), notre_dame(540, 640, 1.52, '#8a3230', BOR, ENC)+el(540, 640-188*1.52, 9, 9, IVO)+''.join(rai(540, 354, 5, 540+a, 700, 34, IVO, .16) for a in (-260, -130, 0, 130, 260)), sym(maison(226, 720, 190, 400, '#8a3230', BOR, ENC, 1)+maison(96, 800, 180, 580, '#5c141a', ENC, NUI, 2, ((0, 3),), ca=PEAU)+maison(-22, 1010, 230, 900, ENC, NUI, NN, 5, ((2, 4),), ca='#cc6b56')), F.etal5()+''.join(rai(150+(i+.5)*780/9, 806, 40, 540+(i-4)*165, 1400, 74, RAI, .10) for i in range(0, 9, 2))
def paris5(t):
    oy = cle(t, [(7.55, 1500), (8.75, 330), (11.3, 0)]); k = douce(10.7, 12.9, t); L, N, M, E = _nd5(); up = -900*k*k; z = zoom(1, 1.75, k); s = ''
    if k < .98:
        s += dep(0, oy*.80+up*.55, L)+pres(zoom(1, 1.12, k), dep(0, oy*.86+up*.75, N), 540, 400)+pres(zoom(1, 1.3, k), dep(0, oy*.93+up*.9, M+R(-300, 780, 1700, 1500, NUI)+R(-20, 780, 1120, 5, BOR)), 540, 700)
        s += oiseaux(t, [(210, 250+oy*.7+up, .5), (270, 290+oy*.7+up, .4), (780, 200+oy*.7+up, .45)], 8.5, 22, BOR)
        so = pv(560, lambda X, Z: (.03 if math.floor(X*4.05+4.5) % 2 == 0 else .50) if abs(X) < 1.0+.02*Z else .93, z0=1.6, z1=4.0, w=.247, pas=.18, y0=930); s += dep(0, oy+420*k, pres(z, so, 540, 1000))
        for x, y, h, sg in ((96, 1230, 250, 1), (985, 1260, 262, -1)): yy = y-26*(t-9); hh = h*(yy-560)/(y-560); X = 540+(x-540)*(yy-560)/(y-560); s += dep(0, oy+420*k, pres(z, ombre(X, yy, 22, 200, X-sg*40)+MA.s_eloigne(t, X, yy, taille=hh, debut=7, cadence=1.1, costume=A1.nourrice if sg > 0 else lambda q: homme(q, NN)+A1.tricorne(0, -131, .62, NN, RD), c=NN), 540, 1000))
        fu = ''.join(fum(spline([(x, 990), (x+30*sg, 900), (x-10*sg, 800), (x+90*sg, 700), (x+60*sg, 560)], 80), np.linspace(8, 26, 80), t, (PEAU, RV, CREME), gr=i+2, op=.8) for i, (x, sg) in enumerate(((290, -1), (800, 1))))
        T_ = lambda c: g(f'translate(540 {1200+oy-1080*k*k:.1f}) scale({z:.4f}) translate(-540 -1200)', c); s += T_(E+fu)
    # sous la table : la même scène, petite, puis en grand
    q = zoom(.589, 1, k); ax = mix(1196, 1090, k)+oy; ye = 1200+oy-1080*k*k+(1078-1200)*z; bx = 318*z; yb = mix(1206+oy, 1420, rampe(0, .55, k))
    if ye < 1400: s += clip(f'M{540-bx:.1f} {ye:.1f}H{540+bx:.1f}V{max(yb, ye):.1f}H{540-bx:.1f}Z', g(f'translate(540 {ax:.1f}) scale({q:.4f}) translate(-540 -1090)', dessous(t))) if k < 1 else dessous(t)
    return s
RECT6 = [(126, 884), (126, 700), (126, 480), (126, 240), (330, 240), (540, 240), (750, 240), (954, 240), (954, 480), (954, 700), (954, 884)]
def _rayons(P, c=(540, 590), n=150):
    """Un contour vu de son centre : deux ouvertures se mélangent alors sans se tordre."""
    P = np.asarray(P, float); Q = np.roll(P, -1, 0); o = []
    for a in np.linspace(0, 2*PI, n, endpoint=False):
        d = np.array([C(a), S(a)]); best = 0
        for p_, q in zip(P, Q):
            e = q-p_; det = d[0]*-e[1]+d[1]*e[0]
            if abs(det) < 1e-9: continue
            w = p_-c; r_ = (w[0]*-e[1]+w[1]*e[0])/det; u = (d[0]*w[1]-d[1]*w[0])/det
            if r_ > 0 and -1e-6 <= u <= 1+1e-6: best = max(best, r_)
        o.append((c[0]+best*d[0], c[1]+best*d[1]))
    return np.array(o)
_O1, _O2 = _rayons([(126, 884), (126, 240), (954, 240), (954, 884)]), _rayons(bez('M300 820L300 430Q300 190 540 190Q780 190 780 430L780 820', 90))
def ouverture(m): return mix(_O1, _O2, m)
def dessous(t):
    """6 puis 7 : le panier ne bouge pas ; l'ouverture du marché devient le porche du cloître."""
    m = douce(14.2, 15.35, t); s = R(-900, -900, 2900, 3300, NN)
    if m > 0: s += mur7(NN, teinte(NN, '#240a0f', m), teinte(NN, '#1a070b', m)) if m > .98 else groupe(mur7(NN, teinte(NN, '#240a0f', m), teinte(NN, '#1a070b', m)), m)
    sx, sy, r = 540, mix(640, 470, m), mix(150, 118, m); b = soleil(sx, sy, r, mc(['#a53a2d', '#a53a2d', '#ba4d3b', '#cc6b56', '#e0a392'], [PEAU, '#efc6b6', '#f3d5c7', CREME, '#f5e2d6'], m), .55, teinte('#a53a2d', RS, m)).replace(IVO, teinte('#eebfae', IVO, m))
    if m < 1: b += dep(0, 500*m, sym(maison(210, 850, 150, 380, '#7a2326', BOR, '#3a0f14', 2))+R(-20, 846, 1120, 60, '#8a2b26'))
    if m > 0: b += dep(0, 420*(1-m), lointain(660, '#cf8d7b', PEAU, 3, .55)+sym(maison(336, 770, 130, 280, RD, '#8a3230', BOR, 3)+maison(430, 740, 80, 170, '#cf8d7b', RD, '#8a3230', 4))+R(280, 700, 520, 240, PEAU))+dep(0, 420*(1-m), nuees(((420, 330-420*(1-m), 150, 12), (690, 290-420*(1-m), 130, 10)), CREME))
    O = ouverture(m); fe = fermeture(t); nou = ''
    if t < 18.2: u = _f(14.3, 18.0, t); x = mix(372, 540, rampe(14.3, 15.9, t)); y = mix(866, 762, u); h = mix(330, 196, u); nou = MA.s_eloigne(t, x, y, taille=h, debut=14.3, cadence=1.15, costume=A1.nourrice, c=NN)
    h_ = mix(1.1, 1.6, m); so = pv(560, (lambda X, Z: mix((.05 if (X*3.1+20.25) % 1 < .5 else .55) if abs(X) < .95 else .95, min(1, max(0, abs(X)/(.50+.17*Z)-.35)), m)) if fe <= 0 else (lambda X, Z: mix(min(1, max(0, abs(X)/(.50+.17*Z)-.35)), fentes_sol(X, Z), fe)), h=h_, z0=1.1, z1=5.54, w=.32, pas=.2, y0=mix(884, 820, m))
    jup = ''.join(F.jupes(x+sg*-1*(700*m)+5*S(1.3*t+x), sg, c, y1=y) for x, sg, c, y in ((236, 1, '#5c141a', 868), (372, 1, '#4a1016', 846), (720, -1, '#5c141a', 850), (862, -1, '#3a0f14', 872))) if m < 1 else ''
    if m > 0: b += clip('M250 700H830V840H250Z', dep(0, 140*(1-m), pv(560, F.axe(.62, .09), z0=5, z1=11, y0=706, joint='#8a3230', pas=.45)))
    if t > 15.4: u = _f(14.3, 18, t); y = mix(866, 762, u); h = mix(330, 196, u); x = 540; b += fum(pousse(spline([(x+8, y-h*.74), (x+66, y-h*.95), (x+40, y-h*1.3), (x+110, y-h*1.6), (x+80, y-h*2.0), (x+20, y-h*2.3)], 110), 0, rampe(15.4, 17.0, t)), np.linspace(10, 36, 110), t, (BRI, '#8a2b26', '#c4553f'), gr=4)
    s += clip('M-900 -900H2000V'+f'{mix(892, 826, m):.1f}'+'H-900Z', clip(poly(O), b+(nou if t < 16.2 else '')+jup)) if fe < 1 else ''
    s += so+(nou if 16.2 <= t and fe < .9 else '') if False else so
    if t >= 14.3 and fe < 1 and nou: s += clip(poly(O), nou) if m < 1 else clip(AR7, nou)
    if m > .02: s += R(300, 814, 480, 12, teinte(NN, '#2a0b10', m))+porte7(t, m, fe)
    if m < 1:                                                               # les planches du plateau, les poissons, puis tout remonte
        d = -760*m; pl = R(-20, -900, 1120, 1136, NN)
        for i in range(9): a, b_ = 540+(i-4.5)*150, 540+(i-3.5)*150-9; pl += pg((a+(a-540)*.35, -20), (b_+(b_-540)*.35, -20), (540+(b_-540)*.72, 206), (540+(a-540)*.72, 206), c=('#2a0b10', '#33101a', '#240a0f')[i % 3])+pg((b_+(b_-540)*.35, -20), (b_+12+(b_-540)*.35, -20), (540+(b_+8-540)*.72, 206), (540+(b_-540)*.72, 206), c=IVO)
        pl += R(60, 204, 960, 40, NUI)+R(60, 238, 960, 5, '#cc6b56')+''.join(g(f'rotate({2.4*S(1.4*t+i):.2f} {x} 240)', A1.poisson(x, 322, 130, 90, (RV, PEAU)[i % 2], RD)+R(x-1.5, 240, 3, 26, RD)) for i, x in enumerate((180, 330, 750, 900)))
        s += dep(0, d, pl)+(R(-900, -900, 1026, 3300, NN)+R(954, -900, 1100, 3300, NN) if m <= 0 else '')
        s += ''.join(rai(540+(b_-540)*.8, 200, 5, 540+(b_-540)*1.35, 1400, 44, RAI, .14*(1-m)) for b_ in [540+(i-3.5)*150-5 for i in range(1, 8)])
        for i, (c, y, sg) in enumerate((((IVO, PEAU, CREME), 470, -1), ((RV, RD, PEAU), 560, 1), ((PEAU, CREME, RV), 660, -1))):
            L_ = [(-60, y+60), (170, y-10), (300, y+60), (400, y-20-i*20), (540, 620-i*46), (690, y-20-i*20), (790, y+60), (930, y-10), (1150, y+50)]; s += fum(pousse(spline(L_[::sg], 150), rampe(14.0+.1*i, 14.95+.1*i, t)*.99, rampe(12.0+.35*i, 13.5+.35*i, t)), 40, t, c, gr=i+3, tours=1.5, op=.95)
        s += dep(0, 400*m, A1.paille(1086, '#cc8877', 30))
    if m > 0 and fe < 1: s += rai(540, 826, 240, 540, 1400, 470, RAI, .08*m*(1-fe))+rai(540, 826, 110, 540, 1400, 220, RAI, .08*m*(1-fe))
    X, Y, K = 540, mix(1090, 1146, m), mix(1.12, 1.0, m); 
    if t < 19.25: s += ombre(540, Y-16, mix(230, 200, m), 300, ev=1.4, op=.85)
    if fe > 0: s += odeurs8(t, fe)
    return s+pous(70, (200, 300, 880, 1200), t, IVO)+(panier(X, Y, K, mix(1, .92, fe)) if t < 19.25 else '')
def fermeture(t): return douce(16.4, 18.05, t)
def fentes_sol(X, Z): return min(.95, .02+min(abs(X-(q-540)/900*3.6*(1+.55*(3.4-Z))) for q in FT)/.30+max(0, (3.6-Z)*.10))
def porte7(t, m, fe, rec=0.):
    """Deux battants sur leurs gonds : ouverts vers nous, ils se ferment. rec : ils s'ouvrent de l'autre côté. Les fentes s'allument quand la porte est fermée."""
    th = math.radians(mix(108, 0, fe)) if rec <= 0 else -math.radians(96*rec); q = lambda c: teinte(NN, c, m); lu = rampe(.80, 1, fe)*(1-rampe(0, .25, rec)); s = ''
    def F_(u, y): e = 1+.30*u*S(th); return 300+240*u*C(th), 560+(y-560)*e
    haut = lambda u: 430-240*(1-(1-u)**2.0)**.5 if u < 1 else 190
    def pan(u0, u1, c, y0=None, y1=822, op=1): n = 7; U = [mix(u0, u1, i/n) for i in range(n+1)]; return p(poly([F_(u, y0 if y0 is not None else haut(u)) for u in U]+[F_(u, y1) for u in U[::-1]]), c, op=op)
    f = pan(0, 1, q('#33101a'))
    for i in range(4): f += pan(i*.25+.006, i*.25+.24, q(('#33101a', '#2a0b10', '#3a0f14', '#2a0b10')[i]))
    if lu > 0:
        for x in FT[:3]: u = (x-300)/240; f += pan(u-.032, u+.032, teinte('#2a0b10', '#a8584b', lu), op=.8*lu)+pan(u-.011, u+.011, teinte('#2a0b10', IVO, lu))
    for y in (370, 690): f += pan(0, .985, q('#4a1016'), y, y+26)+pan(0, .985, q('#8a3f35'), y, y+4)
    f += pan(.982, 1, q(PEAU if fe < .97 else '#1c070b'))
    s = f+g('translate(1080 0) scale(-1 1)', f)
    if lu > 0: s += R(296, 822, 488, 7, teinte('#2a0b10', IVO, lu))+groupe(el(540, 536, 34, 46, '#1c070b')+el(540, 526, 11, 11, teinte('#1c070b', IVO, lu))+pg((535, 528), (545, 528), (551, 562), (529, 562), c=teinte('#1c070b', IVO, lu)), min(1, 3*lu) if rec <= 0 else 1-rampe(0, .15, rec))
    return s
CO8 = [(PEAU, RV, CREME), (BRI, '#c4553f', '#f0a586'), (CREME, IVO, PEAU), (CV, CA, '#e4404a'), (RD, RV, PEAU), (IVO, PEAU, CREME)]
def odeurs8(t, fe):
    s = ''.join(rai(q, 500, 4, 540+(q-540)*2.6, 1400, 46, RAI, .20*rampe(.8, 1, fe)*(1-rampe(19.2, 19.7, t))) for q in FT)
    for i, q in enumerate(FT):
        y = (430, 600, 330, 300, 560, 470)[i]; sg = 1 if q > 540 else -1; t0 = 18.0+.14*((i*4) % 6); s += fum(pousse(spline([(q, y), (q+sg*22, y+60), (mix(q, 540, -.35), 760+12*i), (540+sg*(190-26*i % 90), 880), (540+sg*60, 930+6*i), (428, 960), (400, 1000)], 130), rampe(t0+.9, t0+1.75, t)*.985, rampe(t0, t0+.95, t)), np.linspace(20, 34, 130), t, CO8[i], gr=i+3, bouts=(.05, .1), op=.95) if t0 < t < t0+1.75 else ''
    return s


# ------------------------------------------------------------ 8 → 11 : on enjambe le panier, la porte s'ouvre, et l'on marche : la ruelle, le porche, la cour
_v0 = A2.Vue.__init__
def _vi(s, t): _v0(s, t); s.hy = mix(610, 560, douce(23.6, 26.2, t))
A2.Vue.__init__ = _vi
_fu = A2.fum; A2.fum = lambda P, w, t, *a, **k: '' if k.get('gr') == 7 else _fu(P, w, t, *a, **k)
def mur10(v, k):
    """Le porche du plan 10, posé à sa distance au fond de la ruelle."""
    r, h = .82, 2.25; z = A2.ZW; q = lambda a, b: teinte(a, b, k); A_ = [(-r, 0)]+[(-r*C(PI*i/24), h-r+r*S(PI*i/24)) for i in range(25)]+[(r, 0)]; s = ''
    if z-v.z > .16:
        e = A2.FO*r/(z-v.z)/330; y0 = v(0, 0, z)[1]; T_ = f'translate(540 {y0:.2f}) scale({e:.4f}) translate(-540 -1010)'; H_ = 1010-2.25/.82*330
        def ar(d, c): return f'M{210-d} 1012V{H_+330:.0f}A{330+d} {330+d} 0 0 1 {870+d} {H_+330:.0f}V1012Z', c
        w = ''.join(p(cale([(i*158+(79 if j % 2 else 0)-70, j*82-30), (i*158+(79 if j % 2 else 0)+80, j*82-30), (i*158+(79 if j % 2 else 0)+80, j*82+44), (i*158+(79 if j % 2 else 0)-70, j*82+44)], 4, i*13+j*5), q('#12060a', ('#2a0b10', '#33101a', '#3a0f14')[(i*3+j) % 3])) for j in range(-22, 13) for i in range(-3, 10))
        for d, c in ((96, NN), (84, q('#1c070b', '#6b1f22')), (58, q('#14060a', '#3a0f14')), (30, q('#200a0e', '#8a3230')), (10, '#2a0b10')): a, c = ar(d, c); w += p(a, c)
        w += ''.join(g(f'translate({540+330*C(a):.1f} {H_+330-330*S(a):.1f}) rotate({90-math.degrees(a):.1f})', R(-2, -62, 4, 50, NN)) for a in [PI*(i+.5)/15 for i in range(15)])
        d0 = poly([v(-9, 0, z), v(-9, 16, z), v(9, 16, z), v(9, 0, z)])+poly([v(a, b, z) for a, b in A_]); _n[0] += 1
        s = f'<path d="{d0}" fill="{NN}" fill-rule="evenodd"/><clipPath id="mu{_n[0]}{int(k*100)}"><path d="{d0}" clip-rule="evenodd"/></clipPath><g clip-path="url(#mu{_n[0]}{int(k*100)})">{g(T_, w)}</g>'
    i_ = ''.join(v.q([(*A_[i], z), (*A_[i+1], z), (*A_[i+1], z+1.5), (*A_[i], z+1.5)], teinte('#0d0406', '#7a2f28', .15+.75*abs(i-12.5)/12.5)) for i in range(len(A_)-1))+v.q([(-r, 0, z), (r, 0, z), (r, 0, z+1.5), (-r, 0, z+1.5)], '#4a1418')
    return s, i_, [v(a, b, z+1.5) for a, b in A_] if z+1.5-v.z > .16 else None
_n = [0]; A2.passage = mur10
def e_cour(t):
    """La taille de la cour : liée au porche tant qu'il est devant nous, puis elle continue de grandir."""
    f = lambda u: .62*A2.FO*.82/(A2.ZW-A2.zc(u))/330; T0 = 23.55
    return f(t) if t < T0 else zoom(f(T0), 1, _f(T0, 27.2, t)**.82)
S_C, OX_C, OY_C = .37, 590-540*.37, 1010-1616*.37
def art(t):
    """La place à l'écran du dessin de l'auvent : (échelle, x, y). Un seul mouvement du 10 au 14."""
    if t < 27.2: e = e_cour(t); hy = mix(610, 560, douce(23.6, 26.2, t)); return e*S_C, 540+e*(OX_C-540), hy+e*(OY_C-560)
    if t < 30.5: z = zoom(1, .8/S_C, pano(27.2, 30.5, t, .8, .8)); fx, fy = (120-.8/S_C*OX_C)/(1-.8/S_C), (138-.8/S_C*OY_C)/(1-.8/S_C); return S_C*z, fx+z*(OX_C-fx), fy+z*(OY_C-fy)
    k = douce(30.8, 31.85, t); return mix(.8, 1, k), 120*(1-k), 138*(1-k)
@lru_cache(2)
def _c11(): return R(-900, -400, 2900, 2600, '#1c070d')+cour11(0).replace(R(-20, -20, 1120, 1440, '#2a0b10'), '')
_om = CO.ombre_mur
def ombre_mur(t): y = mix(2150, 1190, douce(28.5, 29.75, t)); return groupe(dos(742, y, 860, NN), .95)
CO.ombre_mur = ombre_mur; A2.ombre_mur = ombre_mur
_bo = CO.bougie
def _bg(t, *a, **k):
    if a or k or t < 30.5: return _bo(t, *a, **k)
    v, f, br = A2.chandelle(t); return _bo(t, f, .30+.70*f, v, br)
CO.bougie = _bg
def tresse(t, X=590):
    """Le voile rouge, de sa chevelure jusqu'à nous : il serpente sur le pavé, plus large à mesure qu'il approche."""
    P, w = [], []
    for u in np.linspace(0, 1, 170): d = 236*math.exp(u*3.1); x = X-40+(.24*d*S(2.2*math.log(d/236)*2.1+.4+.12*t)*min(1, 4*u))-.10*(d-236); P.append((x, 560+d)); w.append(8+.088*d)
    return np.array(P), np.array(w)
def cour_ecran(t, veil=True):
    s_, x, y = art(t); z = s_/S_C; ax, ay = x-z*OX_C, y-z*OY_C; T_ = lambda c: g(f'translate({ax:.2f} {ay:.2f}) scale({z:.5f})', c)
    a = clip('M-60 60H1140V1640H-60Z', R(-80, 0, 1240, 1660, '#170609')+CO.cour(t)+(groupe(CO.elle(t)+CO.chevelure(t), 1-rampe(30.7, 31.15, t)) if t < 31.15 else ''))+A2.toit_auvent()
    s = T_(_c11()+g(f'translate({OX_C} {OY_C}) scale({S_C})', a))
    return s
def voile11(t):
    a = rampe(22.3, 24.3, t); o = 1-rampe(30.7, 31.1, t)
    if a < .02 or o < .01: return ''
    s_, x, y = art(t); z = s_/S_C; P, w = tresse(t); P = P*z+np.array([x-z*OX_C, y-z*OY_C]); n = max(6, int(a*169)); i = max(6, min(n, int((P[:, 1] < 1480).sum())+1)); P, w = P[:i], w[:i]*z; return fum(regulier(P, 150), np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(w)), w), t, gr=7, bouts=(.7, .1 if n < 165 else .7), a=5, op=o)
A2.cour_vue = lambda v, t: cour_ecran(t)
def rue(t):
    v = A2.Vue(t); s = A2.scene_rue(t); ap = rampe(20.42, 21.0, t)
    if ap < 1: s = s[:-len(R(0, 0, 1080, 1360, NN, op=1-ap))]
    zf = A2.ZW-v.z
    if zf > .3:
        lar = lambda z: 1.62 if z < zf else .82
        so = pv(v.hy, lambda X, Z: min(1, .06+abs(X)/(.55+.10*Z)*.58+max(0, 3.2-Z)*.10), cam=v.z, f=A2.FO, h=v.y, z1=min(8.8, zf), w=.34, pas=.32, y0=v(0, 0, min(A2.ZW, v.z+8.8))[1], tons=('#d07a64', '#a8493d', '#7a2a28', '#4a1418', '#240a0f', '#14070b'), joint='#0a0305', larg=2.2)
        z_ = v.z+.62; s += clip(poly([v(-A2.LM, 0, A2.ZW), v(A2.LM, 0, A2.ZW), v(A2.LM, 0, z_), v(-A2.LM, 0, z_)]), so)
        s += clip(poly([v(-.82, 0, A2.ZW+1.5), v(.82, 0, A2.ZW+1.5), v(.82, 0, A2.ZW), v(-.82, 0, A2.ZW)]), pv(v.hy, lambda X, Z: min(1, .10+abs(X)*.7), cam=v.z, f=A2.FO, h=v.y, z1=min(8.8, zf+1.5), w=.34, pas=.32, y0=v(0, 0, A2.ZW+1.5)[1], tons=('#d07a64', '#a8493d', '#7a2a28', '#4a1418', '#240a0f', '#14070b'), joint='#0a0305', larg=2.2)) if zf < 6 else ''
        pal = rampe(23.0, 24.0, t)
        for pts, w, col, t0, gr in A2.ODEURS:
            a = rampe(t0-.25, t0+1.0, t); r = A2.trace(v, pts, 0, a) if a > .10 else None
            if r: P, k = r; s += fum(P, w*k, t, col, n=7, op=(1-pal)*rampe(.10, .38, a), gr=gr, a=9, bouts=(.12, .05))
    return s+voile11(t)+pous(50, (300, 380, 780, 1000), t, '#f0a586')
def cloitre8(t):
    """19 à 21 : on avance. Tout grossit autour du même point de fuite ; la porte s'ouvre sur la ruelle."""
    d = 5.6*(_f(19.25, 21.25, t)**1.9*.72+.28*_f(19.25, 21.25, t)); zw = 5.54; rec = douce(19.55, 20.45, t); k = zw/(zw-d) if d < zw-.05 else 99
    if k > 5.5: return rue(t)
    M = lambda c: g(f'translate(540 560) scale({k:.4f}) translate(-540 -560)', c); so = pv(560, lambda X, Z: mix(fentes_sol(X, Z+d), .90, rampe(0, .5, rec)), cam=d, z1=zw-d, w=.32, pas=.2, y0=560+260*k if 560+260*k < 1400 else 1400, larg=4)
    s = R(-20, -20, 1120, 1440, NN)+M(mur7())+so
    s += clip(poly([(540+(x-540)*k, 560+(y-560)*k) for x, y in contour(bez('M300 826L300 430Q300 190 540 190Q780 190 780 430L780 826', 120).tolist(), 70)]), dep(0, -50*(1-_f(19.3, 21.2, t)), rue(t)))+M(porte7(t, 1, 1, rec)+(R(296, 822, 488, 7, teinte(IVO, '#2a0b10', rampe(0, .4, rec))) if 0 else ''))
    zb = 2.46-d
    if zb > .75: q = 2.46/zb; y = 560+586*q; s += ombre(540, y-16*q, 200*q, 300*q, ev=1.4)+odeurs8(t, 1)*(d < .05)+panier(540, y, q, .92)
    return s+(odeurs8(t, 1) if d < .6 else '')+pous(60, (250, 300, 830, 1200), t, IVO)


# ------------------------------------------------------------ 12 à 14 : la bougie ne quitte pas l'image
A2.LEVER = (31.7, 32.95)
def nuit13(t):
    s_, x, y = art(t); D = mix(0, .86, rampe(30.66, 31.05, t)); D = mix(D, 1, rampe(31.35, 31.8, t)); s = cour_ecran(t)+voile11(t)
    if D > 0:
        ve, k, br = A2.chandelle(t); s += R(-20, -20, 1120, 1440, NN, op=D)+g(f'translate({x:.2f} {y:.2f}) scale({s_:.4f})', (anneaux(BX_, BY_, 210, CA, 5, .12) if 0 else groupe(anneaux(742, 706, 210, CA, 5, .12), br))+_bo(t, k, .30+.70*k, ve, br)+fumee13(t))
    return s+(pous(60, (300, 300, 1000, 1000), t, '#f0a586') if D < .5 else '')
def fumee13(t):
    if not 30.78 < t < 33.4: return ''
    BX, BY = 742, 706; P = spline([(BX, 704), (BX+34, 600), (BX-66, 470), (BX+46, 310), (BX-84, 150), (BX+20, -40), (BX-30, -240)], 130); return fum(pousse(P, rampe(31.5, 33.2, t), rampe(30.78, 32.0, t)), np.linspace(26, 92, 130), t, gr=9)
def boutique14(t):
    d0 = A2.dos; L = rampe(*A2.LEVER, t)*(1-rampe(34.05, 34.6, t)); A2.dos = lambda x, yy, hh, c=NN, lum=None, tt=0, **k: lui(x, 1060, 520, teinte(NN, CREME, L), t) if hh == 760 else d0(x, yy, hh, c, lum, tt, **k)
    try: s = A2.boutique(t)
    finally: A2.dos = d0
    if t < 32.9: s += groupe(anneaux(742, 706, 210, CA, 5, .12), A2.chandelle(t)[2])
    a = rampe(32.4, 33.0, t)*(1-rampe(34.0, 34.35, t))
    if a > .01:
        s += rai(540, 872, 190, 540, 1400, 400, RAI, .10*a)+rai(540, 872, 80, 540, 1400, 190, RAI, .10*a)+pg((400, 896), (680, 896), (760, 1000), (320, 1000), c=PEAU, op=.60*a)+pg((512, 896), (568, 896), (592, 1000), (488, 1000), c='#26090e', op=.80*a)
        s += ''.join(pg((x-15, 900), (x+15, 900), (x+30+(x-540)*.10, 994), (x-12+(x-540)*.10, 994), c=c, op=.55*a) for x, c in ((40, CV), (112, PEAU), (196, '#e8705f'), (320, CV), (742, IVO), (842, CV), (918, PEAU), (1000, '#e8705f')))+groupe(pous(90, (250, 260, 830, 1000), t, IVO), a)
    return s


def film1(t):
    if t < 7.55: return place(t)
    if t < 9.0: return ciel_place(t)+dep(0, 1600*douce(7.55, 8.95, t), place(t, True))+paris5(t)
    if t < 13.0: return ciel_place(t)+paris5(t)
    if t < 19.25: return dessous(t)
    if t < 21.25: return cloitre8(t)
    if t < 30.5: return rue(t) if A2.ZW+1.5-A2.zc(t) > .16 else cour_ecran(t)+voile11(t)+pous(60, (300, 380, 860, 1100), t, '#f0a586')
    if t < 31.85: return nuit13(t)
    return boutique14(t)
__all__ = [n for n in dir() if not n.startswith('__')]+['_f', '_al', '_n']
