"""Livre 8 · les plans composés en affiche : une grande masse sombre, une seule lumière, un écart d'échelle par phrase.
3 · 9 à 11 · 18 à 23 · 25 à 28 · 34 à 36. Le disque clair (comprimé, soleil, projecteur) passe de l'un à l'autre."""
from commun import *
import re
from affiche import _f
def fige(svg): return re.sub(r'#[0-9a-f]{6}', lambda m: '#'+m[0][1:].upper(), svg)      # couleurs que noir() n'éteint pas : la forme qui fait le raccord
def disque(x, y, r, c=PC, ha=None): return (el(x, y, r*1.22, r*1.22, ha) if ha else '')+el(x, y, r, r, c)
def rainure(x, y, r, c=PF, a=-38, op=1): return g(f'rotate({a} {x} {y})', rect(x-r*.72, y-r*.035, r*1.44, r*.07, c), op)
def lisere(d, c, lum, dx=0, dy=5): return bord(d, c, lum, dx, dy)
_lg = {}
def courbe(cle, pts, x):
    """Hauteur d'une courbe souple à l'abscisse x, et sa pente en degrés."""
    if cle not in _lg:
        q = np.array(lissage(pts+[(pts[-1][0]+1, 3000, 1), (pts[0][0]-1, 3000, 1)], 40)); _lg[cle] = q[:40*(len(pts)-1)+1]
    P = _lg[cle]; f = lambda u: float(np.interp(u, P[:, 0], P[:, 1])); return f(x), math.degrees(math.atan2(f(x+24)-f(x-24), 48))


def debout(c=VE, o=VF, k=0., tete=0.):
    """Un habitant en pied, de dos, immobile ; pieds en (0, 0), 936 de haut."""
    s = ''.join(p(f'M{x-34} -330H{x+34}L{x+26} -24H{x-26}Z', BN)+p(f'M{x-30} -26H{x+30}V0H{x-34}Z', NN) for x in (-46, 46))
    return s+dep(0, -790, habitant(k, c, o, tete, bas=480))


# ------------------------------------------------------------ 3 · une haie de gens pareils, un seul marche entre eux vers la lumière
def alignes(t, fin=None):
    """Tout est dans l'axe : la roue, le point de fuite, John. La roue ne disparaît pas : elle passe à contre-jour, recule, devient la rosace au bout de l'allée,
    puis file au fond du hall (4) et s'y pose, rouge, sur la petite vanne ; fin : (x, y, échelle) de cette vanne. Renvoie (mur, roue, allée)."""
    u = t-3.6; ap = rampe(3.35, 4.45, t); cam = Cam((0, 1.62, -1.5+.42*u), 0, 0, f=1000, cy=680); L = 1
    X, Y = cam.pt((0, 2.1, 34)); m = douce(3.45, 4.75, t); X, Y = mix(540, X, m), mix(680, Y, m); R = mix(326, 262, m); lu = rampe(3.3, 3.95, t)
    f_ = douce(4.95, 6.3, t); q = rampe(3.45, 3.95, t)*(1-rampe(5.65, 6.2, t)); ha = 1-rampe(5.75, 6.25, t)
    if fin and f_ > 0: X, Y, R = mix(X, fin[0], f_), mix(Y, fin[1], f_), zoom(R, 100*fin[2], f_)
    mur = fond(NN)+noir(raies(-40, 1120, 0, 740, 74, NO)+traits(4, 0, 1080, 0, 520, 40, BN, (30, 90), 90, 3), 1-ap)
    roue = f'<g opacity="{lu*ha:.3f}">'+el(X, Y, R*1.36, R*1.36, BN)+el(X, Y, R*1.18, R*1.18, BL)+el(X, Y, R*.96, R*.96, PC)+'</g>' if lu*ha > 0 else ''
    roue += mets(X, Y, R/100, vanne(60+120*distance(t, 3.6, 6.3, 1, .8, .9), tuple(teinte(a_, NN, q) for a_ in (ROC, RO, ROF)), 1-q, False))
    if t <= 3.45: return mur, roue, ''
    y0 = cam.pt((0, 0, 34))[1]; s = rect(-10, y0, 1100, 1000, NN)+cam.plat(-1.22, 1.22, 0, -1, 34, BF)+cam.plat(-1.02, 1.02, .002, -1, 34, BC)
    for z in np.arange(-1, 34, 1.1): s += cam.plat(-6, 6, .004, z, z+.035, NN)
    mo = 820*(1-rampe(3.45, 4.72, t)); zj = 6.2+distance(t, 3.95, 7.0, 3.1, .6, 0); P = [(1.6+i*1.75, sg*1.75, sg, i) for i in range(13) for sg in (-1, 1)]+[(zj, 0, 0, 0)]
    for z, x, sg, i in sorted(P, reverse=True):
        d = cam.z((x, 0, z))
        if d < .55: continue
        a, b = cam.pt((x, 0, z)); kk = 1000/d
        if sg:                                                    # de près, presque noirs ; un filet de lumière du côté du disque
            k_ = rampe(4.55+.05*i, 4.85+.05*i, t); s += mets(a, b, 1.80*kk/936, g(f'scale({-sg} 1)', noir(debout(VE, VF, k_, -5*k_), min(1, max(.12, .82-i*.075)))))
        else:
            kj = 1.78*kk/420; J = lissage(john(1, 10+5*S(t*5)), 6); s += p(poly([(a+x_*kj*(1+.9*(-y_/420)), b+(-y_/420)*kj*760) for x_, y_ in J]), NN)+john_marche(t, a, b, 420*kj, 3.95, 9, 12+6*S(t*5), PC, BC, 1.55)
    return mur, roue, dep(0, mo, s)                               # le sol entre par le bas, d'un seul tenant : rien n'apparaît sur la roue
# ------------------------------------------------------------ 9 à 11 · le même couloir, le même point de fuite : des bébés à perte de vue, des livres et des roses à perte de vue
def bebe(ph, c=VC, o=VE):
    """De profil, vers la droite, à quatre pattes ; genoux en (0, 0), 190 de long. ph : pas."""
    def membre(x, y, a, l, c_, w, pli=0): x1, y1 = x+l*S(a), y+l*C(a); return tr(f'M{x} {y}L{x1:.1f} {y1:.1f}'+(f'L{x1-46+8*S(ph):.1f} {min(y1+6, -9):.1f}' if pli else f'l13 1'), c_, w)
    a = .46*S(ph); s = membre(48, -74, -a, 62, o, 25)+membre(-44, -58, a, 42, o, 32, 1)
    s += p(forme([(-84, -66), (-66, -104), (-10, -108), (46, -108), (72, -84), (52, -58), (0, -52), (-52, -40), (-80, -44)]), c)+p(forme([(-84, -66), (-68, -98), (-40, -100), (-36, -44), (-60, -36), (-82, -44)]), PC)
    s += membre(-46, -60, -a, 46, c, 34, 1)+membre(52, -76, a, 64, c, 27)
    h = 3*S(ph*2); return s+dep(92, -122+h, el(0, 0, 46, 43, PEAU)+p('M-46 -4C-46 -34 -22 -48 4 -46C22 -45 30 -36 24 -30C2 -26 -20 -18 -28 6C-36 8 -44 4 -46 -4Z', NO)+tr('M-6 -44C-14 -66 12 -74 12 -58', NO, 6)+el(-12, 6, 9, 11, PEAUF)+el(24, 2, 3.6, 4.6, NO)+el(47, 8, 7, 7, PEAU))
