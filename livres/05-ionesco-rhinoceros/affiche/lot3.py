"""Livre 05, plans 16 à 24 : l'escalier, Madame Bœuf, la course, la chambre de Jean, la porte."""
import re, sys
from commun import *
from affiche import _f
from corps import pli
import pilotes as L0, lot1 as L1, lot2 as L2, papier as PA


def face(c=JA, o=JO, n=NO, k=1, clin=1, cc=CR, co=OM):
    """Tête de face, 400 de haut, la corne pointée vers nous et vers le haut. k : longueur de la corne."""
    s = ''.join(g(f'scale({sg} 1)', p('M66 -112C62 -160 84 -196 112 -200C136 -190 142 -140 116 -96Z', c)+p('M84 -118C82 -154 96 -178 112 -180C124 -168 124 -138 108 -110Z', n)) for sg in (-1, 1))
    d = lisse([(0, -128), (60, -126), (112, -92), (124, -30), (106, 26), (116, 78), (104, 130), (60, 158), (0, 164), (-60, 158), (-104, 130), (-116, 78), (-106, 26), (-124, -30), (-112, -92), (-60, -126)]); s += p(d, c)
    s += clip(d, p('M34 -140C84 -60 60 60 84 180H140V-140Z', o)+''.join(g(f'scale({sg} 1)', p('M40 -112C80 -106 106 -80 108 -50C88 -80 66 -98 40 -112Z', n)+p('M60 26C82 44 98 40 108 18C104 58 78 66 60 26Z', n)) for sg in (-1, 1))+p('M-70 140Q0 166 70 140Q0 184 -70 140Z', n))
    s += ''.join(g(f'translate({sg*84} -20) scale({sg} 1)', p(f'M-22 4Q0 -20 22 2Q4 {18*clin:.0f} -22 4Z', n)+(el(2, 0, 4, 4*clin, CR) if clin > .3 else '')) for sg in (-1, 1))+''.join(p(lisse([(sg*66, 104), (sg*84, 92), (sg*90, 110), (sg*74, 120)]), n) for sg in (-1, 1))
    q = lambda y: mix(60, y, k); d2 = f'M-24 -28C-20 -60 -8 {q(-92):.0f} 6 {q(-122):.0f}C22 {q(-90):.0f} 28 -56 24 -28Q0 -12 -24 -28Z'
    s += p(d2, cc)+clip(d2, p('M6 -130C14 -80 12 -40 8 0H40V-130Z', co))
    d = f'M-58 92C-52 40 -44 {q(-40):.0f} -52 {q(-120):.0f}Q-54 {q(-190):.0f} -22 {q(-236):.0f}C-4 {q(-170):.0f} 50 {q(-60):.0f} 58 92Q0 128 -58 92Z'
    return s+p(d, cc)+clip(d, p(f'M-22 {q(-240):.0f}C0 {q(-120):.0f} 14 0 4 140H90V-250Z', co)+tr('M-64 66Q0 102 64 66M-60 38Q0 72 60 38M-54 12Q0 42 54 12', JF, 5))


# ------------------------------------------------------------ 16 et 17 : l'escalier vu d'en haut
CX, CY = 540, 560
def marche_pts(i, tour=16):
    a = i*2*PI/tour-.4; e = 1/(1+.052*i); R, r = 760*e, 300*e; b = a+2*PI/tour*1.04; q = 5
    return [(CX+R*C(mix(a, b, j/q)), CY+R*S(mix(a, b, j/q))) for j in range(q+1)]+[(CX+r*C(mix(b, a, j/q)), CY+r*S(mix(b, a, j/q))) for j in range(q+1)], a+PI/tour, e


def saute(i, n=64): return 35.95+1.5*(1-i/n)**1.15+.05*(i*7 % 3)      # l'instant où la marche i s'arrache


def cam16(t):
    v = 7*S(43*t)*rampe(35.7, 36.4, t)*(1-rampe(37.0, 37.6, t)); return 1.06+.04*(t-34.86), mix(9*(t-34.86), 10, rampe(36.7, 37.3, t))-10, v, -.7*v


def marche_bois(P, m, e, i, c, prof, t):
    """Une marche : deux planches veinées, un nez clair, l'ombre de la marche du dessus, le tapis et sa tringle ; elle se fend avant de sauter."""
    a = i*2*PI/16-.4; b = a+2*PI/16*1.04; R, r = 760*e, 300*e; q = lambda u, v: (CX+mix(r, R, u)*C(mix(a, b, v)), CY+mix(r, R, u)*S(mix(a, b, v)))
    zone = lambda u0, u1, v0, v1: poly([q(u0, mix(v0, v1, j/4)) for j in range(5)]+[q(u1, mix(v1, v0, j/4)) for j in range(5)]); fonce, clair = teinte(c, NO, .30), teinte(c, '#f0a184', .34*(1-prof)); d = poly(P); g_ = random.Random(i*7+1); s = p(d, c)
    if prof < .75:
        s += p(zone(0, 1, .5, 1), teinte(c, RN, .22))
        for v in (.17, .30, .42, .60, .72, .86):                      # le fil du bois, interrompu
            u0 = g_.uniform(0, .25); s += fil([q(u, v+.014*S(9*u+i)) for u in np.linspace(u0, g_.uniform(.7, 1), 7)], fonce, 3.4*e)
        nx, ny = q(g_.uniform(.72, .92), g_.choice((.24, .66))); s += el(f'{nx:.1f}', f'{ny:.1f}', f'{8*e:.1f}', f'{5*e:.1f}', fonce)
        s += fil([q(u, .5) for u in (0, 1)], fonce, 5*e)+''.join(el(f'{x:.1f}', f'{y:.1f}', f'{4*e:.1f}', f'{4*e:.1f}', NO) for x, y in (q(.95, .22), q(.95, .74), q(.06, .3), q(.06, .7)))
        tp = teinte('#4a120b', RN, prof); bo = teinte('#d8c8a6', RN, min(.85, prof*1.25)); s += p(zone(.27, .69, 0, 1), tp)+p(zone(.27, .295, 0, 1), bo)+p(zone(.665, .69, 0, 1), bo)      # le tapis
        for v in (.32, .72):
            x, y = q(.48, v); w = math.degrees(mix(a, b, v)); s += g(f'translate({x:.1f} {y:.1f}) rotate({w:.1f}) scale({e:.3f})', p('M0 -20L30 0L0 20L-30 0Z', teinte(RO, RN, min(.8, prof*1.1)))+p('M0 -8L12 0L0 8L-12 0Z', tp))
        s += fil([q(.255, .13), q(.705, .13)], teinte('#c2b417', RN, min(.85, prof*1.2)), 7*e)
    s += p(zone(0, 1, .80, 1), NO, op=.34)+p(zone(0, 1, 0, .055), clair)       # l'ombre portée, le nez de la marche
    f = _f(saute(i)-.5, saute(i)-.05, t)
    if f > 0 and prof < .8:                                            # la fente court avant l'arrachement
        L = [q(mix(0, 1, k/7*f), .5+(.16 if k % 2 else -.14)*(1 if i % 2 else -1)*min(1, k)) for k in range(8)]; s += fil(L, NO, 9*e*f)+fil([L[3], q(.43*f+.12*f, .86)], NO, 6*e*f)
    return clip(d, s)


def copies(t):
    """Les papiers du bureau tombent dans la cage : des feuilles tapées, qui tournoient et rapetissent en descendant."""
    s = ''
    for i in range(6):
        r = random.Random(60+i); t0 = 34.75+.27*i; u = (t-t0)/2.1
        if not 0 < u < 1 or t > 37.25: continue
        a = r.uniform(0, 6.28); d = mix(980, 120, u**.8)+1700*rampe(36.35, 37.25, t); k = zoom(1.5, .16, u); x, y = CX+d*C(a+1.1*u), CY+d*S(a+1.1*u); w = C(5.2*u+i)
        s += g(f'translate({x:.1f} {y:.1f}) rotate({math.degrees(a)+200*u:.1f}) scale({k:.3f} {k*(.25+.75*abs(w)):.3f})', p('M-60 -84H60V84H-60Z', CR if w > 0 else OM)+(''.join(p(carre(-44, -62+q*17, 88 if q % 4 else 50, 6), '#8d8069') for q in range(8)) if w > 0 else ''))
    return s


def collegues(t):
    """Tout le bureau est penché sur la rampe, de dos ; ils reculent quand la tête arrive."""
    m = rampe(34.95, 35.55, t); f = rampe(36.35, 37.0, t); s = ''
    if m <= 0 or f >= 1: return ''
    for i, (x, k, gn, ph) in enumerate(((60, 1.08, 'femme', .4), (262, 1.2, 'beret', 2.2), (505, 1.02, 'femme', 4.1), (725, 1.2, 'berenger', 1.2), (965, 1.12, 'melon', 5.0))):
        X = x+(x-540)*.5*f+6*S(1.7*t+ph); Y = 1390+16*(i % 2)+420*(1-m)+430*f-14*abs(S(11*t+ph))*rampe(35.7, 36.2, t); b = L0.dos(t, '' if gn in ('beret', 'berenger') else gn, ph, NO)
        if gn == 'beret': b += L0.col(2)+g('translate(0 -190)', L2.beret(RO, RM))
        elif gn == 'berenger': b += L0.accessoire('epi', 0)+p('M-40 -104Q0 -86 40 -104L46 -78Q0 -54 -46 -78Z', EC)+p('M14 -84L40 -88L52 10L22 14Z', EO)+tr('M-42 -92Q0 -72 42 -92', EO, 4)
        else: b += L0.col(4 if i else 3)
        s += g(f'translate({X:.1f} {Y:.1f}) rotate({(4 if x < 540 else -4)+2*S(1.4*t+ph):.1f}) scale({k})', b)
    return s


