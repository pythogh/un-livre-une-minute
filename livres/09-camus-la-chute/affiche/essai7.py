"""Essai, images fixes : « Il défend les pauvres », avant la voiture. Deux idées à valider.
PYTHONPATH=outils python3 livres/09-camus-la-chute/affiche/essai7.py   →  out/essai7"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from commun import *
from commun import _f
import noir as X
NU = X.NU; T7 = 13.65                                                  # le mot « il aide » : la voiture arrive


# ------------------------------------------------------------ les pauvres : de dos ou de trois quarts, 400 de haut pour un adulte
def vieux(c=RF, lum=RC, cap=RN):
    """Vieil homme voûté, casquette, une canne de bois."""
    s = tr('M74 -178L92 0', NU, 11)+''.join(p(f'M{x-19} -130H{x+19}L{x+16} -12H{x-15}Z', RN)+p(forme([(x-18, -14), (x+15, -16), (x+20, -3), (x+16, 0, 1), (x-20, 0, 1)]), NU) for x in (-22, 24))
    s += lisere(forme([(-20, -322), (-62, -300), (-84, -240), (-84, -170), (-72, -92, 1), (70, -88, 1), (66, -170), (74, -196), (84, -190), (90, -170), (74, -160), (92, -216), (76, -280), (40, -318)]), c, lum, 8, 4)
    return s+p('M-40 -150h38v34h-38Z', RN)+lisere(forme([(4, -300), (-14, -330), (-10, -366), (20, -384), (52, -368), (56, -334), (40, -304)]), '#2c1a13', lum, 6, 3)+lisere(forme([(-18, -352), (-16, -384), (18, -402), (56, -388), (84, -356, 1), (60, -352), (20, -358)]), cap, lum, 6, 3)
def mere(c=RO, chale=RN, lum=RC, fichu=RC):
    """Une femme de dos, fichu noué, châle en pointe, un panier au bras."""
    q = p('M-20 -40H-4V-4H-24ZM8 -40H24V-4H6Z', NU)+lisere(forme([(-30, -250), (-50, -160), (-78, -34, 1), (0, -24), (78, -36, 1), (50, -160), (34, -250)]), c, lum, 8, 3)
    q += tr('M66 -196Q92 -232 104 -190', RN, 7)+p('M58 -196H122L112 -146H68Z', '#5b463b')
    q += lisere(forme([(-14, -326), (-54, -300), (-74, -236), (-66, -206), (0, -128, 1), (66, -206), (74, -236), (54, -300), (14, -326)]), chale, lum, 8, 3)
    return q+lisere(forme([(0, -396), (-28, -384), (-37, -352), (-28, -322), (0, -286, 1), (28, -322), (37, -352), (28, -384)]), fichu, PA, 5, 2)+tr('M-34 -346Q0 -326 34 -346', RF, 5)
def gosse(c=RN, lum=RC, cap=RF):
    """Un gamin, casquette trop grande, culotte courte."""
    s = ''.join(p(f'M{x-9} -80H{x+9}L{x+7} -8H{x-7}Z', '#5b463b')+p(forme([(x-11, -14), (x+11, -14), (x+14, 0, 1), (x-14, 0, 1)]), NU) for x in (-14, 16))
    s += p('M-34 -112H36L34 -62H4L0 -78L-4 -62H-32Z', NU)+lisere(forme([(-14, -204), (-40, -190), (-52, -140), (-44, -92, 1), (44, -92, 1), (52, -140), (40, -190), (14, -204)]), c, lum, 6, 3)
    return s+el(1, -222, 23, 26, '#2c1a13')+lisere(forme([(-32, -226), (-30, -250), (0, -264), (30, -250), (34, -226), (0, -220)]), cap, lum, 5, 3)
def groupe(e, x, y, S_='#2a1711', sol=True):
    """Quelques-uns, serrés, presque en silhouette : un filet de lumière, un seul fichu clair."""
    G = [(-62, -34, .93, mere('#3a1c12', S_, RC, RF)), (128, -28, 1.04, vieux('#3a1c12', RC, S_)), (-158, -4, .98, vieux(S_, RC, RN)), (28, 4, .97, mere(RN, S_, RC, EC)), (-66, 24, .98, gosse(RN, RC, S_)), (112, 26, .84, gosse(S_, RC, RF))]
    return mets(x, y, e, (el(-10, 8, 250, 22, NU, op=.7) if sol else '')+''.join(mets(a, b, k, s) for a, b, k, s in G))


# ------------------------------------------------------------ A : le tribunal. Même caméra, mêmes lampes et mêmes bandes de lumière que la voiture au moment où elle arrive ; tout est trois fois plus grand
def camera(t):
    v = rampe(12.3, 15.35, t); b = 0; ya = math.radians(mix(44, 0, v)); d = mix(4.5, 1.95, v); X0 = mix(-.55, 0, v); return ya, d, X0, 900, mix(455, 610, v), mix(1.42, .74, v)
YA, D0, XX, F, HY, HC = camera(T7)
def W(x, y, z): u = x*C(YA)+z*S(YA)+XX; w = max(.28, z*C(YA)-x*S(YA)+D0); return 540+F*u/w, HY+F*(HC-y)/w
def pan(q):
    r = []; q = [(x*C(YA)+z*S(YA)+XX, z*C(YA)-x*S(YA)+D0) for x, z in q]
    for (x0, z0), (x1, z1) in zip(q, q[1:]+q[:1]):
        if z0 >= .3: r.append((x0, z0))
        if (z0 >= .3) != (z1 >= .3): k = (.3-z0)/(z1-z0); r.append((mix(x0, x1, k), .3))
    return poly([(540+F*x/z, HY+F*HC/z) for x, z in r]) if len(r) > 2 else ''
def balance(x, y, k):
    pl = lambda a, h: tr(f'M{a} {h}L{a-46} {h+92}M{a} {h}L{a+46} {h+92}', RC, 5)+p(f'M{a-58} {h+92}H{a+58}Q{a+40} {h+126} {a} {h+126}Q{a-40} {h+126} {a-58} {h+92}Z', RC)
    return mets(x, y, k, tr('M0 -8V196', RC, 12)+p('M-58 214Q-20 188 0 188Q20 188 58 214Z', RC)+tr('M-122 8Q-60 -14 0 0Q60 14 122 -8', RC, 11)+el(0, -10, 15, 15, PA)+pl(-122, 8)+pl(122, -8))
def juge7(c, lum=RC, a=0):
    """Un juge derrière son bureau, dans l'ombre : épaules, rabat blanc, toque."""
    s = lisere(forme([(-34, -118), (-84, -96), (-116, -30), (-122, 60, 1), (122, 60, 1), (116, -30), (84, -96), (34, -118)]), c, lum, 8, 3)+p(forme([(-15, -112), (15, -112), (25, -34, 1), (0, -24), (-25, -34, 1)]), PA)
    return s+g(f'rotate({a})', el(0, -152, 36, 44, RC)+el(4, -150, 34, 43, '#5d230b')+lisere('M-44 -178L-48 -238Q0 -254 48 -238L44 -178Q0 -166 -44 -178Z', NU, lum, 7, 3)+tr('M-45 -188Q0 -176 45 -188', RO, 8))
