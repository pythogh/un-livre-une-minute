"""LA marche de la série : celle du livre 04, validée par l'artiste. S'en servir pour tout personnage qui se déplace, ne pas en réinventer une autre.

Ce qui la rend naturelle : un vrai squelette (hanche, genou, cheville), un pied posé qui ne glisse jamais, des bras opposés aux jambes,
l'avant-bras et les pans du manteau en retard sur le corps, un départ et un arrêt en douceur, pieds joints.
Ne jamais faire marcher une silhouette en déformant son contour.

    from marche import en_marche, s_eloigne
    x, svg = en_marche(t, 200, 700, debut=3.0, fin=6.4, sol=1000, taille=300)              # de profil ; x sert à l'ombre et à la caméra
    jambes, corps = de_dos(cycle)                                                            # de dos : la même marche, projetée ; à préférer dès que l'on voit les pieds
    jambes, corps = de_dos(cycle, m=0, pivot=demi_tour(p))                                   # se retourner sur place, p de 0 à 1
    svg = s_eloigne(t, 540, 1000, taille=300, debut=3.0, fin=6.4)                           # de dos ou de face, au loin seulement : de près, elle marche « comme un canard »

Autre personnage : garder les jambes, donner son buste. costume(q) reçoit le squelette (dict, repère : sol entre les pieds, homme de 138 de haut,
tourné vers la droite) et renvoie le SVG dessiné par-dessus les jambes ; accrocher chaque forme aux articulations.
    def john(q): return manteau_bleu(q['pan']) + bras(q['bras']) + g(f"rotate({q['tete']} 0 -112)", sa_tete)
    x, svg = en_marche(t, 200, 700, 3.0, 6.4, 1000, 300, costume=john)

Contrôle et planche : python3 outils/marche.py   → outils/bibliotheque/marche.jpg"""
import math, warnings
from affiche import NOIR, g, lissage, mix, p, poly, tr

HAUT, PAS = 138, 41                                         # la taille du modèle, et la longueur d'un de ses pas
JOINT = .29                                                 # le moment du cycle où les pieds se croisent : on part et on s'arrête là
CADENCE = 1.4                                               # pas par seconde de la marche validée ; au-delà de 2,2, il trottine


# ------------------------------------------------------------ le squelette
def pied(f):
    """Un pied au fil du cycle (0 à 1) : (x, y, angle). Posé 58 % du temps, il recule exactement à la vitesse où le corps avance ; puis il se lève et passe devant."""
    A = .58*PAS
    if f < .58: u = f/.58; return A-2*A*u, 0, -16*max(0, 1-u/.22)+30*max(0, (u-.72)/.28)**1.5
    u = (f-.58)/.42; e = u*u*(3-2*u); return -A+2*A*e, -8.5*math.sin(math.pi*u)**.9, 30*(1-e)**2-16*e**3


def squelette(cycle, pose=0., face=0., bras=0., penche=0., dos=0., pw=0.):
    """Toutes les articulations. pose : 1 = debout, pieds joints ; face : 0 = profil, 1 = de face ou de dos ;
    bras : 1 = écartés, en équilibre ; dos et pw : il s'éloigne, phase du pas. Un cycle = deux pas."""
    m = 1-pose; w = 2*math.pi*cycle; hy = -56+m*(1.1-1.5*math.cos(2*w-.9)); q = dict(m=m, face=face, hanche=hy, bassin=hy+56, jambes=[], bras=[])
    for d, sg in ((0, 1), (.5, -1)):
        fx, fy, fa = pied((cycle+d) % 1); fx, fy, fa = fx*m-sg*5.5*pose, fy*m-dos*9*max(0, math.sin(pw)*sg), fa*m
        hx = -sg*4*pose; ax, ay = fx-2*math.sin(math.radians(fa)), fy-4-3*max(0, math.sin(math.radians(fa))); dx, dy = ax-hx, ay-hy
        r = min(math.hypot(dx, dy), 53.9); c = math.sqrt(max(0, 27**2-(r/2)**2))*(1-.8*pose)
        q['jambes'].append(dict(hanche=(hx, hy), genou=(hx+dx/2+dy/r*c, hy+dy/2-dx/r*c), cheville=(ax, ay), angle=fa, cote=sg))
    for sg in (-1, 1):
        bal = m*(1-face)*math.cos(w-.35+(math.pi if sg > 0 else 0)); b1 = max(0, min(1, bras*1.12)); b2 = max(0, min(1, bras*1.25-.25))
        a = math.radians(sg*mix(8*face, 80, b1)+21*bal-penche*bras); b = math.radians(sg*mix(-7*face, 96, b2)+(26*bal+13)*(1-face)*(1-bras)-1.5*penche*bras)
        E = (sg*mix(3, 12.5, face), -103); C = (E[0]+24*math.sin(a), E[1]+24*math.cos(a)); M = (C[0]+21*math.sin(b), C[1]+21*math.cos(b))
        q['bras'].append(dict(epaule=E, coude=C, poignet=M, main=(M[0]+7*math.sin(b), M[1]+7*math.cos(b)), angles=(a, b)))
    o = m*math.sin(2*w-1.7); q['ouvre'] = o; q['pan'] = (-3.2*m-2.6*o, -1.28*m+2.6*o)          # bas du manteau, derrière et devant
    q['tete'] = 5*(1-face)+m*1.5*math.sin(2*w); q['buste'] = 3.5*m*(1-face)+1.7*dos*math.sin(pw)  # degrés : la tête un peu baissée, le buste en avant
    q['corps'] = (1.2*dos*math.sin(pw), q['bassin']-1.3*dos*abs(math.sin(pw)))                 # le rebond du corps
    return q


