"""Livre 2 · 5 à 9 : le cercueil en vrai volume, la caméra qui tourne, le plongeon articulé, la descente dans l'eau.
PYTHONPATH=outils python3 …/lot7.py [instants…]"""
from lot6 import *
import lot6 as L6
from affiche import _f
OUT = 'out/camus-lot7'
L1.BORD, L1.BORD_ = False, ''


# ------------------------------------------------------------ le cercueil : un prisme à six côtés et son couvercle biseauté
EP, EL = 330, 452                                            # épaisseur de la caisse, hauteur avec le couvercle
HX = [(x, -y) for x, y in HEX]                                # largeur, longueur (0 = pied)
HI = [(x*.80, 505+(y-505)*.90) for x, y in HX]


class Vue:
    """Caméra : azimut (0 = face au couvercle, 90 = de flanc), hauteur en degrés, échelle, point visé et sa place à l'écran. th : chute."""
    def __init__(v, az, el_, ech, cible, ecran, th=0, dist=4300):
        v.a, v.e, v.s, v.c, v.o, v.th, v.D = math.radians(az), math.radians(el_), ech, cible, ecran, math.radians(th), dist
        v.R = (C(v.a), 0, -S(v.a)); v.F = (S(v.a)*C(v.e), S(v.e), C(v.a)*C(v.e)); v.U = (-S(v.a)*S(v.e), C(v.e), -C(v.a)*S(v.e))
    def monde(v, x, y, z): return x, y*C(v.th)+z*S(v.th), z*C(v.th)-y*S(v.th)
    def ecr(v, w):
        d = [w[i]-v.c[i] for i in range(3)]; q = lambda n: sum(a*b for a, b in zip(d, n)); f = v.s*v.D/max(400, v.D-q(v.F)); return v.o[0]+q(v.R)*f, v.o[1]-q(v.U)*f, f
    def pt(v, x, y, z): return v.ecr(v.monde(x, y, z))[:2]
    def face(v, P):
        """Contour projeté si la face regarde la caméra."""
        Q = [v.pt(*q) for q in P]; ar = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(Q, Q[1:]+Q[:1])); return Q if ar < 0 else None


def poly3(Q): return 'M'+'L'.join(f'{a:.1f} {b:.1f}' for a, b in Q)+'Z'


def caisse(v):
    s = ''; n = 6
    def pose(P, c):
        Q = v.face(P); return p(poly3(Q), c) if Q else ''
    q = v.face([(x, y, 0) for x, y in HX]); s += p(poly3(q), INK) if q else ''
    for i in range(n):
        a, b = HX[i], HX[(i+1) % n]; ia, ib = HI[i], HI[(i+1) % n]; pied = i == n-1; F_ = [(*b, 0), (*a, 0), (*a, EP), (*b, EP)]
        co = ('#2b2529', '#3b3439', '#2b2529', '#2b2529', '#3b3439', '#332d31')[i] if 0 else ('#1f1a1d' if i in (0, 4) else '#2c262a' if i in (1, 3) else '#383136')
        if v.face(F_):
            s += pose(F_, co); s += pose([(*b, EP-24), (*a, EP-24), (*a, EP), (*b, EP)], JO)
            L = math.hypot(b[0]-a[0], b[1]-a[1])
            if i in (0, 4):                                     # deux poignées sur le grand flanc
                pp = lambda u, z: (mix(a[0], b[0], u), mix(a[1], b[1], u), z)
                for m in (.27, .73):
                    e = 130/L; quad = lambda u0, u1, z0, z1, c: p(poly3([v.pt(*pp(u0, z0)), v.pt(*pp(u1, z0)), v.pt(*pp(u1, z1)), v.pt(*pp(u0, z1))]), c)
                    s += quad(m-e*.8, m-e*.55, 150, 214, JO)+quad(m+e*.55, m+e*.8, 150, 214, JO)+quad(m-e, m+e, 144, 172, JA)+quad(m-e, m+e, 144, 152, JF)
        s += pose([(*b, EP), (*a, EP), (*ia, EL), (*ib, EL)], '#443c42' if i in (1, 2, 3) else '#352e33')
    q = v.face([(x, y, EL) for x, y in reversed(HI)])
    if q:
        s += p(poly3(q), INK); t_ = lambda P: poly3([v.pt(x, y, EL) for x, y in P])
        s += p(t_([(-17, 380), (17, 380), (17, 690), (112, 690), (112, 724), (17, 724), (17, 850), (-17, 850), (-17, 724), (-112, 724), (-112, 690), (-17, 690)]), JA)
        k = v.s; s += ''.join(el(*v.pt(x, y, EL), 13*k, 13*k*max(.12, abs(v.U[1]*S(v.th)*0+C(v.th)*1)) if 0 else 13*k, JA) if abs(math.degrees(v.th)) < 40 else '' for x, y in ((-140, 905), (140, 905), (-232, 722), (232, 722), (-128, 90), (128, 90)))
    return s


