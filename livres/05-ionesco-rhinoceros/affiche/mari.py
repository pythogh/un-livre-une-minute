"""Livre 05, plans 16 à 20, essai du 29 décembre : l'ombre du mari. Le rhinocéros freine de face, sans se tourner ; son ombre au mur devient celle de Monsieur Bœuf ;
Madame Bœuf saute sur son dos ; il part vers nous, le mur tombe planche par planche, et le rond de lumière était le soleil du 20."""
from commun import *
from affiche import _f
import bete as BE, lot1 as L1, lot3 as L3

OMB = '#4a140b'; SX, SY, SR = 540, 250, 215                            # le rond de lumière : exactement le soleil du plan 20
GF, T1, TF = .51, 36.95, 37.44                                        # sa taille à l'arrêt ; il freine ; il est arrêté
LUM0, LUM1 = 36.70, 37.40                                             # l'escalier tombé, la lampe éclaire le mur
ENTRE, ARRIVE = 37.46, 38.28                                          # elle sort de la porte, à petits pas
OM0, OM1 = 38.42, 38.98                                               # l'ombre change
SA, SB = 40.28, 40.80                                                 # elle saute, elle se pose
PART, OUT = 40.98, 41.50                                              # il part vers nous
MUR = 41.02                                                           # les planches du mur tombent


XB, XO = 512, 338                                                     # la bête s'arrête là ; l'ombre est à sa gauche, pour que les deux visages tiennent dans le rond de lumière
PALIER, DOS = (884, 648, 1.12), (606, 480, 1.04)                      # Madame Bœuf : au bord du palier, puis en haut du dos, derrière les oreilles
def pousse(t):
    if t < T1: return .035+.625*_f(35.50, 37.18, t)**4.35
    G1 = .035+.625*((T1-35.5)/1.68)**4.35; v = .625*4.35/1.68*((T1-35.5)/1.68)**3.35; D = TF-T1; x = _f(T1, TF, t); return G1+min(v*D, 2.9*(GF-G1))*(x-2*x*x+x**3)+(GF-G1)*(3*x*x-2*x**3)


def choc(t): u = t-TF+.10; return 30*math.exp(-6*u)*S(13*u) if u > 0 else 0       # le nez plonge quand il s'arrête
def pli(t): u = t-SB; return 40*math.exp(-6.5*u)*S(14*u) if u > 0 else 0           # le dos cède quand elle se pose
def galop(t): return max(1-rampe(36.95, TF, t), rampe(PART, PART+.12, t))
def place(t): G = pousse(t); w = (G-.035)/(GF-.035); return mix(540, XB, w), mix(560, 800, w), 2.197*G


def bete(t, dame=''):
    """La bête de face : le corps, les pattes, puis la tête. dame : Madame Bœuf, assise entre le dos et la tête."""
    x, y, r = place(t); q = galop(t); ph = 15*(t-36); b = 16*abs(S(ph))*q; resp = 1+.008*S(2.6*t)*(1-q); rec = 26*rampe(40.84, PART, t)*(1-rampe(PART, PART+.1, t)); d = choc(t)+pli(t)+rec
    s = g(f'translate({x:.2f} {y+300*r:.2f}) scale({r:.4f})', g(f'translate(0 {-b+.45*d:.2f}) scale({2-resp:.4f} {resp:.4f})', BE.corps_face())+BE.patte_face(1, 110*max(0, -S(ph))*q)+BE.patte_face(-1, 110*max(0, S(ph))*q))
    f = r*mix(1.36, 1.10, rampe(T1, TF+.1, t)); cl = 1-.92*(math.exp(-((t-39.35)/.045)**2)+math.exp(-((t-SB-.05)/.05)**2)); v = 2.2*S(1.5*t)*(1-q)
    return s+dame+g(f'translate({x+9*S(ph)*q*r/2.2:.2f} {y+d*r+3*S(2.6*t)*(1-q):.2f}) rotate({v:.2f}) scale({f:.4f})', BE.tete_face(max(.08, cl), 5*S(PI*_f(39.5, 39.75, t))-4*S(PI*_f(38.1, 38.3, t))))