def jambes(q, c=NOIR, largeur=1.):
    """Cuisse, mollet et soulier d'un seul tenant, pour les deux jambes."""
    s = ''; l = largeur
    for j in q['jambes']:
        (hx, hy), (kx, ky), (ax, ay), sg = j['hanche'], j['genou'], j['cheville'], j['cote']
        s += p(poly(lissage([(hx-6.5*l, hy, 1), (hx+6.5*l, hy, 1), (kx+5*l, ky), (ax+3.4*l, ay, 1), (ax-3.4*l, ay, 1), (kx-4.6*l, ky)], 6)), c)
        av, ar = mix(10.5, 4+2.2*(sg < 0), q['face']), mix(3.8, 4+2.2*(sg > 0), q['face'])
        s += g(f"translate({ax:.2f} {ay:.2f}) rotate({j['angle']:.1f})", p(poly(lissage([(-ar, 4, 1), (-ar+.2, -1), (0, -3), (av*.5, -.4), (av, 2.4), (av, 4, 1)], 6)), c))
    return s


def manches(q, c=NOIR):
    s = ''
    for b in q['bras']:
        (a, k), E, C, M, D = b['angles'], b['epaule'], b['coude'], b['poignet'], b['main']
        n = lambda th, l: (l*math.cos(th), -l*math.sin(th)); z = [(E, a, 6), (C, (a+k)/2, 5), (M, k, 5.4)]
        r = [(P[0]+n(th, l)[0], P[1]+n(th, l)[1]) for P, th, l in z]+[(P[0]-n(th, l)[0], P[1]-n(th, l)[1]) for P, th, l in z[::-1]]
        s += p(poly(lissage([(x, y, 1) if i in (2, 3) else (x, y) for i, (x, y) in enumerate(r)], 8)), c)+tr(f'M{M[0]:.2f} {M[1]:.2f}L{D[0]:.2f} {D[1]:.2f}', c, 6)
    return s


# ------------------------------------------------------------ le costume par défaut : l'homme au manteau du 04
TETE_FACE = [(-6.6, -115), (-8, -121), (-8.8, -127), (-8.6, -132), (-5.4, -136.4), (0, -137.6), (4.6, -137), (8.4, -134.4), (8.4, -130), (8.6, -127), (8.2, -123.6), (7.2, -119), (6, -115)]
TETE_PROFIL = [(476, 790), (479, 775), (466, 755), (468, 738), (477, 726), (503, 714), (524, 718), (543, 733), (535, 748), (545, 766), (536, 770), (530, 787), (506, 783)]
def manteau(q, c=NOIR):
    """Manches, manteau dont les pans traînent, col relevé, tête."""
    f = q['face']; e, nez = mix(.74, 1, f), 1-f; a, d = q['pan']; o = q['ouvre']
    s = manches(q, c)
    s += p(poly(lissage([(x*e+dx, y) for x, y, dx in [(-6, -115, 0), (-14, -110, 0), (-17.5, -101, 0), (-14.5, -80, 0), (-15, -66, a*.3), (-19.5, -36, a)]] + [(-19.5*e+a, -34, 1), ((a+d)/2, -32.5-.6*o), (19.5*e+d, -34, 1)] + [(x*e+dx, y) for x, y, dx in [(19.5, -36, d), (15, -66, d*.3), (14.5, -80, 0), (17.5, -101, 0), (14, -110, 0), (6, -115, 0)]], 8)), c)
    s += p(poly(lissage([(x*mix(.8, 1, f), y, *z) for x, y, *z in [(-9, -111), (-8.4, -121, 1), (-3, -117), (3, -117), (8.4, -121, 1), (9, -111)]], 6)), c)
    return s+g(f"rotate({q['tete']:.2f} 0 -112)", tr('M0 -110V-122', c, 8) + p(poly(lissage([(mix(u, (x-502)*.31, nez), mix(v, -138+(y-714)*.31, nez), *([1] if k > 6 and nez > .3 or k == 7 else [])) for k, ((u, v), (x, y)) in enumerate(zip(TETE_FACE, TETE_PROFIL))], 8)), c))


