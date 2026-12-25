"""Livre 7 · lot 4, plans 28 à 33 (65 à 79,6 s).
27 → 28 le noir de la cage s'éclaire, ses barreaux sont une grille qui s'ouvre · 28 → 29 la lumière glisse jusqu'au café, on y entre · 29 → 31 une seule caméra : la table, puis l'écran
32 → 33 on recule, c'était la cinquième fenêtre ; la même façade est dans l'œil du plan 1"""
import sys
from lot3 import *
from lot3 import _f, _pts
import lot3 as L3
from facade import facade, KE, _c, helico
MOT = L3.MOT+'<defs><linearGradient id="nuit" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a2b30"/><stop offset=".04" stop-color="#0a2b30"/><stop offset="1" stop-color="#0a2b30" stop-opacity="0"/></linearGradient></defs>'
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


# ------------------------------------------------------------ 28 : la rue, le café au bout, tout près
S0, VX28, VY28 = .40, 730, 484                                  # la salle du café dans l'image, et le point de fuite : le café est à droite, l'œil n'est pas caché
T0, T1 = 67.35, 70.05                                          # la caméra descend sur le rond de lumière, qui devient la table
W28 = (540, 1012.2, 1.572)                                      # lui : même place, même taille que la silhouette du 27 ; il n'en bouge plus
def vue28(t): return S0, VX28, VY28
def rue28(t):
    S_, sx, sy = vue28(t); zf = S0*3.71/S_; sh = 3.71-zf; V = lambda x, y, z: (sx+900*x/max(.06, z-sh), sy-900*(y-1.55)/max(.06, z-sh)); q = lambda P, c, **k: p(poly([V(*a) for a in P]), c, **k); r = random.Random(8)
    s = fond(TF)+''.join(p(f'M-900 {y}C100 {y-70} 500 {y+20} 900 {y-40}C1200 {y-70} 1500 {y} 2000 {y-40}V900H-900Z', f'url(#c{k+1})') for k, y in enumerate((60, 190, 320)))
    s += p(cadre(-20, sy, 1120, 1500), '#1a6c71')
    for sg, m1, m2, vi in ((-1, TU, '#2a9a9c', TN), (1, '#134b51', '#0f4046', '#0a2b30')):
        for n, (z0, z1, h) in enumerate(((3.9, 2.9, 5.2), (2.9, 2.1, 6.0), (2.1, 1.35, 5.4), (1.35, .5, 6.4))):
            if z0-sh < .12: continue
            X = sg*1.72; z1 = max(z1, sh+.08); s += q([(X, 0, z0), (X, h, z0), (X, h, z1), (X, 0, z1)], (m1, m2)[n % 2])+q([(X, 0, z0), (X, .32, z0), (X, .32, z1), (X, 0, z1)], vi)
            for i in range(2):
                for y in np.arange(.85, h-.6, 1.05):
                    d = (z0-z1)/2; a, b = z0-d*(i+.25), z0-d*(i+.75); lit = r.random() < .3; s += q([(X, y, a), (X, y+.66, a), (X, y+.66, b), (X, y, b)], (PA if sg < 0 else TU) if lit else vi)+q([(X, y-.06, a), (X, y, a), (X, y, b), (X, y-.06, b)], TC if sg < 0 else TF)
            if sg > 0: s += q([(X, 0, z0), (X, h, z0), (X, h, z1), (X, 0, z1)], 'url(#ht)')
        s += q([(sg*1.72, .01, 3.9), (sg*1.28, .01, 3.9), (sg*1.28, .01, sh+.08), (sg*1.72, .01, sh+.08)], '#2a9a9c' if sg < 0 else '#12454a')+q([(sg*1.28, .01, 3.9), (sg*1.23, .01, 3.9), (sg*1.23, .01, sh+.08), (sg*1.28, .01, sh+.08)], TC if sg < 0 else TF)
    for i in range(12):
        z = 3.5-i*.42
        if z-.2-sh > .1: s += q([(-.028, 0, z), (.028, 0, z), (.028, 0, z-.2), (-.028, 0, z-.2)], TC)
    # le café : l'immeuble, la devanture grande ouverte, la salle, l'enseigne
    f = p(cadre(-260, -3000, 1600, 4500), '#0c2a2f')+''.join(p(cadre(x, y, 210, 330), '#071518')+p(cadre(x-20, y+336, 250, 22), TF) for x in (-130, 260, 610, 1000) for y in (-1180, -1760))
    f += p(cadre(-200, -90, 1480, 1590), NO)+p(cadre(-130, -44, 1340, 1544), '#2a3140')+clip(cadre(-112, -30, 1304, 1530), fin(cafe(t, lui=0, px=S_, chaise=True), S_))+p(cadre(-200, 1488, 1480, 12), '#39404d')
    f += g(f'translate({540-540*4.1:.1f} {-70-577*4.1:.1f}) scale(4.1)', enseigne())
    return s+g(f'translate({sx:.2f} {sy:.2f}) scale({S_:.5f}) translate(-540 -560)', f)