def dessin_16(t, couche='tout'):
    """L'escalier vu d'en haut, au milieu du palier. La corne monte du fond ; chaque marche se fend, puis saute quand elle l'atteint.
    couche : 'sous' (tout ce qui est derrière la tête) ou 'voles' (ce qui passe devant), pour que le 17 glisse la tête qui tourne entre les deux."""
    n = 64; voles = ''; zc, rot, tx, ty = cam16(t); T = f'translate({tx:.1f} {ty:.1f}) translate({CX} {CY}) rotate({rot:.2f}) scale({zc:.3f}) translate({-CX} {-CY})'
    noir = zoom(1500, 92, rampe(34.50, 35.12, t)); gouffre = 640*(1-rampe(36.75, 37.35, t))
    s = (el(CX, CY, f'{gouffre+16:.0f}', f'{gouffre+16:.0f}', NO)+el(CX, CY, f'{gouffre:.0f}', f'{gouffre:.0f}', '#1a0b07') if gouffre > 1 else '')
    J = mix(6, 86, rampe(35.3, 35.9, t)); s += el(CX, CY, f'{J:.1f}', f'{J:.1f}', JF) if gouffre > 60 else ''
    for i in range(n-1, -1, -1):
        P, m, e = marche_pts(i); prof = i/n; c = teinte((RO, '#a52c1a')[i % 2], RN, min(.88, prof*1.1)); u = t-saute(i)
        if i % 16 in (3, 4, 11, 12): c = teinte(c, '#d2452c' if prof < .5 else RM, .35*(1-prof))
        if u <= 0:
            v = 5*S(50*t+i)*rampe(saute(i)-.3, saute(i), t)*e; s += g(f'translate({v:.1f} {-v:.1f})', marche_bois(P, m, e, i, c, prof, t)+tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in P[:6]), NO, 5*e)+tr(f'M{P[0][0]:.1f} {P[0][1]:.1f}L{P[11][0]:.1f} {P[11][1]:.1f}', NO, 9*e))
            for h in (.25, .75):                                       # les balustres, vus de dessus
                w = i*2*PI/16-.4+2*PI/16*h; x, y, x2, y2 = CX+300*e*C(w), CY+300*e*S(w), CX+334*e*C(w), CY+334*e*S(w); s += tr(f'M{x:.1f} {y:.1f}L{x2:.1f} {y2:.1f}', NO, 13*e)+tr(f'M{x:.1f} {y:.1f}L{x2:.1f} {y2:.1f}', teinte(OM, RN, prof*.8), 6*e)+el(f'{x2:.1f}', f'{y2:.1f}', f'{9*e:.1f}', f'{9*e:.1f}', teinte(OM, RN, prof*.8))
        elif u < .75:
            r = random.Random(i); X = sum(a[0] for a in P)/12; Y = sum(a[1] for a in P)/12; D = 1500*u*r.uniform(.7, 1.2)+60*u; f = lambda: r.choice((-1, 1))*r.uniform(3.2, 6.4)*u      # la marche s'arrache et culbute, avec son épaisseur
            voles += prisme([(P[j][0]-X, P[j][1]-Y) for j in (0, 2, 5, 6, 9, 11)], 62*e, X+D*C(m), Y+D*S(m)+500*u*u, 1+1.1*u, f(), f(), f()*.6, teinte(c, RO, .6))
            for j in range(2):                                         # des esquilles
                w = m+r.uniform(-.5, .5); q = D*r.uniform(1.1, 1.6); voles += eclat_bois(X+q*C(w), Y+q*S(w)+700*u*u, e*r.uniform(.22, .5)*(1+u), f()*1.5, f()*1.5, f(), RO, i+j)
    # la rampe
    pts = [(CX+306/(1+.052*i)*C(i*2*PI/16-.4), CY+306/(1+.052*i)*S(i*2*PI/16-.4)) for i in np.arange(0, n, .5) if t < 35.95+1.5*(1-i/n)**1.15]; s += fil(pts, NO, 17)+fil(pts, OM, 9)+fil(pts, '#fffaf0', 2.5)
    if couche == 'voles': return g(T, voles)
    sol = g('translate(20 0)', cage(t))
    if couche == 'sous': return sol+g(T, s)
    tet = derapage(t) if t > SORT else ''
    fin = el(CX, CY, f'{noir:.0f}', f'{noir:.0f}', NO) if noir > 93 else ''; av = voles
    if couche == 'trou': return fond(RN)+sol+g(T, s)+g(T, fin)
    return fond(RN)+sol+g(T, s)+tet+g(T, fin+av)+(PA.papier(t) if t < 35.5 else '')+(copies(t) if t > 35.0 else '')+collegues(t)


def eclat_bois(x, y, k, rx, ry, rz, c, i=0):
    """Un bout de planche ou de limon, en volume, aux bouts cassés."""
    P = ([(-150, -26), (118, -26), (142, -8), (112, 2), (150, 26), (-134, 26), (-156, 8), (-128, -6)], [(-96, -30), (70, -30), (104, 4), (74, 30), (-84, 30), (-108, 2)], [(-60, -20), (52, -20), (66, 20), (-44, 20)])[i % 3]
    return prisme(P, (26, 44, 40)[i % 3], x, y, k, rx, ry, rz, c)


def planche_bois(x, y, a, k, c, o): return g(f'translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({k:.2f})', p('M-150 -26L120 -30L142 -12L116 0L150 18L-138 30L-156 10L-132 -4Z', c)+p('M-138 30L150 18L146 34L-134 46Z', o)+tr('M-120 -8H60M-90 12H100', o, 5))


SORT, FREIN, STOP = 35.50, 37.02, 38.12                               # il sort du fond de l'escalier, de face ; il commence à freiner ; il est arrêté, de profil
FIN17 = 38.36                                                         # après, le plan 18 reprend la même image
PLEINE = np.array([[2.9, 0, 540.], [0, 2.9, 676.8]])                  # la tête de face, à sa taille finale


def vire(t):
    """Le dérapage, de 0 (de face) à 1 (de profil) : il part doucement, balaie, puis s'éteint en glissant."""
    x = _f(FREIN, STOP, t)**.80; return x*x*(3-2*x) if x < 1 else 1


def pousse_(t):
    """Sa taille dans l'image, 1 à l'arrêt. Il fonce de plus en plus vite, puis l'élan s'épuise : la vitesse ne saute jamais."""
    T1, G1 = 37.18, .66; G0 = .035; v = 1.62                         # vitesse au moment où il freine
    if t < T1:
        n = v*(T1-SORT)/(G1-G0); return G0+(G1-G0)*_f(SORT, T1, t)**n
    D = STOP-T1; x = _f(T1, STOP, t); return G1+v*D*(x-2*x*x+x**3)+(1-G1)*(3*x*x-2*x**3)


def poitrail(t, k):
    """Son corps vu de face, au galop. Quand il se met de travers, le poitrail part vers la gauche avec l'épaule : le flanc le recouvre et l'emmène hors du cadre."""
    ph = 15*(t-36)*1.0; q = 1-rampe(0, .5, k); r = 2.197; b = 16*abs(S(ph))*q
    s = p(lisse([(-250, -330), (-190, -540), (0, -620), (190, -540), (250, -330), (190, -200), (0, -150), (-190, -200)]), JO)+p(lisse([(-250, -330), (-190, -540), (0, -620), (60, -600), (96, -420), (60, -170), (0, -150), (-190, -200)]), JA)+p('M-226 -420C-180 -300 -120 -230 -40 -190C-120 -190 -200 -260 -226 -420ZM226 -420C180 -300 120 -230 40 -190C120 -190 200 -260 226 -420Z', NO)
    j = L1.jambe_face(1, 110*max(0, -S(ph))*q, JO)+L1.jambe_face(-1, 110*max(0, S(ph))*q, JA); w = mix(1, .50, rampe(0, .8, k)); h = mix(1, .80, rampe(.1, .8, k)); f_ = rampe(.05, .92, k)
    return g(f'translate({mix(540, -640, f_):.1f} {mix(676.8+300*r, 1540, f_):.1f}) scale({r*w:.4f} {r*h:.4f})', g(f'translate(0 {-b:.1f})', s)+j)


def derapage(t):
    """Le rhinocéros du 16 au 18 : il charge de face, puis freine en se mettant de travers ; l'arrière-train chasse vers la gauche, tout le corps glisse et se penche."""
    k = vire(t); G = pousse_(t); w = (G-.035)/.965; e = S(PI*k)*(1-.35*k); s = ''
    galop = 9*S(15*(t-36))*(1-rampe(0, .4, k))
    if k < .97: s += poitrail(t, k)
    sx = S(PI/2*k**1.55); flanc = g(f'translate(330 700) scale({sx:.4f} {mix(.60, 1, rampe(.12, .75, sx)):.4f}) translate(-330 -700) translate({20+RX} {RY}) scale({RZ})', rhino_c(t, 0, tete_a=-6, avec_tete=False)) if k > .12 else ''
    s = flanc+s+tete_tourne(t) if k < .62 else s+tete_tourne(t)+flanc      # d'abord derrière la tête, puis l'épaule passe devant le cou, comme au 18
    return g(f'translate({mix(CX, 540, w)+galop+128*e:.2f} {mix(CY, 676.8, w)+34*e:.2f}) rotate({-10*e:.2f}) scale({G:.4f}) translate(-540 -676.8)', s)


