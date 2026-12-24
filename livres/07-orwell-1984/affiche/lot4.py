"""Livre 7 · lot 4, plans 28 à 33 (65 à 79,6 s).
27 → 28 le noir de la cage s'éclaire, ses barreaux sont une grille qui s'ouvre · 28 → 29 la lumière glisse jusqu'au café, on y entre · 29 → 31 une seule caméra : la table, puis l'écran
32 → 33 on recule, c'était la cinquième fenêtre ; la même façade est dans l'œil du plan 1"""
import sys
from lot3 import *
from lot3 import _f, _pts
import lot3 as L3
from facade import facade, KE, _c, helico
MOT = L3.MOT+'<defs><linearGradient id="nuit" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a2b30"/><stop offset=".04" stop-color="#0a2b30"/><stop offset="1" stop-color="#0a2b30" stop-opacity="0"/></linearGradient></defs>'
KC, CXF, CYF = .112, 540, 664                                   # la salle du café, posée dans sa vitrine


LIME = str(Path(__file__).with_name('limelight.woff'))           # Limelight, l'enseigne des années 30 (licence libre, à côté)
def enseigne():
    """L'enseigne peinte : une planche, un double filet, deux lignes ; les lettres ont une épaisseur."""
    s = p(cadre(362, 456, 356, 112), '#07090d')+p(cadre(362, 456, 356, 5), TC)+p(cadre(366, 463, 348, 98), '#10262b')+tr(cadre(372, 469, 336, 86), '#4fa9a8', 1.6)+tr(cadre(376, 473, 328, 78), '#2a7f82', .8)
    for txt, c, y, esp in (('CAFÉ DU', 17, 494, 5), ('CHÂTAIGNIER', 45, 541, 1.4)):
        L = [lettres(k, c, LIME) for k in txt]; w = sum(q[1]+esp for q in L)-esp; x = 540-w/2; q = ''
        if c < 20: s += ''.join(p(f'M{540+sg*(w/2+12):.1f} 488l{sg*78} -1.6v3.2Z', TC)+p(f'M{540+sg*(w/2+100):.1f} 483l5 5l-5 5l-5 -5Z', TC) for sg in (-1, 1))
        for d, l in L: q += g(f'translate({x:.2f} {y})', p(d, PA) if d else ''); x += l+esp
        s += g(f'translate({c*.045:.2f} {c*.055:.2f})', q.replace(PA, TF))+q
    return s+p(cadre(362, 568, 356, 9), '#05080b')+p(cadre(362, 566, 356, 3), TF)