def corolle():
    """Une rose, vue de trois quarts ; pied en (0, 60), 360 de large."""
    f = p('M-60 20C-50 52 -22 62 0 62C22 62 50 52 60 20L96 48L52 38L28 74L0 60L-30 78L-52 38L-98 46Z', VN)
    f += p(forme([(-60, 26), (-138, -4), (-166, -70), (-128, -132), (-44, -168), (56, -168), (136, -128), (166, -66), (134, 0), (58, 28), (0, 36)]), PF)
    f += p(forme([(-150, -110), (-182, -56), (-150, 14), (-64, 46), (6, 30), (-44, -8), (-92, -70)]), PA)+p(forme([(150, -106), (182, -48), (138, 22), (46, 50), (-16, 26), (58, -8), (94, -58)]), PC)
    f += p(forme([(-96, -96), (-88, -34), (-30, 8), (34, 6), (90, -38), (96, -100), (44, -140), (-44, -142)]), PN)+p(forme([(-104, -106), (-76, -134), (-24, -120), (28, -90), (68, -34), (26, 4), (-32, 2), (-84, -40)]), PA)
    f += p(forme([(104, -112), (70, -144), (4, -142), (-34, -116), (16, -104), (50, -74), (58, -32), (92, -56)]), PC)+p(forme([(-50, -110), (-14, -132), (38, -124), (52, -92), (22, -68), (-26, -74)]), PN)+p(forme([(-40, -106), (-8, -122), (26, -116), (34, -94), (8, -80), (-24, -84)]), PF)+tr('M-20 -100Q2 -116 18 -98Q10 -88 -2 -94', PN, 5)
    f += tr('M-150 -60Q-128 0 -70 24M-128 -76Q-108 -22 -62 2M148 -56Q120 4 60 26M126 -70Q108 -14 58 6M-72 -92Q-58 -40 -20 -18M-46 -96Q-34 -58 -4 -36M78 -112Q50 -128 22 -128', PN, 3)
    return f
COROLLE = corolle()
def bouquet(t, i=0):
    """Une coupe de verre, cinq roses ; pied en (0, 0), 330 de large, 460 de haut."""
    s = ''; B = ((6, -372, .66, 4), (-104, -272, .64, -14), (104, -262, .64, 14))
    for x, y, k, a in B: b = 3*S(t*1.7+i+x); s += tr(f'M{x*.2:.0f} -90Q{x*.5:.0f} {y*.6:.0f} {x+b:.0f} {y+20}', VF, 9)
    s += p('M-40 -170C-110 -190 -170 -160 -190 -128C-140 -120 -80 -130 -40 -170ZM40 -170C110 -190 170 -160 190 -128C140 -120 80 -130 40 -170Z', VN)+tr('M-52 -166Q-120 -160 -176 -132M52 -166Q120 -160 176 -132', VF, 4)
    for x, y, k, a in B: b = 3*S(t*1.7+i+x); s += mets(x+b, y-16, k, COROLLE, a+b)
    V = 'M-118 -176C-164 -120 -146 -20 -62 -8H62C146 -20 164 -120 118 -176Z'; s += p(V, BL, op=.55)+clip(V, p('M-170 -118Q0 -104 170 -118V0H-170Z', VE, op=.45)+p('M40 -180H170V0H60Q120 -90 40 -180Z', BN, op=.45))+tr(V[:-1], VC, 6)+tr('M-116 -140Q-130 -80 -92 -40', PC, 7)
    return s+p('M-74 -10H74L84 2H-84Z', VN)
def cornet(t, cri=0.):
    """Un haut-parleur de profil, pendu au plafond, tourné vers la gauche."""
    h = 1+.05*S(t*61)*cri; return tr('M60 -210V-20', NN, 12)+rect(28, -30, 64, 60, NN)+g(f'scale({h:.3f})', p('M40 -18C-10 -24 -50 -48 -92 -96L-104 -90V90L-92 96C-50 48 -10 24 40 18Z', NN)+tr('M36 -18C-10 -24 -50 -48 -92 -96L-104 -90V90', VE, 6)+tr('M-40 -52Q-50 0 -40 52', BF, 4))
_V = np.cumsum([.70*rampe(15.95, 17.0, x)*(1-.80*rampe(17.9, 19.3, x))/60 for x in np.arange(15.95, 26, 1/60)])
_T8 = np.arange(15.95, 20.45, 1/60); _P8 = np.cumsum([.86*rampe(16.1, 17.5, v)*(1-.42*rampe(19.0, 20.45, v))/60 for v in _T8]); _U8 = [temps(v) for v in _T8]
def cz(t):
    """La marche dans la nef : une vitesse égale tout le long du 8 (comptée en temps de voix), puis plus lente devant les bébés."""
    w = lambda x: float(np.interp(x, np.arange(15.95, 26, 1/60), _V)); return w(t) if t >= 18.45 else w(18.45)-float(_P8[-1])+float(np.interp(t, _U8, _P8))