def figure(cycle, costume=manteau, c=NOIR, largeur=1., **k):
    """Le personnage au repère du modèle : jambes, puis costume, qui rebondit et se penche avec le corps."""
    q = squelette(cycle, **k); x, y = q['corps']
    return jambes(q, c, largeur)+g(f"translate({x:.2f} {y:.2f}) rotate({q['buste']:.2f} 0 -56)", costume(q, c) if costume is manteau else costume(q))


# ------------------------------------------------------------ le déplacement
def distance(t, debut, fin, total, elan=.6, frein=.8):
    """Chemin parcouru : il accélère, marche d'un pas égal, ralentit et s'arrête. Jamais de départ ni d'arrêt net."""
    T = fin-debut; k = min(1, T/(elan+frein)); a, b = elan*k, frein*k; u = max(0, min(T, t-debut)); V = total/(T-a/2-b/2)
    if u < a: return V*u*u/(2*a)
    if u < T-b: return V*(u-a/2)
    r = T-u; return total-V*r*r/(2*b)


def en_marche(t, depart, arrivee, debut, fin, sol, taille=250, elan=.6, frein=.8, costume=manteau, c=NOIR, **k):
    """De profil, de depart à arrivee. Renvoie (x, svg). Le pas est réglé sur la distance : le nombre de pas est entier, il part et s'arrête pieds joints.
    elan=0 : il marchait déjà à l'entrée ; frein=0 : il sort du cadre en marchant."""
    e = taille/HAUT; D = abs(arrivee-depart); n = max(1, round(D/(PAS*e))); cad = n/(fin-debut-elan/2-frein/2)
    if cad > 2.2: warnings.warn(f'Marche trop rapide ({cad:.1f} pas par seconde, {CADENCE} dans la marche validée) : raccourcir le trajet ou allonger le temps.', stacklevel=2)
    d = distance(t, debut, fin, D, elan, frein); s = 1 if arrivee >= depart else -1; x = depart+s*d; f = D/(n*PAS*e)
    r = lambda a, b: (lambda u: u**3*(u*(6*u-15)+10))(max(0., min(1., (t-a)/(b-a))))
    pose = max(1-r(debut, debut+.45) if elan else 0, r(fin-.45, fin) if frein else 0)
    return x, g(f'translate({x:.1f} {sol:.1f}) scale({s*e*f:.4f} {e:.4f})' if .9 < f < 1.1 else f'translate({x:.1f} {sol:.1f}) scale({s*e:.4f} {e:.4f})', figure(JOINT+d/(2*PAS*e*(f if .9 < f < 1.1 else 1)), costume, c, pose=pose, **k))


def s_eloigne(t, x, sol, taille=250, debut=0., fin=9e9, cadence=CADENCE, costume=manteau, c=NOIR, **k):
    """De dos (ou de face) : un pied se lève, puis l'autre, le corps passe d'un appui à l'autre. Faire varier x, sol et taille avec la perspective."""
    a = max(0, min(1, (t-debut)/.4))*max(0, min(1, (fin-t)/.4)); a = a*a*(3-2*a); e = taille/HAUT
    return g(f'translate({x:.1f} {sol:.1f}) scale({e:.4f})', figure(JOINT, costume, c, pose=1, face=1, dos=a, pw=math.pi*cadence*(t-debut), **k))


