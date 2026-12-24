"""Livre 10 · le carrosse (24), la place en grand (25 à 27), le mur du jardin (28), Paris la nuit (29), le cimetière des Innocents (30 à 35)."""
from base import *
import place as Z, paris as A
from grasse import SX, SY, SR
from marche import en_marche


# ------------------------------------------------------------ 24 : dans le carrosse, derrière lui, le soleil derrière sa tête
def carrosse_dedans(t):
    L = rampe(54.3, 54.8, t); q = lambda c: teinte(NN, c, L); s = fond(q('#230a0e'))
    c = Z.Cam(.15, 2.7, 1.2+.22*(t-54.3), SY+232, 1150); vue = Z.place_a(c, t, soleil=(SX, SY, SR), vue_tour=lambda p_: rampe(57.0, 57.8, t)*(-1 if p_[0] > 0 else 1))
    for i in range(18): s += p(cale([(-10+i*64, -20), (38+i*64, -20), (36+i*64, 1400), (-12+i*64, 1400)], 3, 1000+i), q('#33101 5'.replace(' ', '') if i % 2 else '#2b0c11'))   # le capiton
    O = [(196, 1420, 1), (204, 330), (250, 196), (372, 120), (540, 100), (708, 120), (830, 196), (876, 330), (884, 1420, 1)]
    s += p(forme([(x+(18 if x > 540 else -18 if x < 540 else 0), y-20 if y < 1400 else y, *z) for x, y, *z in O]), q('#7a2c26'))+p(forme([(x+(5 if x > 540 else -5 if x < 540 else 0), y-6 if y < 1400 else y, *z) for x, y, *z in O]), q(NN))
    s += clip(forme(O), dep(0, 2.5*S(t*5.3)*S(t*1.9), vue)+(noir(1-L) if L < 1 else ''))
    for sg in (-1, 1):                                                        # deux rideaux retenus
        X = lambda x: 540+sg*x; v = 5*S(t*1.3+sg); s += p(forme([(X(346), 150, 1), (X(230), 116), (X(196)+v, 260), (X(236)+v, 480), (X(318), 640), (X(352), 700, 1)]), q(CA))+p(forme([(X(346), 160, 1), (X(300), 134), (X(286)+v, 300), (X(306)+v, 500), (X(338), 660), (X(352), 690, 1)]), q(CF))+p(forme([(X(236), 122), (X(220), 130), (X(200)+v, 260), (X(238)+v, 470), (X(262)+v, 470), (X(226)+v, 270)]), q('#d0525a'))+boite(X(330)-24, 640, 48, 26, q(RD), 3, 1020+sg)
    return s+(lueur(SX, SY, SR*2.6, .8*(1-L))+el(SX, SY, SR, SR, PA, op=1-L) if L < 1 else '')
def nuque(t):
    """Lui, de dos : les cheveux tirés, un ruban noir, un col blanc, les épaules droites. Une goutte, rose, sur la nuque."""
    L = rampe(54.35, 54.9, t); q = lambda c: teinte(NN, c, L); b = 5*S(t*1.9); X = 540
    E_ = [(X-70, 886-b), (X-190, 926-b), (X-300, 1010), (X-346, 1160), (X-372, 1440, 1), (X+372, 1440, 1), (X+346, 1160), (X+300, 1010), (X+190, 926-b), (X+70, 886-b)]; d = forme(E_)
    s = p(d, q(RS))+clip(d, dep(0, 9, p(d, NN)))
    s += p(forme([(X-62, 760-b), (X-60, 850-b), (X-76, 900-b), (X+76, 900-b), (X+60, 850-b), (X+62, 760-b)]), q('#9a5347'))+p(forme([(X+30, 760-b), (X+34, 850-b), (X+40, 900-b), (X+76, 900-b), (X+60, 850-b), (X+62, 760-b)]), q(RV))
    s += p(forme([(X-88, 872-b), (X-72, 850-b), (X, 868-b), (X+72, 850-b), (X+88, 872-b), (X+94, 926-b), (X, 952-b), (X-94, 926-b)]), q(PA))+p(forme([(X-88, 872-b), (X-72, 850-b), (X-50, 858-b), (X-58, 940-b), (X-94, 926-b)]), q(RV))
    for sg in (-1, 1): s += p(forme([(X+sg*108, 664-b), (X+sg*128, 652-b), (X+sg*136, 684-b), (X+sg*124, 722-b), (X+sg*106, 724-b)]), q(RD))
    H_ = forme([(X, 478-b), (X-72, 492-b), (X-116, 552-b), (X-122, 640-b), (X-108, 724-b), (X-72, 786-b), (X-26, 814-b), (X+26, 814-b), (X+72, 786-b), (X+108, 724-b), (X+122, 640-b), (X+116, 552-b), (X+72, 492-b)]); s += p(H_, q(RL))+clip(H_, dep(0, 9, p(H_, NN)))
    v = 4*S(t*1.4); s += p(forme([(X-24, 806-b), (X-30, 880-b), (X-38+v*.4, 980-b), (X-30+v, 1090-b), (X+v*1.4, 1150-b, 1), (X+30+v, 1090-b), (X+38+v*.4, 980-b), (X+30, 880-b), (X+24, 806-b)]), '#1a0709')+p(forme([(X+16, 830-b), (X+20, 900-b), (X+26+v*.4, 990-b), (X+18+v, 1090-b), (X+30+v, 1080-b), (X+37+v*.4, 980-b), (X+29, 880-b)]), q('#4a1a1c'))
    for sg in (-1, 1): s += p(forme([(X, 826-b), (X+sg*46, 796-b), (X+sg*92, 794-b, 1), (X+sg*80, 830-b), (X+sg*90, 868-b, 1), (X+sg*44, 858-b), (X, 842-b)]), NN)+p(forme([(X+sg*40, 804-b), (X+sg*92, 794-b, 1), (X+sg*85, 812-b), (X+sg*44, 814-b)]), q(RM))
    s += p(forme([(X-17, 814-b), (X+17, 814-b), (X+20, 850-b), (X-20, 850-b)]), '#2b0a0e')
    u = rampe(56.35, 56.95, t); x, y = X+47, 826-b
    if u > .01: s += lueur(x, y+18, 100*u, .75)+p(forme([(x, y-22*u), (x+14*u, y+8*u), (x+17*u, y+25*u), (x, y+42*u), (x-17*u, y+25*u), (x-14*u, y+8*u)]), '#f2aaa2')+el(x-6*u, y+20*u, 4*u, 8*u, PA)
    return s
