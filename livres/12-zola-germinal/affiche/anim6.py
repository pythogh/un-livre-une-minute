"""Plans 1 à 6 animés, d'après les images fixes de proposition.py. La caméra ne bouge pas, le soleil non plus. Tout avance vers la droite, au pas.
   Le décor change derrière une chose noire qui passe : des grévistes tout près de nous (2 → 3), Étienne (3 → 4 → 5), un pilier de la mine (5 → 6).
   Personne ne glisse : la phase du pas se calcule sur le chemin parcouru.
   python3 livres/12-zola-germinal/affiche/anim6.py out/germinal-anim6 [début fin]"""
import proposition as PR
from proposition import *
P2 = lambda h: 2*W_.PAS*h/138                                                  # un cycle, deux pas, en pixels, pour quelqu'un de taille h
def doux3(a, b, t): u = max(0., min(1., (t-a)/(b-a))); return u*u*(3-2*u)
# ------------------------------------------------------------ ce qui vit partout
@functools.lru_cache(None)
def _sol_(): return terrils()+neige()
@functools.lru_cache(None)
def _ciel_(): return fond('#120e07')+''.join(re.findall(r'<ellipse[^>]*/>', ciel()))                                  # les ronds de lumière, sans les nuages
def ciel_(t):
    s = _ciel_(); s += ''
    for a, b, l, e, c, v in ((-60, 150, 420, 26, '#1e170a', 9), (700, 236, 460, 30, '#2b200b', -7), (-90, 372, 330, 20, '#4b380f', 6), (820, 452, 330, 18, '#4b380f', -10)): s += M.nuage(a+v*t, b, l, e, c)
    return s
@functools.lru_cache(None)
def _flo():
    r = random.Random(3); return [(r.uniform(0, 1080), r.uniform(0, 1400), r.choice((2.2, 3, 4, 5.4, 7)), r.choice((.55, .8, .95)), r.uniform(0, 7)) for _ in range(150)]
def neige_(t): return ''.join(el(round((x+14*math.sin(t*.8+a)-6*t) % 1100-10, 1), round((y+t*(26+q*11)) % 1400-20, 1), q, q, BLANC, op=o) for x, y, q, o, a in _flo())
# ------------------------------------------------------------ 1 et 2
def etienne(t):
    h = 262; v = 1.6*W_.PAS*h/138; x = 425+v*t; return homme(x, crete_(x)+4, h, x/P2(h), 'casquette', L=2.3)
@functools.lru_cache(None)
def _greve():
    r = random.Random(17); G_L = ['casquette', 'fichu', 'cuir', 'casquette', 'nu', 'casquette', 'long', 'cuir', 'casquette', 'fichu']; o = []
    for rang, (dy, h, pas, c) in enumerate(((-8, 236, 47, '#2a1f0b'), (18, 254, 55, '#18120a'), (56, 276, 64, NO))):
        x = -760+rang*13
        while x < 0: o.append((rang, x+r.uniform(-7, 7)-rang*26, dy, h*r.uniform(.95, 1.05), r.random(), r.choice(G_L), c, r.random() < .10)); x += pas*r.uniform(.82, 1.18)
    return o
def greve(t):
    """Ils marchent derrière lui, un peu plus vite que lui, et le rattrapent."""
    O, Q = '', ''; f = -70+150*t
    for rang, x, dy, h, a, g_, c, ou in _greve():
        X = x+f
        if -110 < X < 1180: p_, q = homme(X, crete_(X)+dy, h, a+X/P2(h), g_, c, '#f2c933' if rang < 2 else CR, ou, 1.5); O += p_; Q += q
    return O, Q
# ------------------------------------------------------------ 2 → 3 : d'autres passent tout près de nous
PRES = [(0, 850, 1500, 'casquette', .1), (-118, 905, 1522, 'cuir', .55), (-255, 835, 1496, 'fichu', .3), (-375, 920, 1530, 'casquette', .8), (-505, 865, 1505, 'casquette', .05)]
VP = 2.3*W_.PAS*875/138                                                        # un bon pas de marche
TP = 2.15
def fx(t): return -200+VP*(t-TP)
def pres_(t):
    f = fx(t); s = p(poly(lissage([(f-640, 1400, 1), (f-610, 1300), (f-500, 1262), (f-250, 1250), (f, 1262), (f+110, 1300), (f+150, 1400, 1)], 6)), NO) if -200 < f < 1800 else ''      # leur ombre, à leurs pieds, vers nous
    for x, h, y, c, a in sorted(PRES, key=lambda q: q[2]):
        X = f+x; e = h/138
        if -330 < X < 1420: cy = a+X/P2(h); s += g(f'translate({X+5:.1f} {y-5}) scale({e:.4f})', W_.figure(cy, habit(c, CR), CR))+g(f'translate({X:.1f} {y}) scale({e:.4f})', W_.figure(cy, habit(c, NO), NO))
    return s
# ------------------------------------------------------------ 3 : la flamme des quatorze lanternes
@functools.lru_cache(None)
def _pio3():
    import chaud as C_; L = []; o = PR.lanterne; PR.lanterne = lambda x, y, k, t, a: L.append((x, y, k, a)) or f'<path d="M0 0" fill="#{len(L)-1:06d}"/>'; O, Q = pioches_(); PR.lanterne = o; return O, Q, L
def pio3(t):
    O, Q, L = _pio3(); s = Q
    for i, (x, y, k, a) in enumerate(L):
        m = re.search(r'<path d="M0 0" fill="(#[0-9a-f]{6})"[^>]*/>', s); s = s[:m.start()]+chaud(lanterne(x, y, k, t, a*1.7))+s[m.end():]
    return O+s