def glissade(t):
    """La poussière du freinage : deux nuages au ras du sol, d'un seul tenant, chassés vers la droite, qui s'aplatissent et retombent."""
    from shapely.geometry import Point
    from shapely import affinity
    s = ''
    for n, (co, y1, g0) in enumerate((('#7d2b1b', 1330, 5), ('#96402b', 1392, 9))):
        r = random.Random(g0); F = []
        for i in range(20):
            t0 = FREIN+.06+.022*i+.05*n; u = (t-t0)/r.uniform(.62, .80); x0, v, R = r.uniform(-60, 520), r.uniform(420, 820), r.uniform(70, 150)
            if 0 < u < 1: q = 1-(1-u)**2.4; m = min(1, u*4)*(1-u)**.7; F.append(affinity.scale(Point(x0+v*q, y1-70*S(PI*min(1, u*1.1))).buffer(max(1, R*m)), 1.25, .62))
        if F: s += p(fondues(F, 34), co)
    return s


@lru_cache(None)
def tetes():
    """Les mêmes morceaux de la tête, de face puis de profil, point pour point : [(nom, couleur, face, couleur, profil)…]."""
    m = lambda P, sg=-1: [(sg*x, y) for x, y in P]; L = []
    def paire(nom, c0, A, c1, B, tel=False):
        if tel: L.append((nom, c0, np.array(A), c1, np.array(B)))
        else: A, B = egal(A, 120 if nom == 'tete' else 60), egal(B, 120 if nom == 'tete' else 60); L.append((nom, c0, A, c1, accorde(A, B)))
    seg = lambda d, i, n=16: [q for k in i for q in trace(d, n)[k]]
    bout = lambda P, f=.04: [(P[0][0]*(1-f)+x*f, P[0][1]*(1-f)+y*f) for x, y in P]
    oreille = 'M66 -112C62 -160 84 -196 112 -200C136 -190 142 -140 116 -96Z'; creux = 'M84 -118C82 -154 96 -178 112 -180C124 -168 124 -138 108 -110Z'
    F = [(0, -128), (60, -126), (112, -92), (124, -30), (106, 26), (116, 78), (104, 130), (60, 158), (0, 164), (-60, 158), (-104, 130), (-116, 78), (-106, 26), (-124, -30), (-112, -92), (-60, -126)]
    paire('loin', JA, points(oreille), NO, points('M-30 -140C-30 -168 -14 -184 -4 -188C4 -170 0 -148 -10 -132Z')); paire('loin2', NO, points(creux), NO, points('M-24 -142C-24 -164 -13 -178 -6 -181C0 -168 -3 -150 -12 -136Z'))
    paire('tete', JA, lissage(F, 8), JA, lissage(CORPS_T, 8))
    paire('ombre', JO, points('M34 -140C84 -60 60 60 84 180H190V-140Z'), JO, points('M120 -62C74 -40 48 -52 26 -60C34 -34 16 -18 22 40H120Z'))
    Q1, Q2 = 'M40 -112C80 -106 106 -80 108 -50C88 -80 66 -98 40 -112Z', 'M60 26C82 44 98 40 108 18C104 58 78 66 60 26Z'
    paire('pli1', NO, m(points(Q1)), NO, points('M-70 -140C-30 -100 -34 -50 -74 -6C-58 -56 -56 -96 -70 -140Z')); paire('pli2', NO, m(points(Q2)), NO, points('M-34 -62C-14 -36 12 -30 44 -30C10 -18 -26 -26 -34 -62Z'))
    paire('bouche', NO, points('M-70 140Q0 166 70 140Q0 184 -70 140Z'), NO, points('M97 -64C82 -66 68 -64 54 -54C68 -56 84 -56 97 -64Z'))
    paire('naseau', NO, lissage([(-66, 104), (-84, 92), (-90, 110), (-74, 120)], 6), NO, points('M84 -84Q92 -90 93 -80Q87 -72 83 -77Z'))
    paire('oeil', NO, points('M-62 -16Q-84 -40 -106 -18Q-88 -2 -62 -16Z'), NO, points('M-2 -98Q16 -112 36 -92Q24 -82 12 -83Q2 -88 -2 -98Z')); paire('eclat', CR, points('M-90 -20Q-86 -25 -82 -20Q-86 -15 -90 -20Z'), CR, points('M14.6 -96Q18 -99.5 21.4 -96Q18 -92.5 14.6 -96Z'))
    for n_, A in (('p1', points(Q1)), ('p2', points(Q2)), ('n', lissage([(66, 104), (84, 92), (90, 110), (74, 120)], 6)), ('o', points('M62 -16Q84 -40 106 -18Q88 -2 62 -16Z'))): paire('fuit_'+n_, NO, A, NO, bout([(x*.04+(104 if y < 0 else 96), y*.3-(100 if y < 0 else 70)) for x, y in A], .02))
    paire('pres', JA, m(points(oreille)), JA, points('M-58 -138C-62 -164 -58 -180 -52 -190C-38 -180 -28 -162 -28 -134Z')); paire('pres2', NO, m(points(creux)), NO, points('M-50 -140C-53 -160 -51 -170 -48 -178C-40 -166 -37 -152 -38 -136Z'))
    pc = 'M8 -122C18 -128 24 -138 26 -160C40 -146 44 -128 40 -110L8 -122Z'; gc = 'M46 -108C62 -116 78 -132 82 -196C104 -166 112 -128 96 -92Q70 -84 46 -108Z'
    d2 = 'M-24 -28C-20 -60 -8 -92 6 -122C22 -90 28 -56 24 -28Q0 -12 -24 -28Z'; d1 = 'M-58 92C-52 40 -44 -40 -52 -120Q-54 -190 -22 -236C-4 -170 50 -60 58 92Q0 128 -58 92Z'
    paire('petite', CR, seg(d2, (1, 2, 3)), CR, seg(pc, (1, 2, 3)), True)
    A = [tuple(q) for q in egal_ouvert(seg(d1, (1, 2)), 32)]+trace(d1, 32)[3]+trace(d1, 16)[4]; B = trace(gc, 32)[1]+[]; B = [tuple(q) for q in egal_ouvert([(46, -108)]+trace(gc, 32)[1], 32)]+trace(gc, 32)[2]+trace(gc, 16)[3]
    paire('corne', CR, A, CR, B, True); paire('corne2', OM, seg('M-22 -236C-4 -170 50 -60 58 92Q30 110 4 111C14 0 0 -120 -22 -236Z', (1, 2, 3)), CR, seg('M82 -196C104 -166 112 -128 96 -92Q86 -86 74 -92C86 -124 88 -160 82 -196Z', (1, 2, 3)), True)
    return L


def egal_ouvert(P, n):
    d = np.concatenate([[0], np.cumsum([math.hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(P, P[1:])])]); t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, [q[0] for q in P]), np.interp(t, d, [q[1] for q in P])], 1)


def tete_tourne(t):
    """La tête pivote : chaque morceau glisse de sa place de face à sa place de profil ; ce qui passe derrière s'amincit au bord."""
    k = vire(t); a = -6+13*S(PI*k)**1.5*(1-k)*1.6+2.5*S(1.6*t)*rampe(37.86, 38.3, t); Mv = PLEINE
    def ecran(P):                                                     # le repère de `bete`, dans l'image
        c, s_ = C(math.radians(9)), S(math.radians(9)); X = 372+1.5*(P[:, 0]*c-P[:, 1]*s_); Y = -190+1.5*(P[:, 0]*s_+P[:, 1]*c); c, s_ = C(math.radians(a)), S(math.radians(a)); X, Y = X-240, Y+330
        return np.stack([20+RX+RZ*(240+X*c-Y*s_), RY+RZ*(-330+X*s_+Y*c)], 1)
    s = ''; dt = None; arc = S(PI*k)
    for nom, c0, A, c1, B in tetes():
        q = k; fin = 1
        if nom.startswith('fuit'): q = min(1, k*1.55); fin = 1-_f(.60, .72, k)
        if nom in ('pli1', 'pli2'): q = k
        A = A @ Mv[:, :2].T+Mv[:, 2]; P = A+(ecran(B)-A)*q; P[:, 1] -= 34*arc; d = poly(P); c_ = teinte(c0, c1, k)
        if fin <= 0: continue
        if nom == 'tete': dt = d
        s += clip(dt, p(d, c_)) if nom in ('ombre', 'pli1', 'pli2') or nom.startswith('fuit') else p(d, c_)
        if nom == 'pli1' and k > .3: V = ecran(np.array([q_ for q_ in points('M-120 40V-160H-60C-100 -110 -96 -50 -84 40Z')])); V[:, 0] -= 260*(1-_f(.3, 1, k)); s += clip(dt, p(poly(V), NO))
        if nom == 'petite' and k > .5:                                 # le pli sous la grande corne
            w = _f(.5, 1, k); V = ecran(np.array([(68+(x_-68)*w, -84+(y_+84)*w) for x_, y_ in points('M48 -104C58 -82 74 -78 88 -84C74 -66 50 -74 48 -104Z')])); s += clip(dt, p(poly(V), JO))
        if nom == 'corne' and k < .55:                                # les stries s'effacent en passant sur le côté
            for y0 in (66, 38, 12): U = np.array([(x, y0+(1-(x/58)**2)*34*.5) for x in np.linspace(-56, 56, 12)]); U = U @ Mv[:, :2].T+Mv[:, 2]; s += clip(d, fil([tuple(v) for v in U+(P.mean(0)-A.mean(0))], JF, 14*(1-k/.55)))
    if k > .62: w = _f(.62, 1, k); R = ecran(np.array([(91.5, -148.)]))[0]; s += g(f'translate(20 0) translate({RX} {RY}) scale({RZ}) rotate({a:.3f} 240 -330) translate(372 -190) rotate(9) scale(1.5) translate(91.5 -148) scale({w:.3f} 1) translate(-91.5 148)', alliance())
    return s


