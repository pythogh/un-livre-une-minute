"""Livre 05, plans 16 à 24 : l'escalier, Madame Bœuf, la course, la chambre de Jean, la porte."""
import re, sys
from commun import *
from affiche import _f
from corps import pli
import pilotes as L0, lot1 as L1, lot2 as L2, papier as PA, porte as PT, rue as RU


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


# ------------------------------------------------------------ 20 : la course, dans la rue des plans 8 et 9
def fuyard(t, ombre=None):
    """Bérenger de dos, qui court : 264 de haut. Les pieds se posent l'un devant l'autre, presque sur une ligne ; la jambe qui revient se replie et montre sa semelle. Les pans du manteau battent, l'écharpe file derrière lui."""
    c = ombre or NO; ph = 11.5*t; reb = 11*abs(C(ph)); f = 8*S(ph-.8); s = ''; bal = S(ph)
    for sg, l in sorted(((-1, S(ph)), (1, -S(ph)))):                  # l > 0 : la jambe revient, pliée ; l < 0 : elle pousse, tendue
        u, v = max(0, l), max(0, -l); hx, gx, px = sg*13, sg*(14+3*u), sg*(8+3*u); py = -5-66*u**1.3+reb*v*.6; gy = -62-8*u
        s += p(lisse([(hx-15, -130), (hx+15, -130), (gx+12.5, gy), (px+7.5, py-8), (px-7.5, py-8), (gx-12.5, gy)], 5), c)
        s += p(f'M{px-9:.1f} {py-15:.1f}Q{px:.1f} {py-20:.1f} {px+9:.1f} {py-15:.1f}L{px+10.5:.1f} {py+3:.1f}Q{px:.1f} {py+7:.1f} {px-10.5:.1f} {py+3:.1f}Z', c)                       # le talon
        if u > .12: s += el(f'{px:.1f}', f'{py+9*u:.1f}', 10.5, f'{5+15*u:.1f}', c)+('' if ombre else el(f'{px:.1f}', f'{py+10*u:.1f}', 7, f'{2.5+12*u:.1f}', '#4a3427'))      # la semelle
    for sg, l in ((-1, -bal), (1, bal)):                              # les coudes pliés, près du corps, en opposition avec les jambes ; les avant-bras sont devant lui
        ex, ey = sg*(55+5*l), -150-15*l; s += p(lisse([(sg*18, -210), (sg*42, -203), (sg*(56+3*l), -184-6*l), (ex+sg*8, ey-4), (ex+sg*5, ey+13), (ex-sg*7, ey+17), (sg*36, -138), (sg*24, -160)], 6), c)
    s += p(lisse([(-20, -212), (-40, -203), (-45, -176), (-39, -142), (-43+f, -86, 1), (-14+f*.7, -94), (3+f*.6, -84, 1), (20+f*.7, -94), (45+f, -86, 1), (39, -142), (45, -176), (40, -203), (20, -212)], 6), c)
    s += g('translate(0 -158) scale(.5)', p('M-40 -150C-42 -196 -26 -212 0 -212C26 -212 42 -196 40 -150C38 -124 22 -108 0 -108C-22 -108 -38 -124 -40 -150Z', c)+el(-41, -152, 7, 13, c)+el(41, -152, 7, 13, c)+p('M-22 -122H22V-88H-22Z', c)+p('M-44 -150C-60 -168 -58 -192 -42 -198C-44 -216 -24 -226 -12 -218C-2 -232 18 -230 24 -218C40 -222 52 -206 44 -194C60 -184 56 -162 44 -150Z', c))
    v = 9*S(13*t)
    if not ombre: s += p(f'M6 -212L22 -214C{40+v:.0f} -226 {58+v:.0f} {-206-v:.0f} {82+v:.0f} {-222-v:.0f}L{88+v:.0f} {-200-v:.0f}C{62+v:.0f} {-186-v:.0f} 36 -204 12 -196Z', EO)+p('M-23 -216Q0 -204 23 -216L25 -198Q0 -186 -25 -198Z', EC)
    return g(f'translate({2.5*bal:.2f} {-reb:.1f}) rotate({1.6*bal:.2f} 0 -120)', s)