# ------------------------------------------------------------ l'ombre
def ouvert(P, n):
    P = np.array([q[:2] for q in P]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; u = np.linspace(0, d[-1], n); return np.stack([np.interp(u, d, P[:, 0]), np.interp(u, d, P[:, 1])], 1)


@lru_cache(None)
def contours():
    """L'ombre de la bête, puis celle de l'homme : le même trait, de l'épaule gauche à l'épaule droite ; la pointe de la corne devient le haut du chapeau."""
    B = lissage([(-150, 160, 1), (-160, 10), (-142, -48), (-104, -86), (-90, -112), (-112, -134), (-118, -168), (-98, -186), (-74, -166), (-62, -140), (-40, -150), (-34, -196), (-14, -250), (22, -296, 1), (20, -240), (34, -190), (40, -150), (62, -140), (74, -166), (98, -186), (118, -168), (112, -134), (90, -112), (104, -86), (142, -48), (160, 10), (150, 160, 1)], 7)
    H = lissage([(-150, 160, 1), (-146, 0), (-104, -48), (-46, -70), (-52, -110), (-62, -150), (-58, -182), (-88, -180), (-106, -190), (-88, -200), (-68, -203), (-64, -250), (-38, -284), (2, -291), (40, -284), (66, -252), (70, -201), (94, -191), (112, -184), (104, -173), (62, -180), (62, -160), (84, -134), (70, -124), (84, -118), (92, -106), (104, -104), (107, -117), (113, -100), (103, -87), (86, -89), (68, -98), (66, -84), (56, -72), (30, -66), (34, -52), (100, -34), (140, 0), (150, 160, 1)], 7)
    def deux(P): i = min(range(len(P)), key=lambda k: P[k][1]); return np.vstack([ouvert(P[:i+1], 130), ouvert(P[i:], 170)])
    return deux(B), deux(H)


def ombre(t):
    """Elle respire avec lui ; elle se tasse quand il plie, et le chapeau tressaute quand elle se pose."""
    B, H = contours(); k = rampe(OM0, OM1, t); L = _f(OM0, OM1, t); P = B*(1-k)+H*k; onde = 5*S(PI*L)*np.sin(P[:, 1]/21+24*t); P = P+np.stack([onde, 0*onde], 1)
    u = t-SB; h = 40*S(PI*_f(39.22, 39.95, t))**1.3*k+26*S(PI*_f(0, .34, u))+9*S(PI*_f(.34, .52, u)); T_ = [tuple(a) for a in P]
    bas = p(poly([(-150, 156), (150, 156), (168, 480), (-172, 480)]), OMB); s = p(poly(T_), OMB)      # l'ombre descend jusqu'au sol
    if k >= 1 and h > .3:                                              # le melon se soulève d'un bloc ; dessous, le crâne
        I = [i for i, a in enumerate(T_) if a[1] < -179.5]; i0, i1 = I[0], I[-1]; dome = [(-61+123*j/12, -181-31*S(PI*j/12)**.6) for j in range(13)]
        s = p(poly(T_[:i0]+dome+T_[i1+1:]), OMB)+g(f'translate(0 {-h:.1f}) rotate({-.22*h:.1f} -60 -185)', p(poly(T_[i0:i1+1]), OMB))
    monte = 520*(1-rampe(36.85, 37.42, t)); return g(f'translate({XO} {440+monte+.8*choc(t)+.7*pli(t)+2.5*S(2.6*t):.2f}) rotate({1.2*S(1.5*t):.2f}) scale(1.42)', bas+s)


# ------------------------------------------------------------ le décor
def mur(t):
    """Le mur de planches ; la lampe y dessine le rond de lumière, l'ombre est dedans."""
    raies = ''.join(p(carre(x, -20, 5, 1130), '#8f2415', op=.35) for x in range(-90, 1100, 120)); s = p(carre(-60, -60, 1200, 1170), RF)+''.join(p(carre(x, -60, 6, 1170), RN) for x in range(-90, 1100, 120)); l = rampe(LUM0, LUM1, t)
    if l > 0:
        lu = p(carre(-60, -60, 1200, 1170), '#c5432a')+''.join(el(SX, SY, SR*k, SR*k, c) for k, c in ((2.3, '#cf4f31'), (1.75, '#da6140'), (1.33, '#e88463'), (1, CR)))+raies+ombre(t); s += lu if l >= 1 else clip(rond(SX, SY, 1300*l), lu)
    return s


def palier():
    """Ce qui reste du palier : un plancher cassé net, ses consoles, et la porte ouverte du bureau."""
    s = p(carre(842, 250, 250, 400), RN)+p(carre(866, 274, 230, 376), '#5a160c')+p(carre(842, 240, 250, 14), OM)+p(carre(866, 610, 230, 40), '#47110a')
    s += ''.join(p(f'M{x} 712l{a} {b}h34l{-a+8} {-b}Z', RF) for x, a, b in ((850, -12, 58), (930, 6, 90), (1010, -6, 44)))
    return s+p('M1100 648H812L790 660L822 672L776 686L830 700L806 716H1100Z', NO)+p('M1100 648H812L800 656H1100Z', '#c5553a')


def planches_sol(t):
    """Les débris : ils partent de derrière la bête et retombent à leur place."""
    r = random.Random(3); s = ''; x0, y0, k0 = place(t)
    for i in range(13):
        X, Y, a, k, c = r.uniform(0, 1080), r.uniform(1120, 1330), r.uniform(-28, 28), r.uniform(.5, 1), (RM, RO, '#a52c1a')[i % 3]; u = _f(36.98+.02*i, 37.50+.03*i, t)
        if u <= 0: continue
        s += L3.planche_bois(mix(x0, X, u), mix(y0+60, Y, u)-420*4*u*(1-u)*.5, a+(1-u)*(260+40*i)*(-1)**i, k*mix(.25, 1, u), c, RF)
    return s


def sol(t): return p(carre(-60, 1085, 1200, 400), RN)+p(carre(-60, 1085, 1200, 12), '#7a2112')
def hall(t): return mur(t)+palier()+sol(t)


def chute(t):
    """Le mur tombe, planche par planche, à partir du milieu ; derrière, la rue, avec le même soleil à la même place."""
    s = ''; plein = mur(t)+palier()
    for i in range(10):
        x = -90+120*i; u = max(0, t-MUR-.032*abs(i-4.2)); dy = 7000*u*u
        if dy < 1470: ep = min(9, dy*.2); s += g(f'translate(0 {dy:.1f}) rotate({(-1)**i*26*u*u:.2f} {x+60} 1100)', (p(carre(x+118, -52, ep, 1156), '#5a160c') if dy else '')+clip(carre(x, -60, 120.6, 1160), plein))
    u = max(0, t-MUR-.02); dy = 7000*u*u; return s+(g(f'translate(0 {dy:.1f})', sol(t)+planches_sol(t)) if dy < 500 else '')


# ------------------------------------------------------------ Madame Bœuf
def fleurs(P):
    return ''.join(''.join(el(f'{x+r*.72*C(a):.1f}', f'{y+r*.72*S(a):.1f}', r*.46, r*.46, '#ee9a78') for a in np.arange(5)*2*PI/5+i)+el(x, y, r*.34, r*.34, CR) for i, (x, y, r) in enumerate(P))


DEB = [(-20, -234), (-52, -214), (-66, -178), (-62, -140), (-66, -96), (-78, -44, 1), (0, -34), (78, -44, 1), (66, -100), (56, -146), (60, -186), (46, -218), (18, -236)]
ASS = [(-20, -234), (-52, -214), (-66, -178), (-74, -120), (-126, -30), (-166, 72, 1), (-40, 90), (100, 34, 1), (102, -40), (70, -130), (62, -186), (46, -218), (18, -236)]
def soulier(x, y, a): return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f})', p(lisse([(-11, -64), (13, -64), (11, -16), (13, 0, 1), (-28, 0, 1), (-30, -7), (-14, -14)], 5), NO))
def dame(q, pieds, vol=0, tete=0, sac=0, chap=0, bosse=0):
    """Madame Bœuf, 330 de haut, de profil vers la gauche. q : de debout à assise en amazone ; vol : le manteau se gonfle ; tete : elle se penche pour mieux voir ; sac : il balance ; chap : le chapeau se soulève."""
    P = [(mix(a[0], b[0], q)*(1+.22*vol*(i in (5, 7))), mix(a[1], b[1], q)-24*vol*(i in (5, 7))+14*vol*(i == 6)-bosse)+tuple(a[2:]) for i, (a, b) in enumerate(zip(DEB, ASS))]
    s = ''.join(soulier(*a) for a in pieds)+p(lisse(P, 7), NO)+g(f'translate(0 {-bosse:.1f})', tr('M50 -200C36 -170 34 -140 40 -108', '#4a3427', 4))
    c = p(lisse([(-16, -224), (-14, -244), (-24, -248), (-33, -254), (-31, -262), (-37, -267), (-34, -272), (-45, -279), (-36, -290), (-34, -304), (-18, -318), (12, -318), (30, -300), (28, -272), (18, -250), (20, -224)], 6), NO)+el(38, -286, 17, 17, NO)
    c += g(f'translate(0 {-chap:.1f}) rotate({.35*chap:.1f} 0 -310)', p(lisse([(-28, -304), (-24, -338), (4, -346), (30, -336), (34, -308), (0, -300)], 6), RM)+p(lisse([(-66, -296), (-30, -312), (10, -318), (52, -316), (60, -308), (20, -300), (-30, -294), (-62, -288)], 6), RO)+tr('M-28 -311Q4 -320 34 -314', NO, 6)+fleurs(((-16, -334, 17), (12, -346, 20), (36, -328, 15))))
    s += g(f'translate(0 {-bosse:.1f}) rotate({tete:.2f} 0 -232)', c)+g(f'translate(0 {-bosse:.1f})', tr('M-24 -232Q2 -222 24 -234', CR, 7))
    return s+g(f'translate({mix(-50, -58, q):.1f} {-168-bosse:.1f}) rotate({sac:.2f})', tr('M-16 40Q0 -2 16 40', RM, 6)+p('M-33 38H33L27 90H-27Z', RO)+p('M-33 38H33L31 56H-31Z', RM)+el(0, 58, 5, 5, CR))