def debris(t):
    """Les derniers éclats et les papiers : ils finissent leur chute dans le 18, aucun ne s'éteint en l'air."""
    u = t-37.40; r = random.Random(8); s = copies(t)
    for i in range(20):
        a = i*2*PI/20+r.uniform(-.2, .2); D_ = r.uniform(300, 600)+r.uniform(800, 1500)*max(0, u); Y = 620+D_*S(a)+1700*max(0, u)**2; v = [r.uniform(0, 6)+r.choice((-1, 1))*r.uniform(4, 8)*u for _ in range(3)]; q = r.uniform(.55, 1.35)
        if u > 0 and -300 < Y < 1700: s += eclat_bois(540+D_*C(a), Y, q*(.4+.6*_f(0, .12, u))*_f(0, .1, u), *v, (RO, '#a5301c')[i % 2], i)
    return s


def dessin_17(t):
    """La fin de la même charge : il freine de travers, les marches volent, la poussière file ; puis le palier se calme."""
    h = 9*S(46*t)*rampe(36.95, 37.15, t)*(1-rampe(37.3, 37.95, t)); s = dessin_16(t, 'sous')+g('translate(20 0)', dame_porte(t) if t > PO0 else '')+derapage(t)+glissade(t)+dessin_16(t, 'voles')+debris(t)
    return fond(RN)+g(f'translate({.5*h:.1f} {h:.1f}) translate(540 680) scale({1+abs(h)*.0016:.4f}) translate(-540 -680)', s)+collegues(t)


PO0, PO1 = 37.84, 38.36                                               # la porte de Madame Bœuf s'ouvre
def dame_porte(t):
    """Madame Bœuf dans l'embrasure, découverte par la porte qui s'ouvre."""
    o = rampe(PO0, PO1, t); return clip(carre(856, 60, 188*o, 520), g('translate(942 530)', boeuf(t))) if o > .02 else ''


# ------------------------------------------------------------ 18 et 19 : Madame Bœuf
DEBOUT = [(-20, -246), (-46, -222), (-58, -140), (-86, -30, 1), (0, -16), (86, -30, 1), (62, -130), (48, -210), (16, -246)]
ASSISE = [(-18, -196), (-46, -172), (-54, -92), (-104, 26, 1), (0, 62), (92, 30, 1), (60, -70), (48, -158), (18, -196)]
def boeuf(t, q=0, vol=0, saut=0):
    """Madame Bœuf, une seule silhouette noire. q : de debout (0) à califourchon (1) ; vol : le manteau se gonfle ; saut : le chapeau se soulève."""
    P = [(mix(a[0], b[0], q)*(1+.34*vol*(i in (3, 5))), mix(a[1], b[1], q)-26*vol*(i in (3, 5))+20*vol*(i == 4))+tuple(a[2:]) for i, (a, b) in enumerate(zip(DEBOUT, ASSISE))]; r = 1.5*S(2*t); s = ''
    for x, d in ((-24, -1), (20, 1)):                                  # les jambes : sous le manteau, puis l'une le long du flanc
        if d < 0 and q > .95: continue
        x1, y1 = mix(x, 20 if d > 0 else -30, q)+34*vol*d, mix(-6, 150 if d > 0 else 60, q)+10*vol; s += tr(f'M{mix(x, 4, q):.1f} {mix(-60, 20, q):.1f}L{x1:.1f} {y1:.1f}', NO, 20)+p(f'M{x1-12:.1f} {y1-12:.1f}h20q22 6 26 24h-46Z', NO)
    d = lisse(P); s += p(d, NO)+clip(d, p('M-120 -260H-30C-20 -160 -34 -60 -56 90H-160Z', '#3a2a20'))
    ny = mix(0, 50, q); s += g(f'translate(0 {ny:.1f}) rotate({r:.1f} 0 -244)', p(lisse([(14, -236), (14, -258), (28, -262), (32, -272), (44, -281), (34, -290), (34, -308), (10, -322), (-14, -318), (-28, -300), (-24, -276), (-14, -262), (-16, -236)], 5), NO)+el(-30, -292, 15, 15, NO)
             + g(f'translate(0 {-saut:.1f}) rotate({-.25*saut:.1f} 0 -306)', p('M58 -303Q6 -326 -46 -308Q-44 -297 6 -302Q50 -293 58 -303Z', RO)+p('M32 -308C32 -340 -22 -342 -26 -310Z', RO)+''.join(el(x, y, a, a, CR)+el(x, y, a*.38, a*.38, JF) for x, y, a in ((20, -330, 11), (-4, -338, 12), (-25, -328, 10)))))
    bx, by = mix(44, 52, q), mix(-150, -78, q); return s+g(f'translate({bx:.1f} {by:.1f}) rotate({-22*vol:.1f})', p('M-22 0H26V38H-22Z', RO)+p('M10 0H26V38H10Z', RM)+tr('M-14 0Q2 -30 18 0', RO, 5))


RZ, RX, RY = 2.9, -900, 1560                                          # échelle et place du rhinocéros dans le trou de l'escalier
def alliance():
    """L'anneau, glissé sur la corne ; repère de la tête."""
    return p('M78 -160Q92 -151 105 -157L106 -138Q92 -131 77 -141Z', JA)+p('M97 -154L105 -157L106 -138L97 -135Z', JF)+tr('M78 -160Q92 -151 105 -157M77 -141Q92 -131 106 -138', NO, 3)


def cage(t):
    """Le palier : la porte s'ouvre et l'éclaire."""
    s = p(carre(-3600, -1900, 6600, 5400), RF)+p('M-3600 -1900H3000V-900L-3600 1100Z', RM)
    for x in range(-3500, 2900, 170): s += p(carre(x, -1900, 10, 5400), RN)
    o = rampe(PO0, PO1, t); s += p(carre(842, 96, 216, 430), RN)+p(carre(856, 110, 188*o, 416), CR)+(p(f'M856 526V320L{856+188*o:.0f} {320-140*o:.0f}V526Z', OM)+tr(carre(856, 110, 188, 416), NO, 8) if o > 0 else '')
    s += p('M770 526H3000V566H790L818 548L760 540Z', NO)+p('M850 566H3000V600H890L910 584Z', RN)+p(carre(-3600, RY-10, 6600, 2200), RN)+p(carre(-3600, RY-10, 6600, 26), NO)
    for x, y, a in ((-1500, 1500, 12), (900, 1505, -9), (1250, 1490, 30), (-1950, 1495, -24)): s += planche_bois(x, y, a, 1.5, RM, RF)
    return s


def bete(t, pas, a, dx=0, dy=0):
    q = 2.5*S(1.6*t)*rampe(37.86, 38.3, t)
    return g(f'translate({RX+dx:.0f} {RY+dy:.1f}) scale({RZ})', rhino_c(t, pas, tete_a=a+q, clin=1-.9*((t*.7) % 1 < .07))+g(f'rotate({a+q+2*S(pas):.2f} 240 -330)', g('translate(372 -190) rotate(9) scale(1.5)', alliance()+eclat(t))))


SA, SB, VU = 40.24, 40.86, 41.22                                      # elle saute, elle se pose ; le flanc jaune remplit l'image
def part19(t): return 10200*max(0, t-40.95)**3
def cam19(t):
    c = douce(39.7, 40.35, t); pr = rampe(38.95, 39.5, t); f = _f(40.95, VU, t)**1.7; z, x, y, o = zoom(mix(1, 1.16, pr), .405, c), mix(mix(520, 610, pr), -420, c), mix(mix(520, 440, pr), 930, c), mix(520, 580, c)
    return zoom(z, 2.34, f), mix(x, RX+part19(min(t, VU))-174, f), mix(y, 830, f), mix(o, 680, f)


def dessin_18_19(t, trou=None):
    """La caméra recule jusqu'à voir la bête entière ; elle saute à califourchon, et la bête l'emporte. Son flanc remplit l'image, puis découvre la rue (`trou`)."""
    z, cx, cy, oy = cam19(t); T = f'translate(540 {oy:.1f}) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})'; dx = part19(t); pas = dx/(47*RZ)
    q = _f(SA, SB, t); el_ = rampe(SA-.24, SA-.08, t)*(1-rampe(SA-.08, SA, t)); u = max(0, t-SB); pli_ = 46*math.exp(-6*u)*S(15*u); k = mix(1, 1.9, rampe(39.7, 40.35, t))
    x0, y0, x1, y1 = 942, 530, -905+dx, 440; qx = q; bx = mix(x0, x1, qx); by = mix(y0, y1, q)-4*150*q*(1-q)+pli_*(q >= 1)-(10*abs(S(pas)) if dx else 0); vol = S(PI*q)**.8 if 0 < q < 1 else .5*math.exp(-7*u)*abs(C(13*u)) if q >= 1 else 0
    dame = g(f'translate({bx:.1f} {by:.1f}) rotate({-13*S(PI*q)+3*S(pas):.1f}) scale({-k if False else k:.3f} {k*(1-.16*el_-.10*math.exp(-9*u)*(q >= 1)):.3f})', boeuf(t, rampe(.35, .95, q), vol, 34*S(PI*_f(SB, SB+.32, t))+16*S(PI*q))) if t > PO1 else dame_porte(t)
    return (g(T, cage(t)) if trou is None else trou)+g(T, bete(t, pas, mix(-6, 3, rampe(39.7, 40.3, t))+4*math.exp(-6*u)*(q >= 1), dx, pli_*.6*(q >= 1))+dame)+(debris(t) if t < 39.4 else '')


