"""Plans 6 à 11, animés. Une même lumière jaune passe d'un plan à l'autre : la porte de la mine, la lampe, la bougie, une pièce, le soleil, la lanterne d'Étienne.
   Les planches sont celles de jaune.py et debut.py, prises par calques (K).
   python3 livres/12-zola-germinal/affiche/bloc2.py <dossier> [début fin]     (8.6 à 21.7 s ; avant 9.8 s, la fin du bloc 1)"""
import re
import bloc1 as B1
from bloc1 import *
import matiere as MT
import jaune as JA, debut as DE
JA.nuit = DE.nuit = lambda *a, **k: ''                                         # l'ombre des bords est dans le papier (matiere.py)
T6, T7, T8, T9, T10, T11, T12 = 9.26, 11.58, 13.66, 15.82, 18.22, 19.98, 21.64
doux = lambda a, b, t: rampe(a, b, t)
def calques(s):
    """(le fond avec ses emplacements, {nom : dessin})"""
    C = {}
    def pr(m): C[m[1]] = m[2]; return f'<!--@{m[1]}-->'
    return re.sub(r'<!--([a-z0-9_]+)-->(.*?)<!--/\1-->', pr, s, flags=re.S), C
@functools.lru_cache(None)
def planche_(n): jaune(); return calques({6: JA.p6b, 7: DE.p7, 8: JA.p8b, 9: lambda: DE.p9((15, 14, 13, 12, 11)), 10: DE.p10, 11: DE.p11}[n]())
def pose(s, L): return re.sub(r'<!--@([a-z0-9_]+)-->', lambda m: L.get(m[1], ''), s)
def autour(q, x, y, k, dx=0., dy=0., a=0., ky=None): return g(f'translate({x+dx:.2f} {y+dy:.2f}) rotate({a:.3f}) scale({k:.5f} {k if ky is None else ky:.5f}) translate({-x} {-y})', q)
def vue(q, x, y, k, X=None, Y=None): return g(f'translate({x if X is None else X:.2f} {y if Y is None else Y:.2f}) scale({k:.5f}) translate({-x} {-y})', q)      # la caméra : le point (x, y) arrive en (X, Y), agrandi k fois

# ------------------------------------------------------------ 6 · la galerie
FX, FY = JA.FX, JA.FY
def p6(t):
    s, C = planche_(6); C = dict(C); z = .13+1.32*(11.54-t)      # la distance du wagonnet : vitesse égale, droit vers nous
    z = max(.09, z); k = 1/z; leve = -290*k*doux(10.98, 11.44, t); bob = 2.2*math.sin(t*17)*min(1, k); a = 5.5*math.sin(2.5*t+.5)
    C['w'] = vue(C['w'], FX, FY, k, FX, FY+bob*min(k, 2)+leve); C['ombre6'] = vue(C['ombre6'], FX, FY, k)
    C['lampe0'] = autour(C['lampe0'], 544, 58, 1, a=a); z1 = .92; C['lampe1'] = autour(C['lampe1'], FX+4, round(FY-z1*500), 1, a=4.5*math.sin(2.2*t+2))
    if k > 1.15: C['w'] = C['lampe0']+C['w']; C['lampe0'] = ''                   # il est maintenant plus près de nous que la lampe : il la cache
    return pose(s, C)

# ------------------------------------------------------------ 7 · la tartine
def p7(t):
    s, C = planche_(7); C = dict(C); o = doux(12.15, 13.05, t); fl = 1+.012*math.sin(t*9)+.008*math.sin(t*23)
    x0 = {0: 540-352-6, 2: -(728-540)+6}                                        # d'abord une seule tranche, contre la lampe ; puis il y en a deux
    C['pain0'] = g(f'translate({mix(54, 0, o):.1f} {-7*math.sin(math.pi*o):.1f}) rotate({mix(3, 0, o):.2f} 352 1090)', C['pain0']); C['pain2'] = g(f'translate({mix(-292, 0, o):.1f} {-26*math.sin(math.pi*o):.1f}) rotate({mix(-3, 0, o):.2f} 728 1090)', C['pain2'])
    pen = doux(12.0, 12.8, t)*(1-.55*doux(12.9, 13.5, t)); C['om1'] = autour(C['om1'], 262, 1000, fl, 10*pen, 0, 1.6*pen); C['om2'] = autour(C['om2'], 812, 1000, 2-fl, -14*pen, 5*pen, -2.4*pen)
    return pose(s, C)