def de_dos(cycle, m=1., c=NOIR, largeur=1., ecart=2.7, oeil=86, loin=293, pivot=None, plie=None, decale=0.):
    """LA marche validée, celle de profil, regardée de derrière : le squelette n'est pas refait, il est projeté. Ce qui avance de profil s'éloigne ici.
    Le pied qui part devant monte un peu et se cache derrière la cheville ; celui qui reste derrière descend vers nous, puis le talon se lève et montre la semelle.
    Les bouts de pieds sont dans l'axe de la marche, jamais tournés vers l'extérieur ; les pas se posent presque sur une ligne.
    cycle : comme pour en_marche (un cycle = deux pas) ; m : 0 debout, 1 elle marche ; oeil et loin : hauteur du regard et distance, dans l'unité du modèle.
    pivot : (angle du corps, angle du pied droit, du gauche, hauteur du pied droit, du gauche), voir demi_tour : un pied ne tourne que levé.
    plie : ((avance, hauteur) du bassin, du genou), voir s_asseoir.
    decale : écarte chaque jambe entière de l'axe (hanche, genou, pied ensemble) sans changer son mouvement ; pour un homme en pantalon, dont on doit voir les deux jambes. Ne pas le faire avec ecart : les pieds s'écartent sans les genoux, et il a les genoux qui se touchent.
    Renvoie (svg des jambes, corps) ; corps = (dx, dy, bascule du bassin, épaules, balancier des bras) pour accrocher le costume."""
    q = squelette(cycle, pose=0, face=0); w = 2*math.pi*cycle; e = mix(4.2, ecart, m); s = ''; T0, TA, TB, LA, LB = pivot or (0, 0, 0, 0, 0); mm = 1. if plie else m
    P = lambda x, y, d, a=0.: (lambda X, D: (X*loin/(loin+D*mm), -oeil+(oeil+y)*loin/(loin+D*mm), loin/(loin+D*mm)))(x*math.cos(a)+d*math.sin(a), d*math.cos(a)-x*math.sin(a))
    for j in sorted(q['jambes'], key=lambda j: -j['cheville'][0]):
        sg = j['cote']; hy = mix(-56, j['hanche'][1], m); (kx, ky), (ax, ay), fa = j['genou'], j['cheville'], j['angle']*m; kx, ax = kx*m, ax*m; tp, lv = (TA, LA) if sg > 0 else (TB, LB); ky, ay = mix(-29.5, ky, m)-.6*lv, mix(-4, ay, m)-lv; kx += .9*lv; hx = 0
        if plie: (hx, hy), (kx, ky) = plie; hy, ky = -hy, -ky
        c_ = decale; A = [P(sg*(4.2+c_), hy, hx, T0), P(sg*(mix(4.1, 3.3, m)+c_), ky, kx, (T0+tp)/2), P(sg*(e+c_+.25), mix(ky, ay, .32), mix(kx, ax, .32), tp), P(sg*(e+c_), ay, ax, tp)]; L = (6.0, 3.9, 4.15, 2.15)
        s += p(poly(lissage([(x-l*k*largeur, y, *([1] if i in (0, 3) else [])) for i, ((x, y, k), l) in enumerate(zip(A, L))]+[(x+l*k*largeur, y, *([1] if i in (0, 3) else [])) for i, ((x, y, k), l) in reversed(list(enumerate(zip(A, L))))], 6)), c)
        r = math.radians(fa); R = lambda u, v: (ax*1+u*math.cos(r)-v*math.sin(r), ay+u*math.sin(r)+v*math.cos(r))          # le soulier : talon, plante, pointe
        pts = []
        for u, v, l in ((-3.6, -1.6, 2.1), (-3.8, 3.8, 2.35), (4.5, 3.8, 2.9), (10.2, 3.4, 1.9), (8.6, .6, 1.9), (1.5, -2.6, 2.2)):
            d, y = R(u*(.74 if pivot and u > 0 else 1), v); x, y, k = P(sg*(e+c_+.03*max(0, u)), y, d, tp); pts += [(x-l*k*largeur, y), (x+l*k*largeur, y)]
        s += p(poly(_enveloppe(pts)), c)
    dx = 1.25*m*math.cos(w-2*math.pi*.29); return s, (dx, m*(q['bassin']-.0), -1.5*m*math.cos(w-2*math.pi*.29), 1.3*m*math.sin(w+.5), m*math.cos(w-.35))


def s_asseoir(z, siege=33, recul=25):
    """S'asseoir, comme on le fait vraiment : le bassin part en arrière et descend, le buste se penche en avant pour garder l'équilibre, les genoux plient, puis le dos se redresse.
    Les pieds ne bougent pas. z : 0 debout, 1 assise. Renvoie (bassin, genou, inclinaison du buste en radians) ; bassin et genou en (avance, hauteur)."""
    H_ = (-recul*z**.95, 56-(56-siege)*z**1.1); A = (0, 4); L1, L2 = 26.5, 25.5; dx, dy = A[0]-H_[0], A[1]-H_[1]; d = min(math.hypot(dx, dy), L1+L2-1e-6); a = (L1*L1-L2*L2+d*d)/(2*d); h = math.sqrt(max(0, L1*L1-a*a))
    return H_, (H_[0]+dx*a/d-dy*h/d, H_[1]+dy*a/d+dx*h/d), math.radians(20*math.sin(math.pi*z)**1.2+3*z)