KJ, ZJ = 2.818, 7.3                                                   # la maison de Jean, au bout de la rue : un étage y vaut un étage de la rue ; sa profondeur
XJ, HJ = 0, 1017                                                    # son axe ; la hauteur de la fenêtre, dans son dessin
@lru_cache(None)
def murs_tour():
    """Les murs de la tour, sans la fenêtre de Jean : pierres d'angle, briques, corbeaux sous les bandeaux, un œil-de-bœuf, la porte et ses deux lanternes, le toit et sa girouette."""
    s = p('M-3 -1392h6v-112h-6ZM-46 -1470H40l-14 -11v22Z', NO)+p('M40 -1470l-22 -15v30ZM-46 -1470l-20 -15h22l10 15l-10 15h-22Z', NO)+p(carre(84, -1400, 44, 150), NO)+p(carre(77, -1412, 58, 16), RF)
    toit = 'M-218 -1221L0 -1392L218 -1221Z'; s += p(toit, NO)+clip(toit, ''.join(tr(''.join(f'M{x} {y}q14 15 28 0' for x in range(-224+14*(j % 2), 224, 28)), '#4a3427', 3.4) for j, y in enumerate(range(-1366, -1222, 24))))+tr('M-214 -1224L0 -1388L214 -1224', '#e88463', 6)
    s += p('M-195 0V-1221H195V0Z', RN); r = random.Random(14)
    for y in range(-1190, -40, 34):
        for x in range(-150, 140, 58):
            if r.random() < .20: s += p(carre(x+(y//34 % 2)*24, y, 44, 17), ('#561a0f', '#4b160c', '#2f0c07')[r.randrange(3)])
    for sg in (-1, 1):
        s += ''.join(p(carre(-195 if sg < 0 else 195-w, y, w, 33), '#70261a') for i, y in enumerate(range(-1200, -30, 41)) for w in ((44, 28)[i % 2],))+p(carre(-195 if sg < 0 else 188, -1221, 7, 1221), '#d2664a')      # les pierres d'angle ; le soleil borde la tour des deux côtés
    s += p(carre(-195, -34, 390, 34), '#2b0d08')
    for y in (407, 814, 1221): s += ''.join(p(f'M{x} {-y+12}h18v13q0 11 -9 11q-9 0 -9 -11Z', '#a98a68') for x in range(-180, 170, 38))+p(carre(-208, -y-10, 416, 22), OM)+p(carre(-208, -y-10, 416, 6), CR)+p(carre(-208, -y+12, 416, 7), NO)
    s += el(0, -615, 66, 66, OM)+el(0, -615, 66, 66, 'none', '#a98a68', 5)+el(0, -615, 50, 50, NO)+tr('M0 -665V-565M-50 -615H50', OM, 7)+el(0, -615, 11, 11, OM)+''.join(g(f'rotate({a} 0 -615)', p(carre(-9, -692, 18, 26), '#a98a68')) for a in (0, 90, 180, 270))      # l'œil-de-bœuf
    s += p('M-86 0V-300A86 74 0 0 1 86 -300V0Z', OM)+p('M-66 -300A66 55 0 0 1 66 -300Z', '#e8a06f')+tr('M0 -300V-354M0 -300L-46 -340M0 -300L46 -340', OM, 6)+p(carre(-66, -300, 132, 300), RM)+''.join(p(carre(x, y, 44, h), RF)+p(carre(x+5, y+5, 39, h-5), '#a02a19') for x in (-52, 8) for y, h in ((-278, 118), (-136, 108)))+el(-3, -146, 5, 5, JF)+p(carre(-66, -306, 132, 9), OM)
    for sg in (-1, 1): s += tr(f'M{sg*128} -262q0 -20 {-sg*18} -20', NO, 6)+p(f'M{sg*128-17} -250L{sg*128-11} -206H{sg*128+11}L{sg*128+17} -250Z', CR)+p(f'M{sg*128-21} -249L{sg*128} -272L{sg*128+21} -249ZM{sg*128-13} -207h26v8h-26Z', NO)
    return s+p(carre(-104, -14, 208, 14), OM)+p(carre(-124, 0, 248, 12), '#a98a68')


def maison_jean(t):
    """La tour de Jean, devant le soleil. Un seul point allumé : sa fenêtre, entre deux volets rouges. Sol à 0, axe à 0."""
    s = murs_tour()+''.join(p(carre(x, -1122, 54, 226), RF)+p(carre(x+5, -1117, 44, 216), RM)+''.join(p(carre(x+9, y, 36, 9), RF) for y in range(-1106, -912, 20)) for x in (-146, 92))
    v = carre(-82, -1119, 164, 220); s += p(v, RO)+clip(v, g(f'translate(0 -{HJ}) scale({1/7.6:.5f}) translate(-540 -560)', chambre_21(t)+battant(OUVERTE)))      # l'ombre au chapeau, déjà là
    return s+tr(v, OM, 9)+p(carre(-100, -897, 200, 18), CR)+''.join(p(f'M{x} -879h14v12q0 12 -14 12Z', '#a98a68') for x in (-78, 64))


COIN = 4.9                                                            # la rue s'arrête là : au-delà passe une rue transversale, devant la tour
@lru_cache(None)
def buisson(i, w, h):
    """Un arbuste : un seul massif de feuillage aux bords bouclés, éclairé par derrière ; quelques touffes plus sombres. Sol à 0."""
    from shapely.geometry import Point, box
    from shapely.ops import unary_union
    r = random.Random(i); n = max(7, int(w/15)); B = [Point(w/2*C(a)*r.uniform(.80, .9), -h*.36-h*.55*S(a)*r.uniform(.84, 1)).buffer(r.uniform(.13, .19)*h+7) for a in np.linspace(-.25, PI+.25, n)]
    U = unary_union(B+[box(-w*.42, -h*.62, w*.42, 0)]).intersection(box(-w, -2*h, w, 0)); U = U if U.geom_type == 'Polygon' else max(U.geoms, key=lambda q: q.area); d = poly(list(U.exterior.coords)[:-1])
    t_ = ''.join(tr(f'M{x:.0f} {y:.0f}q{e*.5:.0f} {-e*.7:.0f} {e:.0f} 0q{e*.5:.0f} {-e*.6:.0f} {e:.0f} {e*.1:.0f}', '#6e2415', 5) for _ in range(max(3, int(w/42))) for x, y, e in ((r.uniform(-w*.36, w*.2), r.uniform(-h*.72, -h*.2), r.uniform(12, 19)),)); return p(d, '#d2664a')+clip(d, g('translate(0 7)', p(d, '#451309'))+t_)


def arbre(i, h):
    """Un petit arbre : un tronc, deux branches, une boule de feuilles."""
    return p(f'M-9 0L-6 {-h*.55:.0f}H6L10 0Z', NO)+tr(f'M0 {-h*.36:.0f}L-26 {-h*.56:.0f}M0 {-h*.42:.0f}L24 {-h*.6:.0f}', NO, 7)+g(f'translate(0 {-h*.42:.0f})', buisson(i, h*.62, h*.60))


def arbustes():
    """Au pied de la tour : quelques arbustes et un petit arbre, avec des trouées entre eux."""
    L = ((-262, 120, 92), (-392, 170, 128), (-690, 150, 104), (-820, 210, 140), (-1240, 180, 120), (-1700, 230, 150), (268, 130, 104), (560, 190, 132), (690, 130, 92), (1090, 210, 140), (1560, 190, 120))
    return g('translate(850 0)', arbre(5, 300))+g('translate(-1010 0)', arbre(6, 330))+''.join(g(f'translate({x} 0)', buisson(20+i, w, h)) for i, (x, w, h) in enumerate(L))


def baraque(c, w, h, genre):
    """Une petite maison isolée : un pignon ou un long toit, une seule ouverture."""
    if genre == 'pignon': s = p(f'M{-w/2} 0V{-h}L0 {-h-w*.52:.0f}L{w/2} {-h}V0Z', c)+p(carre(w*.14, -h-w*.52, 26, w*.3), NO)+tr(f'M{-w/2-16} {-h+13}L0 {-h-w*.52:.0f}L{w/2+16} {-h+13}', NO, 20)+tr(f'M{-w/2-14} {-h+4}L0 {-h-w*.52-9:.0f}L{w/2+14} {-h+4}', '#e88463', 5)
    else: s = p(carre(-w*.30, -h-128, 30, 80), NO)+p(carre(-w/2, -h, w, h), c)+p(f'M{-w/2-14} {-h+6}L{-w/2+34} {-h-92}H{w/2-34}L{w/2+14} {-h+6}Z', NO)+tr(f'M{-w/2+34} {-h-92}H{w/2-34}', '#e88463', 5)
    s = p(f'M{-w*1.7:.0f} 22C{-w*1.1:.0f} -34 {-w*.8:.0f} -30 {-w*.5:.0f} -22H{w*.5:.0f}C{w*.8:.0f} -30 {w*1.2:.0f} -28 {w*1.8:.0f} 22Q0 78 {-w*1.7:.0f} 22Z', '#8c2616')+s+p(f'M{(0 if genre == "pignon" else -w*.22)-32:.0f} 0h64l22 46q-54 9 -108 0Z', '#c5553a')+g(f'translate({w*.56:.0f} 8)', buisson(int(w), 110, 74))+g(f'translate({-w*.62:.0f} 6)', buisson(int(w)+1, 84, 56))      # sa butte, son allée, deux touffes : elle est posée
    if genre != 'pignon': s += p(carre(w*.10, -h*.66, 60, 62), OM)+p(carre(w*.10+8, -h*.66+8, 44, 46), NO)+tr(f'M{w*.10+30:.0f} {-h*.66+8:.0f}v46', OM, 5)
    X = 0 if genre == 'pignon' else -w*.22; return s+p(carre(X-32, -h*.78, 64, h*.78), OM)+p(carre(X-24, -h*.78+9, 48, h*.78-9), RF)


BARAQUES = ((-3050, 11.5, '#6a1f11', 330, 210, 'long'), (-1560, 8.7, '#581b0f', 230, 205, 'pignon'), (1720, 9.0, '#5e1d10', 320, 200, 'long'))      # trois, pas une de plus : (x, profondeur, couleur, largeur, hauteur, forme)


def camera_20(t):
    """Un seul mouvement, sans zoom : la caméra court derrière lui, puis décolle, monte le long de la maison et arrive à la fenêtre.
    On règle où la fenêtre est dans l'image, et à quelle distance ; la hauteur de la caméra en découle."""
    u = _f(41.2, 42.95, t); fin = KJ/7.6; e = .13*u+.87*u**2.7; d = ZJ*(fin/ZJ)**e
    w = _f(.16, 1, u); w = w*w*(3-2*w); px, py = mix(X20, 540, w), mix(Y20, 560, w); return XJ-(px-540)*d, RU.SOLY-KJ*HJ-(py-400)*d, ZJ-d


X20, Y20 = 540, 400+(480-2.818*1017)/7.3                      # où la fenêtre est au départ : la caméra est alors exactement celle des plans 8 et 9
def q_ombre(cz):
    """Les deux bandes de soleil, de part et d'autre de l'ombre de la tour : son ombre à lui n'existe que là."""
    return ''.join(RU.q((sg*550, RU.SOLY, ZJ), (sg*4000, RU.SOLY, ZJ), (sg*4000, RU.SOLY, cz+.11), (sg*550, RU.SOLY, cz+.11)) for sg in (-1, 1))


def dessin_20(t):
    """La même rue qu'aux 8 et 9. Bérenger court vers la maison de Jean ; la caméra le suit, les façades passent, puis elle monte vers la fenêtre allumée."""
    RU.CAM[:] = camera_20(t); cx, cy, cz = RU.CAM
    try:
        SX, SY, R = 540, 250, 215; s = p(carre(-1200, -1300, 3500, 2900), '#c5432a')+''.join(el(SX, SY, R*k, R*k, co) for k, co in ((2.3, '#cf4f31'), (1.75, '#da6140'), (1.33, '#e88463'), (1, CR)))
        for a, b, w in ((372, 150, 78), (730, 40, 92)): X = a+9*(t-41); s += p(f'M{X-w:.1f} {b}Q{X-w*.5:.1f} {b-15} {X-w*.1:.1f} {b-9}Q{X+w*.3:.1f} {b-20} {X+w:.1f} {b}Z', '#f3c3a4')
        s += RU.sol_vivant(550, COIN)
        for z, h, co, f_ in ((30, 1500, '#b84a30', .4), (13, 620, '#a5341f', 2.1)):      # deux collines, très simples
            bas = RU.P(0, RU.SOLY, 8)[1]; s += p(poly([(RU.P(-32000, 0, z)[0], bas)]+[RU.P(x, RU.SOLY-h*(.72+.28*S(x/2600+f_)), z) for x in range(-32000, 32001, 400)]+[(RU.P(32000, 0, z)[0], bas)]), co)
        (x, y), k = RU.P(XJ, RU.SOLY, ZJ), KJ/(ZJ-cz); T_ = f'translate({x:.3f} {y:.3f}) scale({k:.5f})'; s += ''.join(g(f'translate({X_:.2f} {Y_:.2f}) scale({KJ/(z_-cz):.5f})', baraque(co, w_, h_, ge)) for x_, z_, co, w_, h_, ge in BARAQUES for X_, Y_ in (RU.P(x_, RU.SOLY, z_),))+p(RU.q((-9000, RU.SOLY, 7.75), (9000, RU.SOLY, 7.75), (9000, RU.SOLY, ZJ-.22), (-9000, RU.SOLY, ZJ-.22)), '#7a2112')+g(T_, arbustes()+maison_jean(t))+RU.cote.__wrapped__(-1, True, 2)+RU.cote.__wrapped__(1, True, 2); O = '#7a2112'
        u = _f(41.2, 42.95, t); r_ = min(1, u/.80); z = 1.9+5.0*r_; X = mix(-770, XJ, _f(.15, 1, r_)**1.5); d = z-cz
        if d > .5:
            x, y = RU.P(X, RU.SOLY, z); k = 770/264/d; dt = max(d/2.84, d-1.3); xt, yt = RU.P(X, RU.SOLY, cz+dt)      # son ombre, couchée vers nous, parallèle à celle de la tour : même soleil
            s += clip(q_ombre(cz), g(f'matrix({k:.4f} 0 {-(xt-x)/264:.4f} {-(yt-y)/264:.4f} {x:.1f} {y-3*k:.1f})', fuyard(t, O)))+el(f'{x:.1f}', f'{y:.1f}', f'{44*k:.1f}', f'{7*k*(480-cy)/480:.1f}', O)+g(f'translate({x:.1f} {y:.1f}) scale({k:.4f})', fuyard(t))
    finally: RU.CAM[:] = 0, 0, 0
    return fond('#c5432a')+s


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
    cn = lambda f: g(f'translate({hx:.1f} {hy:.1f}) rotate({mix(50, 24, k):.1f}) scale({mix(.7, 1, b)*mix(.62, 1.0, k):.3f} {e:.3f})', p(lisse(CORNE_J), f)+(clip(lisse(CORNE_J), p('M-28 -90C-10 -56 4 -26 8 24H40V-96Z', OM)) if f == CR else '')) if b > .02 else ''
    pt = lambda f: g(f'translate(24 {-116-r:.1f}) rotate(8) scale({.52*max(0, k*2-1):.3f})', p(lisse(CORNE_J), f)) if k > .52 else ''
    d = lisse(corps); s = cn(c)+pt(c)+p(d, c)
    if vert > 0:
        o = p(d, VERTE)+clip(d, p('M-120 100V-160H-66C-104 -100 -96 -30 -88 100Z', OL)+g('', p('M-70 -140C-30 -100 -34 -50 -74 -6C-58 -56 -56 -96 -70 -140Z', OL)+p('M-34 -62C-14 -36 12 -30 44 -30C10 -18 -26 -26 -34 -62Z', OL)+p('M-30 -20C10 0 30 10 40 40C0 30 -30 20 -30 -20Z', OL), rampe(.6, 1, k)))+cn(CR)+pt(CR)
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
def battant(f, t=0):
    """La porte de la chambre, ses gonds au bord droit : entrouverte sur sa tranche, puis refermée. f : part de l'image qu'elle couvre."""
    x = 1090*(1-f); return g(f'translate({x:.1f} 0) scale({f:.4f} 1)', porte_face()+fond(NO, .42*(1-f)))+p(carre(x-15*(1-f), -200, 15*(1-f)+1, 1800), RN)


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
    import lot4; return lot4.dessin_24(t)
def zoom_porte(t): return PT.zoom_porte(t)
def porte_face(): return PT.face_porte()


def dessin(t):
    if t < 36.95: return dessin_16(t)
    if t < FIN17: return dessin_17(t)
    if t < 42.95:
        return dessin_18_19(t) if t < VU else dessin_18_19(t, dessin_20(t)) if t < 41.62 else dessin_20(t)
    if t < 49.62:
        f = mix(OUVERTE+.004*S(1.3*t), 1, _f(49.16, 49.5, t)**1.9); z = mix(1+.012*(t-42.95)+.06*rampe(48.9, 49.6, t), zoom_porte(t), _f(49.16, 49.5, t)); return dessin_21_23(t)+g(f'translate(540 560) scale({z:.4f}) translate(-540 -560)', battant(f, t))
    return dessin_porte(t)


if __name__ == '__main__':
    T = [float(a) for a in sys.argv[1:]]; rendre(dessin, 'out/rhino-ep', 34.86, 50.6, instants=T or None)