def plan24(t):
    q = _f(57.3, 58.3, t); f = zoom(1, 2.3, q**1.7)*(1+.07*_f(54.3, 58.3, t)); c2 = lambda s: cam2(540, 520, f, s, ox=540, oy=520)
    P = spline([(587, 850), (660, 815), (760, 760), (800, 640), (740, 500), (610, 400), (460, 370), (330, 440), (290, 580), (370, 700)], 120); k = rampe(56.8, 58.1, t)
    s = c2(carrosse_dedans(t))+dep(0, 900*q**1.6+980*(1-sort(54.28, 55.1, t)), c2(nuque(t)))
    return s+(dep(0, 300*q**1.6, c2(voile(onde(tronque(P, 0, k), t, 11, 7), np.linspace(24, 120, 120), t, VIF, 9, 81, .5))) if k > 0 else '')
def grand_voile(t):
    """Le voile passe devant l'objectif : on est dehors, au-dessus de la place, avec lui."""
    k = _f(57.7, 59.1, t)
    if not 0 < k < 1: return ''
    x = 400+(k-3/7)*(1900 if k < 3/7 else 2900)*2.35; P = spline([(x-1700, 900), (x-900, 600), (x-100, 760), (x+700, 560), (x+1300, 700)], 140); 
    B = lambda d, r=0: [(x+d+(r or 1)*(150*S(y/300-5*t+r)+60*S(y/140+3*t)), y) for y in np.linspace(-120, 1480, 26)]      # la nappe de tissu : au moment du changement, elle couvre tout le cadre
    m = p(poly(np.array(B(-1150)+B(1150)[::-1])), CA)
    for i, (d, l, c) in enumerate(((-900, 210, CV), (-480, 120, CF), (-140, 260, CV), (330, 100, '#e8505a'), (520, 230, CF), (860, 150, CV))): m += p(poly(np.array(B(d, .6+.15*i)+[(a+l*(.55+.45*S(y/420+i-2*t)), y) for a, y in B(d, .6+.15*i)][::-1])), c)
    return m+voile(onde(P, t, 30, 4), 6600*np.ones(140), t, (CA, CV, CF, CA, '#e8505a', CA, CV, '#b81826'), 14, 82, .97, .55, bouts=(.0, .0))


# ------------------------------------------------------------ 25 à 27 : la place vue d'en haut. Rien que des chapeaux ; puis une allée ; puis plus que lui
SOLB = '#eec7b6'
def _tete_haut(k, e):
    """Une personne vue du ciel : épaules, coiffe. c, lum, det en jeu de couleurs e."""
    c, l, d = e; s = p('M-44 6C-46 -10 -30 -20 -12 -20H12C30 -20 46 -10 44 6C42 20 24 26 0 26C-24 26 -42 20 -44 6Z', l)+p('M-43 4C-44 -11 -29 -20 -12 -20H12C29 -20 44 -11 43 4C40 17 23 23 0 23C-23 23 -40 17 -43 4Z', c)
    if k in (0, 4): return s+p('M0 -40C10 -34 26 -8 36 10C38 18 30 23 22 21C8 17 -8 17 -22 21C-30 23 -38 18 -36 10C-26 -8 -10 -34 0 -40Z', l)+p('M0 -38C10 -32 25 -7 34.5 10C36 16 29 20.5 22 18.5C8 14.5 -8 14.5 -22 18.5C-29 20.5 -36 16 -34.5 10C-25 -7 -10 -32 0 -38Z', c)+el(0, -3, 15.5, 16.5, d)+el(0, -4.5, 14, 14.5, c)
    if k == 1: return s+el(0, 0, 35, 33, l)+el(0, -1.6, 34, 31.5, c)+el(0, -1, 18, 17.5, d)+el(0, -3, 15.5, 15, c)
    if k == 2: return s+p(forme([(22*C(i*PI/7)*(1 if i % 2 else .9), 21*S(i*PI/7)*(1 if i % 2 else .9)) for i in range(14)], 4), RS)+el(0, -2, 17, 16, PA)+p('M-9 8Q0 14 9 8L6 24Q0 27 -6 24Z', RS)
    return s+p('M0 -26C16 -26 22 -10 20 6C18 22 8 30 0 34C-8 30 -18 22 -20 6C-22 -10 -16 -26 0 -26Z', l)+p('M0 -24.5C15 -24.5 20.5 -9 18.5 6C16.5 20 8 28 0 32C-8 28 -16.5 20 -18.5 6C-20.5 -9 -15 -24.5 0 -24.5Z', c)+p('M-1.6 -22H1.6V26H-1.6Z', d)
ENCH = ((NO, '#d98a78', RB), (RN, '#d98a78', BF), (CN, '#d0776a', CF), ('#4a1518', '#e0a090', RD), (NN, '#c9705f', RB), ('#5a1c1e', '#e6ab9a', RM), (NO, '#d98a78', CA))
def _semis_haut():
    r = random.Random(25); L = []
    for j in range(-34, 24):
        for i in range(-13, 14): L.append((i*86+(j % 2)*43+r.uniform(-13, 13), j*72+r.uniform(-24, 24), r.choices((0, 1, 2, 3, 4), (5, 5, 2.4, 2.4, 3))[0], r.randrange(7), r.uniform(-24, 24), r.uniform(0, 6.3)))
    return L