def tribunal(homme=1):
    s = fond('#1c100c')
    for i in range(-1, 9):                                             # le mur : hauts lambris de bois, une corniche
        x = -60+i*150; s += rect(x, -20, 138, 440, '#26140e')+rect(x+18, 40, 102, 340, '#1f110c')+tr(f'M{x+18} 380V40H{x+120}', '#3a1f14', 5)
    x0, y0 = W(0, 1.55, .9); s += p(rond(x0, 210, 196), RN)+p(rond(x0, 210, 176), '#2e140b')+balance(x0, 128, .98)+rect(-10, 418, 1100, 16, RF)+rect(-10, 434, 1100, 900, '#17100e')
    s += p(pan([(-.8, 0), (.8, 0), (3.6, -7), (-3.6, -7)]), RF)+''.join(p(pan(q), RO) for q in ([(a*.55-.14, -.1), (a*.55+.14, -.1), (a*1.1+1.0, -7), (a*1.1-1.0, -7)] for a in (-1, 1)))   # le même sol que sous la voiture
    ba = [pan([(i*.92-.24, -.75), (i*.92+.24, -.75), (i*.92+.24, -4.2), (i*.92-.24, -4.2)]) for i in range(-9, 10)]; ba = [q for q in ba if q]
    s += ''.join(p(q, '#5b463b') for q in ba)+clip(pan([(-.8, 0), (.8, 0), (3.6, -7), (-3.6, -7)]), ''.join(p(q, PA) for q in ba))
    Q = lambda pts, c: p(poly([W(*u) for u in pts]), c); L_ = 1.42; H = .60                                                              # le bureau des juges, très haut
    for x, a, c in ((-1.27, -4, RF), (1.06, 5, RF), (-.10, 0, RO)): X_, Y_ = W(x, H, .28); e = 900/(.28*C(YA)-x*S(YA)+D0)*.62/300; s += mets(X_, Y_+30*e, e, juge7(c, RC, a))
    s += Q([(-L_, H, .5), (L_, H, .5), (L_, H, -.06), (-L_, H, -.06)], RF)+Q([(L_, 0, 0), (L_, 0, .8), (L_, H, .8), (L_, H, 0)], '#140a07')+Q([(-L_, 0, 0), (L_, 0, 0), (L_, H, 0), (-L_, H, 0)], RN)
    for i in range(6): a = -L_+.06+i*(2*L_-.02)/6; b = a+(2*L_-.02)/6-.10; s += Q([(a, .09, -.005), (b, .09, -.005), (b, H-.12, -.005), (a, H-.12, -.005)], RF if i in (1, 2, 3, 4) else '#5d230b')+Q([(a+.05, .13, -.01), (b-.05, .13, -.01), (b-.05, H-.16, -.01), (a+.05, H-.16, -.01)], '#7a2f0e' if i in (2, 3) else RN)
    s += Q([(-L_-.04, H-.05, -.05), (L_+.04, H-.05, -.05), (L_+.04, H, -.05), (-L_-.04, H, -.05)], RC)+Q([(-L_-.03, 0, -.03), (L_+.03, 0, -.03), (L_+.03, .06, -.03), (-L_-.03, .06, -.03)], NU)
    for sg in (-1, 1):                                                # les deux lampes : à la place exacte des phares
        pts = [W(*u) for u in X.arc3(sg*.55, .74, -.12, .150, .150, 0, 2*PI, 72)]; xs, ys = [q[0] for q in pts], [q[1] for q in pts]; cx, cy, r = (min(xs)+max(xs))/2, (min(ys)+max(ys))/2, (max(ys)-min(ys))/2; bx, by = W(sg*.55, H, -.03)
        s += el(cx, cy, r*1.75, r*1.75, RO, op=.30)+p(f'M{cx-8:.1f} {cy+r-4:.1f}H{cx+8:.1f}V{by:.1f}H{cx-8:.1f}Z', NU)+el(bx, by, r*.62, 8, NU)+p(poly(pts), PA)
    if homme:
        h, y = 372, 805+372*.9556                                      # Clamence : même place et même taille qu'à la fin du plan 6
        s += p(ombre(lambda a, u: (540+a*.80*(1+.9*u/474)-.10*u, y+30+u*.95)), NU, op=.94)
        s += p(f'M392 {y+4:.0f}L432 {y-26:.0f}H648L688 {y+4:.0f}V{y+40:.0f}H392Z', '#3a1f14')+p(f'M392 {y+4:.0f}H688V{y+40:.0f}H392Z', RN)+tr(f'M392 {y+4:.0f}H688', RC, 5)
        s += groupe(.80, 842, 1150)+mets(540, y-8, h/474, clamence(c=NU, lum=RC, detail='#2c2422', ruban=RO))
    return s