L7 = (540, 760+.70*(900-760), 2.3*.70)                                         # où est la lampe du 7

# ------------------------------------------------------------ 8 · la table
def p8(t):
    s, C = planche_(8); C = dict(C); C['ombres8'] = autour(C['ombres8'], 540, 610, 1+.012*math.sin(t*8.5)+.008*math.sin(t*21), a=.7*math.sin(t*6.1)+.35*math.sin(t*13.7))
    for i in range(9): C[f'f{i}'] = g(f'translate({1.6*math.sin(t*1.7+i*2.1):.2f} {1.6*math.cos(t*1.4+i*1.3):.2f})', C[f'f{i}'])
    C['bol8'] = el(462, 704, 25.5, 24.5, NUIT, op=doux(15.05, 15.45, t)) if t > 15 else ''; return pose(s, C)
BOL = (490.1, 690.2)

# ------------------------------------------------------------ 9 · la paie
N0, N1, PX = (15, 14, 13, 12, 11), (15, 10, 6, 3, 1), ((392, 962), (530, 974), (664, 966), (794, 976), (914, 968))
def p9(t):
    s, C = planche_(9); C = dict(C); C['patron'] = autour(C['patron'], 690, 1000, mix(1, 1.10, doux(16.4, 18.2, t)))
    for j in range(5):
        n = N0[j]; reste = float(n)
        for i in range(n):
            if i < N1[j]: continue
            t0 = 16.62+.10*j+(n-1-i)*.112; u = t-t0                              # la plus haute part la première, glisse vers nous, tombe derrière le bord, dans les sacs
            if u > 0:
                x, y = PX[j]; b = y-i*17; gl = min(u/.16, 1); dy = 60*gl**2*.5+max(0, u-.10)**2*3300; sg = 1 if i % 2 else -1; reste -= min(1, u/.2)
                C[f'c{j}_{i}'] = '' if b+dy > 1300 else autour(C[f'c{j}_{i}'], x, b, 1, sg*46*min(1, u/.45), dy, sg*220*max(0, u-.10), 1)
        x, y = PX[j]; h = reste*17; w = 47; C[f'cs{j}'] = p(poly([(x-w*.6, y+10), (x+w*.9, y-8), (x+w+h*.95+30, y-14+h*.05), (x+w+h*.95+16, y+24+h*.05)]), J[8], op=.72)
    if t > 17.86: C['c4_0'] = ''                                                 # la dernière pièce s'envole
    return pose(s, C)
def piece(t):
    """La dernière pièce de la dernière pile monte en tournant ; de face, elle devient le soleil du 10."""
    u = lin(t, 17.86, 18.42); v = doux(0, 1, u); x = mix(914, 540, v); y = mix(958, 500, v)-150*math.sin(math.pi*u); R = 47*(262/47)**(u**1.25); f = abs(math.cos(math.pi*(1.5+.08)*(1-u)+0)) if u < 1 else 1; f = max(.24 if u < .1 else .10, f); tr_ = 1-u
    s = el(round(x, 1), round(y+R*.10*tr_, 1), round(R, 1), round(R*f, 1), J[7])+el(round(x, 1), round(y, 1), round(R, 1), round(R*f, 1), teinte(J[4], M.T['soleil'], min(1, u*1.6)))
    if u < 1: s += g('', el(round(x, 1), round(y, 1), round(R*.76, 1), round(R*.76*f, 1), 'none', J[6], round(R*.055, 1))+el(round(x, 1), round(y, 1), round(R*.40, 1), round(R*.40*f, 1), 'none', J[6], round(R*.04, 1)), max(0, 1-u*1.15))
    return s