HAUT = _semis_haut()
YP = 780                                                                      # il reste là, au milieu ; c'est la place qui défile sous lui
def cam_haut(t): return zoom(1.75, .60, douce(58.0, 60.7, t))*zoom(1, 1.75, douce(61.2, 65.2, t))
def pas_haut(t): return MA.distance(t, 61.3, 64.9, 560, .7, 1.1) if t > 61.3 else 0
def vue_haute(t):
    z = cam_haut(t); m = pas_haut(t); s = fond(SOLB); r = random.Random(8); d = ''
    for i in range(620):                                                      # pavés en éventail, usés
        x, y = r.uniform(-1000, 1000), r.uniform(-1500, 1000)+m; X, Y = 540+x*z, YP+y*z
        if -40 < X < 1120 and -40 < Y < 1400: a = r.uniform(13, 21)*z; h = r.uniform(5, 9)*z; d += f'M{X-a:.1f} {Y:.1f}Q{X:.1f} {Y-h*1.7:.1f} {X+a:.1f} {Y:.1f}Q{X:.1f} {Y-h*.7:.1f} {X-a:.1f} {Y:.1f}Z'
    s += p(d, '#d99f8c'); o = douce(60.85, 62.2, t); omb = ''; T = ''; part = _f(63.2, 65.6, t)
    for x, y, k, e, a, f in HAUT:
        Y0 = y+m; w = 150*o*(1+.05*S(y*.013)); X0 = (1 if x >= 0 else -1)*(w+abs(x)*(1-w/1500)) if o else x
        onde_ = math.exp(-((y+520-1500*_f(58.3, 60.6, t))/260)**2)*(1-rampe(60.3, 60.9, t))            # le voile passe : les têtes se penchent, puis se relèvent
        X0 += 26*onde_*S(f); Y0 -= 16*onde_
        if t > 63.2: u = max(0, part*2.7-.25*f/6.3-.00042*(Y0+900)); g_ = 860*u*u*(1.15-.15*min(u, 1)); Y0 -= g_*1.25; X0 += (.62*g_+30*S(3*u+f)*min(1, 2*u))*(1 if x >= 0 else -1)*.55
        X, Y = 540+X0*z, YP+Y0*z
        if not (-60*z < X < 1080+60*z and -90*z < Y < 1360+70*z): continue
        an = a*(1-.75*rampe(58.6, 60.4, t))+7*onde_*S(f+2)+2.2*S(1.3*t+f); q_ = z*(1+.012*S(1.7*t+f)); omb += f'M{X-32*z:.1f} {Y:.1f}L{X-6*z:.1f} {Y-92*z:.1f}Q{X+14*z:.1f} {Y-104*z:.1f} {X+30*z:.1f} {Y-86*z:.1f}L{X+36*z:.1f} {Y+4*z:.1f}Z'
        T += mets(X, Y, q_, _tete_haut(k, ENCH[e]), an)
    s += p(omb, '#8a3f38', op=.55)+T+voile_haut(t, z, m)+lui_haut(t, z)
    return s
def voile_haut(t, z, m):
    """Le grand ruban serpente au-dessus des têtes ; puis le vent l'emporte, et toute la place avec."""
    q = rampe(58.2, 60.4, t); v = _f(62.9, 65.3, t)
    if q < .01 or v >= 1: return ''
    P = [(-760, 1050), (-420, 640), (180, 560), (560, 250), (240, -60), (-330, -150), (-600, -480), (-180, -800), (420, -860), (620, -1250), (0, -1560), (-300, -2100)]; o = douce(60.85, 62.2, t)
    P = spline([(540+x*z, YP+(y+m-2900*v**1.8)*z) for x, y in P], 200); w = np.linspace(330, 250, 200)*z; s = groupe(p(poly(np.r_[tronque(P, 0, q)+[40*z-w[0]*.16, -70*z], (tronque(P, 0, q)+[40*z+w[0]*.16, -70*z])[::-1]]), '#3a070c'), 0)
    return s+voile(onde(tronque(P, 0, q), t, 16, 12, 2.2, 1), w, t, VIF, 13, 84, .55, .5+2.7*q, bouts=(.2, 0))
ET = 2.35                                                                      # la taille de son ombre : elle deviendra lui, au plan 28
def lui_haut(t, z):
    a = 1-rampe(61.1, 62.0, t); X, Y = 540, YP+960*a
    if a >= 1: return ''
    dos = rampe(61.4, 61.9, t)*(1-rampe(64.4, 64.9, t)); e = ET*mix(.75, 1, rampe(61.2, 65.0, t)); ph = PI*1.5*(t-61.3)
    s = g(f'translate({X} {Y:.1f}) scale({e:.3f})', groupe(silhouette_dos(c='#3a0c12', dos=dos, pw=ph), .90)); k = e*.36       # sa longue ombre, droit devant lui
    for sg in (-1, 1): s += el(X+sg*9*k, Y+(10-26*max(0, S(ph)*sg)*dos)*k, 7*k, 13*k, NN)
    n = 2.5*S(ph)*dos; return s+g(f'translate({X} {Y:.1f}) scale({k:.3f}) rotate({n:.1f})', p('M-46 6C-47 -10 -31 -20 -12 -20H12C31 -20 47 -10 46 6C43 21 24 27 0 27C-24 27 -43 21 -46 6Z', PA)+p('M-44.5 4C-45 -10 -30 -19 -12 -19H12C30 -19 45 -10 44.5 4C41 18 23 23.5 0 23.5C-23 23.5 -41 18 -44.5 4Z', NN)+el(0, -4, 19, 21, NN)+p('M-4 14H4L6 44L0 52L-6 44Z', NN)+p(forme([(0, 15), (-15, 9, 1), (-12, 17), (-15, 25, 1), (0, 19), (15, 25, 1), (12, 17), (15, 9, 1)]), CV)) if z else s


# ------------------------------------------------------------ 28 : son ombre devient lui. L'aube, une crête, la route ; il arrache le ruban qui le suit et s'en va
CRETE = forme([(-60, 790, 1), (120, 730), (300, 762), (420, 740), (640, 756), (820, 716), (1000, 750), (1140, 726, 1), (1140, 1000, 1), (-60, 1000, 1)])
def aube(t):
    L = rampe(66.72, 67.25, t); q = lambda c: teinte(NN, c, L); s = fond(q('#4a141b'))
    s += p('M-20 860V470C200 400 420 500 640 440S960 400 1110 450V860Z', q('#7a2429'))+p('M-20 860V640C240 590 380 660 620 610S900 640 1110 590V860Z', q('#a83f3c'))+nuages(t-60, q('#a83f3c'), [(180, 330, 330, 24), (900, 240, 300, 28)], .9)+nuages(t-60, q('#d0695d'), [(880, 520, 300, 20), (130, 560, 280, 18)], .9)
    s += lueur(540, 560, 640, .85*L)+el(540, 560, 292, 292, '#f7dfd0')
    s += p(CRETE, q('#6b2023'))
    return s