# ------------------------------------------------------------ 28 : la rue
def rue28(t, dedans=''):
    VX, VY = 540, 640; f = 900; q = lambda P, c, **k: p(poly([(VX+f*x/z, VY-f*(y-1.55)/z) for x, y, z in P]), c, **k); r = random.Random(8)
    s = p(cadre(-900, -900, 2900, 3100), TF)
    for k, y in enumerate((80, 230, 380, 500)): s += p(f'M-900 {y}C100 {y-70} 500 {y+20} 900 {y-40}C1200 {y-70} 1500 {y} 2000 {y-40}V900H-900Z', f'url(#c{k+1})')
    for x, y, l in ((180, 120, 220), (640, 60, 260)): x += 12*(t-66); s += p(f'M{x:.0f} {y}C{x+l*.2:.0f} {y-34} {x+l*.45:.0f} {y-30} {x+l*.55:.0f} {y-12}C{x+l*.75:.0f} {y-26} {x+l:.0f} {y-8} {x+l*1.15:.0f} {y+6}C{x+l*.8:.0f} {y+14} {x+l*.3:.0f} {y+12} {x:.0f} {y}Z', TN)
    for k in range(6): w, y = 40+k*34, 230+k*62; s += p(f'M{540-w} {y}H{540+w}L{540+w+14} {y+64}H{540-w-14}Z', TN)+p(f'M{540-w} {y}H{540+w}V{y+6}H{540-w}Z', TC)
    s += q([(-60, 0, 14), (60, 0, 14), (60, 0, .5), (-60, 0, .5)], '#1a6c71')
    # les deux rangées d'immeubles
    for sg, (m1, m2, vi) in ((-1, (TU, '#2a9a9c', TN)), (1, ('#134b51', '#0f4046', '#0a2b30'))):
        for z0, z1, h in ((13, 9.6, 6.4), (9.6, 6.6, 7.4), (6.6, 4.2, 6.8), (4.2, 2.4, 8.2), (2.4, .9, 7.6)):
            X = sg*2.75; s += q([(X, 0, z0), (X, h, z0), (X, h, z1), (X, 0, z1)], m1 if int(z0*10) % 4 else m2)+q([(X, h, z0), (X, h+.22, z0), (X*.95, h+.22, z1), (X*.95, h, z1)], TC if sg < 0 else TF)+q([(X, 0, z0), (X, .5, z0), (X, .5, z1), (X, 0, z1)], vi)
            n = 3 if z0 > 5 else 2; d = (z0-z1)/n
            for i in range(n):
                for y in np.arange(1.2, h-1, 1.5):
                    a, b = z0-d*(i+.25), z0-d*(i+.75); lit = r.random() < .30; s += q([(X, y, a), (X, y+.95, a), (X, y+.95, b), (X, y, b)], (PA if sg < 0 else TU) if lit else vi)+q([(X, y-.09, a+.05), (X, y, a+.05), (X, y, b-.05), (X, y-.09, b-.05)], TC if sg < 0 else TF)
            if sg > 0: s += q([(X, 0, z0), (X, h, z0), (X, h, z1), (X, 0, z1)], 'url(#ht)')
        s += q([(sg*2.75, .02, 13), (sg*1.75, .02, 13), (sg*1.75, .02, .6), (sg*2.75, .02, .6)], '#2a9a9c' if sg < 0 else '#12454a')+q([(sg*1.75, .02, 13), (sg*1.66, .02, 13), (sg*1.66, .02, .6), (sg*1.75, .02, .6)], TC if sg < 0 else TF)
    for z in (10, 7.6, 5.8, 4.4, 3.3, 2.4): s += q([(-.06, 0, z), (.06, 0, z), (.06, 0, z*.88), (-.06, 0, z*.88)], TC)
    # le café, au bout
    s += p(cadre(370, 500, 340, 262), NO)+enseigne()
    s += p(cadre(CXF-150, CYF-92, 300, 190), '#39404d')+p(cadre(CXF-144, CYF-86, 288, 178), TU)+(clip(cadre(CXF-144, CYF-86, 288, 178), dedans) if dedans else '')
    return s
def releve(t):
    """27 → 28 : la cage se soulève, la table s'en va. La silhouette, elle, ne bouge pas : c'était Julia, c'est lui. Autour, la rue sort de la brume."""
    cm, _, _ = L3.cam25(t); X, Y, K0 = L3.pied27(cm); m = _f(64.50, 65.30, t); m = m*m*(3-2*m)*.6+m*m*.4; e = _f(64.70, 66.10, t); e = e*e*e*(e*(6*e-15)+10); w = _f(65.6, 68.4, t); Zp = 1+.05*_f(65.0, T0, t); w = _f(65.6, T0, t); X1, Y1, K1 = 540, 680+Zp*(mix(1230, 1150, w)-680), Zp*mix(.98, .86, w)
    x, y, K = mix(X, X1, e), mix(Y, Y1, e), zoom(K0, K1, e); o = rampe(64.95, 65.75, t); s = ''
    k = rampe(64.72, 65.42, t); c = 1-rampe(64.55, 64.85, t); h = rampe(65.42, 65.72, t); f = L3.mix_formes(L3.forme_svg(julia(ceinture=False, t=t)), L3.forme_svg(marche(t, v=1.7)), k) if h < 1 else None
    j = rampe(64.5, 65.3, t); v = Zp*K/K1; A = [(-70*K, 0), (70*K, 0), (120*K, 46*K), (-120*K, 46*K)]; B = [(-30*v, 0), (40*v, 0), (110*v, 120*v), (-10*v, 120*v)]      # son ombre au sol, de la cage à la rue
    q = p(poly([(x+mix(a[0], b[0], j), y+mix(a[1], b[1], j)) for a, b in zip(A, B)]), teinte('#05080b', '#0a2b30', o), op=round(mix(.6, 1, j), 3))
    if f is not None: q += p(poly([(x+K*a, y+K*b) for a, b in f]), NO)
    if c > 0: b = 5*S(2.2*t); q += g(f'translate({x:.2f} {y:.2f}) scale({K:.4f})', CEINT+tr(f'M-14 -362C-20 -330 -14 -300 {-14+b:.0f} -262M8 -364C14 -330 10 -300 {8+b:.0f} -258', '#2a3140', 4), round(c, 3))
    if h > 0: q += g(f'translate({x:.2f} {y:.2f}) scale({K:.4f})', marche(t, v=1.7), round(h, 3))
    if o < 1: s += L3.scene25(t, False, 1500*m, 760*m, False, q if o <= 0 else '')
    if o > 0: r = g(f'translate({x:.2f} {y:.2f}) scale({K/K1:.4f}) translate({-X1} {-Y1:.2f})', plan28(t, False)); s = (s+g('', r, round(o, 3)) if o < 1 else r)+q
    return s