# ------------------------------------------------------------ B : le manteau. Il reste où il est ; dans le noir de son dos, minuscules, ceux qu'il protège
def manteau():
    s = X.enfilade(12.33).rsplit('<path', 1)[0]
    return s+p(forme([(330, 1290), (430, 1270), (540, 1266), (650, 1270), (750, 1290), (660, 1312), (540, 1318), (420, 1312)]), RF)+groupe(.50, 545, 1290, RF)


# ------------------------------------------------------------ C : le tribunal et le manteau réunis. Il écarte les pans ; les pauvres sont dans le noir, entre lui et nous
HC_ = 500                                                              # sa taille à l'écran, prise à la fin du plan 6
def ouvert(k=1, t=0, lum=RC):
    """Clamence de dos ; k ouvre le manteau, les bras écartés vers le bas, comme on abrite quelqu'un."""
    m = lambda a, b: mix(a, b, k); v = 5*S(t*2)
    s = ''.join(p(f'M{x-19} -130H{x+19}L{x+15} -14H{x-15}Z', NU)+p(forme([(x-17, -18), (x+17, -18), (x+21, -4), (x+15, 0, 1), (x-15, 0, 1), (x-21, -4)]), NU) for x in (-27, 27))
    cote = [(20, -372), (54, -358), (90, -334), (m(103, 134), m(-290, -284)), (m(113, 186), m(-236, -222)), (m(101, 214), m(-188, -178)), (m(90, 226), m(-178, -150), 1), (m(91, 240)+v, m(-130, -96)), (m(92, 252)+v, m(-98, -44), 1)]
    bas = [(m(60, 176), m(-94, -64)), (m(30, 92), m(-90, -46)), (0, m(-98, -60))]
    g_ = lambda P: [(-q[0], *q[1:]) for q in P[::-1]]
    man = forme(cote+bas+g_(bas[:-1])+g_(cote)); s += p(man, RF)+clip(man, dep(-3.5, 0, lisere(man, NU, lum, 9.5, 3)))
    tt = forme([(-26, -376), (-31, -402), (-24, -424), (24, -424), (31, -402), (26, -376)]); cou = forme([(-30, -352), (-32, -384), (0, -392), (32, -384), (30, -352)])
    return s+p(tt, NU)+p(forme([(-31, -398), (-38, -404), (-36, -390), (-30, -386)]), NU)+p(forme([(31, -398), (38, -404), (36, -390), (30, -386)]), NU)+lisere(cou, NU, lum, 6, 3)+mets(0, -414, 1, chapeau(NU, RO, lum, 5))