def premier_plan(t):
    """La crête, la route qui descend vers nous, les cyprès : une seule masse noire."""
    L = rampe(66.72, 67.25, t); q = lambda c: teinte(NN, c, L); s = ''
    for x, h, w in ((96, 560, 46), (186, 400, 36), (930, 640, 52), (1022, 460, 40)): v = 5*S(t*1.2+x); y = 830; s += p(forme([(x-w, y+40, 1), (x-w*1.08, y-h*.36), (x-w*.6+v*.5, y-h*.78), (x+v, y-h, 1), (x+w*.6+v*.5, y-h*.78), (x+w*1.08, y-h*.36), (x+w, y+40, 1)]), q('#1c070a'))+p(forme([(x-w*.98, y-h*.30), (x-w*.6+v*.5, y-h*.78), (x+v, y-h, 1), (x-w*.40+v*.5, y-h*.74), (x-w*.74, y-h*.30), (x-w*.72, y-20), (x-w*.92, y-20)]) if x > 540 else forme([(x+w*.98, y-h*.30), (x+w*.6+v*.5, y-h*.78), (x+v, y-h, 1), (x+w*.40+v*.5, y-h*.74), (x+w*.74, y-h*.30), (x+w*.72, y-20), (x+w*.92, y-20)]), q('#a83f3c'))
    s += p(forme([(-60, 836, 1), (200, 812), (420, 786), (540, 780), (680, 788), (900, 822), (1140, 840, 1), (1140, 1500, 1), (-60, 1500, 1)]), NN)+p(forme([(-60, 836, 1), (200, 812), (420, 786), (540, 780), (680, 788), (900, 822), (1140, 840, 1), (1140, 848, 1), (900, 832), (680, 797), (540, 788), (420, 795), (200, 821), (-60, 845, 1)]), q(RD))
    s += p(forme([(512, 788, 1), (568, 788, 1), (600, 846), (560, 920), (620, 1030), (880, 1200), (1010, 1500, 1), (300, 1500, 1), (420, 1200), (440, 1040), (470, 920), (520, 846)]), q('#7a2c26'))+p(forme([(530, 790, 1), (550, 790, 1), (572, 846), (524, 920), (560, 1036), (740, 1200), (800, 1500, 1), (640, 1500, 1), (610, 1200), (490, 1036), (492, 920), (548, 846)]), q('#a5493f'))
    for i in range(34): x = -20+i*33; y = 806+abs(x-540)*.055; h = 16+14*_al(45, i); s += p(f'M{x-4} {y+8}Q{x+4*S(t*2.4+i):.1f} {y-h*.5:.1f} {x+9+6*S(t*2.4+i):.1f} {y-h:.1f}Q{x+5} {y-h*.3:.1f} {x+6} {y+8}Z', NN) if abs(x-540) > 60 else ''
    return s
def plan28(t):
    k = _f(67.95, 69.6, t); av = rampe(67.9, 68.25, t); y = mix(YP+2, YP+150, k**1.1); e = ET*zoom(1, .78, k); br = 67.86; s = aube(t)
    m1, m2, m3 = rampe(67.25, 67.66, t), rampe(67.72, 67.92, t), rampe(68.0, 68.5, t); an = (mix(mix(mix(8, 78, m1), 98, m2), 8, m3), mix(mix(mix(-7, 226, m1), 104, m2), -7, m3))      # la main au cou, il arrache, le bras retombe
    fig = g(f'translate(540 {y:.1f}) scale({e:.3f})', silhouette_dos(angles=an if 67.25 < t < 68.5 else None, dos=av, pw=PI*1.55*(t-67.95))); C_ = (540+3*e, y-108*e); f = ''; app = rampe(66.95, 67.35, t)
    if t < br:                                                                # le ruban s'accroche à lui, tendu par le vent
        P = spline([C_, (640, 470+14*S(t*5)), (760, 505), (880, 440+20*S(t*4)), (1010, 480), (1180, 420)], 80); f = voile(onde(tronque(P, 0, 1), t, 12, 9, 5), np.linspace(26, 92, 80)*app, t, VIF, 9, 91, .5, 2.4, bouts=(.5, .5), op=min(1, app*1.5)) if app > .01 else ''
    else:
        u = t-br; g_ = 420*u*rampe(0, .25, u)+1000*u*u; P = spline([(C_[0]+g_*1.02, C_[1]+(40*S(7*u)-20*u)*min(1, 4*u)), (640+g_, 470+14*S(t*5)-20*u), (760+g_, 505-60*u), (880+g_, 440+20*S(t*4)-90*u), (1010+g_, 480-110*u), (1180+g_, 420-140*u)], 80); f = voile(onde(P, t, 12, 9, 5), np.linspace(26, 92, 80), t, VIF, 9, 91, .5, 2.4, bouts=(.5*max(0, 1-5*u), .5)) if u < 1.2 else ''
    return s+fig+f+premier_plan(t)+rect(-10, 1040, 1100, 330, 'url(#bas)')*2+rect(-10, 1330, 1100, 40, NN)