T0, T1 = 66.55, 68.45                                          # la caméra avance avec lui, de la rue à la salle
def zoom28(t):
    k = trap(T0, T1, t, .3); Z = zoom(1+.05*_f(65.0, T0, t), 1/KC, k); f = 1-(1-(Z-1.05)/(1/KC-1.05))*1.05/Z if k > 0 else 0; return Z, f
def lui28(t):
    """28 → 29 : c'est lui, le raccord. Il marche, il garde sa place et sa taille dans l'image ; la rue passe derrière nous, le café vient à lui.
    Il contourne la chaise, passe entre elle et la table, et s'assoit. → x, pied, taille dans le repère de la salle ; il est derrière la chaise ; assis."""
    Z, f = zoom28(t) if t < T1 else (1/KC, 1); S_c, wy = Z*KC, 680+Z*(CYF-mix(680, CYF, f)); w = _f(65.6, T0, t); zz = 1.05
    y0, K0 = 680+zz*(mix(1230, 1150, w)-680), zz*mix(.98, .86, w); Ks = mix(K0, 1.36, rampe(T0, 68.10, t)); K = Ks/S_c; y = mix((y0-wy)/S_c+680, 515+596*K, rampe(T0, 67.25, t))
    e = rampe(68.05, 68.62, t); K = mix(K, 1.27, e); y = mix(y, 515+596*1.27, e) if t >= T0+.7 else y
    x = 540+82*rampe(67.55, 68.12, t)-202*rampe(68.42, 68.90, t); a = rampe(68.84, 69.24, t); return mix(x, 420, a), mix(y, 1246, a), mix(K, 1.12, a), t > 68.40, a, S_c, wy
def corps28(t, ombre=True):
    """Lui, debout puis assis, dans le repère de la salle."""
    x, y, K, _, a, S_c, wy = lui28(t); b = 1+.005*S(1.9*t); n = rampe(67.2, 68.0, t)
    q = marche(min(t, 68.62)+.13*rampe(68.62, 68.88, t), v=1.7)     # le dernier pas ralentit
    q = clip(f'M-200 -460H200V{mix(6, -128, a):.1f}H-200Z', q)+(g('', lisere(TC, 1)+lisere(TC), round(n, 3)) if n > 0 else '')
    s = p(poly([(x-30*K, y), (x+36*K, y), (x+mix(108, 70, n)*K, y+120*K), (x+mix(-10, -70, n)*K, y+120*K)]), teinte('#0a2b30', '#071518', n), op=round(1-a, 3)) if ombre and a < 1 else ''
    return s+g(f'translate({x:.2f} {y:.2f}) scale({K:.4f} {K*mix(1, b, a):.4f})', q)