def pas_dame(t):
    """Ses petits pas : chaque pied se pose et ne glisse plus. Rend (x du corps, pieds dans son repère, bosse)."""
    D = 276.; u = _f(ENTRE, ARRIVE, t); x = D*(1-(1.18*u-.18*u**4 if u < 1 else 1)); n = 5; T = [ENTRE+(ARRIVE-ENTRE)*k/n for k in range(n+1)]; X = [D*(1-(1.18*k/n-.18*(k/n)**4)) for k in range(n+1)]; F = []
    for dec, x0 in ((0, 22), (1, -14)):
        px, h = X[0], 0
        for k in range(dec, n+dec, 2):                                 # ce pied part au pas k, se pose un pas plus tard, en avance d'un demi-pas
            a, b = T[min(k, n)], T[min(k+1, n)]+(.09 if k >= n else 0); but = X[min(k+2, n)] if k+1 < n else 0; dep = X[0] if k == dec else X[min(k, n)]
            if t >= b: px, h = but, 0
            elif t > a: e = (t-a)/(b-a); px = mix(dep, but, e*e*(3-2*e)); h = 15*S(PI*e); break
        F.append((px-x+x0, -h, -14*S(PI*_f(0, 1, h/15))*.5))
    return x, F, 3.5*abs(S(PI*n*u)) if u < 1 else 0