# ------------------------------------------------------------ 29 : Paris, la nuit. On descend dans le noir de la crête ; la rue du début, vide ; au bout, l'arcade et le feu
DM = 3.4                                                                      # distance au mur du charnier quand on s'arrête
def vers_mur(t): s = max(0, t-69.05); return DM+18.6*math.exp(-1.12*(s-.55*(1-math.exp(-s/.55))))-.22*_f(71.5, 80, t)
ZM = A.Z_ARC+6.0
KS = .80*DM                                                                   # échelle du cimetière : .80 à l'arrivée
def plan29(t):
    d = vers_mur(t); b = (t-68.5)*2*PI*.8; ba = 1-rampe(70.6, 71.6, t); c = Cam(.03*S(b)*ba, 1.7+.03*abs(S(b))*ba, ZM-d, 640, 1000); P = A.NUIT; e = KS/d
    cim = g(f'translate({540-1000*c.x/d:.2f} 640) scale({e:.4f}) translate(-540 {-YC0})', cimetiere(t, 1)); da = A.Z_ARC-c.z
    if da < -.2: return fond(NN)+cim
    s = A.rue(c, P, t, 0, lambda k: '#c9614f' if k % 11 == 4 else None) if da > .5 else fond(NN)
    f = lambda u, v, z=A.Z_ARC-.02: (u, v, z); ar = arche(.05, 1.16, 4.2, 14); ouv = c.poly([f(*u) for u in ar], .06)
    s += (clip(ouv, fond(NN)+cim) if ouv else fond(NN)+cim)
    B = [p(c.poly([(*ar[i], A.Z_ARC-.02), (*ar[i+1], A.Z_ARC-.02), (*ar[i+1], A.Z_ARC+.9), (*ar[i], A.Z_ARC+.9)], .06), '#2b0c10' if i < 8 else '#4a1a1c') for i in range(len(ar)-1)]; s += clip(ouv, ''.join(B)) if ouv else ''
    ce = Cam(c.x+2.95, c.y, c.z-10.4, c.hy, c.F)
    if ce.z < A.ZT+1.2: s += A.etal(ce, t, P, 0)
    return s
def scene_retour(t):
    if t < 68.5: return plan28(t)
    q = douce(68.5, 69.4, t)
    if q >= 1: return plan29(t)
    return dep(0, 1360*(1-q), clip('M-4 0H1084V1364H-4Z', plan29(t)))+f'<g transform="translate(0 {1360*(1-q):.1f})"><rect x="-10" y="-2" width="1100" height="420" fill="url(#haut)" opacity="{1-q:.3f}"/></g>'+dep(0, -1360*q, clip('M-4 -4H1084V1361H-4Z', plan28(t)))


# ------------------------------------------------------------ 30 à 35 : le cimetière des Innocents
XG, YG, EG = 540, 1000, 4.3
YC0 = 590                                                                     # la hauteur du mur qu'on regarde
def feu(x, y, k, t):
    s = lueur(x, y-40*k, 330*k*(1+.05*S(t*15)), .8)
    for i, (dx, h, w, c) in enumerate(((-34, 92, 26, BR), (30, 104, 28, BR), (0, 150, 38, '#ef9a78'), (-14, 92, 22, RL), (12, 74, 18, PA))): a = 12*S(t*(9+i*1.7)+i*2)*k; hh = h*k*(1+.13*S(t*(12+i)+i)); s += p(forme([(x+dx*k-w*k, y), (x+dx*k-w*k*1.05, y-hh*.35), (x+dx*k-w*.3*k+a*.4, y-hh*.7), (x+dx*k+a, y-hh, 1), (x+dx*k+w*.6*k+a*.3, y-hh*.6), (x+dx*k+w*k, y-hh*.25), (x+dx*k+w*.8*k, y)]), c)
    return s+''.join(p(cale([(x-70*k, y-6), (x+66*k, y-20), (x+70*k, y-4), (x-66*k, y+12)], 3, 1200), NN) for _ in (0,))+p(cale([(x-64*k, y-22), (x-58*k, y-34), (x+72*k, y+4), (x+66*k, y+16)], 3, 1201), '#35110f')