def lui28(t, op=1.):
    """Lui, de dos, debout. Il ne marche pas : il respire, il passe d'un pied sur l'autre. Le projecteur l'éclaire en passant."""
    x, y, K = W28; e = math.exp(-((disque28(t)[0]-x)/230)**2) if t > 65.8 else 0
    return g(f'translate({x} {y}) scale({K} {K*(1+.004*S(1.9*t)):.4f}) rotate({.35*S(.9*t):.3f})', winston()+(g('', lisere(TC, 1)+lisere(TC), round(e, 3)) if e > .02 else ''), op)
def disque28(t):
    """Le rond du projecteur : il arrive de la gauche, passe sur lui sans s'arrêter, va se poser devant le café. x, y, rayon."""
    e = _f(65.75, 67.35, t); e = 1-(1-e)**1.6; return mix(-330, 860, e), 1000+160*e**4, 215
def sol28(v, j=1., c='#0a2b30'):
    """Son ombre au sol, de la cage (v = 0) à la rue (v = 1)."""
    x, y, K = W28; A = [(-70, 0), (70, 0), (120, 46), (-120, 46)]; B = [(-34, -3), (34, -3), (-6, 112), (-104, 112)]; return p(poly([(x+K*mix(a[0], b[0], v), y+K*mix(a[1], b[1], v)) for a, b in zip(A, B)]), c, op=round(mix(.6, 1, v)*j, 3))
def plan28(t, lui=True):
    bx, by, rx = disque28(t); v = 1-rampe(67.95, 68.65, t); s = rue28(t)
    if lui: s += sol28(1)
    if t > 65.75: s += (p(f'M880 -60L{bx-rx:.1f} {by:.1f}A{rx} {rx*.31:.1f} 0 0 0 {bx+rx:.1f} {by:.1f}L900 -60Z', PA, op=round(.20*v, 3)) if v > 0 else '')+(el(round(bx, 1), round(by, 1), rx, rx*.31, '#a9cfcc') if t < T0 else '')
    return s+(lui28(t) if lui else '')
def descente(t):
    """28 → 29 : une seule caméra, vers le rond de lumière. Il garde sa forme et devient la table du café ; lui sort par la gauche, la caméra ne le suit pas."""
    bx, by, rx = disque28(t); k = trap(T0, T1, t, .3); z0 = rx/TR; z = zoom(z0, 4.5, k); q = (z-z0)/(4.5-z0); X, Y = mix(bx, 540, q), mix(by, 680-4.5*8, q); r_ = z/z0; tl = rampe(68.80, T1, t); m = rampe(68.0, 69.05, t); f = rampe(68.75, 69.55, t)
    s = g(f'translate({X:.2f} {Y:.2f}) scale({r_:.4f}) translate({-bx:.2f} {-by:.2f})', plan28(t))
    if f > 0: s += g('', cam(TX, TY+8, 4.5, cafe(t, 1, px=4.5, lui=0, tables=False)), round(f, 3))
    T_ = lambda q_, o=1: g(f'translate({X:.2f} {Y:.2f}) scale({z:.4f}) translate({-TX} {-TY})', q_, o); b = TR*mix(.31, .74, tl)
    s += T_(el(TX, TY, TR, round(b, 2), '#a9cfcc')); return s+(T_(table(t, tl, False), round(m, 3)) if m > 0 else '')