CAM_S, FLANC_Y = 1.06, 1150
def vue56(t):
    """Un seul mouvement : il tombe en arrière pendant que la caméra passe de face à flanc, puis glisse jusqu'à son extrémité."""
    u = rampe(12.02, 13.36, t); u2 = _f(12.02, 13.36, t); u = .5*u+.5*u2*u2*(3-2*u2); th = 90*_f(12.12, 12.78, t)**2.5-(abs(amorti(t-12.78, 2.6, 7, 16)) if t > 12.78 else 0)
    az = mix(16, 90, u); ech = mix(.90, CAM_S, u); g_ = rampe(12.30, 13.36, t); cible = (mix(0, 0, u), mix(505, 0, rampe(12.10, 12.8, t)), mix(160, -964, g_))
    return Vue(az, mix(3.0, .8, u), ech, cible, (mix(560, 812, g_), mix(1100-505*.90, FLANC_Y, rampe(12.10, 12.8, t))), max(0, th)), u


VF = Vue(90, .8, CAM_S, (0, 0, -964), (812, FLANC_Y), 90)
XS, YS = VF.pt(0, 505+505*.90, EL)                          # le bout du couvercle, où il s'assoit


# ------------------------------------------------------------ un corps articulé
def corps_pose(hx, hy, rot, k, A1, A2, pitch, lean, mav, mar, tete, t=0, main=True):
    """Tourné vers la droite. Hanche en (hx, hy) ; chevilles relatives à la hanche ; bras dans le repère du buste."""
    J = []
    for A in (A2, A1):
        L = math.hypot(*A); A = (A[0]*312/L, A[1]*312/L) if L > 312 else A; J.append((pli((0, 0), A, 158, 156, 1), A, pitch))
    return g(f'translate({hx:.1f} {hy:.1f}) rotate({rot:.2f}) scale({-k:.4f} {k:.4f}) translate(0 346)', homme(t=0, allure=(346, J, mar, mav, lean, tete), main_av=main))


CLE = [  # t, dx, dy de la hanche, rotation, chevilles, pointe du pied, buste, main avant, main arrière, tête
    (16.05, 0, -14, 0, -158, 152, -150, 146, -.25, 0, -104, -556, 30, -346, 0),
    (16.30, 0, -14, 0, -158, 152, -150, 146, -.25, 0, -104, -556, 30, -346, 0),
    (16.52, -20, -62, 0, -92, 176, -20, 128, -.1, -30, -90, -380, 70, -400, 6),
    (16.80, -34, -138, 0, -6, 311, 10, 311, 0, -2, -14, -338, 10, -338, 0),
    (16.98, -38, -92, 0, 16, 196, 26, 196, 0, -44, 96, -410, 112, -420, 14),
    (17.13, -10, -152, 14, 30, 308, 40, 306, -.75, -4, -52, -780, -30, -786, -6),
    (17.32, 38, -244, 40, 34, 308, 44, 304, -1.05, 8, -84, -770, -60, -778, -10),
    (17.50, 82, -280, 84, -10, 312, 0, 311, -1.05, -66, -120, -752, -100, -760, 6),
    (17.66, 116, -236, 128, -4, 312, 6, 311, -1.05, -40, -70, -778, -48, -784, 4),
    (17.80, 138, -92, 160, 0, 312, 8, 311, -1.05, -8, -40, -790, -16, -792, 0),
    (17.94, 152, 150, 175, 2, 312, 8, 311, -1.05, 0, -34, -792, -10, -794, 0),
    (18.10, 158, 470, 180, 2, 312, 8, 311, -1.05, 0, -34, -792, -10, -794, 0),
    (18.32, 160, 840, 180, 2, 312, 8, 311, -1.05, 0, -34, -792, -10, -794, 0),
    (18.56, 160, 1120, 180, 2, 312, 8, 311, -1.05, 0, -34, -792, -10, -794, 0)]