# ------------------------------------------------------------ 4 : lui
KB = .62                                                                       # plus petit qu'à la planche
def xb(t):
    """Il traverse l'image d'un pas égal, sans s'arrêter : les pioches devant lui, la mine derrière. Au milieu quand on dit son nom."""
    return 520*(t-6.12)
@functools.lru_cache(None)
def _buste(): return buste(0.)
def bas_(s): return s.replace('1420', '2000').replace('1400.0', '2000.0')
def lui4(t):
    x = xb(t); by = 6*math.cos(math.tau*x/400); a = .55*math.sin(math.pi*x/400)
    return g(f'translate({540+x-10:.1f} {600+by:.1f}) rotate({a:.2f}) scale({KB}) translate(-560 -560)', _buste()+p('M150 1395H734V2300H140Z', NO)+p('M146 1395h6V2300h-9Z', CR)+p('M733 1395h6V2300h-5Z', CR))
# ------------------------------------------------------------ 5 et 6
def scene5(t):
    m, b = fosse_t(t); return terrils(b)+m+g(f'translate(0 {b-905+16:.0f})', _n5())
@functools.lru_cache(None)
def _n5(): return neige(a=.35)
def fosse_t(t): dy = LY-452; return chaud(g(f'translate(0 {dy})', FO.mine(t, 1.))), 766+dy
@functools.lru_cache(None)
def _g6():
    """La galerie en morceaux : le fond, la lumière, l'ombre et les rayons, le wagonnet, le devant ; les deux lampes sont dessinées à part."""
    jaune(); s = p6b(); s = re.sub(r'(<path d="[^"]*2400[^"]*" fill=")#f0e9a4("[^>]*opacity=")[\d.]+', r'\1#a4a038\g<2>.26', s)
    s = re.sub(r'<!--lampe([01])-->(.*?)<!--/lampe\1-->', r'<!--L\1-->', s, flags=re.S); k = s.rindex('<g transform', 0, s.index('<!--ombre6-->')); a, b = s[:k], s[k:]; i, j = b.index('<!--w-->'), b.index('<!--/w-->')
    a0, a1 = a.split('<!--L1-->'); c0, c1 = b[j:].split('<!--L0-->'); return [chaud(q) for q in (a0, a1, b[:i], b[i:j], c0, c1)]
def lampe_(x, y, e, t, a, haut):
    v = gres(t, a); return ''.join(el(x, y+36*e, round(r*e*(1+q*v), 1), round(r*e*(1+q*v), 1), c, op=o) for r, c, o, q in ((150, '#cb9a20', .16, .03), (104, '#f2c933', .20, .05), (66, '#fbeec2', .30, .09)))+tr(f'M{x} {haut}V{y-20*e}', NO, 4)+chaud(lanterne(x, y, e, t, a))
def scene6(t):
    a0, a1, b0, w, c0, c1 = _g6(); dy = LY-FY-20; k = .90+.045*max(0, t-8.6); o = 1+.006*math.sin(t*1.7)
    lum = ''.join(el(FX, FY+20, round(r*o, 1), round(r*1.05*o, 1), c, op=q) for r, c, q in ((262, '#f2c933', .22), (202, '#f2c933', .42)))+el(FX, FY+20, 118, 124, BLANC)+el(FX, FY+20, 118, 124, 'none', '#f8e08a', 10, .6)
    L1 = lampe_(FX+6, round(FY-.92*430), 1.2, t, .4, FY-.92*500); L0 = lampe_(552, 176, 1.35, t, 2.3, 58)
    W = g(f'translate({FX*(1-k):.2f} {FY*(1-k)+.9*math.sin(t*8):.2f}) scale({k:.4f})', w)
    return fond('#0b0906')+g(f'translate(0 {dy})', a0+L1+a1+lum+b0+W+c0+L0+c1)+p('M-10 -10H1090V60H-10Z', '#0b0906')
def xp(t): return 1330-1590*max(0, (t-8.42))/1.25                              # le pilier : toujours la même vitesse
# ------------------------------------------------------------ l'ensemble
def dessin(t):
    jaune()
    if t > 9.72: return scene6(t)+bords()
    s = ciel_(t); xe = 540+xb(t)-20
    sm = fx(t)-250                                                             # 1, 2 → 3 : la limite est cachée derrière ceux qui passent
    if xe < -5:
        s += _sol_()
        if sm < 1085: O, Q = greve(t); o, q = etienne(t); d = o+O+Q+q; s += cote(max(-10, sm), d, False) if sm > 0 else d
        if sm > 0: s += cote(min(1090, sm), pio3(t))
        s += neige_(t)+pres_(t)
    elif xe < 1085: s += cote(xe, scene5(t))+cote(xe, _sol_()+pio3(t), False)+neige_(t)+pres_(t)       # 3 → 4 → 5 : la limite est cachée derrière lui
    else: s += scene5(t)+neige_(t)
    if t > 4.6: s += lui4(t)
    s += bords()
    if t > 8.42: x = xp(t); s = (cote(min(1085, x), s) if x > -5 else '')+(cote(max(-5, x), scene6(t)+bords(), False) if x < 1085 else '')+pilier(x)
    return s
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[1:2] == ['vues']: rendre(dessin, a[0], 0, 12, instants=[float(x) for x in a[2:]])
    else: rendre(dessin, a[0], *(map(float, a[1:3]) if len(a) > 2 else (0, 11.6)))