def reuni(k=1):
    y = 805+HC_*.9556; s = tribunal(0); e = HC_/474
    l = mix(60, 236, k)*e; s += p(poly([(540-l*.95, y-90*e), (540+l*.95, y-90*e), (540+l*1.32, 1400), (540-l*1.32, 1400)]), NU)+mets(540, y, e, ouvert(k))
    return s+(groupe(.56, 546, y-22, RN, sol=False).replace(f'"{NU}"', '"#5d230b"').replace('"#5b463b"', '"#8c3510"') if k > .5 else '')


def fin6(h=372):
    """La fin du plan 6, à l'instant où Clamence a la taille voulue."""
    a = min((abs(760*1.8/(X.ZLUI-X.avance(q))-h), q) for q in [10.6+i*.01 for i in range(190)])[1]; print('fin du 6', round(a, 2)); return X.enfilade(a)


if __name__ == '__main__':
    from pathlib import Path
    O = Path('out/essai7'); O.mkdir(parents=True, exist_ok=True)
    for n, s in (('6c', fin6(HC_)), ('C', reuni()), ('6a', fin6()), ('A', tribunal()), ('7', X.scene_traverse(T7)), ('6b', X.enfilade(12.33).rsplit('<path', 1)[0]), ('B', manteau())): Image.fromarray(image(s, MOTIFS)).save(O/f'{n}.jpg', quality=95)