def profil(svg):
    """Une silhouette, ligne par ligne : bord gauche, bord droit, et l'écart entre les jambes. Deux profils se mélangent sans jamais se croiser."""
    import io, resvg_py; from PIL import Image
    a = np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-200 -460 400 480">{svg}</svg>', width=1600, height=1920))))[..., 3] > 128
    L = np.where(a.any(1))[0]; h, b = L[0], L[-1]; R = []
    for u in np.linspace(0, 1, 220):
        n = int(round(mix(h, b, u))); x = np.where(a[n])[0]; g0, d0 = x[0], x[-1]; c = int(round((800))); e0 = e1 = 0.
        if u > .5 and not a[n, c]: i = c; j = c; i -= int(np.argmax(a[n, c::-1])); j += int(np.argmax(a[n, c:])); e0, e1 = (i-800)/4, (j-800)/4
        R.append((n/4-460, g0/4-200, d0/4-200, e0, e1))
    return np.array(R)
PJ, PW = profil(julia(ceinture=False, t=0)), profil(winston())
def fondu_profil(k):
    P = PJ*(1-k)+PW*k; H_ = [(a[1], a[0]) for a in P]; D = [(a[2], a[0]) for a in P[::-1]]; J = [(a[3], a[4], a[0]) for a in P if a[4]-a[3] > .6]
    if not J: return H_+D
    return H_+[(x, y) for x, _, y in J[::-1]]+[(x, y) for _, x, y in J]+D
def releve(t):
    """27 → 28 : la cage se soulève, la table s'en va. La silhouette reste debout, à la même place, à la même taille : c'était Julia, c'est lui. Autour, la rue sort de la brume."""
    m = _f(64.50, 65.30, t); m = m*m*(3-2*m)*.6+m*m*.4; x, y, K = W28; o = rampe(64.95, 65.75, t); k = rampe(64.70, 65.35, t); c = 1-rampe(64.52, 64.80, t); h = rampe(65.35, 65.70, t); pose = lambda q_, op=1.: g(f'translate({x} {y}) scale({K}) rotate({.35*S(.9*t)*k:.3f})', q_, op)
    q = sol28(rampe(64.6, 65.4, t), c=teinte('#05080b', '#0a2b30', o))+(pose(p(poly(fondu_profil(k)), NO)) if h < 1 else '')
    if c > 0: b = 5*S(2.2*t); q += pose(CEINT+tr(f'M-14 -362C-20 -330 -14 -300 {-14+b:.0f} -262M8 -364C14 -330 10 -300 {8+b:.0f} -258', '#2a3140', 4), round(c, 3))
    if h > 0: q += lui28(t, round(h, 3))
    s = L3.scene25(t, False, 1500*m, 760*m, False, q if o <= 0 else '') if o < 1 else ''
    if o > 0: r = plan28(t, False); s = (s+g('', r, round(o, 3)) if o < 1 else r)+q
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
def table(t, tl, pied=True):
    """La table ronde ; tl : de 0 (vue de la salle) à 1 (la caméra se penche)."""
    b = TR*mix(.31, .74, tl); P = lambda x, y: (TX+TR*x, TY+b*y)
    s = (p(f'M{TX-16} {TY}V{TY+230}H{TX+16}V{TY}Z', '#05080b')+el(TX, TY+232, 84, 22, '#05080b') if pied else '')+el(TX, TY+12, TR, b, '#05080b')+el(TX, TY, TR, b, TN)+el(TX, TY, TR*.985, b*.985, '#8fb5b3')+el(TX, TY, TR*.94, b*.94, '#a3c4c1')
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
    x, y = RG.suit(t, [(65, -70, 44), (66.2, -86, 62, .3), (67.0, 10, 74, .6), (69.5, 20, 84, 1.0), (73.2, 0, 0, .9), (74.5, -40, 70, .6), (75.4, -44, 74), (77.35, 0, 10, .5)]); cl = max(0, S(math.pi*_f(68.95, 69.2, t)))+max(0, S(math.pi*_f(74.95, 75.2, t)))+max(0, S(math.pi*_f(78.0, 78.25, t)))
    return oeil(.93-.0011*max(0, y)-.8*cl, 150+RG.pupille(t)+34*rampe(75.9, 76.9, t), fond(NO), t, 1, x, y)