def demi_tour(p, angle=math.pi):
    """Se retourner sur place, en trois petits pas. p : 0 à 1 ; angle : de combien. Le corps mène, les pieds suivent, l'un après l'autre, et ne tournent que levés."""
    f = lambda a, b: (lambda u: u*u*(3-2*u))(max(0., min(1., (p-a)/(b-a)))); h = lambda a, b: math.sin(math.pi*max(0., min(1., (p-a)/(b-a))))**.8
    return angle*f(0, .94), angle*(.55*f(.06, .36)+.45*f(.68, .96)), angle*f(.34, .70), 4.2*(h(.06, .36)+h(.68, .96)), 4.8*h(.34, .70)


def _enveloppe(P_):
    """Le contour convexe de quelques points, un peu arrondi."""
    P_ = sorted(set((round(x, 3), round(y, 3)) for x, y in P_)); d = lambda o, a, b: (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]); h = []
    for S_ in (P_, P_[::-1]):
        k = []
        for q in S_:
            while len(k) > 1 and d(k[-2], k[-1], q) <= 0: k.pop()
            k.append(q)
        h += k[:-1]
    o = []
    for i, b in enumerate(h): a, c_ = h[i-1], h[(i+1) % len(h)]; o += [(b[0]+(a[0]-b[0])*.25, b[1]+(a[1]-b[1])*.25), (b[0]+(c_[0]-b[0])*.25, b[1]+(c_[1]-b[1])*.25)]
    return o


# ------------------------------------------------------------ contrôle
def glissement(taille=250, D=600, T=4.2, ips=15):
    """Le plus grand écart, en pixels, d'un pied posé entre deux images, en marche établie : doit rester sous 1."""
    e = taille/HAUT; n = round(D/(PAS*e)); f = D/(n*PAS*e); pire = 0; avant = None
    for i in range(int(.7*ips), int((T-.9)*ips)):
        d = distance(i/ips, 0, T, D); cy = JOINT+d/(2*PAS*e*f)
        ici = [(((cy+k) % 1), d+e*f*pied((cy+k) % 1)[0]) for k in (0, .5)]
        if avant: pire = max([pire]+[abs(b[1]-a[1]) for a, b in zip(avant, ici) if a[0] < b[0] < .58])
        avant = ici
    return pire


if __name__ == '__main__':
    import cv2, numpy as np
    from pathlib import Path
    from affiche import fond, image
    print(f'Glissement du pied posé : {glissement():.2f} px'); assert glissement() < 1
    B, R, O, N = '#e9cf8c', '#cf1428', '#c49a36', '#46312d'
    # un second personnage, pour montrer que le squelette s'habille : robe longue, bras le long du corps
    def robe(q):
        a, d = q['pan']
        return manches(q, N)+p(poly(lissage([(-6, -113), (-12, -100), (-10, -78), (-20+1.6*a, -14, 1), (16+1.6*d, -14, 1), (9, -78), (11, -100), (5, -113)], 8)), R)+g(f"rotate({q['tete']} 0 -112)", tr('M0 -108V-118', N, 6)+p('M-9 -126a9 11 0 1 0 18 0a9 11 0 1 0 -18 0Z', N)+p('M-15 -127a6 6 0 1 0 12 0a6 6 0 1 0 -12 0Z', N))
    s = fond(B)
    for i in range(10): s += g(f'translate({70+i*104} 330) scale(1.75)', figure(JOINT+i/10))
    for i in range(10): s += g(f'translate({70+i*104} 700) scale(1.75)', figure(JOINT+i/10, robe, N))
    for y in (330, 700, 1190): s += p(f'M0 {y+4}H1080V{y+12}H0Z', O)
    for i in range(6): s += en_marche(1.5*i, 90, 990, 0, 7.5, 1190, 330)[1]
    im = cv2.cvtColor(image(s), cv2.COLOR_RGB2BGR); cv2.imwrite(str(Path(__file__).parent/'bibliotheque/marche.jpg'), im, [cv2.IMWRITE_JPEG_QUALITY, 90])