_K = np.array(CLE, float)
def pose_t(t):
    """Interpolation continue en position et en vitesse (Hermite)."""
    T, V = _K[:, 0], _K[:, 1:]; t = max(T[0], min(T[-1], t)); i = min(len(T)-2, int(np.searchsorted(T, t, 'right'))-1); m = lambda j: (V[min(len(T)-1, j+1)]-V[max(0, j-1)])/(T[min(len(T)-1, j+1)]-T[max(0, j-1)])
    h = T[i+1]-T[i]; u = (t-T[i])/h; return (2*u**3-3*u*u+1)*V[i]+(u**3-2*u*u+u)*h*m(i)+(3*u*u-2*u**3)*V[i+1]+(u**3-u*u)*h*m(i+1)


# ------------------------------------------------------------ 5 à 8, d'un seul tenant
D5n = marche.Depart(11.16, .52, 178, 18)
def ciel(t, u):
    """Le soleil du jour part à gauche avec la caméra qui tourne ; la lune arrive de la droite."""
    s = carre(-900, -1500, 3200, 5200, teinte(CR, BF, u)); r = random.Random(3)
    for i in range(60): a = r.choice((2.5, 3, 4)); x, y = r.uniform(0, 1080)+900*(1-u), r.uniform(0, 700); s += el(x, y, a*u, a*u, MER) if u > .5 else ''
    if u < 1: s += el(560-1500*u, 520-14*(t-11), 400-40*u, 400-40*u, JA)
    return s+(el(250+1500*(1-u), 270-6*(t-13), 130, 130, JA) if u > .58 else '')