# ------------------------------------------------------------ 10 · la roue
def tour_(t): T0, T1 = 18.2, 19.25; u = min(max(t-T0, -.5), T1-T0); return 70*(u-u*u/(2*(T1-T0)))      # elle ralentit et s'arrête
Z10, W10 = 2.0, (540, 512)                                                     # la même mine qu'aux plans 1 à 5, deux fois plus près ; la roue au milieu du soleil
EXT = [(i*7) % 15 for i in range(15)]                                          # l'ordre où les fenêtres s'éteignent
@functools.lru_cache(None)
def _sol10(): return FO.cour(0.)+FO.sol(0.)
@functools.lru_cache(None)
def _ciel10(): return M.ciel(r=0, bas=1240, nuages=False)+g('scale(1 1.62)', MT.ciel_traits())+''.join(el(540, 500, 262*k, 262*k, c) for k, c in zip((1.566, 1.358, 1.18), M.T['anneaux']))+el(540, 500, 262, 262, M.T['soleil'])
def p10(t):
    """La grève : la grande roue ralentit et s'arrête, les fenêtres s'éteignent l'une après l'autre, la neige et les corbeaux se posent."""
    _, C = planche_(10); jaune(); X, Y = M.SX, M.SY; a = math.radians(tour_(t)); n = FO.A1; F_ = FO.FEN; alu = [q for i, q in enumerate(F_) if t < 18.95+EXT[i]*.055]
    FO.FEN = alu; w0 = .16+t*.62; ang = a+.3; m = FO.mine(t); FO.FEN = F_; ray = lambda b: ''.join(tr(f'M{X+12*math.cos(q):.1f} {Y+12*math.sin(q):.1f}L{X+86*math.cos(q):.1f} {Y+86*math.sin(q):.1f}', FO.A1, 5) for q in [i*math.tau/10+b for i in range(10)])
    v = ray(w0); assert v in m; m = m.replace(v, ray(ang))+FO.fen([q for q in F_ if q not in alu], '#0d1316')
    f = doux(19.05, 19.8, t); R1 = 99.5; neige = ''
    if f > 0: L = [math.pi*(1.16+.68*i/40) for i in range(41)]; neige = p(poly([(X+R1*math.cos(q), Y+R1*math.sin(q)-f*(7.5+2*math.sin(q*13))*max(0, -math.sin(q))**.8) for q in L]+[(X+(R1-3)*math.cos(q), Y+(R1-3)*math.sin(q)) for q in L[::-1]]), '#8f9ea3')
    s = _ciel10()+g(f'translate({W10[0]} {W10[1]}) scale({Z10}) translate({-X} {-Y})', m+_sol10()+neige)
    for i, (x, y, t0, sg, nom, u0, v0) in enumerate(((468, 326, 19.40, -1, 'cb0', 372, 178), (572, 302, 19.55, 1, 'cb1', 658, 152), (640, 344, 19.70, 1, 'cb2', 728, 184), (934, 440, 19.28, 1, 'cb3', 760, 940))):
        if t < t0: u = min(1, (t0-t)/.95); s += '' if u >= 1 else g(f'translate({x+sg*620*u:.1f} {y-26-300*u*u-50*math.sin(math.pi*u):.1f}) scale(1.0)', battre(t % 1, 0, 0, 1, distance=0, battements=4, couleur=NUIT))
        else: s += vue(C[nom], u0, v0, .62, x, y-12)
    dy = (t*105) % 1420; q = C['flocons']; return s+g(f'translate({14*math.sin(t*1.2):.1f} {dy:.1f})', q)+g(f'translate({14*math.sin(t*1.2):.1f} {dy-1420:.1f})', q)

# ------------------------------------------------------------ 11 · le chef
LP = (362, 853)
def p11(t):
    s, C = planche_(11); C = dict(C); u = doux(20.22, 21.15, t); k = mix(.125, 1, u)*(1+.006*math.sin(t*9)); C['ombre11'] = autour(C['ombre11'], 700, 900, k, mix(-232, 0, u), mix(-26, 0, u))
    for i in range(12): n = round(27-i*1.35); C[f'r{n}'] = g(f'translate({1.2*math.sin(t*1.9+i*1.7):.2f} {(1.2+.12*i)*math.sin(t*2.6+i*2.4):.2f})', C.get(f'r{n}', ''))
    return pose(s, C)