FP = 17.5
def cam8(t): return Cam((0, mix(1.7, 1.5, rampe(15.95, 18.2, t)), cz(t)), 0, 0, f=1000)
def ogive(cam, w, h, z): return poly(cam.pol([(w, 0, z)]+[(w*C(a), h+w*S(a), z) for a in np.linspace(0, PI, 30)]+[(-w, 0, z)]))
def porte8(cam): z = FP+.5; return p(ogive(cam, 2.0, 2.6, z), VF)+p(ogive(cam, 1.8, 2.6, z), VE)+p(ogive(cam, 1.6, 2.6, z), PC)
Z9 = 4.35
def couloir(t, cri=0., nuit=0., noirs=False):
    """noirs : tout en silhouettes, pour l'éclat de la sirène."""
    cam = cam8(t); z0 = cam.o[2]; zf = FP+.6; hy = cam.pt((0, 0, zf))[1]; VX, VY = 540, 680; tr_ = 7*S(t*53)*cri; O = (lambda q, k: noir(q, .94, NN)) if noirs else (lambda q, k: noir(q, k, BN))
    if noirs:
        s = fond(VC); n = 30
        for i in range(n): a, b = 2*PI*i/n+.02, 2*PI*(i+.5)/n+.02; s += p(poly([(VX, VY), (VX+1700*C(a), VY+1700*S(a)), (VX+1700*C(b), VY+1700*S(b))]), PC if i % 2 else VE)
        for i in range(34): a = 2*PI*(i*.618 % 1); q = (t*2.6+i*.37) % 1; d0 = 150+q*820; s += tr(f'M{VX+d0*C(a):.0f} {VY+d0*S(a):.0f}L{VX+(d0+70+90*q)*C(a):.0f} {VY+(d0+70+90*q)*S(a):.0f}', NN, 4+7*q)
        s += p(ogive(cam, 1.8, 2.6, FP+.5), NN)
    else:
        s = fond(NN)+cam.cote(-3, 3, 0, 60, zf, NO); lum = teinte(BL, BN, nuit); lu2 = teinte(VE, BF, nuit)
        for i in range(24):                                      # à gauche des fenêtres sans fin, à droite un mur rayé
            z = -1+i*1.6; s += cam.flanc(-3, 0, 9, z, z+1.6, NO if i % 2 else NN)+cam.flanc(3, 0, 9, z, z+.8, NO)+cam.flanc(3, 0, 9, z+.8, z+1.6, '#101a33')+cam.flanc(-2.99, 1.3, 7.5, z+.35, z+1.25, lum)+cam.flanc(-2.985, 1.3, 3.2, z+.35, z+1.25, lu2)+cam.flanc(-2.98, 1.2, 7.5, z+.77, z+.83, NN)+cam.flanc(-2.98, 3.2, 3.3, z+.35, z+1.25, NN)+cam.flanc(-2.97, 1.12, 1.22, z+.25, z+1.35, BF)
        s += cam.plat(-3, 3, 0, z0, zf, NO)+''.join(cam.plat(-3, 3, .01, z, z+.035, NN) for z in np.arange(0, zf, .8))+''.join(cam.face([(x-.015, .01, z0+.3), (x+.015, .01, z0+.3), (x+.015, .01, zf), (x-.015, .01, zf)], NN) for x in np.arange(-2.4, 3, .8))
        for i in range(24): z = -1+i*1.6; s += cam.face([(-3, .02, z+.35), (-3, .02, z+1.25), (2.2, .02, z+3.1), (2.2, .02, z+2.2)], lu2 if not nuit else BC, op=.30 if not nuit else .13)
        s += cam.face([(-.5, .03, zf), (.5, .03, zf), (.9, .03, z0), (-.9, .03, z0)], VC, op=.16*(1-nuit))+(fige(porte8(cam)) if not nuit and t < 19.5 else porte8(cam) if not nuit else p(ogive(cam, 1.8, 2.6, FP+.5), BN)+p(ogive(cam, 1.6, 2.6, FP+.5), BF))
    P = []; av = .34*(min(t, 21.02)-18.2)
    for i in range(8):
        z = Z9+i*1.32; P.append((z, 'r', i)); P.append((z+.5, 'b', i))
        if i % 2 == 0: P.append((z+.2, 'h', i)); P.append((z-1.5, 'h', i)) if i == 0 else None
    for z, q, i in sorted(P, reverse=True):
        d = cam.z((0, 0, z)); ob = max(.0, min(.5, .95-d*.21))+min(.3, max(0, (d-8)*.05))
        if d < .75: continue
        if q == 'h': X, Y = cam.pt((1.95, 3.55, z)); s += mets(X, Y, 5.2/d, O(cornet(t, cri), 0) if not noirs else cornet(t, cri))
        elif q == 'r': X, Y = cam.pt((1.42, 0, z)); s += el(X, Y, 300/d, 26/d, NN, op=.5)+mets(X+tr_/d*2, Y, (2.9 if i % 2 else 3.0)/d, O(livre_images(0, i//2 % 2) if i % 2 else bouquet(t, i), ob*.45), 2.5*S(t*47+i)*cri)
        else:                                                    # tous du même pas ; à la sirène, un sursaut, puis ils s'en retournent
            f0 = i*.35; x = -1.95+av+.10*S(i*2.4); re = max(0, t-21.2); x -= 1.05*re+.12*rampe(21.05, 21.2, t); sg = -1 if t > 21.2 else 1
            if x < -3.3: continue
            ob = max(ob, 0 if noirs else rampe(-2.2, -3.1, x))                # il s'enfonce dans l'ombre du mur
            X, Y = cam.pt((x, 0, z)); s += el(X, Y, 480/d*.9, 30/d, NN, op=.45)+mets(X, Y, 1, g(f'scale({5.0/d*sg:.3f} {5.0/d:.3f})', O(bebe(f0+(x+1.95)*7.5, (VC, BC)[i % 2], (VE, BL)[i % 2]), ob)), -9*rampe(21.05, 21.15, t)*(1-rampe(21.2, 21.4, t)))
    if noirs: return s
    s += rais([(-10, -10), (420, -10), (-10, 700)], NN, .45)+rais([(1090, 900), (1090, 1400), (560, 1400)], NN, .4)+poussiere(t, 140, 960, 200, 1150, 26, VC if not nuit else BC)
    return s
def petales(t):
    """La nuit, les roses des coupes se défont."""
    cam = cam8(t); s = ''
    for i in range(12):
        q = t-(22.4+i*.13); z = Z9+((i*2) % 8)*1.32
        if q > 0 and cam.z((0, 0, z)) > .8:
            d = cam.z((0, 0, z)); q_ = min(1, q/1.3); a = cam.pt((1.42, .95, z)); b = cam.pt((1.0+(1.0*S(i*2.3)), .02, z-.35)); s += mets(mix(a[0], b[0], q_)+60/d*S(q_*7+i)*(1-q_), mix(a[1], b[1], q_**1.4), 1.6/d, noir(petale_(1, 6*q_+i if q_ < 1 else 0), .25, BL), 24*S(q_*6+i)*(1-q_))
    return s
def depart_petale():
    cam = cam8(23.15); z = Z9+2*1.32; return cam.pt((1.42, 1.0, z))
def jardin(t):
    if t > 22: return noir(couloir(t, 0, 1), .10)+petales(t)
    return couloir(t)
def sirene(t):
    """Deux éclats : la salle vire au blanc, tout devient noir."""
    k = max(rampe(21.04, 21.09, t)*(1-rampe(21.42, 21.5, t)), rampe(21.62, 21.68, t)*(1-rampe(21.92, 22.02, t))); s = noir(couloir(t, 1), .15)
    return couloir(t, 1, noirs=True) if k > .98 else s if k <= 0 else noir(s, k, VC)
def petale_(k, tour):
    from enfance import petale
    return petale(k, tour)


# ------------------------------------------------------------ 15 à 19 · il ne bouge plus de la place ; le monde change autour de lui
from plaine import plaine as maison


# ------------------------------------------------------------ 20-21 · une salle de spectacle à Londres : d'abord l'écran, puis la scène
MAMAN = 43.35
RANGS = ((905, .74, (110, 268, 424, 760, 918, 1076)), (1020, .98, (20, 226, 640, 846, 1052)), (1180, 1.36, (-30, 250, 742, 1020)), (1370, 1.9, (96, 500, 930)))
def public(t):
    s = ''; reg = rampe(44.95, 45.4, t)
    for r_, (y, k, X) in enumerate(RANGS):
        for i, x in enumerate(X):
            sg = 1 if x > 520 else -1; q = rampe(MAMAN+.10*(3-r_)+.03*i, MAMAN+.32+.10*(3-r_)+.03*i, t)*(1-rampe(44.9+.05*i, 45.35+.05*i, t)); Y = y-(x-540)*.05+(1-sort(41.55+.1*r_, 42.4+.1*r_, t))*760+3*S(t*2+i*1.3+r_)
            inc = -7*q+5*S(t*2.4+i*1.9+r_)*rampe(45.9, 46.4, t); ob = (.30, .44, .60, .76)[r_]; s += mets(x+sg*22*q*k, Y, k, g(f'scale({-sg} 1)', noir(habitant(q, (VE, BC, VC, VE)[r_], (VF, BL, VE, VF)[r_], inc, 5*q, bas=600, chev=(NN, BL)), ob)))
    return s
def rideau(x0, x1, y1, t, sg=1):
    s = p(f'M{x0} -10H{x1}V{y1}H{x0}Z', VN); n = 7; w = (x1-x0)/n
    for i in range(n): x = x0+i*w; d = 5*S(t*1.1+i); s += p(f'M{x:.0f} -10H{x+w*.55:.0f}Q{x+w*.7+d:.0f} {y1*.5:.0f} {x+w*.5:.0f} {y1}H{x+w*.06:.0f}Q{x-w*.05+d:.0f} {y1*.5:.0f} {x:.0f} -10Z', NO)+tr(f'M{x+w*.62:.0f} -10Q{x+w*.8+d:.0f} {y1*.5:.0f} {x+w*.58:.0f} {y1-8}', VF, 3)
    return s
def bocal(t):
    """John sous verre, au bout d'un câble."""
    s = tr('M0 -640V-2400', BF, 7)+el(0, -664, 26, 26, 'none', BF, 8)+rect(-64, -644, 128, 30, VN)+rect(-64, -644, 50, 30, VE); V = 'M-214 0V-420C-214 -560 -120 -630 0 -630C120 -630 214 -560 214 -420V0Z'
    s += p(V, VF, op=.55)+clip(V, p('M70 -640H230V10H120Z', VN, op=.5)+p('M-230 -200L230 -470V-330L-230 -60Z', VC, op=.22))+mets(0, -26, 1.02, john_fig(1, 2, NN, PC, BL, t=t, dx=-3))
    return s+clip(V, p('M-176 -80V-410C-176 -500 -140 -556 -92 -582L-72 -556C-118 -526 -140 -484 -140 -410V-80Z', PC, op=.9)+rect(160, -400, 12, 300, VC))+tr(V, VC, 7)+p('M-244 -30H244V26H-244Z', NO)+p('M-244 -30H244V-18H-244Z', VC)+tr(''.join(f'M{x} -4V16' for x in range(-220, 230, 40)), BF, 5)
JX = 540
def ecran(t, cloche=True):
    """20 : l'image de la mère et de l'enfant n'est plus qu'un film. 21 : le rideau se ferme sur le film et se rouvre sur la curiosité, déjà en train de descendre."""
    k = douce(41.35, 42.25, t); ferme = rampe(43.98, 44.72, t)*(1-rampe(44.76, 45.72, t)); av = t < 44.74; s = fond(NN); sx = mix(1, .60, k); cx, cy = 540, mix(680, 470, k); e = rampe(0, .30, k)      # on recule droit : le centre ne bouge pas, le bord de l'écran entre par les bords du cadre
    of = mix(mix(690, 338, k), -8, ferme); pans = rideau(-146, 540-of, 860, t)+rideau(540+of, 1226, 860, t)+rect(-10, 0, 1700, 40, NN)
    s += rect(-10, 846, 1700, 14, VF)+rect(-10, 860, 1700, 90, NO)+lattes(862, 540, NN, 110, 3, 950, 4, 0)+rect(-10, 950, 1700, 460, NN)
    xb, yh, yb = 30*(1-e), mix(-60, 78, e), mix(1420, 1210, e); Q = f'M{-xb:.1f} {yh:.1f}H{1080+xb:.1f}V{yb:.1f}H{-xb:.1f}Z'; T = f'translate({cx:.1f} {cy:.1f}) scale({sx:.4f}) translate(-540 -{mix(680, 640, k):.1f})'
    lum = ''
    if av:
        im = clip(Q, maison(t)); n = 0; bd = tr(Q, NN, 34)+tr(f'M{-xb-14:.1f} {yh-14:.1f}H{1094+xb:.1f}V{yb+14:.1f}H{-xb-14:.1f}Z', VF, 7)
        s += g(T, p(f'M{-xb-24:.1f} {yh-24:.1f}H{1104+xb:.1f}V{yb+24:.1f}H{-xb-24:.1f}Z', NN)+im+bd) if k > .001 else maison(t)
        L = k*(1-ferme)
        if L > .02: lum = rais([(1010, -30), (1040, -30), (900, 800), (236, 836), (222, 130)], VC, .10*L)+rais([(1016, -30), (1034, -30), (880, 520), (240, 540), (232, 300)], PC, .09*L)+poussiere(t, 380, 960, 40, 620, 22, PC, 9)
    else:
        u = t-44.85; o = rampe(44.6, 45.0, t); d_ = distance(t, 44.4, 46.05, 1, .3, 1.0); y = mix(250, 890, d_); a = 1.6*(1-d_)*S(u*3.4); jx = JX; w = 14*S(t*1.6)
        s += rais([(630, -20), (710, -20), (940+w, 900), (190+w, 900)], VC, .16*o)+rais([(646, -20), (694, -20), (810+w, 900), (310+w, 900)], PC, .20*o)+el(jx+w, 900, 380, 42, VE, op=.75*o)+el(jx+w, 900, 270, 28, PC, op=.85*o)
        s += p(poly([(jx-50, 905), (jx+50, 905), (jx-190, 950), (jx-360, 950)]), NN, op=o*rampe(45.6, 46.0, t))
        s += (g(f'translate({jx} {y:.1f}) rotate({a:.2f} 0 -900) scale(.98)', bocal(t)) if cloche else '')+poussiere(t, 380, 900, 60, 850, 24, PC, 12)
    return s+(pans if k > .001 else '')+lum+(public(t) if t > 41.5 and cloche else '')
def londres(t): return ecran(t)


# ------------------------------------------------------------ 22-23 · la nuit, une longue salle de lits ; puis la porte s'ouvre sur eux
def lit(t, cl, so):
    """Le lit de fer, elle, le drap en colline. so : son souffle, 1 puis 0."""
    r = 13*S(t*2.6)*so; s = tr('M985 1190V650C985 600 1066 600 1066 650V1190M985 760H1066M1012 650V1000M1039 650V1000', NN, 17)+tr('M992 760V660C994 622 1052 622 1060 660', cl(VF, BF), 4)+tr('M76 1190V880C76 846 130 846 130 880V1190M76 940H130', NN, 17)+tr('M84 960V886C90 866 116 866 122 886', cl(VF, BF), 4)
    s += rect(80, 1080, 960, 40, NN)+rect(80, 1000, 940, 92, cl(PF, BC))+tr('M90 1030H1000', cl(PN, BL), 4)
    s += p(forme([(760, 1004), (756, 930), (800, 896), (900, 890), (985, 906), (996, 960), (980, 1008)]), cl(PC, VC))+p(forme([(790, 1004), (850, 960), (930, 950), (990, 966), (984, 1008)]), cl(PF, VE))+tr('M920 902Q950 916 962 938M800 914Q786 930 784 952', cl(PN, VF), 3)
    s += p(forme([(842, 938), (850, 890), (884, 862), (930, 866), (956, 900), (950, 942), (905, 958)]), NO)+el(962, 936, 32, 26, NO)+tr('M872 880Q910 872 938 906M876 900Q900 898 916 928', BF, 3)
    s += p('M764 948C778 930 790 918 796 900C800 886 812 878 822 874L828 856L842 866C856 860 878 864 890 876C900 900 890 934 860 946C830 956 800 960 764 962Z', cl(PEAU, VC))+p('M764 962C800 960 830 956 860 946C886 936 898 910 892 884C880 912 850 930 800 940Z', cl(PEAUF, VE))+tr('M848 880Q858 888 866 884', NO, 5)+tr('M806 896Q812 900 818 896', PEAUF, 5)
    D = f'M70 1096V1000C120 {940-r*.2:.0f} 170 900 220 {902-r*.3:.0f}C300 {906-r*.4:.0f} 380 {936-r*.6:.0f} 470 {916-r:.0f}C560 {880-r*1.5:.0f} 640 {862-r*1.7:.0f} 700 {880-r*1.2:.0f}C750 {898-r*.5:.0f} 800 930 812 962L806 1010C760 1030 740 1060 760 1128H70Z'
    pl = p(f'M220 902C260 980 230 1060 250 1130H150C160 1040 170 960 220 902ZM470 {916-r:.0f}C450 1000 500 1060 480 1130H380C420 1050 430 980 470 {916-r:.0f}ZM700 {880-r:.0f}C700 960 660 1040 690 1130H600C610 1040 650 940 700 {880-r:.0f}Z', cl(PF, VE))
    return s+p(D, cl(PC, VC))+clip(D, pl+tr(f'M300 950Q320 1030 300 1120M340 960Q352 1040 344 1120M540 {930-r:.0f}Q556 1030 540 1120M580 {920-r:.0f}Q600 1010 582 1120M740 940Q720 1000 728 1090M120 990Q110 1050 118 1100', cl(PN, VF), 3))+p('M812 962L806 1010C790 1016 770 1026 762 1040C740 1000 760 940 780 920C796 930 808 944 812 962Z', cl(PC, VC))
CORPS = [(-112, 0, 1), (-118, -16), (-74, -26), (-92, -62), (-98, -128), (-74, -190), (-34, -226), (4, -232), (40, -212), (92, -196), (140, -192), (142, -172), (84, -164), (40, -146), (34, -96), (56, -40), (62, 0, 1)]
def agenou(t, lum=BC, pen=0.):
    """À genoux contre le lit, le manteau jusqu'au sol, la tête sur son bras."""
    sg = 2.0*S(t*15)*rampe(50.9, 51.2, t); s = bord(poly(lissage(CORPS, 8)), NN, lum, -4, 5)
    s += p('M-26 -222Q8 -206 44 -224L48 -206Q10 -186 -34 -204Z', BC)+p('M-22 -212L-46 -196L-58 -118L-38 -112L-24 -186Z', BC)+tr('M-54 -138L-34 -132M-55 -126L-36 -121', BN, 4)+tr('M-56 -116l-2 13M-50 -114l-1 13M-44 -112v13', BC, 3)
    return s+tete_j(16, -224, .95, NN, lum, 1, 26+20*pen+sg, dx=-3)
def fenetre(t):
    fin = rampe(49.1, 50.5, t); cl = lambda a, b: teinte(a, b, fin); ym = mix(250, 470, douce(48.4, 50.6, t))
    V = 'M70 700V260C70 120 150 50 236 50S402 120 402 260V700Z'; s = p('M44 720V256C44 104 134 22 236 22S428 104 428 256V720Z', NN)+tr('M44 720V256C44 104 134 22 236 22S428 104 428 256V720', cl(VF, BF), 6)
    s += clip(V, fond(cl(BL, BN))+p('M0 560C120 500 260 600 500 520V900H0Z', cl(BF, NO))+disque(262, ym, 104, cl(PC, VC), cl(BC, BF))+rainure(262, ym, 104, cl(PF, VE)))+tr('M236 50V700M70 300H402M70 500H402', NN, 13)+rect(24, 700, 424, 24, cl(VF, BF))
    return s
def chambre(t):
    fin = rampe(49.1, 50.5, t); so = 1-rampe(48.9, 49.8, t); cl = lambda a, b: teinte(a, b, fin); pr = douce(50.72, 51.5, t); s = fond(NN)
    s += raies(-20, 1100, -10, 930, 64, NO)+traits(6, 0, 1080, 40, 860, 40, BN, (24, 90), 90, 3)
    # les autres lits, au fond, à peine visibles ; des lampes éteintes
    s += rect(-10, 850, 1100, 10, BN)+''.join(mets(x, 868, k, tr('M-150 0V-86M150 0V-150M-150 -60H150', BF, 9)+p('M-150 -60C-110 -100 -40 -84 20 -92C70 -98 96 -76 110 -62L150 -60V-34H-150Z', BN)+el(112, -84, 22, 18, NN)) for x, k in ((470, .52), (690, .52), (910, .52)))
    s += ''.join(tr(f'M{x} -10V{y}', NO, 6)+p(f'M{x-46} {y+36}Q{x-40} {y} {x} {y}Q{x+40} {y} {x+46} {y+36}Z', BN)+tr(f'M{x-46} {y+36}H{x+46}', BF, 4) for x, y in ((520, 190), (760, 190), (1000, 190)))
    s += fenetre(t)                                              # à gauche, et sa lumière couchée jusqu'à nous
    s += rect(-10, 930, 1100, 480, NO)+lattes(932, 240, NN, 190, 3.6, w=5, joints=12)
    lo = mix(.24, .10, fin); s += rais([(70, 120), (402, 60), (1180, 1400), (330, 1400), (70, 700)], VC, lo)+rais([(236, 120), (402, 120), (1100, 1230), (760, 1400)], VC, lo*.7)+poussiere(t, 260, 900, 200, 1100, 24, cl(VC, BC), 7)
    s += el(610, 1262, 470, 26, NN)
    if pr > 0:                                                   # la porte : ils sont là, tous, et ils ne comprennent pas
        w = 250*pr; x1 = 1040; s += rect(x1-w-16, 392, w+32, 560, VN)+rect(x1-w, 408, w, 544, PC)
        s += clip(f'M{x1-w:.0f} 408H{x1}V956H{x1-w:.0f}Z', ''.join(mets(x, 960, k, g(f'scale({f} 1)', noir(debout(BL, BF, 0, a), .62))) for x, k, f, a in [(x, k, f, (16*rampe(51.65+.05*i, 51.95+.05*i, t)-29*rampe(52.08+.05*i, 52.4+.05*i, t))*f) for i, (x, k, f) in enumerate(((842, .50, 1), (1004, .52, 1), (922, .46, 1)))]))
        s += rais([(x1-w, 954), (x1, 954), (1000, 1400), (1000-w*3.4, 1400)], PC, .55)
    s += mets(110, 330, .78, lit(t, cl, so)+mets(676, 1214, 1.26, agenou(t, cl(BC, BL) if pr < .4 else PC, rampe(49.3, 50.2, t))))
    s += rais([(-10, -10), (60, -10), (-10, 700)], NN, .5)+rais([(1100, 1060), (1100, 1400), (560, 1400)], NN, .35*(1-pr))
    if t > 50.8:                                                 # tout près, deux nuques
        for i, (x, y, kk, sg) in enumerate(((66, 1290, 2.5, 1), (420, 1420, 1.9, 1))):
            q = sort(50.95+.12*i, 51.6+.12*i, t); a = 14*rampe(51.75+.08*i, 52.0+.08*i, t)-26*rampe(52.1, 52.42, t); s += mets(x-(1-q)*620, y+3*S(t*2+i)-16*abs(S(PI*1.4*(t-50.95-.12*i)))*(1-rampe(.75, 1, q)), kk, noir(habitant(0, VE, VF, a, bas=420, chev=(NN, BL)), .66))
    return s
def deuil(t): z = 1+.045*_f(48.0, 52.6, t); return g(f'translate(600 900) scale({z:.4f}) translate(-600 -900)', chambre(t))
CF22 = (46.90, 48.60)
def cloche_fenetre(t):
    """21 → 22 : une seule caméra glisse vers la droite et vers le bas, du théâtre à la chambre ; la cloche de verre, portée par ce mouvement, devient la fenêtre, même arche."""
    q = douce(*CF22, t); z = 1+.045*_f(48.0, 52.6, t); Z = lambda x, y: (600+(x-600)*z, 900+(y-900)*z); op = lambda o, svg: f'<g opacity="{o:.3f}">{svg}</g>' if o > .002 else ''
    D, W = (JX-214*.98, 890-630*.98, JX+214*.98, 890), (*Z(70, 50), *Z(402, 700)); x0, y0, x1, y1 = (mix(a, b, q) for a, b in zip(D, W)); c = lambda B: ((B[0]+B[2])/2, (B[1]+B[3])/2); (dx, dy), (wx, wy), (nx, ny) = c(D), c(W), c((x0, y0, x1, y1))
    dans = lambda a, b, e, d, svg: g(f'translate({x0:.2f} {y0:.2f}) scale({(x1-x0)/(e-a):.5f} {(y1-y0)/(d-b):.5f}) translate({-a} {-b})', svg)
    th, ch = 1-rampe(47.05, 47.95, t), rampe(47.40, 48.45, t); s = fond(NN)
    if ch > 0: s += g(f'translate({nx-wx:.2f} {ny-wy:.2f})', noir(deuil(t), 1-ch))
    if th > 0: s = noir(s, th)+op(th, g(f'translate({nx-dx:.2f} {ny-dy:.2f})', ecran(t, False)))
    s += op(rampe(47.10, 47.75, t)*(1-rampe(48.35, 48.75, t)), dans(70, 50, 402, 700, fenetre(t)))+op(1-rampe(47.35, 48.05, t), dans(-214, -630, 214, 0, bocal(t)))
    return s+(op(th, g(f'translate({nx-dx:.2f} {ny-dy+820*rampe(46.90, 47.95, t):.2f})', public(t))) if th > 0 else '')


# ------------------------------------------------------------ 25 · la caméra passe par-dessus son épaule, franchit la fenêtre et tombe avec les comprimés
import pilotes as PI_
VX25, VY25, RD25 = 540, 565, 90
def z25(t): return .15*rampe(54.9, 55.8, t)+8.85*douce(55.48, 57.12, t)
def boite25(t):
    """24 → 25 : un seul mouvement, du comptoir au fond de la cour ; le comprimé de l'étiquette ne s'arrête qu'une fois devenu le rond clair. (avancée, x, y, rayon)"""
    q = distance(t, 54.15, 55.95, 1, .7, 1.0); return q, mix(690-30*1.05, VX25, q), mix(1080-13*1.05, VY25, q), zoom(24*1.05, r25(max(t, 55.2)), q)
def gouffre(t):
    cam = Cam((.10*S(t*1.3), 0, z25(t)), 0, 0, f=1000, cx=VX25, cy=VY25, roulis=5*(1-rampe(55.3, 57.1, t))); zc = cam.o[2]; s = fond(NN); Z = 35; X_, Y0, Y1 = 3.1, -4.4, 4.4; n0 = max(.5, zc+.25)
    s += cam.flanc(-X_, Y0, Y1, n0, Z, BN)+cam.flanc(X_, Y0, Y1, n0, Z, NO)+cam.plat(-X_, X_, Y1, n0, Z, '#0f1930')+cam.plat(-X_, X_, Y0, n0, Z, '#13264c')
    for i in range(30, -1, -1):
        z = 1.0+i*1.12; z1 = z+.62; r = random.Random(i*7+4)
        if z1 < zc+.2: continue
        for j in range(5):
            y = -3.9+j*1.65; q = r.random(); s += cam.flanc(-X_+.01, y, y+1.05, z, z1, BL if q < .07 else NN)+cam.flanc(X_-.01, y, y+1.05, z, z1, VF if .9 < q else NN)
            if z-zc < 8: s += cam.flanc(-X_+.02, y+.49, y+.56, z, z1, BN)+cam.flanc(X_-.02, y+.49, y+.56, z, z1, NO)
        for j in range(4):
            x = -2.75+j*1.5; q = r.random(); s += cam.plat(x, x+1.0, Y1-.01, z, z1, BF if q < .1 else NN)+cam.plat(x, x+1.0, Y0+.01, z, z1, PF if q > .95 else NN)
        zz = z1+.16; s += cam.flanc(-X_+.03, Y0, Y1, zz, zz+.07, BL)+cam.flanc(X_-.03, Y0, Y1, zz, zz+.07, BF)+cam.plat(-X_, X_, Y1-.03, zz, zz+.07, BF)+cam.plat(-X_, X_, Y0+.03, zz, zz+.07, BL)
    s += cam.cote(-X_, X_, Y0, Y1, Z, NN)+cour(t); R = r25(t)
    for i in range(46): a = i*2.39996+.1*S(t+i); q = R*.86*math.sqrt((i+.5)/46); s += el(round(VX25+q*C(a), 1), round(VY25+q*S(a), 1), R*.04, R*.04, (NN, BF, VF)[i % 3], op=1-rampe(56.7, 57.0, t))
    return s
def r25(t): return RD25*26/(35-z25(t))
def cour(t): R = r25(t); return el(VX25, VY25, R*1.45, R*1.45, '#1d5a63')+el(VX25, VY25, R*1.2, R*1.2, VE)+el(VX25, VY25, R, R, PC)
def vide(t):
    q, x, y, R = boite25(t); s = _vide(t); return g(f'translate({x:.2f} {y:.2f}) scale({R/r25(t):.5f}) translate({-VX25} {-VY25})', s) if q < 1 else s
def _vide(t):
    ent = 1-rampe(55.2, 55.46, t); ext = rampe(56.8, 57.14, t); s = noir(gouffre(t), max(ent, ext))+(el(VX25, VY25, r25(t), r25(t), PC, op=1-rampe(55.34, 55.6, t)) if t < 55.6 else '')+(noir(el(VX25, VY25, r25(t)*1.45, r25(t)*1.45, '#1d5a63')+el(VX25, VY25, r25(t)*1.2, r25(t)*1.2, VE), ext)+el(VX25, VY25, r25(t), r25(t), PC) if ext > 0 else ''); zc = z25(t); cam = Cam((0, 0, zc), 0, 0, f=1000, cx=VX25, cy=VY25); L = []
    for i, c in enumerate(PI_.PLUIE):                            # ils partent de derrière lui et tombent plus vite que nous
        t0 = 55.02+(c['t0']-54.92)*.62; u = t-t0
        if u < 0: continue
        z = 1.55+1.6*u+11*u*u; k = min(1, u/.9); a = i*2.39996; q = np.array([mix(.42*C(a), (.5+.75*(i % 5)/4)*C(a), k), mix(-.62, (.5+.75*(i % 5)/4)*S(a)*.9, k), z]); n = np.array([C(c['a']+c['w']*u), .5*c['b']+.4, S(c['a']+c['w']*u)])
        if zc+.5 < z < 34: L.append((z, q, n))
    L.sort(key=lambda x: -x[0]); s += noir(''.join(comprime(cam, q, n, .105*(1-.97*ext), .34, (PC, PF, PN)) for z, q, n in L), ent)
    # la fenêtre et lui, d'un seul bloc noir, que nous dépassons
    if zc < 1.2:
        e = 1.35/(1.35-zc); F = p('M-900 -900H2000V2300H-900ZM96 74V1210H984V74Z', NN).replace('<path ', '<path fill-rule="evenodd" ')+tr('M96 74V1210H984V74Z', BC, 7)+p('M40 1206H1040V1262H40Z', NO)+p('M40 1206H1040V1216H40Z', VC)
        s += g(f'translate({VX25} {VY25}) scale({e:.4f}) translate({-VX25} {-VY25})', noir(F+mets(540, 1960+5*S(t*3), 2.5, john_fig(1, 9+7*S(t*5), NN, PC, t=t, dx=0, dy=3, relief=1)), ent))
    return s
def pastille_(*a, **k):
    from suite import pastille
    return pastille(*a, **k)


# ------------------------------------------------------------ 26 à 28 · une seule salle immense ; on finit derrière John, qui cache le disque
ZF, XJ, ZJ, ZG = 22., 0., 13.2, 11.9
def cam26(t):
    """Une seule marche, lente, qui ne s'arrête que dans son dos."""
    q = _f(56.9, 64.25, t); z = -4+16.35*(q*q*(3-2*q)); x = XJ*douce(60.2, 63.0, t); return Cam((x, mix(1.9, 1.12, douce(60.2, 63.2, t)), z), 0, 0, f=1000)
def administrateur(cam, t):
    """Assis derrière son bureau, noir contre la baie ; il ouvre les bras."""
    o = rampe(59.2, 59.9, t)*(1-rampe(61.0, 61.4, t)); m = .06*S(t*3.1)*o; z = ZF-3; F = lambda P, c, dz=0: cam.face([(x, y, z+dz) for x, y in P], c)
    s = F(lissage([(-.62, .9, 1), (-.62, 1.62), (-.50, 1.94), (-.16, 2.06), (.16, 2.06), (.50, 1.94), (.62, 1.62), (.62, .9, 1)], 8), NN)+F(lissage([(-.13, 2.0), (-.15, 2.16), (-.27, 2.32), (-.27, 2.56), (-.14, 2.74), (.14, 2.74), (.27, 2.56), (.27, 2.32), (.15, 2.16), (.13, 2.0)], 8), NN)
    s += F([(-.09, 2.0), (.09, 2.0), (0, 1.62)], VC, -.02)+F([(-.03, 1.98), (.03, 1.98), (.05, 1.70), (0, 1.62), (-.05, 1.70)], BL, -.03)
    for sg in (-1, 1):
        c, h = (sg*mix(.74, 1.02, o), mix(1.18, 1.42, o)), (sg*mix(.40, 1.52, o), mix(1.16, 1.98+m, o)); k = 1000/cam.z((0, 1, z))
        s += fil([cam.pt((sg*.50, 1.80, z)), cam.pt((*c, z)), cam.pt((*h, z))], NN, .25*k)+el(*cam.pt((*h, z)), .12*k, .12*k, PEAU)
    s += cam.cote(-2.5, 2.5, 0, 1.12, z-.8, BN)+cam.cote(-2.7, 2.7, 1.0, 1.16, z-.85, VE)+cam.cote(-2.3, -.15, .15, .86, z-.81, NO)+cam.cote(.15, 2.3, .15, .86, z-.81, NO)
    return s
def lancette(w, h, z, y0=0., n=16):
    """Une ouverture en ogive : w demi-largeur, h naissance de l'arc."""
    a = np.linspace(0, PI/3, n); D = [(-w+2*w*C(q), h+2*w*S(q), z) for q in a]; return [(w, y0, z)]+D+[(-x, y, z) for x, y, z in D[::-1]]+[(-w, y0, z)]
def vitrail(cam, t, or_, ec):
    """Une verrière immense : le disque au centre, des éclats de verre tout autour, sertis de plomb."""
    d = ZF-cam.o[2]; R = (2.35, 3.0, 3.9, 5.1, 6.7, 8.8, 11.6); n = 20; q = lambda ro, a: cam.pt((ro*C(a), 4.9+ro*S(a), ZF)); s = fond(NN); jour = ((VC, VE, '#a5d0c3'), (VE, BC, VC), (VF, BC, VE), (BL, VF, BC), (BF, VF, BL), (BN, BF, VF)); nuit = ((BC, BL, BC), (BL, BF, BC), (BF, BL, BN), (BN, BF, BL), (BN, NO, BF), (NO, BN, BN))
    for k in range(6):
        m = n*(1 if k < 2 else 2); de = PI/m*(k % 2)
        for i in range(m):
            a, b = 2*PI*i/m+de, 2*PI*(i+1)/m+de; j = (i*7+k*3+(i*i) % 5) % 3; c = teinte(teinte(jour[k][j], nuit[k][j], or_), PC, ec*.8); c = teinte(c, PC, .16*max(0, S(t*1.1+i*1.7+k))*(1-or_)); s += p(poly([q(R[k], a), q(R[k], (a+b)/2), q(R[k], b), q(R[k+1], b), q(R[k+1], (a+b)/2), q(R[k+1], a)]), c, NN, max(1.5, 52/d*(1.15 if k % 2 else .8)))
    X, Y = q(0, 0); dq = el(X, Y, 1000*2.35/d, 1000*2.35/d, PC); s += (fige(dq) if t < 58.5 else dq)+''.join(el(X, Y, 1000*ro/d, 1000*ro/d, 'none', NN, 95/d) for ro in (R[2], R[4]))
    return s
def dalles(cam, za, n, c, or_=0., veines=False):
    """Un sol poli où la lumière du fond se couche, carreau par carreau. veines : un peu de matière dans la pierre."""
    z0 = cam.o[2]; zf = za+n*1.05; s = ''; hy = cam.pt((0, 0, zf))[1]
    for q in range(n):
        z = za+q*1.05
        if z+1.05 < z0+.2: continue
        for i in range(-5, 6):
            j = (i*7+q*3+(i*i+q) % 5) % 4; a, b = (VC, BC) if i == 0 else ((VE, VC, BC, VE)[j], (BC, BL, BL, BC)[j]) if abs(i) < 3 else ((VF, BL, BF, VF)[j], (BF, BN, BL, BF)[j]); op = (.78 if i == 0 else .62 if abs(i) < 3 else .5)*(1-.35*or_)
            s += cam.face([(i*.70-.35, .02, z), (i*.70+.35, .02, z), (i*.70+.35, .02, z+1.05), (i*.70-.35, .02, z+1.05)], c(a, b), op=op)
            if veines and z0+1.2 < z < z0+9:
                R = random.Random(q*31+i*7); x0 = i*.70-.35; w = 2.6*2.4/(z-z0)
                for _ in range(3):
                    x1, zz, dx = x0+R.uniform(.04, .3), z+R.uniform(.1, .9), R.uniform(.12, .34); s += fil([cam.pt((x1, .024, zz)), cam.pt((x1+dx*.5, .024, zz+R.uniform(-.05, .05))), cam.pt((x1+dx, .024, zz+R.uniform(-.09, .09)))], teinte(c(a, b), NN if _ else PC, .38), max(1.2, w), .8)
                if R.random() < .3: X, Y = cam.pt((x0+R.uniform(.1, .6), .024, z+R.uniform(.2, .8))); s += el(round(X, 1), round(Y, 1), 9*2.4/(z-z0), 2.6*2.4/(z-z0), teinte(c(a, b), NN, .3), op=.7)
    lig = lambda x: cam.face([(x-.018, .025, max(z0+.3, za)), (x+.018, .025, max(z0+.3, za)), (x+.018, .025, zf), (x-.018, .025, zf)], NN)
    return s+''.join(lig((.35+.70*i)*sg) for i in range(6) for sg in (-1, 1))+''.join(cam.plat(-6, 6, .03, za+i*1.05, za+i*1.05+.045, NN) for i in range(n+1))
def travee(cam, z, c, fond_=0.):
    """Une ogive : son épaisseur, sa face, ses colonnettes, ses bagues, son socle."""
    O = lambda w, h, z, y0=0.: poly(cam.pol(lancette(w, h, z, y0))); d = z-cam.o[2]; f = min(1, max(0, (d-4)/16)); face = teinte(NN, '#152347', f); A = ''; L = c(teinte(BL, VE, f), BL)
    for zz, w, col in ((z+.9, 3.92, c(BF, BN)), (z+.45, 4.06, teinte(NN, BN, .5)), (z, 4.2, face)): yb = cam.pt((0, 0, zz))[1]; A += p(poly([(-3000, -3000), (4000, -3000), (4000, yb), (-3000, yb)])+O(w, 8.6, zz, 0), col).replace('<path ', '<path fill-rule="evenodd" ')
    A += tr(O(4.2, 8.6, z-.01, -3), L, max(1.6, 26/d))+tr(O(4.42, 8.6, z-.01, -3), teinte(face, BF, .8), max(1, 11/d))
    fin = teinte(face, BF, .75)
    for sg in (-1, 1):
        for x, w in ((4.62, .03), (4.80, .05), (5.02, .03), (5.6, .04), (6.4, .04)): A += cam.cote(*sorted((sg*x, sg*(x+w))), 0, 40, z-.01, fin)
        for y, h in ((1.05, .09), (1.22, .04), (4.4, .07), (4.55, .035), (8.45, .16), (8.7, .06)):           # bagues et chapiteau
            A += cam.cote(*sorted((sg*4.2, sg*5.1)), y, y+h, z-.02, teinte(face, BL, .55 if h > .05 else .4))
        A += cam.cote(*sorted((sg*4.12, sg*5.2)), 0, .55, z-.03, teinte(face, NN, .4))+cam.cote(*sorted((sg*4.12, sg*5.2)), .50, .56, z-.04, teinte(BF, VE, .5*f))
        if d < 12:
            R = random.Random(int(z*10)+sg)
            for _ in range(7): x, y = sg*R.uniform(4.7, 6.2), R.uniform(1.4, 7.5); a, b = cam.pt((x, y, z-.02)), cam.pt((x, y+R.uniform(.25, .9), z-.02)); A += fil([a, b], fin, max(1.2, 9/d), .8)
    yb = cam.pt((0, 0, z))[1]; return clip(f'M-3000 -3000H4000V{yb+1:.1f}H-3000Z', A)
def salle26(t):
    """Une nef : des ogives noires à perte de vue, une verrière au fond, sa lumière en couleurs sur le sol."""
    cam = cam26(t); z0 = cam.o[2]; or_ = rampe(62.0, 63.0, t); s = fond(NN); c = lambda a, b: teinte(a, b, or_); ec = max([0]+[math.exp(-(t-a)*7) for a in (63.0, 63.22) if t >= a])
    s += cam.cote(-9, 9, 0, 34, ZF, '#0f1a35'); O = lambda w, h, z, y0=0.: poly(cam.pol(lancette(w, h, z, y0))); s += p(O(4.35, 6.2, ZF-.02, .7), NN)+tr(O(4.22, 6.2, ZF-.03, .8), c(VF, BL), 150/(ZF-z0))+clip(O(4.0, 6.2, ZF-.04, 1.0), vitrail(cam, t, or_, ec))
    s += cam.cote(-.10, .10, 1.0, 2.6, ZF-.05, NN)+''.join(cam.cote(x-.06, x+.06, 1.0, 4.9-math.sqrt(max(0, 2.35**2-x*x))-.02, ZF-.05, NN) for x in (-1.9, 1.9))
    # le sol poli : la verrière s'y couche en bandes de couleur
    s += cam.plat(-6, 6, 0, z0, ZF, NN)+cam.plat(-3.7, 3.7, .01, z0, ZF, c('#132a44', NO))
    s += dalles(cam, -5, 26, c, or_)
    s += cam.face([(-1.9, .04, ZF), (1.9, .04, ZF), (1.1, .04, z0), (-1.1, .04, z0)], PC, op=.16)
    s += administrateur(cam, t)
    F = [(-5.2+i*2.9, 'arc', i) for i in range(9, -1, -1)]+[(ZG, 'garde', sg) for sg in (-1, 1)]+[(ZJ, 'john', 0)]; lj = c(VC, PC)      # ils ne bougent pas : c'est nous qui venons
    for z, q, i in sorted(F, reverse=True, key=lambda e: e[0]):
        d = z-z0
        if d < .45: continue
        if q == 'arc':                                           # une travée : l'épaisseur, la face, un filet de lumière
            s += travee(cam, z, c)
        elif q == 'garde':
            X, Y = cam.pt((i*1.28, .02, z)); kg = 1000*.00198/d; s += el(X, Y, 190*kg, 24*kg, NN, op=.45)+mets(X, Y, kg, g(f'scale({-i} 1)', debout(c(VF, BF), VN, 0, 2.5*S(t*1.4+i))))
        else:
            s += poussiere(t, 200, 880, 120, 1150, 22, c(VC, BC), 15); X, Y = cam.pt((0, .02, z)); k = 1000*1.78/420/d; vt = 7*S(t*3)+9*or_; J = lissage(john(1, vt), 8)
            s += p(poly([(X+x*k*(1+.25*(-y/420)), Y+(-y/420)*k*600) for x, y in J]), NN)+mets(X, Y, k, john_fig(1, vt, NN, lj, t=t, dy=4 if k < 1.4 else 3))
    return s


# ------------------------------------------------------------ 34 à 36 · la porte est ouverte, il n'y a personne, la lumière s'éteint ; le soleil était le comprimé
def envolee(t, scene):
    """34 et 35 · la lumière de sa porte s'éteint ; on se tourne vers le soleil, et il ne reste que lui."""
    k = douce(74.15, 75.75, t); zi = 1+.011*(t-64.66); z = zoom(1, 1.875/zi, k); SX, SY = 540-290*zi, 800+(mix(540, 690, rampe(71, 75.4, t))-800)*zi; scene = (g(f'translate({2*(540-549*zi):.2f} 0) scale(-1 1)', re.sub(r'<ellipse cx="250"[^>]*>', '', scene)) if k > .2 else '')+scene; s = g(f'translate(540 {mix(680, 552, k):.2f}) scale({z:.4f}) translate({-mix(540, SX, k):.2f} {-mix(680, SY, k):.2f})', scene)
    m = rampe(75.4, 75.98, t); s = noir(s, m); s += el(540+(SX-mix(540, SX, k))*z, mix(680, 552, k)+(SY-mix(680, SY, k))*z, 112*zi*z, 112*zi*z, PC) if m > 0 else ''      # exactement sur le soleil, tant qu'il bouge encore
    return s
def offre(t):
    """36 · le soleil était le comprimé. Il se pose sur un comptoir, sous une lampe, à côté d'un verre d'eau ; en face, quelqu'un sans visage attend."""
    u = t-76.02; k = rampe(76.02, 76.55, t); po = sort(76.05, 76.75, t); tour = 1.13*rampe(76.05, 76.7, t); s = fond(NN); b = 2.2*S(t*1.3); z = 1+.05*_f(76, 79, t)
    f = raies(-20, 1100, -10, 900, 66, NO)+traits(9, 0, 1080, 40, 860, 40, '#1a2745', (24, 90), 90, 3)
    # les étagères du fond : les flacons du début, dans le noir
    for y in (330, 640): f += ''.join(mets(x, y, .36, noir(flacon(t, .5, .86, i % 2, 1, i, False), .58)) for i, x in enumerate(range(60, 1080, 120)) if not 330 < x < 750)+rect(-10, y-2, 330, 12, VN)+rect(770, y-2, 330, 12, VN)
    f += mets(540, 640, 1.42, noir(habitant(0, VE, VF, 2*S(t*1.4), bas=500, chev=(NN, BF)), .72))
    f += tr('M540 -10V96', NO, 8)+rais([(470+b, 150), (610+b, 150), (1010, 1010), (70, 1010)], VC, .13)+rais([(490+b, 150), (590+b, 150), (830, 1010), (250, 1010)], PC, .13)+p(f'M{408+b} 160Q{420+b} 90 {540+b} 84Q{660+b} 90 {672+b} 160Z', VN)+p(f'M{408+b} 160Q{420+b} 90 {540+b} 84L{530+b} 160Z', VF)+el(540+b, 160, 132, 14, PC)
    # le comptoir
    f += p('M-10 930H1100V1400H-10Z', NN)+p('M-10 930H1100V944H-10Z', VF)+p('M-10 944H1100V1290H-10Z', NO)+traits(12, 0, 1000, 960, 1280, 30, '#22305a', (80, 240), 0, 4)+el(540, 1090, 470, 120, VN)+el(540, 1090, 350, 86, VF)+p('M-10 1290H1100V1308H-10Z', BF)+raies(-10, 1100, 1308, 1400, 120, NO, .9)
    f += el(560, 1150, 250, 44, NN, op=.55)
    g_ = p('M742 850L760 1096Q812 1116 864 1096L882 850Z', BC, op=.30)+clip('M742 850L760 1096Q812 1116 864 1096L882 850Z', p(f'M700 {930+2*S(t*3):.1f}Q812 {944-3*S(t*3):.1f} 920 {930+2*S(t*3):.1f}V1130H700Z', BC, op=.55)+p('M820 850H900V1130H846Z', BN, op=.35)+p('M762 860L776 1086L790 1090L778 860Z', PC, op=.8))+tr('M742 850L760 1096Q812 1116 864 1096L882 850', VC, 5)+el(812, 850, 70, 11, 'none', VC, 5)+el(812, 932, 63, 9, 'none', PC, 3)
    f += poussiere(t, 260, 820, 200, 900, 22, PC, 4)+g_+p('M330 1150L470 1066L700 1092L570 1186Z', PF)+p('M330 1146L470 1062L700 1088L570 1180Z', PC)
    s += noir(f, 1-k); y = mix(552, 1052, po)-60*S(PI*po)+7*S(PI*3*max(0, u-.72))*math.exp(-4*max(0, u-.72))*(u > .72); q = rampe(76.05, 76.4, t)
    s += pastille_(mix(540, 516, po), y, mix(210, 150, po), .12*q, tour, .5+.4*q, (PC, teinte(PC, PF, q), teinte(PC, PN, q)))
    return g(f'translate(540 1000) scale({z:.4f}) translate(-540 -1000)', s)