def plan58(t):
    if t < 13.36: v, u = vue56(t)
    else: v, u = VF, 1
    s = ciel(t, u); jour = _f(16.22, 16.86, t); ye = eau_y7(t); sx = sy = 0
    if t > 16.2: s += el(700, 1090, 1650*jour**1.7, 1650*jour**1.7, JA)+(el(800, mix(1300, 320, rampe(16.40, 17.10, t))-6*(t-17), 200, 200, '#ffd057') if jour > .35 else '')
    if t > 17.42:                                               # la caméra descend avec lui
        c = rampe(17.42, 18.56, t); c = .35*c+.65*douce(17.42, 18.56, t); sx, sy = (HX0-(XS+160))*c, (HY0-(YS+1120))*c
    yb = mix(1100, 1150, rampe(12.10, 12.8, t)); hor = mix(1040, 1132, u); q = carre(-900, hor, 3200, 2600, teinte(JO, '#07111f', u)) if t < 16.7 else ''
    if u < 1:                                                   # l'ombre, puis lui qui s'éloigne de l'autre côté
        c = D5n.corps(t); X = -430-.30*D5n.bassin(t); a, b, f = v.ecr((X, 0, 300)); k = .27*f/.9; a -= 1500*max(0, u-.02)**1.25; dem = t < 11.10
        M = g(f'translate({a:.1f} {b:.1f}) scale({k:.4f})', ombre(homme(t=t, allure=c, vide=INK), -.6, .42*(1-u), INK)+g(f'scale({-1 if dem else 1} 1)', homme(t=t, allure=c)))
        o = v.face([(x, 0, z) for x, z in ((0, 0), (0, 0), (0, 0))]); om = [v.ecr((x, 0, z))[:2] for x, z in ((-200, 330), (200, 330), (520, 900), (-60, 900))]; q += p(poly3(om), JF, op=1-rampe(12.02, 12.42, t)) if t < 12.42 else ''
        q += (M if a > -160 else '')+caisse(v)
    else: q += caisse_f()
    cham = amorti(t-12.80, 16, 9, 42) if t > 12.80 else 0
    if t >= 12.86:                                              # il est assis au bout quand la caméra y arrive
        a, b = v.pt(0, 505+505*.90, EL) if t < 13.36 else (XS, YS)
        if t < 16.05:
            # le bol sort devant lui, se pose sur ses genoux, monte à la bouche (bord penché vers lui), redescend, puis disparaît
            bh = rampe(13.98, 14.32, t)*(1-rampe(14.86, 15.16, t)); so = rampe(13.66, 13.92, t)*(1-rampe(15.55, 15.85, t)); an = 30*rampe(14.20, 14.46, t)*(1-rampe(14.78, 14.98, t))
            ta = rampe(13.62, 13.9, t)*(1-rampe(15.55, 15.85, t)); bou = S(math.pi*_f(13.28, 13.62, t))
            mv = (mix(-104, -200, ta)+30*bou, mix(-556, -520, ta)-44*bou); w_ = math.radians(an)
            rx, ry = 51*C(w_)+68*S(w_), 51*S(w_)-68*C(w_)              # le bord côté bouche, vu du pied du bol
            hc = (mix(mix(6, -92, so), -35-rx, bh), mix(-392, -628-ry, bh)); mr = (mix(30, hc[0]-20, so), mix(-346, hc[1]-20, so))
            bl = g(f'translate({hc[0]:.1f} {hc[1]+346:.1f}) rotate({an:.1f}) scale(-.17 .17)', bol(t)+tr('M250 -40Q150 -150 178 -226M200 -30Q110 -110 128 -190', INK, 62)) if so > .02 else ''
            q += (g(f'translate({a:.1f} {b-14:.1f}) scale(-.40 .40)', bl.replace('', '')) if so < .97 else '')+corps_pose(a, b-14, 0, .40, (-158, 152), (-150, 146), -.25, 1.2*S(1.5*t), mv, mr, 2*S(1.2*t)*(1-bh)+7*an/30)
            q += g(f'translate({a:.1f} {b-14:.1f}) scale(-.40 .40)', bl) if so >= .97 else ''
            cx, cy = a-.40*(mv[0]-30), b-14+.40*(mv[1]+346-16); q += g(f'translate({cx:.1f} {cy:.1f}) scale(.40)', cigarette(t, 96)); hf = 430*rampe(13.36, 14.0, t)
            q += fumee(cx+38, cy-4, t, hf, CR, 1.9*max(.25, hf/430)) if hf > 4 else ''
            vb = rampe(13.9, 14.05, t)*(1-rampe(13.98, 14.2, t))+rampe(15.1, 15.25, t)*(1-rampe(15.45, 15.6, t))
            if vb > .03: q += fumee(a-.40*hc[0], b-14+.40*(hc[1]+346-76), t+1, 60*vb+1, CR, .5)
        else:
            z = pose_t(t); q += corps_pose(a+z[0], b+z[1], z[2], .40*mix(1, .72, rampe(17.95, 18.56, t)), (z[3], z[4]), (z[5], z[6]), z[7], z[8], (z[9], z[10]), (z[11], z[12]), z[13])
            if t < 16.5: k = 1-_f(16.05, 16.45, t); cx, cy = a+.40*134, b-14+.40*(-556+330); q += fumee(cx+38, cy-4-200*(1-k), t, 430*k, CR, 1.9*k, .9*k)+(g(f'translate({cx+90*(1-k):.0f} {cy+900*(1-k)**2:.0f}) rotate({500*(1-k):.0f}) scale(.40)', cigarette(t, 96)) if k > 0 else '')
    s += g(f'translate(0 {cham:.1f})', q)
    if 15.1 < t < 16.9: s += pluie(t)
    if ye < 1420:
        E_ = p(onde2(t, ye)+'V4200H-60Z', BL); pl = t-ENTREE
        if pl > 0:                                              # l'eau s'ouvre, puis se referme derrière lui
            hx = XS+156; s_ = ''
            for i in range(15): an = math.radians(-155+130*i/14); w = 430+170*S(i*2.3); X, Y = hx+C(an)*w*.42*pl*2.2, ye+S(an)*w*1.9*pl+2100*pl*pl; r_ = 16-4*(i % 3); s_ += goutte(X, Y+r_, r_*.8, CR) if Y < ye+10 else ''
            s += s_
        s += E_+tr(onde2(t, ye), CR, 12)
        if pl > 0: s += el(XS+156, ye+4, 40+330*pl, 9+40*pl, 'none', CR, max(1, 11-9*pl))
        s += ''.join(tr(f'M{x+14*S(1.5*t+x):.0f} {ye+dy:.0f}q30 -16 60 0t60 0', MER, 8) for x, dy in ((160, 80), (520, 150), (300, 235), (700, 300)))
        if t > 17.6:                                            # sous l'eau : la mer du plan 9, déjà en place, et sa traînée
            ox, oy = -(HX0-(XS+160)), -(HY0-(YS+1120)); s += clip(f'M-900 {ye+330:.0f}H2400V4200H-900Z', g(f'translate({ox:.1f} {oy:.1f})', L1.mer(t).replace(fond(BL), '')))+clip(f'M-900 {ye+12:.0f}H2400V4200H-900Z', g(f'translate({ox:.1f} {oy:.1f})', ''.join(ruban(sillage(1, t, sg), 16, 7, CR) for sg in (-1, 1))+nageur(1, t)))
            z = pose_t(t); X, Y = XS+z[0], YS+z[1]; tet = Y+.40*300
            if tet > ye+40:
                for sg in (-1, 1): s += ruban([(X+sg*(9+46*w**.8)+5*S(9*w-7*t), mix(min(Y-60, tet), ye+6, w)) for w in np.linspace(0, 1, 24)], 15, 7, CR) if Y-60 > ye else ''
            m = corps_pose(X, Y, z[2], .40*mix(1, .72, rampe(17.95, 18.56, t)), (z[3], z[4]), (z[5], z[6]), z[7], z[8], (z[9], z[10]), (z[11], z[12]), z[13]); s += clip(f'M-900 {ye:.0f}H2400V4200H-900Z', m)
            s += ''.join(el(X+30*S(5*i+3*t), Y-90-46*i-120*((t*1.7+i*.37) % 1), 11-1.2*i, 11-1.2*i, CR) for i in range(6)) if Y > ye+60 else ''
    return g(f'translate({sx:.1f} {sy:.1f})', s) if sx or sy else s