def eclat(t):
    u = _f(39.1, 39.62, t)
    if not 0 < u < 1: return ''
    k = S(PI*u); return g(f'translate(86 -147) rotate({50*u:.0f}) scale({.55*k:.2f})', p('M0 -34L5 -5L34 0L5 5L0 34L-5 5L-34 0L-5 -5Z', CR))


# ------------------------------------------------------------ 20 : la course
def fuyard(t):
    """Bérenger de dos, qui court vers le fond : 262 de haut, une seule silhouette, l'écharpe rouge par-dessus l'épaule."""
    ph = 11.5*t; a, b = max(0, S(ph)), max(0, -S(ph)); reb = 12*abs(C(ph)); bal = 7*S(ph)
    jambe = lambda sg, l: ([(sg*15, -128), (sg*(17+6*l), -72+8*l), (sg*(15-3*l), -10-62*l)], (19, 14, 10))
    s = souple([lissage([(-34, -206), (-44, -160), (-34, -112), (34, -112), (44, -160), (34, -206), (0, -216)], 5), jambe(-1, a), jambe(1, b), ([(-36, -194), (-62-6*b, -160), (-46+10*a, -128-26*b)], (13, 11, 9)), ([(36, -194), (62+6*a, -160), (46-10*b, -128-26*a)], (13, 11, 9)), ([(0, -200), (0, -226)], (13, 12))], NO, 10)
    s += ''.join(p(f'M{sg*15-13:.0f} {-10-62*l:.0f}h26l{4*sg} {13+9*l:.0f}h-32Z', NO) for sg, l in ((-1, a), (1, b)))
    te = el(0, -240, 25, 29, NO)+el(-25, -238, 5, 8, NO)+el(25, -238, 5, 8, NO)+p('M-27 -238C-38 -250 -34 -266 -25 -268C-24 -280 -10 -286 -4 -279C4 -287 16 -282 18 -273C28 -272 34 -258 28 -250C34 -244 30 -238 27 -236Z', NO)
    v = 9*S(13*t); s += te+p('M-20 -210Q0 -200 20 -210L19 -226Q0 -216 -19 -226Z', EC)+p(f'M8 -214L20 -212C{36+v:.0f} -222 {52+v:.0f} {-206-v:.0f} {72+v:.0f} {-222-v:.0f}L{78+v:.0f} {-204-v:.0f}C{58+v:.0f} {-190-v:.0f} 34 -204 14 -198Z', EC)
    return g(f'translate({bal*.4:.1f} {-reb:.1f}) rotate({bal*.5:.2f} 0 -120)', s)


JX = -1560                                                            # la maison de Jean



def maison_jean(t):
    """Étroite, noire, une seule fenêtre allumée tout en haut ; volets clos, gouttière, perron, cheminées."""
    x, w = JX, 330; c1, c2 = '#2f211a', '#3a281f'; s = p(carre(x+40, -930, 44, 130), NO)+p(carre(x+34, -938, 56, 14), RF)+p(carre(x+232, -900, 38, 110), NO)+p(carre(x+226, -908, 50, 14), RF)
    s += p(f'M{x} 640V-760H{x+w}V640Z', NO)+p(f'M{x+w-90} 640V-760H{x+w}V640Z', '#33231b')+p(f'M{x-26} -760L{x+w/2} -900L{x+w+26} -760Z', RN)+p(f'M{x+w/2} -900L{x+w+26} -760H{x+w-90}Z', '#2b0d08')
    r = random.Random(21); s += ''.join(p(carre(x+8+r.uniform(0, 280), y, 30, 11), c1) for y in range(-740, 600, 34) for _ in range(2))
    s += p(carre(x-16, -772, w+32, 20), OM)+p(carre(x-16, -752, w+32, 8), '#120b08')+''.join(p(carre(x-6, y, w+12, 9), c2) for y in (-360, -150, 60, 270, 455))
    for j in range(4):
        for i in range(2):
            X, Y = x+58+i*130, -300+j*200; s += p(carre(X, Y, 66, 110), '#140d0a')+p(carre(X-8, Y+110, 82, 9), OM)
            s += ''.join(p(carre(X+q, Y+2, 31, 106), c2)+''.join(tr(f'M{X+q+5} {Y+14+l*15}h21', NO, 4) for l in range(6)) for q in (0, 35)) if (i+j) % 3 else tr(f'M{X+33} {Y}v110M{X} {Y+50}h66', c2, 6)+p(f'M{X} {Y}h22q-4 50 -22 80Z', '#6b5a44')
    s += tr(f'M{x+w-10} -750V610q0 14 14 14', '#4a352a', 9)                                    # gouttière
    s += p(carre(x+98, 500, 108, 140), OM)+p(carre(x+112, 514, 80, 126), RN)+p(carre(x+122, 526, 26, 48), RF)+p(carre(x+156, 526, 26, 48), RF)+p(carre(x+122, 584, 26, 44), RF)+p(carre(x+156, 584, 26, 44), RF)+el(x+186, 582, 5, 5, JA)
    s += p(carre(x+82, 628, 140, 14), OM)+p(carre(x+66, 642, 172, 12), '#c3ae83')
    X, Y = x+90, -640; v = carre(X-7, Y-2, 164, 220); s += p(v, RO)+p(carre(X-21, Y+222, 192, 14), CR)      # assez grande pour que son cadre sorte entièrement de l'image à la fin
    # l'ombre au chapeau, déjà là
    s += clip(v, g(f'translate({X+75} {Y+100}) scale({1/7.6:.5f}) translate(-540 -560)', chambre_21(t)+battant(OUVERTE)))+tr(v, OM, 9)
    return s


VX_, VY_, FO, OE = 540, 480, 900, 2.3                                 # point de fuite, focale, hauteur de l'œil en mètres
def pj(x, y, z): return VX_+FO*x/z, VY_+FO*(OE-y)/z


def lointain(ZJ):
    """Derrière la maison : les toits de la ville et un clocher, à contre-jour."""
    r = random.Random(8); s = ''; x = 230; y = pj(0, 0, ZJ)[1]
    while x < 860: w = r.choice((34, 46, 58)); h = r.uniform(40, 96); s += p(f'M{x} {y+4:.0f}V{y-h:.0f}l{w/2} -{16+r.random()*10:.0f}l{w/2} {16+r.random()*4:.0f}V{y+4:.0f}Z', r.choice(('#d9a184', '#cf8f72', '#c9836a'))); x += w-3
    return s+p(f'M318 {y:.0f}V{y-150:.0f}L340 {y-236:.0f}L362 {y-150:.0f}V{y:.0f}Z', '#b9634a')+el(340, y-128, 10, 10, CR)


def colonne(z):
    """Une colonne d'affichage, à gauche ; le rhinocéros y est déjà."""
    if z < 1.4: return ''
    (x, y), k = pj(-3.62, .16, z), FO/z; R, H = .52*k, 2.7*k; s = el(x-.7*k, y+.05*k, 1.0*k, .10*k, '#b5a076')+p(f'M{x-R:.1f} {y:.1f}V{y-H:.1f}H{x+R:.1f}V{y:.1f}Q{x:.1f} {y+.16*k:.1f} {x-R:.1f} {y:.1f}Z', '#23402f' if False else NO)
    s += p(carre(x-R*.98, y-H*.90, R*1.96, H*.64), OM)+p(carre(x-R*.80, y-H*.88, R*1.24, H*.60), RO)+p(carre(x+R*.50, y-H*.90, R*.48, H*.64), '#a8946b')+g(f'translate({x-R*.20:.1f} {y-H*.46:.1f}) scale({R/195:.4f})', tete(petite=True))+p(carre(x-R*.80, y-H*.42, R*1.24, H*.14), NO)
    return s+p(f'M{x-R*1.22:.1f} {y-H*.96:.1f}H{x+R*1.22:.1f}L{x+R*1.05:.1f} {y-H*1.05:.1f}C{x+R*.8:.1f} {y-H*1.25:.1f} {x-R*.8:.1f} {y-H*1.25:.1f} {x-R*1.05:.1f} {y-H*1.05:.1f}Z', NO)+p(carre(x-R*1.1, y-.16*k, R*2.2, .2*k), NO)+el(x, y-H*1.24, .09*k, .12*k, NO)


def banc(z):
    """Un banc vide, à droite."""
    if z < 1.4: return ''
    q = lambda *P: poly([pj(*a) for a in P]); s = p(q((3.4, .16, z), (3.4, .16, z+1.5), (2.9, .16, z+1.3), (2.6, .16, z-.3)), '#b5a076')
    for e in (z+.1, z+1.4): (a, b), (c, d) = pj(3.55, .16, e), pj(3.55, 1.25, e); s += tr(f'M{a:.1f} {b:.1f}L{c:.1f} {d:.1f}', NO, 60/z)
    return s+''.join(p(q((x0, y0, z), (x0, y0, z+1.5), (x1, y1, z+1.5), (x1, y1, z)), c) for x0, y0, x1, y1, c in ((3.62, 1.02, 3.62, 1.24, RF), (3.60, .78, 3.60, .96, RF), (3.55, .62, 3.10, .62, RM)))