def madame(t):
    """Elle sort de la porte, reconnaît son mari, prend son élan, saute, et s'assoit sur l'épaule de l'ombre."""
    x, F, bo = pas_dame(t); r = rampe(38.72, 39.05, t); st = 14*S(PI*_f(38.74, 38.98, t)); tete = -7*rampe(38.25, 38.5, t)+13*r*(1-rampe(39.5, 39.8, t)); sac = 9*S(9*(t-ENTRE))*(1-rampe(ARRIVE-.1, ARRIVE+.5, t))+amorti(t-38.95, 16, 4, 11)
    x0, y0, k0 = PALIER; x1, y1, k1 = DOS
    if t < SA:                                                         # elle plie les genoux, puis se détend d'un coup
        e = rampe(SA-.36, SA-.09, t)*(1-_f(SA-.09, SA, t)**1.6); d = _f(SA-.07, SA, t)
        return g(f'translate({x0+k0*x-10*e:.2f} {y0-st:.2f}) rotate({-5*e-9*d:.2f}) scale({k0*(1+.09*e-.03*d):.4f} {k0*(1-.19*e+.05*d):.4f})', dame(0, F, vol=.25*e, tete=tete+7*e, sac=sac-10*e, chap=.7*st, bosse=bo))
    q = _f(SA, SB, t); u = max(0, t-SB); H = 116; X = mix(x0, x1, q); Y = mix(y0, y1, q)-4*H*q*(1-q)      # une vraie trajectoire de saut : vite, lente en haut, vite
    k = rampe(.30, .92, q); vol = 1.1*S(PI*q)**.8 if q < 1 else .6*math.exp(-6*u)*abs(S(12*u)); tasse = .30*math.exp(-8*u)*S(17*u) if q >= 1 else -.05*S(PI*q)
    rec = 12*math.exp(-6*u)*S(13*u) if q >= 1 else 0; pen = mix(-14, 9, _f(.15, .85, q)) if q < 1 else 9*math.exp(-6*u)*C(9*u)
    traine = 34*S(PI*min(1, q*1.25)) if q < .8 else 0                  # les jambes restent en arrière, puis passent devant
    P = [(mix(22, -92, k)+.8*traine, mix(0, 98, k)-.5*traine, mix(0, 16, k)+1.1*traine), (mix(-14, -128, k)+.5*traine, mix(0, 92, k)-.3*traine, mix(0, 16, k)+.8*traine)]
    dos_ = (.45*pli(t)+16*abs(S(15*(t-36)))*-1*galop(t)+.45*26*rampe(40.84, PART, t)*(1-rampe(PART, PART+.1, t)))*1.12 if q >= 1 else 0      # elle suit le dos
    return g(f'translate({X:.2f} {Y+rec+dos_:.2f}) rotate({pen:.2f}) scale({mix(k0, k1, q)*(1+.55*tasse):.4f} {mix(k0, k1, q)*(1-tasse):.4f})', dame(k, P, vol, tete=-.6*pen, sac=-44*S(PI*q)+amorti(u, 26, 5, 13), chap=18*S(PI*q)**1.2+24*S(PI*_f(0, .32, u))))