@lru_cache(None)
def caisse_f(): return caisse(VF)
def onde2(t, y, A=15): return f'M-960 {y:.1f}'+''.join(f'Q{x+50} {y+(A if (i % 2) else -A)*C(2.6*t):.1f} {x+100} {y:.1f}' for i, x in enumerate(range(-960, 2440, 100)))
def eau_y7(t): return mix(1440, 1085, rampe(15.55, 16.62, t))
ENTREE = 17.86
def pluie(t):
    s = ''; r = random.Random(12)
    for i in range(80):
        x, a, v = r.uniform(-10, 1090), r.uniform(12, 24), r.uniform(1150, 1500); t0 = 15.12+.95*(i/80)**.8; w = t-t0
        if w < 0: continue
        n = math.floor(max(0, v*w-90)/1500); y = v*w-90-1500*n
        if t0+(1500*n)/v > 16.12: continue                       # la pluie s'arrête : plus aucune goutte ne part
        if abs(x-XS-20) < 118 and y > 60: continue
        lim = YS+6 if x < XS else eau_y7(t)
        if y < lim-6: s += goutte(x, y, a, MER)+tr(f'M{x-a*.5:.0f} {y:.0f}q{a*.05:.1f} {a*.5:.1f} {a*.42:.1f} {a*.66:.1f}', CR, a*.16)
        elif y < lim+90: q = (y-lim+6)/96; s += tr(f'M{x-a*(.6+2*q):.0f} {lim-26*q:.0f}l{-a*.5:.0f} {-a*.5:.0f}M{x+a*(.6+2*q):.0f} {lim-26*q:.0f}l{a*.5:.0f} {-a*.5:.0f}', MER, 6*(1-q)+1)
    return s


# ------------------------------------------------------------ 8 et 9 : il remonte et nage ; sa trace vient d'en haut
_chem = L1.chem
HX0, HY0 = _chem(0, 18.56)
def chem(n, t): return (HX0+4*S(6*t), HY0-1050*(18.56-t)) if n == 0 and t < 18.56 else _chem(n, t)
L1.chem = chem


def episode(t):
    if 11.0 <= t < 18.56: s = plan58(t)
    else: return L6.episode(t)+(bulles(t) if 18.5 < t < 18.95 else '')
    return s+(bulles(t) if t > 18.36 else '')


def bulles(t):
    """Un nuage de bulles couvre le passage du plongeon à la nage."""
    r = random.Random(9); s = ''
    for i in range(34):
        x, y, a, d = r.gauss(0, 34), r.uniform(-150, 100), r.uniform(16, 40), r.uniform(0, .08); k = rampe(18.38+d, 18.54, t)*(1-rampe(18.60+d, 18.80+d, t))
        if k > .02: s += el(HX0+x*(.7+.5*_f(18.4, 18.9, t)), HY0+y-150*(t-18.4), a*k, a*k, CR if i % 4 else MER)
    return s


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