def guirlande(t, z, y0):
    """Du linge pendu d'une maison à l'autre, qui bouge."""
    if z < 1.6: return ''
    F = lambda u: pj(mix(-4.6, 4.6, u), y0-1.0*4*u*(1-u), z); s = fil([F(i/24) for i in range(25)], NO, 14/z); k = FO/z
    for i, (u, w, h, c) in enumerate(((.17, .7, .95, CR), (.27, .5, .7, RO), (.36, .62, 1.0, OM), (.60, .55, .9, RN), (.73, .5, .72, RM), (.82, .7, 1.0, OM))):
        x, y = F(u); v = 6*S(2.6*t+i*1.3)*k/90; s += p(f'M{x-w*k/2:.1f} {y:.1f}H{x+w*k/2:.1f}Q{x+w*k/2+v*.6:.1f} {y+h*k*.5:.1f} {x+w*k/2+v:.1f} {y+h*k:.1f}Q{x+v:.1f} {y+h*k*1.06:.1f} {x-w*k/2+v:.1f} {y+h*k*.97:.1f}Q{x-w*k/2+v*.4:.1f} {y+h*k*.5:.1f} {x-w*k/2:.1f} {y:.1f}Z', c)
    return s


def dessin_20(t):
    """La rue en perspective, au couchant ; il court vers la maison de Jean, tout au bout. La caméra monte à la seule fenêtre allumée."""
    m = douce(42.12, 42.95, t); av = 2.4*(t-41.3); s = p(carre(-400, -1400, 1900, 3200), CR)+el(765, 330, 205, 205, RO); q = lambda *P: poly([pj(*a) for a in P])
    for x, y, w in ((180, 150, 230), (900, 90, 210), (120, 380, 150)): X = x+16*(t-41); s += p(f'M{X-w} {y}Q{X-w*.5:.0f} {y-46} {X-w*.1:.0f} {y-28}Q{X+w*.3:.0f} {y-60} {X+w} {y}Z', OM)
    s += oiseaux(t, [(330+i*52, 300-(i*41 % 70), .7) for i in range(4)], 41, 40, NO)
    ZJ = 17-av*.5; gx, gy = pj(0, 0, ZJ); k = .42*17/ZJ; s += lointain(ZJ)+g(f'translate({gx:.1f} {gy:.1f}) scale({k:.4f}) translate({-(JX+165)} -640)', maison_jean(t))
    s += p(f'M-400 {gy:.1f}H1500V1800H-400Z', '#cbb88f')
    CH = 3.0; s += p(q((-CH, 0, ZJ), (CH, 0, ZJ), (CH, 0, .72), (-CH, 0, .72)), '#e6d8b8'); rg = random.Random(17); zs = [21*.935**i for i in range(56)]      # la chaussée, pavée
    for i, (za_, zb_) in enumerate(zip(zs, zs[1:])):
        tir = [(rg.random() < .34, rg.choice(('#dccba6', '#efe4ca', '#d9c79f'))) for _ in range(12)]; a, b = min(ZJ, za_-av), max(.7, zb_-av)      # les pavés sont au sol : ils viennent vers nous quand on avance
        if a <= b: continue
        for j, (oui, co) in enumerate(tir):
            if oui: xx = -CH+.5*j+.25*(i % 2); s += p(q((xx, 0, a), (min(CH, xx+.5), 0, a), (min(CH, xx+.5), 0, b), (xx, 0, b)), co)
        (l0, l1), (l2, _) = pj(-CH, 0, b), pj(CH, 0, b); s += tr(f'M{l0:.1f} {l1:.1f}H{l2:.1f}', '#cdbb94', min(4, 3.2/b))
    for xx in (-.86, .86): s += p(q((xx-.045, 0, ZJ), (xx+.045, 0, ZJ), (xx+.045, 0, .72), (xx-.045, 0, .72)), '#8d7a55')                                     # les rails du tramway mènent à sa porte
    for sg in (-1, 1): s += p(q((CH*sg, 0, ZJ), (CH*sg, 0, .72), (CH*sg, .16, .72), (CH*sg, .16, ZJ)), '#a8946b')+p(q((CH*sg, .16, ZJ), (CH*sg, .16, .72), (4.6*sg, .16, .72), (4.6*sg, .16, ZJ)), '#d3c19a')
    for z in (15, 11.5, 8, 4.9, 3.0):                                 # ombres des réverbères, couchées comme la sienne
        z -= av
        if z > 1.3: s += p(q((-3.36, .16, z), (-3.24, .16, z), (-4.2, .16, max(.8, z*.62)), (-4.4, .16, max(.8, z*.62))), '#b5a076')+p(q((3.24, .16, z), (3.36, .16, z), (2.1, 0, max(.8, z*.55)), (1.9, 0, max(.8, z*.55))), '#c3b088')
    H = [(13.2, 17, 8.5, 9.5), (9.6, 13.2, 11, 8), (6.6, 9.6, 8.6, 11.5), (4.2, 6.6, 12, 9), (2.2, 4.2, 9.5, 12.5), (.8, 2.2, 12, 10)]
    for z0, z1, hg, hd in H:                                          # du fond vers nous
        a, b = max(.75, z0-av), max(.8, min(ZJ, z1-av))
        if b <= .8: continue
        for sg, h, c, o in ((-1, hg, RM, RF), (1, hd, RF, RN)):
            X = 4.6*sg; s += p(q((X, 0, a), (X, 0, b), (X, h, b), (X, h, a)), c if (z0*10) % 2 < 1 else teinte(c, o, .5))+p(q((X, h, a), (X, h, b), (X-.35*sg, h+.5, b), (X-.35*sg, h+.5, a)), NO)+p(q((X, 0, a), (X, 0, b), (X, .5, b), (X, .5, a)), NO)
            n = max(1, round((z1-z0)/1.3)); k0 = int(z0*10); fc = teinte(c, NO, .28); ba = OM if sg < 0 else '#b59f74'; dep = X-.22*sg
            for y0 in (2.75, h-.35): s += p(q((dep, y0, a), (dep, y0, b), (dep, y0+.16, b), (dep, y0+.16, a)), ba)+p(q((X, y0-.12, a), (X, y0-.12, b), (dep, y0, b), (dep, y0, a)), NO)      # bandeau, corniche
            s += p(q((X, .5, a), (X, .5, b), (X, 2.6, b), (X, 2.6, a)), fc)
            for i in range(n):
                um, u0, u1 = z0+(z1-z0)*(i+.5)/n-av, z0+(z1-z0)*(i+.28)/n-av, z0+(z1-z0)*(i+.72)/n-av
                if u0 < .8: continue
                dw = (u1-u0)*.42; genre = (i+k0) % 3
                if genre == 0:                                        # porte
                    s += p(q((X, 0, u0), (X, 0, u1), (X, 2.3, u1), (X, 2.3, u0)), ba)+p(q((X, 0, u0+.06), (X, 0, u1-.06), (X, 2.15, u1-.06), (X, 2.15, u0+.06)), RN)
                else:                                                 # boutique : vitrine et store rayé
                    s += p(q((X, .55, u0-dw*.5), (X, .55, u1+dw*.5), (X, 2.2, u1+dw*.5), (X, 2.2, u0-dw*.5)), '#e8c9a0' if genre == 1 else RN)+tr(q((X, .55, u0-dw*.5), (X, .55, u1+dw*.5), (X, 2.2, u1+dw*.5), (X, 2.2, u0-dw*.5)), NO, min(6, 9/um))
                    A_, B_ = u0-dw*.8, u1+dw*.8; av_ = X-.75*sg
                    for m_ in range(6): e0, e1 = mix(A_, B_, m_/6), mix(A_, B_, (m_+1)/6); s += p(q((X, 2.6, e0), (X, 2.6, e1), (av_, 2.0, e1), (av_, 2.0, e0)), CR if m_ % 2 else RO)+p(q((av_, 2.0, e0), (av_, 2.0, e1), (av_, 1.82, e1), (av_, 1.82, e0)), OM if m_ % 2 else RM)
                for y in range(1, int(h/2.6)):
                    yb, yh = y*2.6+.62, y*2.6+2.12; f = (i*5+y*3+k0) % 7
                    s += p(q((X, yb, u0), (X, yb, u1), (X, yh, u1), (X, yh, u0)), '#e8c9a0' if f == 2 else RN)
                    if f in (0, 5): s += p(q((X, yb, u0), (X, yb, u1), (X, yh, u1), (X, yh, u0)), teinte(c, NO, .5))+''.join(tr('M'+'L'.join(f'{v[0]:.1f} {v[1]:.1f}' for v in (pj(X, yb+.2+.26*l, u0), pj(X, yb+.2+.26*l, u1))), RN, min(4, 5/um)) for l in range(6))
                    else:
                        for e0, e1 in ((u0-dw*.5, u0), (u1, u1+dw*.5)): s += p(q((X, yb, e0), (X, yb, e1), (X, yh, e1), (X, yh, e0)), teinte(c, NO, .5))
                        s += tr('M'+'L'.join(f'{v[0]:.1f} {v[1]:.1f}' for v in (pj(X, yb, (u0+u1)/2), pj(X, yh, (u0+u1)/2))), teinte(c, NO, .35), min(4, 5/um))
                    s += p(q((X, yb-.14, u0-.05), (X, yb-.14, u1+.05), (X, yb, u1+.05), (X, yb, u0-.05)), ba)
                    if f in (2, 4): bx_ = X-.42*sg; s += p(q((X, yb-.14, u0-.12), (X, yb-.14, u1+.12), (bx_, yb-.14, u1+.12), (bx_, yb-.14, u0-.12)), NO)+tr('M'+'L'.join(f'{v[0]:.1f} {v[1]:.1f}' for v in (pj(bx_, yb+.5, u0-.12), pj(bx_, yb+.5, u1+.12))), NO, min(5, 8/um))+''.join(tr('M'+'L'.join(f'{v[0]:.1f} {v[1]:.1f}' for v in (pj(bx_, yb-.14, mix(u0-.12, u1+.12, l/6)), pj(bx_, yb+.5, mix(u0-.12, u1+.12, l/6)))), NO, min(3, 4.5/um)) for l in range(7))
            zc = (a+b)/2                                              # une cheminée par maison
            if zc > 1: s += p(q((X, h+.4, zc-.3), (X, h+.4, zc+.3), (X, h+1.5, zc+.3), (X, h+1.5, zc-.3)), c)+p(q((X-.1*sg, h+1.5, zc-.36), (X-.1*sg, h+1.5, zc+.36), (X-.1*sg, h+1.68, zc+.36), (X-.1*sg, h+1.68, zc-.36)), NO)
    s += guirlande(t, 9.4-av, 6.6)+colonne(7.1-av)+banc(6.3-av)
    for z in (15, 11.5, 8, 4.9):                                      # réverbères
        z -= av
        if z < 1.2: continue
        for sg in (-1, 1): (x0, y0), (x1, y1) = pj(3.3*sg, 0, z), pj(3.3*sg, 3.9, z); w = FO*.05/z; s += p(carre(x0-w, y1, 2*w, y0-y1), NO)+p(f'M{x0-4*w:.1f} {y1:.1f}L{x0-3*w:.1f} {y1-9*w:.1f}H{x0+3*w:.1f}L{x0+4*w:.1f} {y1:.1f}Z', NO)+p(f'M{x0-2.4*w:.1f} {y1-1.4*w:.1f}L{x0-1.8*w:.1f} {y1-7.6*w:.1f}H{x0+1.8*w:.1f}L{x0+2.4*w:.1f} {y1-1.4*w:.1f}Z', CR)
    zr = mix(3.6, 12, _f(41.2, 42.75, t)**.85); xr = mix(-1.0, -1.45, _f(41.2, 42.75, t)); x, y = pj(xr, 0, zr); kr = FO*1.78/zr/262; 
    # son ombre : la même silhouette, couchée vers nous et étirée par le soleil bas
    s += g(f'matrix({1.05*kr:.4f} 0 {1.0*kr:.4f} {-1.55*kr:.4f} {x:.1f} {y-2*kr:.1f})', re.sub('#[0-9a-f]{6}', '#b8a57c', fuyard(t)))+g(f'translate({x:.1f} {y:.1f}) scale({kr:.4f})', fuyard(t))
    wx, wy = gx, gy-1180*k; z = zoom(1, 7.6/k, m); w = (1-1/z)/(1-k/7.6) if z > 1 else 0; return fond(CR)+g(f'translate({mix(wx, 540, m) if False else 540:.1f} 560) scale({z:.4f}) translate({-mix(540, wx, w):.2f} {-mix(560, wy, w):.2f})', s)