def plan28(t, lui=True):
    Z, f = zoom28(t); dans = t > 68.40
    s = rue28(t, g(f'translate({CXF-540*KC:.2f} {CYF-680*KC:.2f}) scale({KC})', fin(cafe(t, lui=0, px=Z*KC, debout=dans and lui), Z*KC)))
    # le projecteur balaie, passe sur lui sans s'arrêter et sort de la rue : plus besoin de le surveiller
    e = _f(65.75, 67.45, t); bx, by, rx = mix(-300, 1560, e), mix(1200, 1090, e), mix(230, 200, e)
    hx, hy = mix(760, 830, _f(65, 68, t)), 120+10*S(1.6*t); s += (p(f'M{hx-16:.0f} {hy+22:.0f}L{bx-rx:.0f} {by:.0f}A{rx:.0f} {rx*.32:.0f} 0 0 0 {bx+rx:.0f} {by:.0f}L{hx-6:.0f} {hy+22:.0f}Z', PA, op=.24)+el(bx, by, rx, rx*.32, PA, op=.5) if 0 < e < 1 else '')+helico(hx, hy, -5+2*S(1.4*t), .55, t)
    s = g(f'translate(540 680) scale({Z:.4f}) translate({-mix(540, CXF, f):.2f} {-mix(680, CYF, f):.2f})', s)
    if lui and not dans: S_c, wy = Z*KC, 680+Z*(CYF-mix(680, CYF, f)); s += g(f'translate(540 {wy:.2f}) scale({S_c:.5f}) translate(-540 -680)', corps28(t))
    return s


# ------------------------------------------------------------ 29 à 32 : le café
TX, TY, TR = 660, 985, 196; K29 = .66
def _courbe(P, n=9):
    """Courbe ouverte par tous les points ; un point marqué 1 garde son angle."""
    R = [P[0][:2]]; m = [np.array(a[:2], float) for a in P]
    for i in range(len(m)-1):
        a, b = m[i], m[i+1]; ta = (b-a) if i == 0 or len(P[i]) > 2 else (b-m[i-1])/2; tb = (b-a) if i == len(m)-2 or len(P[i+1]) > 2 else (m[i+2]-a)/2
        for k in range(1, n+1): u = k/n; R.append(tuple((2*u**3-3*u*u+1)*a+(u**3-2*u*u+u)*ta+(3*u*u-2*u**3)*b+(u**3-u*u)*tb))
    return R
def _geste():
    """2 + 2 = 5, du doigt : chaque trait est une suite de points de la table (de -1 à 1), avec son début et sa fin."""
    N = {'2': [[(.02, .27), (.10, .07), (.30, 0), (.47, .12), (.45, .33), (.24, .62), (0, .97, 1), (.26, .92), (.55, .95)]], '+': [[(0, .55), (.44, .52)], [(.23, .28), (.21, .80)]], '=': [[(0, .43), (.44, .40)], [(.01, .68), (.46, .65)]],
         '5': [[(.50, .02), (.30, .03), (.10, .04, 1), (.05, .42, 1), (.27, .35), (.48, .50), (.47, .80), (.24, 1.0), (0, .90)]]}
    R = []; h = .46
    for c, x, T in (('2', -.52, (71.22, 71.50)), ('+', -.285, (71.55, 71.66, 71.72, 71.82)), ('2', -.085, (71.90, 72.16)), ('=', .15, (72.24, 72.33, 72.39, 72.48)), ('5', .37, (72.58, 72.96))):
        for i, tr_ in enumerate(N[c]): R.append(([(x+q[0]*h*.62, -.20+q[1]*h) for q in (_courbe(tr_) if len(tr_) > 2 else [tuple(np.array(tr_[0])+(np.array(tr_[1])-np.array(tr_[0]))*u) for u in np.linspace(0, 1, 8)])], T[2*i], T[2*i+1]))
    return R