def cafe(t, tl=0., conv=0., lui=1., px=1., ty=None, chaise=True, tables=True):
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
    s += table(t, tl) if tables else ''
    # lui, de dos, assis : le dossier de la chaise cache le bas du corps
    b = 1+.005*S(1.9*t); X, Y, K = 420, 1246, 1.12; s += '' if not chaise else p(f'M{X-60} 1330L{X-150} 1500H{X+150}L{X+70} 1330Z', '#071518')
    fig = lambda c, h: clip('M-200 -460H200V-128H-200Z', winston(c=c, cheveux=h)); s += '' if lui <= 0 else g(f'translate({X} {Y}) scale({K} {K*b:.4f})', fig(NO, PA)+lisere(TC, 1)+lisere(TC), lui)
    ch = '' if not chaise else tr(f'M{X-82} 1040V1370M{X+82} 1040V1370', '#071518', 15)+p(f'M{X-90} 1036H{X+90}V1060H{X-90}ZM{X-82} 1092H{X+82}V1112H{X-82}Z', '#071518')+p(f'M{X-98} 1150H{X+98}L{X+106} 1180H{X-106}Z', '#071518')
    if conv > 0: s += g(f'translate({X} {Y}) scale({K} {K*b:.4f})', clip(f'M-200 -460H200V{mix(-420, -100, conv):.1f}H-200Z', fig(TU, PA)+p('M-30 -300C-10 -290 10 -290 30 -300L20 -150H-20Z', TC, op=.5)))
    return s+ch


# ------------------------------------------------------------ le montage
def cam(cx, cy, z, s, sy=680): return g(f'translate(540 {sy:.1f}) scale({z:.4f}) translate({-cx:.2f} {-cy:.2f})', s)
def dessin(t):
    if t < 64.50: return L3.dessin(t)
    if t < 65.80: return releve(t)
    if t < T0: return plan28(t)
    if t < T1: return descente(t)
    if t < 77.02:
        u1, u2 = douce(73.15, 74.15, t), douce(74.05, 75.15, t); tl = 1-u1; z, cx, cy = 4.5*(1+.04*_f(70.95, 73.2, t)), TX, TY+8      # sur la table ; puis on remonte vers l'écran, et on le découvre assis
        if u1 > 0: z = zoom(zoom(4.5*(1+.04*_f(70.95, 73.2, 73.15)), 2.0, u1), 1.0, u2)*(1+.05*_f(75.2, 77, t)); cx = mix(mix(TX, 540, u1), 540, u2); cy = mix(mix(TY+8, 353, u1), 680, u2)
        return cam(cx, cy, z, cafe(t, tl, rampe(76.0, 76.9, t), px=z))
    k = trap(77.02, 79.45, t, .2); Z = zoom(1.05/KE, 1.32, k); e = (Z-1.32)/(1.05/KE-1.32); q = 1-(1-e)*1.32/Z      # 33 : un seul recul, c'était la cinquième fenêtre
    return cam(mix(590, _c[0], q), mix(690, _c[1], q), Z, virer(facade(TU, 1+.5*(1-rampe(77.3, 78.4, t)), .34+.05*_f(77, 79.6, t), t, fin(cafe(77.02, 0, 1, px=Z*KE, ty=t), Z*KE)), 1))


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(dessin, OUT, 65.05, 79.6, motifs=MOT, instants=A or None)