# ------------------------------------------------------------ les passages
def iris(x, y, r, s): return clip(rond(x, y, max(.5, r)), s)
def vers_porte(t):
    """5 → 6 : la caméra passe par-dessus Étienne et entre par la porte. La galerie est derrière, depuis le début."""
    u = lin(t, 8.62, 9.80); q = math.exp(math.log(16)*u**1.7); m = FO.ech(FO.ZM, B1.camera(t)); dx = 540*(1-m); dy = F0*(1-m); arche = [(540+(dx+x*m-540), dy+y*m) for x, y in lissage([q_ for q_ in FO.ARCHE], 6)]; cy = dy+722*m
    ag = '<g>'+A.dessin(t)+'</g>'; ouv = clip(poly(arche), fond(NUIT)+vue(p6(t), 540, 590, 1/16, 540, cy)); ouv = g('', ouv, lin(t, 8.62, 8.86)) if t < 8.86 else ouv; return g(f'translate(540 {mix(cy, 590, doux(0, 1, u)):.2f}) scale({q:.4f}) translate(-540 {-cy:.2f})', ag+ouv)
def dessin6(t):
    jaune()
    if t < 8.62: return A.dessin(t)
    if t < 9.80: return vers_porte(t)
    if t < 12.0:                                                              # 6 → 7 : le wagonnet nous passe dessus, tout est noir de charbon ; puis une lampe s'allume, posée sur une caisse
        if t < 11.02: return p6(t)
        s = p6(t)+fond(NUIT, op=lin(t, 11.32, 11.58)) if t < 11.58 else fond(NUIT); r = 1300*lin(t, 11.58, 12.0)**1.7
        return s+(iris(540, L7[1]+36*L7[2], r, p7(t)) if r > 1 else '')
    fx, fy = 540, L7[1]+36*L7[2]
    if t < 13.70: k = math.exp(math.log(52)*lin(t, 13.12, 13.70)**2.2); return vue(p7(t), fx, fy, k, 540, mix(fy, 680, min(1, lin(t, 13.12, 13.6))))      # 7 → 8 : on entre dans la flamme…
    if t < 15.90:
        k = math.exp(math.log(95)*(1-lin(t, 13.70, 14.42))**2.2); a = 9*(1-doux(13.7, 14.6, t)); q = vue(p8(t), 540, 630, k, 540, mix(680, 630, lin(t, 13.7, 14.4)))      # … et on ressort par la bougie, au-dessus de la table
        if t > 15.2: k = math.exp(math.log(62)*lin(t, 15.2, 15.90)**1.9); v = doux(15.2, 15.75, t); q = vue(p8(t), *BOL, k, mix(BOL[0], 540, v), mix(BOL[1], 680, v))      # 8 → 9 : au fond du bol vide, il fait noir…
        return g(f'rotate({a:.2f} 540 630)', q)
    if t < 18.02 or t < 17.86:
        k = math.exp(math.log(15)*(1-lin(t, 15.90, 16.62))**2.0); q = vue(p9(t), 700, 640, k, mix(540, 700, doux(15.9, 16.62, t)), mix(680, 640, doux(15.9, 16.62, t))) if k > 1.002 else p9(t); return q+(piece(t) if t > 17.86 else '')      # … c'est l'ombre du patron
    if t < 19.96:                                                              # 9 → 10 : la pièce devient le soleil ; le ciel s'ouvre autour d'elle
        if t < 18.42: return p9(t)+piece(t)
        r = 262+1000*doux(18.42, 18.80, t); return p10(t) if r > 1255 else p9(18.41)+iris(540, 500, r, p10(t))
    u = lin(t, 19.96, 20.36)                                                   # 10 → 11 : le soleil se referme et devient la lanterne, à ses pieds
    if u >= 1: return p11(t)
    v = doux(0, 1, u); r = 1250*(8/1250)**(u**.9); x, y = mix(540, LP[0], v), mix(500, LP[1], v); k = min(1, r/262) if r < 262 else 1; return p11(t)+iris(x, y, r, vue(p10(t), 540, 500, max(.03, k), x, y))
if __name__ == '__main__':
    a = sys.argv[1:]; rendre(dessin6, a[0], *(map(float, a[1:3]) if len(a) > 2 else (8.6, 21.72)))