GESTE = _geste()
def table(t, tl):
    """La table ronde ; tl : de 0 (vue de la salle) à 1 (la caméra se penche)."""
    b = TR*mix(.31, .74, tl); P = lambda x, y: (TX+TR*x, TY+b*y)
    s = p(f'M{TX-16} {TY}V{TY+230}H{TX+16}V{TY}Z', '#05080b')+el(TX, TY+232, 84, 22, '#05080b')+el(TX, TY+12, TR, b, '#05080b')+el(TX, TY, TR, b, TN)+el(TX, TY, TR*.985, b*.985, '#8fb5b3')+el(TX, TY, TR*.94, b*.94, '#a3c4c1')
    r = random.Random(5)
    if tl > .001:
        f0 = len(s)
        for i in range(260):                                    # la poussière
            a, q = r.uniform(0, 6.28), .93*math.sqrt(r.random()); x, y = P(q*C(a), q*S(a)); s += el(round(x, 1), round(y, 1), round(r.uniform(.6, 2.0), 1), round(r.uniform(.5, 1.5)*mix(.5, .9, tl), 1), r.choice(['#7ba19e', '#c4dbd8', '#86aaa7']))
        for a in (.4, 2.2, 4.1): x, y = P(.5*C(a), .6*S(a)); s += tr(f'M{x:.0f} {y:.0f}q30 {-9*tl:.0f} 62 2', '#8fb5b3', 5)
        s = s[:f0]+g('', s[f0:], round(rampe(0, .5, tl), 3)) if tl < .5 else s
    for L_, a, z in GESTE:                                      # le doigt creuse la poussière : le marbre sombre dessous, un bourrelet clair au bord
        k = _f(a, z, t); k = k*k*(3-2*k)
        if k > 0:
            Q_ = [P(*q[:2]) for q in L_[:max(2, round(k*(len(L_)-1))+1)]]; s += fil([(x+1.6, y+1.8) for x, y in Q_], '#dcebe8', 11.5)+fil([(x-1, y-1.2) for x, y in Q_], '#7ba19e', 10.5)+fil(Q_, '#2b6266', 8.4)+fil([(x-.6, y-.9) for x, y in Q_], '#1b4b50', 4.6)
    # l'ombre de sa manche suit le geste ; pas de main
    T_ = [(70.6, (-.5, .1))]+[(mix(a, z, i/6), L_[round(i/6*(len(L_)-1))][:2]) for L_, a, z in GESTE for i in range(7)]+[(73.5, (.9, 1.6))]
    if 69.8 < t < 73.5:
        T1 = [q[0] for q in T_]; W_ = [t+.09*i/6 for i in range(-6, 7)]; m = [float(np.mean([np.interp(w, T1, [q[1][n] for q in T_]) for w in W_])) for n in (0, 1)]      # le geste est lié, sans à-coups
        o = rampe(69.8, 70.8, t); x, y = P(*m); q = poly(lissage([(x-3, y+2), (x+9, y+3), (x+34, y+30), (x+110, y+150), (x+190, y+260), (x+90, y+280), (x+16, y+120)], 8)); s += clip(f'M{TX-TR} {TY}a{TR} {b:.1f} 0 1 0 {2*TR} 0a{TR} {b:.1f} 0 1 0 {-2*TR} 0Z', g(f'translate({160*(1-o):.0f} {200*(1-o):.0f})', p(q, '#1a5358', op=.62)))
    # le verre et son point rouge ; deux pièces d'échecs
    x, y = P(-.62, -.42); h = mix(62, 40, tl); ro = 1-rampe(75.62, 76.15, t); s += p(f'M{x+6:.0f} {y+4:.0f}l44 {9*tl+6:.0f}l-8 11l-44 -7Z', '#6f9794')+p(f'M{x-20:.1f} {y-h:.1f}L{x-16:.1f} {y:.1f}Q{x:.1f} {y+8:.1f} {x+16:.1f} {y:.1f}L{x+20:.1f} {y-h:.1f}Z', '#d8ebe9')+p(f'M{x-18:.1f} {y-h*.55:.1f}L{x-16:.1f} {y:.1f}Q{x:.1f} {y+8:.1f} {x+16:.1f} {y:.1f}L{x+18:.1f} {y-h*.55:.1f}Z', TU)+el(round(x, 1), round(y-h, 1), 20, mix(5, 11, tl), PA)+el(round(x, 1), round(y-h, 1), 17, mix(3.6, 8.5, tl), TC)
    if ro > 0: b_ = 1+.08*S(4*t); s += p(f'M{x-17:.1f} {y-h*.5:.1f}L{x-15.5:.1f} {y-1:.1f}Q{x:.1f} {y+6:.1f} {x+15.5:.1f} {y-1:.1f}L{x+17:.1f} {y-h*.5:.1f}Z', '#f0876c', op=.55*ro)+el(round(x, 1), round(y-h*.30, 1), round(7.5*ro*b_, 1), round(7.5*ro*b_, 1), VE)+el(round(x-3, 1), round(y-h*.30-3, 1), 2.4*ro, 2.4*ro, '#f7c9ba')
    for u, v, c in ((.52, -.52, NO), (.72, -.30, PA)): x, y = P(u, v); s += el(round(x+9, 1), round(y+2, 1), 16, 5, '#6f9794')+p(f'M{x-11:.1f} {y:.1f}Q{x:.1f} {y+5:.1f} {x+11:.1f} {y:.1f}L{x+5:.1f} {y-26:.1f}H{x-5:.1f}Z', c)+el(round(x, 1), round(y-31, 1), 8, 8, c)
    return s