def charnier(t, L=1, feu_=1):
    """Le mur des charniers à la lueur d'un petit feu : arcs, crânes rangés sous le toit, dalles."""
    f = L*(1+.045*S(t*14)+.03*S(t*23.7)); q = lambda c, k=1: teinte(NN, c, max(0, min(1, f*k))); s = p('M-2600 -2600H3700V3600H-2600Z', NN)
    s += p('M-900 200V-700H2000V200Z', '#1c070d')+p('M-900 200V-330C-500 -390 -100 -300 300 -360S1000 -300 2000 -380V200Z', '#2b0b13')+nuages(t-60, '#3d1119', [(0, -420, 420, 30), (1100, -520, 380, 34)], .9)+el(880, -330, 64, 64, '#e8bfae')
    s += p(cale([(196, 60), (200, -420), (330, -424), (334, 60)], 4, 1205), '#12060a')+p(forme([(184, -416, 1), (200, -440), (265, -760, 1), (330, -440), (346, -418, 1)]), '#0d0407')+p(forme([(240, -300, 1), (240, -350), (265, -376), (290, -350), (290, -300, 1)]), '#2b0b13')
    s += p(cale([(-900, 60), (-760, -230), (1840, -238), (2000, 60)], 6, 1206), '#17070a')+''.join(p(cale([(-740+i*96, -226), (-700+i*96, -226), (-742+i*100, 40), (-790+i*100, 40)], 4, 1500+i), '#220b0f') for i in range(26))+''.join(p(cale([(x-34, -40), (x-34, -100), (x, -140), (x+34, -100), (x+34, -40)], 3, 1530+x), '#2b0d11')+boite(x-15, -92, 30, 46, NN, 2, 1531+x) for x in (-160, 540, 1240))
    s += p(cale([(-900, 120), (2000, 108), (2000, 1006), (-900, 1010)], 4, 1209), q('#4a1a1c', .8))
    s += p(cale([(-60, 120), (1140, 108), (1140, 1006), (-60, 1010)], 4, 1210), q('#7a3029', .8))
    for i, (rx, ry, c) in enumerate(((640, 640, '#8d3b31'), (500, 520, '#a34c3f'), (370, 400, '#b86150'))): s += p(forme([(540+rx*C(a)*(1+.05*_al(i, k)), 700+ry*S(a)*(1+.05*_al(i+4, k))) for k, a in enumerate(np.linspace(0, 2*PI, 18, endpoint=False))]), q(c), op=.8) if 0 else clip('M-60 120H1140V1006H-60Z', p(forme([(540+rx*C(a)*(1+.05*_al(i, k)), 720+ry*S(a)*(1+.05*_al(i+4, k))) for k, a in enumerate(np.linspace(0, 2*PI, 18, endpoint=False))]), q(c), op=.85))
    r = random.Random(30)
    for i in range(46): x, y = r.uniform(120, 960), r.uniform(190, 960); w = r.uniform(40, 110); s += p(cale([(x, y), (x+w, y+4), (x+w-5, y+r.uniform(26, 40)), (x+4, y+34)], 5, 1220+i), q(('#8d3b31', '#c67463')[i % 2]), op=.38)
    for sg, x in ((-1, -330), (1, 1410), (-1, 34), (1, 1046)):                                        # deux arcades, noires, d'où ils sortent
        s += p(poly([(x-150, 1010), (x-150, 470)]+[(x-150*C(PI*k/12), 470-150*S(PI*k/12)) for k in range(13)]+[(x+150, 1010)]), q('#c67463'))+p(poly([(x-118, 1010), (x-118, 474)]+[(x-118*C(PI*k/12), 474-122*S(PI*k/12)) for k in range(13)]+[(x+118, 1010)]), NN)
    s += p(cale([(-900, 20), (2000, 20), (2000, 40), (-900, 48)], 4, 1270), q('#250a0d'))+rect(-900, 40, 2900, 88, q('#170609'))
    for i in range(44): x = -640+i*54; y = 96+5*_al(8, i); s += p(forme([(x-19, y), (x-17, y-22), (x, y-32), (x+17, y-22), (x+19, y), (x+11, y+11), (x+9, y+24), (x-9, y+24), (x-11, y+11)]), q(RD, .75))+el(x-7, y-3, 5, 6, NN)+el(x+7, y-3, 5, 6, NN)+p(f'M{x} {y+5}l-3 7h6Z', NN)
    s += p(cale([(-900, 118), (2000, 110), (2000, 146), (-900, 154)], 4, 1271), q(RM))+p(cale([(-900, 116), (2000, 108), (2000, 116), (-900, 124)], 2, 1272), q(RS))
    s += p(cale([(-900, 1002), (2000, 996), (2000, 2600), (-900, 2600)], 4, 1273), q('#2b0c10'))+p(cale([(-900, 1000), (2000, 994), (2000, 1010), (-900, 1016)], 3, 1274), q(RM))
    for i, (x, y, w, h) in enumerate(((60, 1062, 230, 60), (420, 1040, 190, 44), (850, 1070, 260, 64), (250, 1150, 300, 84), (640, 1140, 280, 80))): s += p(cale([(x, y), (x+w, y-6), (x+w*1.12, y+h), (x-w*.10, y+h+6)], 6, 1280+i), q('#401419'))
    s += lueur(540, 1010, 470*(1+.05*S(t*15)), .55*L, 'braise', 90)
    for x, y, k in ((60, 1210, .8), (1010, 1230, .9), (-250, 1190, .8)): s += mets(x, y, k, p(cale([(-14, 60), (14, 60), (12, -230), (-12, -230)], 3, 1290), NN)+p(cale([(-78, -160), (78, -166), (78, -136), (-78, -132)], 3, 1291), NN), 4 if x < 500 else -6)
    return s
def bras_flacon(t): return rampe(71.85, 72.75, t)
def ombre30(t):
    """Son ombre sur le mur : elle lève le flacon et le renverse."""
    l = bras_flacon(t); inc = mix(8, -138, rampe(72.4, 73.0, t))
    return mets(XG, YG, EG, silhouette_dos(leve=max(.012, l), flacon=inc, c=NN))
def coulee(t, op=1):
    """Le parfum, rose, qui devient voile en coulant le long de l'ombre."""
    s = ''; v = 7
    for i, (pts, w, t0) in enumerate((([(566, 372), (516, 352), (462, 420), (398, 540), (420, 690), (384, 840), (372, 992)], 60, 72.75), ([(568, 374), (610, 410), (650, 520), (694, 640), (654, 780), (706, 900), (722, 994)], 56, 72.85), ([(566, 376), (548, 440), (516, 560), (572, 690), (520, 820), (534, 992)], 54, 72.8))):
        q = rampe(t0, t0+1.15, t); s += voile(onde(tronque(spline([(540+(x-540)*.92, 1000+(y-1000)*.93) for x, y in pts], 100), 0, q), t, v, 8, 2.6, i), w, t, (ROSEE, CV, ROSEE, '#e8505a', '#f0b8ae', CV, ROSEE), 8, 95+i, .42, 1.8, bouts=(.12, .1)) if q > .01 else ''
    return groupe(s, op)
# les autres : capes, chapeaux crevés, une lame à la ceinture
CB = '#22090c'
def cape(q, c=CB, chap=0, lame=False):
    a, d = q['pan']; s = ''
    if lame: s += p('M12 -58L46 -47L50 -44L44 -44L11 -53Z', c)+p('M9 -62L14 -49L17 -50L12 -63Z', c)
    s += p(poly(lissage([(-4, -113), (-14, -108), (-18, -92), (-19, -66), (-25+a, -16, 1), ((a+d)/2-6, -20), (2, -15, 1), (10, -21), (20+d, -17, 1), (17, -60), (16, -92), (13, -108), (5, -113)], 8)), c)
    t_ = p(poly(lissage([(-6, -108), (-8, -118), (-7, -128), (0, -133), (8, -130), (10, -124), (13.5, -119.5, 1), (10, -117), (9, -111), (4, -107)], 6)), c)
    if chap == 0: t_ += p(poly(lissage([(-20, -124, 1), (-10, -127), (-10.5, -139), (-6, -144.5), (0, -142), (6, -143), (9.5, -137), (10, -127), (21, -121, 1), (8, -121), (-8, -121)], 6)), c)
    elif chap == 1: t_ += p(poly(lissage([(-9, -108), (-13, -120), (-8, -134), (2, -139), (11, -132), (11, -125), (4, -128), (-1, -118), (0, -107)], 6)), c)
    elif chap == 2: t_ += p(poly(lissage([(-17, -122, 1), (-13, -133), (0, -138), (14, -132), (21, -122, 1), (8, -126), (-4, -125)], 6)), c)
    else: t_ += p(poly(lissage([(-9, -118), (-10, -129), (-3, -137), (6, -135), (11, -127), (3, -127), (-3, -122)], 6)), c)
    return s+g(f"rotate({q['tete']+4:.1f} 0 -108)", t_)