# ------------------------------------------------------------ 21 à 24 : chez Jean
VERTE = '#7b7f1c'
MOUST_ = 'M22 -106C34 -114 48 -112 56 -104C64 -98 72 -102 74 -112C82 -98 70 -88 58 -91C46 -94 36 -99 22 -106Z'   # longue, en guidon
def forme_jean(k): return [(mix(a[0], b[0], k), mix(a[1], b[1], k))+tuple(a[2:]) for a, b in zip(HOMME, RHINO)]


CORNE_J = [(-25, 12), (-21, -14), (-21, -44), (-28, -88, 1), (-4, -62), (15, -30), (25, 10), (0, 20)]
def perce(t): return .72*rampe(44.25, 45.12, t)+.28*rampe(44.95, 45.6, t)


PIV = (-38, -151)                                                     # là où le chapeau repose, à l'arrière du crâne
def pointe(t):
    """La pointe de la corne dans le repère de la tête (homme)."""
    b = perce(t); X, Y, a = -28*mix(.7, 1, b)*.62, -88*b*.66, math.radians(50); return 27+C(a)*X-S(a)*Y, -156+S(a)*X+C(a)*Y


def leve(t):
    """L'angle du chapeau tant que la corne le porte : appuyé derrière sur le crâne, devant sur la pointe."""
    X, Y = pointe(t); return rampe(44.2, 44.75, t)*min(0, math.degrees(math.atan2(Y-PIV[1], X-PIV[0]))-1.8)


@lru_cache(None)
def lache():
    """L'instant où la pointe atteint le bout du bord du chapeau : il ne tient plus. Rend (instant, angle, vitesse)."""
    an = leve; t = 44.3
    while t < 45.6 and math.hypot(pointe(t)[0]-PIV[0], pointe(t)[1]-PIV[1]) < 97: t += .005
    return t, an(t), (an(t)-an(t-.04))/.04


def chapeau_jean(t):
    """(x, y, angle) du point d'appui. 1, la corne soulève le bord avant, elle ne quitte pas le chapeau ;
    2, le bord lui échappe : il bascule en arrière en roulant sur le crâne ; 3, il tombe, avec son poids."""
    r = 1.5*S(2*t); tl, al, vl = lache()
    if t <= tl: return PIV[0], PIV[1]-r, leve(t)
    u = t-tl; T2 = .30; w = min(u, T2); v0 = min(vl, -70); acc = 2*(-104-al-v0*T2)/T2**2; th = al+v0*w+.5*acc*w*w; q = (w/T2)**2; x, y = PIV[0]-19*q, PIV[1]+20*q-r*(1-q)
    if u > T2: v = u-T2; x += -2*19/T2*v*.62; y += 2*20/T2*v+.5*760*v*v; th += (v0+acc*T2)*(1-math.exp(-2.2*v))/2.2*.55
    return x, y, th


def ombre_jean(t, b, k=0, vert=0, oeil=0):
    """L'ombre de Jean, 180 de haut. b : la corne qui perce au front ; k : il devient rhinocéros ; vert : la peau, à partir de la corne."""
    r = 1.5*S(2*t); c = '#4a150c'; P = [(q[0], q[1]-r*min(1, -q[1]/60))+tuple(q[2:]) for q in forme_jean(k)]; corps = P[1:-1]+[(mix(74, 60, k), 100, 1), (mix(-84, -112, k), 100, 1)]
    hx, hy = mix(27, 76, k), mix(-156, -104, k)-r; e = b*mix(.66, 1.05, k)
    cn = lambda f: g(f'translate({hx:.1f} {hy:.1f}) rotate({mix(50, 24, k):.1f}) scale({mix(.7, 1, b)*mix(.62, 1.0, k):.3f} {e:.3f})', p(lisse(CORNE_J), f)+(clip(lisse(CORNE_J), p('M-28 -90C-10 -56 4 -26 8 24H40V-96Z', JO)) if f == JA else '')) if b > .02 else ''
    pt = lambda f: g(f'translate(24 {-116-r:.1f}) rotate(8) scale({.52*max(0, k*2-1):.3f})', p(lisse(CORNE_J), f)) if k > .52 else ''
    d = lisse(corps); s = cn(c)+pt(c)+p(d, c)
    if vert > 0:
        o = p(d, VERTE)+clip(d, p('M-120 100V-160H-66C-104 -100 -96 -30 -88 100Z', OL)+g('', p('M-70 -140C-30 -100 -34 -50 -74 -6C-58 -56 -56 -96 -70 -140Z', OL)+p('M-34 -62C-14 -36 12 -30 44 -30C10 -18 -26 -26 -34 -62Z', OL)+p('M-30 -20C10 0 30 10 40 40C0 30 -30 20 -30 -20Z', OL), rampe(.6, 1, k)))+cn(JA)+pt(JO)
        s += clip(rond(hx+44*(1-vert), hy-42*(1-vert), 340*vert), o)
    if oeil: s += p(f'M4 -98Q20 -110 38 -94Q26 {-94+12*oeil:.1f} 14 {-92+9*oeil:.1f}Z', JA)+el(21, -95, 3.5, 5*oeil, NO)
    if t < 46.25: x_, y_, th = chapeau_jean(t); s += g(f'translate({x_-PIV[0]:.2f} {y_-PIV[1]:.2f}) rotate({th:.2f} {PIV[0]} {PIV[1]})', p('M-60 -158Q0 -174 64 -158Q66 -148 58 -148Q0 -160 -56 -146Q-66 -148 -60 -158Z', c)+p('M-38 -160L-44 -236Q0 -248 46 -236L40 -160Z', c))
    return s


def motif(x, y, c, k=1, a=0): return g(f'translate({x:.0f} {y:.0f}) rotate({a:.1f}) scale({k:.2f})', p('M0 46C-4 10 -30 6 -38 -22C-14 -20 -4 -4 0 14C4 -4 14 -20 38 -22C30 6 4 10 0 46Z', c)+p('M0 6C-14 -14 -12 -40 0 -58C12 -40 14 -14 0 6Z', c))


def papier_peint(t, pousse=0, y1=900, nuit=0):
    n = lambda c: teinte(c, RN, nuit); s = p(carre(-300, -400, 1700, 1700), n(RO)); s += p('M-300 -400H1400V-160L-300 420Z', n('#a92d1b'))
    for i in range(-1, 9):
        for j in range(-2, 8):
            x, y = i*150+(j % 2)*75, j*130+40; s += motif(x, y, n(RM), 1+1.1*pousse*(1+.3*((i*3+j) % 3)), 9*S(1.5*t+i+j)*pousse+3*S(1.2*t+i))
    return s+p(carre(-300, 930, 1700, 20), n(RF))