def tablevide(x, y, k):
    s = ''
    for sg in (-1, 1): s += tr(f'M{x+sg*118*k:.0f} {y-20*k:.0f}V{y+128*k:.0f}M{x+sg*70*k:.0f} {y+20*k:.0f}V{y+140*k:.0f}M{x+sg*118*k:.0f} {y-20*k:.0f}L{x+sg*128*k:.0f} {y-120*k:.0f}', '#071518', 9*k)+p(poly([(x+sg*a*k, y+b*k) for a, b in ((60, 14), (122, 0), (126, 26), (62, 40))]), '#071518')
    return s+p(f'M{x-7*k:.0f} {y:.0f}h{14*k:.0f}v{140*k:.0f}h{-14*k:.0f}Z', '#071518')+el(x, y+142*k, 44*k, 11*k, '#071518')+el(x, y+6*k, 84*k, 25*k, '#071518')+el(x, y, 84*k, 25*k, TF)+el(x, y-1, 76*k, 21*k, '#2a9a9c')
def oeil29(t):
    """Il regarde Winston, suit la caméra qui se penche sur la table ; quand elle remonte, il nous fixe, puis revient à lui. Sur « il l'aime », la pupille s'ouvre."""
    x, y = RG.suit(t, [(67, 0, 30), (67.9, 34, 58, .3), (68.55, -44, 66, .4), (69.5, 20, 84, 1.0), (73.2, 0, 0, .9), (74.5, -40, 70, .6), (75.4, -44, 74), (77.35, 0, 10, .5)]); cl = max(0, S(math.pi*_f(68.95, 69.2, t)))+max(0, S(math.pi*_f(74.95, 75.2, t)))+max(0, S(math.pi*_f(78.0, 78.25, t)))
    return oeil(.93-.0011*max(0, y)-.8*cl, 150+RG.pupille(t)+34*rampe(75.9, 76.9, t), fond(NO), t, 1, x, y)