def jupe(q, c=CB):
    a, d = q['pan']; return MA.manches(q, c)+p(poly(lissage([(-5, -112), (-12, -106), (-13, -90), (-10, -74), (-19, -46), (-27+a, -6, 1), (0, -3), (27+d, -6, 1), (19, -46), (10, -74), (13, -90), (11, -106), (5, -112)], 8)), c)+g(f"rotate({q['tete']:.1f} 0 -108)", p(poly(lissage([(-6, -106), (-9, -118), (-8, -130), (0, -136), (9, -130), (10, -122), (13, -118, 1), (9, -115), (6, -106)], 6)), c)+el(-9, -128, 6.5, 6, c))
#        côté, arrivée, seconde place, sortie, taille, départ, costume
BANDE = [(-1, 300, 452, 62, 690, 73.75, 0, 0), (1, 782, 632, 1016, 720, 73.85, 1, 1), (-1, 196, 400, 18, 640, 74.35, 2, 0), (1, 892, 690, 1068, 660, 74.5, 3, 0), (-1, 384, 520, 88, 610, 74.1, 4, 0), (1, 690, 570, 992, 640, 74.2, 2, 0), (-1, 108, 350, -50, 700, 74.95, 0, 1), (1, 980, 742, 1136, 690, 75.05, 1, 0)]
def bande(t):
    s = ''
    for i, (sg, x1, x2, x3, h, t0, k, lame) in enumerate(BANDE):
        cos = (lambda q, k=k, l=lame: jupe(q, CB) if k == 4 else cape(q, CB, k, l)); x0 = 34 if sg < 0 else 1046; x0 += sg*40; f1 = t0+1.75+.12*(i % 3)
        if t < t0: continue
        if t < 76.55+.05*i: x, sv = en_marche(t, x0, x1, t0, f1, YG-2+i % 3, h, .3, .6, cos, CB); sv = groupe(sv, rampe(t0, t0+.45, t)) if t < t0+.45 else sv
        elif t < 78.87: x, sv = en_marche(t, x1, x2, 76.55+.05*i, 77.75+.05*i, YG-2+i % 3, h, .4, .5, cos, CB)
        else: x, sv = en_marche(t, x2, x3, 78.87, 80.45+.05*i, YG-2+i % 3, h, .4, .6, cos, CB)
        # chacun respire, se balance
        s += g(f'rotate({1.5*S(t*2.2+i*1.7):.2f} {x:.0f} {YG})', sv)
    return s
def masse(t):
    """Une seule masse, qui bouge."""
    k = rampe(77.2, 77.95, t)*(1-rampe(78.92, 79.5, t))
    if k <= 0: return ''
    n = 15; hau = [(mix(560, 540, k)-330*k+660*k*i/(n-1), YG+6-(230+400*S(PI*(i+.6)/(n+.2))**.45+34*S(t*6+i*1.9)+22*S(t*9.3+i*2.7))*k) for i in range(n)]; return p(forme([(540-350*k, YG+6, 1)]+hau+[(540+350*k, YG+6, 1)]), CB)
def police(mots, taille, chemin):
    from fontTools.ttLib import TTFont; from fontTools.pens.svgPathPen import SVGPathPen
    return None
@lru_cache(4)
def _fonte():
    from fontTools.ttLib import TTFont; import glob, os
    return TTFont(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'EBGaramond.ttf'))
@lru_cache(200)
def mot(txt, taille):
    """Un mot en tracés. Renvoie (tracé, largeur)."""
    from fontTools.pens.svgPathPen import SVGPathPen; F = _fonte(); G_ = F.getGlyphSet(); cm = F.getBestCmap(); k = taille/F['head'].unitsPerEm; x = 0; s = ''
    for ch in txt: n = cm[ord(ch)]; pen = SVGPathPen(G_); G_[n].draw(pen); s += f'<path transform="translate({x*k:.2f} 0) scale({k:.5f} {-k:.5f})" d="{pen.getCommands()}"/>'; x += F['hmtx'][n][0]
    return s, x*k
LIGNES = [(('«', 80.32), ('Pour', 80.32), ('la', 80.56), ('première', 80.72), ('fois,', 81.12)), (('ils', 81.44), ('avaient', 81.76), ('fait', 82.0)), (('quelque', 82.24), ('chose', 82.64)), (('par', 82.88), ('amour.', 83.04), ('»', 83.3))]
def citation(t):
    s = ''; y = 452
    for L, T in zip(LIGNES, (76, 76, 76, 102)):
        M = [mot(m, T) for m, _ in L]; e = T*.24; W_ = sum(m[1] for m in M)+e*(len(M)-1); x = 540-W_/2
        for (d, w), (_, t0) in zip(M, L):
            a = rampe(t0-.12, t0+.28, t); 
            if a > 0: s += g(f'translate({x:.1f} {y})', f'<g fill="#2b0a0e" transform="translate(4 5)" opacity="{.6*a:.3f}">{d}</g><g fill="{teinte("#b86150", PA, a)}" opacity="{min(1, a*1.6):.3f}">{d}</g>')
            x += w+e
        y += 98 if T < 100 else 0
    d, w = mot('Patrick Süskind', 46); a = rampe(83.2, 83.75, t); s += g(f'translate({540-w/2:.1f} {y+92})', f'<g fill="{RL}" opacity="{a:.3f}">{d}</g>') if a > 0 else ''
    return s
def cimetiere(t, L):
    s = charnier(t, L)
    if t < 78.0:
        s += groupe(ombre30(t), .95)+coulee(t, 1)
    s += bande(t)+feu(540, 1112, .62, t)
    if t > 77.1: s += masse(t)
    if 77.0 < t < 78.75:                                                  # le rouge s'éteint au milieu
        k = 1-rampe(77.3, 78.7, t); s += voile(onde(spline([(500, 960), (560, 860), (510, 740), (570, 620), (530, 480)], 60), t, 14, 7, 3), 150*k, t, VIF, 9, 99, .5*k+.1, 1.6, op=min(1, k*2)*rampe(77.0, 77.5, t))
    return s