CASSE = 47.26
def mur_21(t):
    """Le mur de la chambre et l'ombre de Jean ; aussi ce qu'on voit par la fenêtre au plan 20."""
    b = perce(t); mal = rampe(43.1, 43.3, t)*(1-rampe(44.0, 44.3, t)); k = rampe(45.95, 47.15, t); vert = rampe(45.72, 46.7, t); voix = rampe(46.74, 46.9, t)*(1-rampe(47.6, 47.9, t)); no = rampe(CASSE, CASSE+.7, t); ch = rampe(49.1, 49.5, t)
    s = papier_peint(t, rampe(47.4, 49.2, t), 1200, .62*no)
    if t > CASSE-.02:                                                  # la lumière de la lampe cassée s'échappe, rougit, monte et devient le soleil
        so = rampe(CASSE, CASSE+1.0, t); R_ = mix(34, 170, so**.8); s += el(f'{mix(900, 300, so):.1f}', f'{mix(800, 330, so)-150*S(PI*so):.1f}', f'{R_:.1f}', f'{R_:.1f}', teinte('#fff6cf', '#c9452b', min(1, 1.5*so)))
    a = 3.5*S(7*t)*mal+2*S(1.4*t)-9*S(PI*_f(46.7, 47.8, t))+10*ch+1.6*S(46*t)*voix
    return s+g(f'translate({500+130*ch:.1f} {1000+30*mal*abs(S(3.5*t)):.1f}) rotate({a:.2f}) scale({3.8+.5*ch:.3f})', ombre_jean(t, b, k, vert, rampe(47.3, 47.55, t)*(1-.9*(48.4 < t < 48.47))))


def lampe_chevet(t):
    """L'ampoule éclate quand sa voix se casse."""
    u = t-CASSE; s = p('M890 950h20v-190h-20Z', NO)+p('M838 948H962V966H838Z', NO); v = max(0, u); ab = g(f'translate({900+150*v:.0f} {770+900*v*v:.0f}) rotate({9*S(50*t)*rampe(46.8, 47.2, t)*(u < 0)+300*v:.1f})', p('M-74 0L-38 -118H38L74 0Z', CR if u < 0 else OM)+p('M8 -118H38L74 0H22Z', OM if u < 0 else '#a89468'))
    if u < 0: s += el(900, 772, 26, 9, '#fff6cf')
    s += ab
    if 0 < u < .6:
        for i in range(11): r = random.Random(50+i); s += g(f'translate({900+r.uniform(-420, 420)*u:.0f} {740+r.uniform(-620, 60)*u+1300*u*u:.0f}) rotate({r.uniform(-900, 900)*u:.0f})', p('M-15 11L4 -20L17 13Z', CR))
    return s


def roseau(x, h, pen, c, w=30):
    X = x+pen; return p(f'M{x-w} 0C{x-w*.8:.0f} {-h*.4:.0f} {x+pen*.3-w*.5:.0f} {-h*.75:.0f} {X:.0f} {-h:.0f}C{x+pen*.3+w*.6:.0f} {-h*.72:.0f} {x+w*.9:.0f} {-h*.4:.0f} {x+w} 0Z', c)


def herbes(t):
    """Les herbes montent du plancher ; elles s'écartent au milieu, devant la bête."""
    s = ''; ch = rampe(49.1, 49.5, t)
    for l, (c, n, h, w, d) in enumerate(((RN, 15, 620, 32, 0), (JF, 14, 520, 34, .12), (JO, 13, 400, 36, .24))):
        r = random.Random(40+l)
        for i in range(n):
            x = -60+i*1200/(n-1)+r.uniform(-26, 26); e = abs(x-560)/560; H_ = h*r.uniform(.8, 1.12)*(.42+.85*min(1, e)**1.1)*sort(47.5+d+.4*r.random(), 48.5+d+.4*r.random(), t)
            if H_ > 4: s += g('translate(0 1130)', roseau(x, H_, (1 if x > 560 else -1)*(26+150*ch)+34*S(1.7*t+i*.7+l), c, w))
    return s


OUVERTE = .088
def battant(f):
    """La porte de la chambre, ses gonds au bord droit : entrouverte sur sa tranche, puis refermée. f : part de l'image qu'elle couvre."""
    x = 1090*(1-f); return g(f'translate({x:.1f} 0) scale({f*1.01:.4f} 1)', porte_face()+fond(NO, .42*(1-f)))+p(carre(x-15*(1-f), -200, 15*(1-f)+1, 1800), RN)


def chambre_21(t):
    """Le mur, la commode, la lampe : la même pièce vue par la fenêtre au plan 20, puis de l'intérieur."""
    return mur_21(t)+p(carre(-300, 966, 1700, 900), NO)+p(carre(-300, 966, 1700, 20), JF)+''.join(p(carre(x, 1030, 380, 190), 'none', '#4a3a2c', 6)+el(x+190, 1125, 14, 14, JF) for x in (60, 560))+lampe_chevet(t)


def dessin_21_23(t):
    """Une seule scène, sans coupe : l'ombre de Jean, la corne qui perce, la peau qui verdit, la lampe qui casse, les herbes qui poussent."""
    z = 1+.012*(t-42.95)+.06*rampe(48.9, 49.6, t); s = chambre_21(t)
    if t > 47.45:
        m = rampe(47.45, 48.3, t); s += p(carre(-300, 1420-330*m, 1700, 900), NO)+herbes(t)+p(carre(-300, 1110+300*(1-m), 1700, 900), NO)+''.join(tr(f'M{(i*197) % 1080-60+14*S(2*t+i):.0f} {1134+300*(1-m)+i*22:.0f}h{90+(i*53) % 130}', (JF, RM)[i % 2], 7) for i in range(12))
    return fond(NO)+g(f'translate(540 560) scale({z:.4f}) translate(-540 -560)', s)


def dessin_porte(t):
    """24 : la porte rouge, le silence, la corne ; puis on passe par le trou."""
    im = 49.94; k = sort(im, im+.10, t); tr_ = amorti(t-im, 26, 8, 44)+(4*S(60*t)*rampe(49.62, 49.9, t) if t < im else 0); s = porte_face()
    if t > im:
        O = [(-150, -40), (-96, -128), (-20, -96), (30, -176), (84, -92), (170, -60), (120, 16), (176, 104), (64, 92), (10, 168), (-54, 96), (-160, 92), (-104, 20)]; z = mix(.5, 1.42, k)*(1+.5*rampe(50.38, 50.6, t))
        t_ = poly([(540+x*z, 560+y*z) for x, y in O]); rec = rampe(50.36, 50.56, t); s += p(poly([(540+x*z*1.12, 560+y*z*1.12) for x, y in O]), NO)+p(t_, teinte(NO, JA, rampe(50.36, 50.5, t)))
        for i in range(9):
            a = i*2*PI/9+.3; u = t-im; q = 160+1500*u; s += eclat_bois(540+q*C(a), 560+q*S(a)+900*u*u, .8, i+7*u, 2*i+9*u, i*1.05+6*u, RO, i) if u < .5 else ''
        if rec < 1:
            h = mix(.3, 1, k)*(1-rec); d = 'M-124 96C-124 -60 -104 -270 44 -420C16 -300 92 -120 124 96Q0 170 -124 96Z'
            s += clip(t_+carre(-100, -200, 1300, 760), g(f'translate(540 {590+500*rec:.0f}) scale({1.3*h+.05:.3f}) rotate({4*S(12*t):.1f})', p(d, CR)+clip(d, p('M44 -424C-20 -240 40 -40 20 160H160V-420Z', OM)+tr('M-120 60Q0 120 130 60M-108 10Q0 66 126 10M-94 -40Q0 10 122 -40', JF, 9))))
    return g(f'translate({tr_:.1f} {tr_*.6:.1f}) translate(540 560) scale({zoom_porte(t):.4f}) translate(-540 -560)', s)


def zoom_porte(t): return 1+.07*max(0, t-49.5)


def porte_face():
    s = p(carre(-60, -60, 1200, 1500), RO)+''.join(p(carre(x, y, 360, h), RM)+p(carre(x+22, y+22, 316, h-44), RO)+p(f'M{x+22} {y+h-22}V{y+h*.6:.0f}L{x+338} {y+h*.3:.0f}V{y+h-22}Z', '#a92d1b') for x in (120, 600) for y, h in ((-30, 330), (380, 400), (860, 420)))
    return s+p(carre(1000, 560, 46, 160), NO)+el(1023, 612, 27, 27, JF)+el(1018, 606, 11, 11, JA)+p('M1017 662h12v34h-12Z', JF)


def dessin(t):
    if t < 36.95: return dessin_16(t)
    if t < FIN17: return dessin_17(t)
    if t < 42.95:
        return dessin_18_19(t) if t < VU else dessin_18_19(t, dessin_20(t)) if t < 41.62 else dessin_20(t)
    if t < 49.62:
        f = mix(OUVERTE+.004*S(1.3*t), 1, _f(49.16, 49.5, t)**1.9); z = mix(1+.012*(t-42.95)+.06*rampe(48.9, 49.6, t), 1, _f(49.16, 49.5, t)); return dessin_21_23(t)+g(f'translate(540 560) scale({z:.4f}) translate(-540 -560)', battant(f))
    return dessin_porte(t)


if __name__ == '__main__':
    T = [float(a) for a in sys.argv[1:]]; rendre(dessin, 'out/rhino-ep', 34.86, 50.6, instants=T or None)