def cafe(t, tl=0., conv=0., lui=1., px=1., ty=None, debout=False):
    """La salle vide, l'écran immense, lui tout petit. conv : la lumière le gagne."""
    s = p(cadre(-1300, -1300, 3700, 2300), TN)
    for i in range(-13, 25): s += p(cadre(i*96, -1300, 48, 2100), '#12525a')
    s += lueur(150, 90, 780, 560, 420, 'gT')
    tv = t if ty is None else ty; s += tr('M540 60V-1300', '#071518', 12)+RG.poste(540-540*K29, 86, K29, fin(oeil29(tv), K29*px, .2), tv, px)      # le même poste que chez lui
    s += p(cadre(-1300, 800, 3700, 1500), '#0c363b')+p(cadre(-1300, 790, 3700, 16), '#071518')
    for a in range(-12, 13):
        for b in range(7):
            if (a+b) % 2: y0, y1 = 806+b*b*13+b*30, 806+(b+1)**2*13+(b+1)*30; k0, k1 = (y0-560)/246, (y1-560)/246; s += p(poly([(540+a*92*k0, y0), (540+(a+1)*92*k0, y0), (540+(a+1)*92*k1, y1), (540+a*92*k1, y1)]), '#164a50')
    s += p('M300 806H780L1000 1400H80Z', TF, op=.55)
    s += p(cadre(-1300, 640, 1230, 170), '#071518')+p(cadre(-1300, 632, 1236, 14), TF)+p(cadre(1150, 640, 1200, 170), '#071518')+p(cadre(1144, 632, 1200, 14), TF)
    for x in (-90, 1170): s += tr(f'M{x} -1300V300', '#071518', 7)+p(f'M{x-60} 340Q{x} 270 {x+60} 340Z', '#071518')+el(x, 342, 54, 9, PA)
    for x, y, k in ((150, 850, .8), (930, 850, .8), (-90, 960, 1.1), (1090, 1010, 1.15), (-420, 880, .9), (1450, 900, .9)): s += tablevide(x, y, k)
    s += table(t, tl)
    if debout: s += corps28(t)                                  # il est passé derrière la chaise
    # lui, de dos, assis : le dossier de la chaise cache le bas du corps
    b = 1+.005*S(1.9*t); X, Y, K = 420, 1246, 1.12; s += p(f'M{X-60} 1330L{X-150} 1500H{X+150}L{X+70} 1330Z', '#071518')
    fig = lambda c, h: clip('M-200 -460H200V-128H-200Z', winston(c=c, cheveux=h)); s += '' if lui <= 0 else g(f'translate({X} {Y}) scale({K} {K*b:.4f})', fig(NO, PA)+lisere(TC, 1)+lisere(TC), lui)
    ch = tr(f'M{X-82} 1040V1370M{X+82} 1040V1370', '#071518', 15)+p(f'M{X-90} 1036H{X+90}V1060H{X-90}ZM{X-82} 1092H{X+82}V1112H{X-82}Z', '#071518')+p(f'M{X-98} 1150H{X+98}L{X+106} 1180H{X-106}Z', '#071518')
    if conv > 0: s += g(f'translate({X} {Y}) scale({K} {K*b:.4f})', clip(f'M-200 -460H200V{mix(-420, -100, conv):.1f}H-200Z', fig(TU, PA)+p('M-30 -300C-10 -290 10 -290 30 -300L20 -150H-20Z', TC, op=.5)))
    return s+ch


# ------------------------------------------------------------ le montage
def cam(cx, cy, z, s, sy=680): return g(f'translate(540 {sy:.1f}) scale({z:.4f}) translate({-cx:.2f} {-cy:.2f})', s)
def dessin(t):
    if t < 64.50: return L3.dessin(t)
    if t < 66.12: return releve(t)
    if t < 68.45: return plan28(t)
    if t < 77.02:
        a = douce(69.35, 70.95, t); u1, u2 = douce(73.15, 74.15, t), douce(74.05, 75.15, t); tl = a*(1-u1)
        z = zoom(1+.03*_f(68.45, 69.4, t), 4.5, a); f = 1-(1-(z-1.03)/3.47)*1.03/z if a > 0 else 0; cx, cy = mix(540, TX, f), mix(680, TY+8, f)
        if u1 > 0: z = zoom(zoom(4.5*(1+.04*_f(70.95, 73.2, 73.15)), 2.0, u1), 1.0, u2)*(1+.05*_f(75.2, 77, t)); cx = mix(mix(TX, 540, u1), 540, u2); cy = mix(mix(TY+8, 353, u1), 680, u2)
        elif a >= 1: z *= 1+.04*_f(70.95, 73.2, t)
        return cam(cx, cy, z, cafe(t, tl, rampe(76.0, 76.9, t), px=z, lui=0 if t < 69.24 else 1, debout=68.40 < t < 69.24))
    k = trap(77.02, 79.45, t, .2); Z = zoom(1.05/KE, 1.32, k); e = (Z-1.32)/(1.05/KE-1.32); q = 1-(1-e)*1.32/Z      # 33 : un seul recul, c'était la cinquième fenêtre
    return cam(mix(590, _c[0], q), mix(690, _c[1], q), Z, virer(facade(TU, 1+.5*(1-rampe(77.3, 78.4, t)), .34+.05*_f(77, 79.6, t), t, fin(cafe(77.02, 0, 1, px=Z*KE, ty=t), Z*KE)), 1))


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(dessin, OUT, 65.05, 79.6, motifs=MOT, instants=A or None)