# ------------------------------------------------------------ 35 : le flacon couché, une dernière goutte
GX, GY = 640, 612                                                          # le bord du goulot
def rayon(t): return mix(7, 42, rampe(84.5, 87.4, t))
def flacon_couche(t):
    """Le flacon vide, couché sur une dalle, le goulot dans le vide ; des braises en contrebas."""
    q = lambda c: c; fl = 1+.04*S(t*13); s = p(cale([(-60, -60), (1160, -60), (1160, 1500), (-60, 1500)], 3, 1300), '#2b0c10')
    for i, (x, y, w, h) in enumerate(((-40, 60, 330, 74), (420, 40, 300, 60), (800, 90, 330, 80), (690, 250, 420, 96), (-50, 230, 400, 90), (880, 440, 300, 110))): s += p(cale([(x, y), (x+w, y-6), (x+w*1.1, y+h), (x-w*.08, y+h+6)], 6, 1310+i), '#3a1217')
    s += lueur(880, 1010, 660*fl, .95, 'braise')
    for i in range(30):
        x, y = 640+(i*83)%520+16*_al(10, i), 985+(i*37)%120+16*_al(11, i); r = 26+13*_al(12, i); b = .5+.5*S(t*(2+.4*(i % 4))+i); s += p(forme([(x+r*(1+.25*_al(13, i*7+m))*C(m*PI/3.5), y+r*.72*(1+.25*_al(14, i*7+m))*S(m*PI/3.5)) for m in range(7)], 4), teinte('#4a1512', '#d9573a', b) if i % 3 else teinte('#7f2a1f', '#f2a184', b))
    for i in range(9): u = (t*.42+i*.37) % 1; s += el(760+i*34+22*S(t*1.7+i*2), 960-520*u, 4.2*(1-u), 4.2*(1-u), '#f2a184')
    s += p(cale([(-60, 734), (548, 722), (590, 800), (560, 1500), (-60, 1500)], 6, 1301), '#1c080b')+p(cale([(-60, 734), (548, 722), (590, 800), (-60, 822)], 5, 1302), '#7a3229')+p(cale([(-60, 734), (548, 722), (556, 738), (-60, 752)], 3, 1303), RD)+p(cale([(548, 722), (590, 800), (560, 1500), (536, 1500), (562, 806)], 4, 1304), '#a5564a')
    s += el(420, 738, 170, 9, NN, op=.75)
    F = flacon_forme(); s += g(f'translate({GX-318} {GY-0}) rotate(90) scale(1.9 2.1)', p(F, '#8a4a40')+clip(F, p('M58 -160H12V10H58Z', '#5a2a27')+p('M-62 -92H-38V-8H-62Z', RS, op=.85)+p('M-30 -96H-22V-10H-30Z', RL, op=.7))+p('M-27 -152H27V-139H-27Z', RL))
    return s
def goutte35(t, lum=0):
    """Elle grossit au bord et ne tombe pas."""
    r = rayon(t)*(1+.015*S(t*5)*(1-lum)); X, Y = GX+2, GY+50+r*.9; c = teinte('#e4606a', PA, lum); h = (r*1.9)*(1-lum)
    s = lueur(X, Y, r*3.2, .35+.45*lum)+p(f'M{X-r:.1f} {Y:.1f}C{X-r:.1f} {Y-r*.62:.1f} {X-r*.30:.1f} {Y-max(r, h*.72):.1f} {X:.1f} {Y-max(r, h):.1f}C{X+r*.30:.1f} {Y-max(r, h*.72):.1f} {X+r:.1f} {Y-r*.62:.1f} {X+r:.1f} {Y:.1f}Z', c)+el(X, Y, r, r, c)
    return s+(groupe(p(f'M{X+r*.2:.1f} {Y+r*.86:.1f}A{r*.88:.1f} {r*.88:.1f} 0 0 0 {X+r*.86:.1f} {Y-r*.2:.1f}Q{X+r*.6:.1f} {Y+r*.5:.1f} {X+r*.2:.1f} {Y+r*.86:.1f}Z', ROSEE)+el(X-r*.36, Y-r*.2, r*.15, r*.26, PA), 1-lum))
def descente(t):
    q = douce(83.72, 84.75, t); k = rampe(84.75, 87.6, t); f = zoom(1, 104/42, k); X, Y = GX+2, GY+50+42*.9; n = rampe(87.15, 87.7, t)
    m = lambda s: cam2(X, Y, f, s, ox=mix(X, 610, k), oy=mix(Y, 372, k)); s = ''
    if q < 1: s += dep(0, -1360*q, fond(NN)+cadre_mur(t)+citation(t))
    return s+dep(0, 1360*(1-q), clip('M-4 -4H1084V1420H-4Z', m(flacon_couche(t)))+noir(n)+m(goutte35(t, rampe(87.05, 87.65, t))))


def cadre_mur(t): d = vers_mur(t); return g(f'translate(540 640) scale({KS/d:.4f}) translate(-540 {-YC0})', cimetiere(t, 1))
def scene_fin(t):
    if t < 57.7: return plan24(t)
    if t < 58.3: return plan24(t)+grand_voile(t)
    if t < 66.72: return vue_haute(t)+grand_voile(t)+(noir(rampe(66.42, 66.7, t))+el(540, 560, 292, 292, teinte(SOLB, '#f7dfd0', rampe(66.42, 66.7, t)), op=rampe(66.4, 66.5, t))+groupe(p(CRETE, NN)+premier_plan(66.6), rampe(66.5, 66.7, t))+g(f'translate(540 {YP}) scale({ET})', groupe(silhouette_dos(c=teinte('#3a0c12', NN, rampe(66.42, 66.7, t))), .9+.1*rampe(66.42, 66.7, t))) if t > 66.4 else '')
    if t < 71.6: return scene_retour(t)
    if t < 83.72: return fond(NN)+cadre_mur(t)+(citation(t) if t > 80.1 else '')
    return descente(t)