# ------------------------------------------------------------ tout le passage
def derapage(t): return planches_sol(t)+bete(t)
def dessin_16_18(t):
    """L'escalier du 16, avec ce mur-ci derrière ; la bête finit sa charge de face."""
    a, b = L3.cage, L3.derapage; L3.cage = lambda t_: g('translate(-20 0)', hall(t_)); L3.derapage = lambda t_: '' if t_ >= 36.95 else derapage(t_)
    try:
        if t < 35.62: return L3.dessin_16(t)
        if t < 36.95: return fond(RF)+L3.dessin_16(t, 'sous')+L3.dessin_16(t, 'voles')+bete(t)+L3.copies(t)+L3.collegues(t)      # les marches étaient sous lui : elles volent derrière lui
        pl = rampe(37.45, 37.95, t); h = 9*S(46*t)*rampe(36.95, 37.12, t)*(1-rampe(37.25, 37.75, t)); s = L3.dessin_16(t, 'sous')+(madame(t) if t > ENTRE else '')+L3.dessin_16(t, 'voles')+planches_sol(t)+contact(t)+bete(t)+(g(f'translate(-40 1250) scale(1 {1-pl:.3f}) translate(0 -1400)', L3.glissade(t)) if pl < 1 else '')+L3.copies(t)
        return fond(RF)+g(f'translate({.5*h:.1f} {h:.1f}) translate(540 680) scale({1+abs(h)*.0016:.4f}) translate(-540 -680)', s)+L3.collegues(t)
    finally: L3.cage, L3.derapage = a, b


def contact(t):
    """Son ombre au sol."""
    k = rampe(37.05, TF, t); x, y, r = place(t); return el(f'{x:.1f}', f'{y+300*r+5:.1f}', f'{360*k:.1f}', f'{32*k:.1f}', '#1c0a06') if k > 0 else ''


def dessin(t):
    if t < 38.40: return dessin_16_18(t)
    if t > 41.75: return L3.dessin(t)
    e = _f(PART, OUT, t)**2.1; k = zoom(1, 3.1, e); T = f'translate({mix(XB, 370, e):.1f} {mix(800, 3500, e):.1f}) scale({k:.4f}) translate({-XB} -800)'
    dec = (L3.dessin_20(t)+chute(t)) if t > MUR else hall(t)+planches_sol(t)
    if t < SA: return fond(RF)+dec+madame(t)+contact(t)+bete(t)
    q = _f(SA, SB, t); return fond(RF)+dec+(g(T, contact(t)+(madame(t) if q < .5 else '')+bete(t, madame(t) if q >= .5 else '')) if e < 1 else '')
