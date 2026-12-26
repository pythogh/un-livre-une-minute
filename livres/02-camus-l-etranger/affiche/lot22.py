"""Livre 2 · mêmes dessins, plus de détails : la mer (9), le cinéma (10), la plage (11 à 13), l'immeuble (14), la chambre de Raymond (15).
Proposition, images fixes ; en attente de validation : episode.py ne l'utilise pas encore. PYTHONPATH=outils python3 …/lot22.py [début fin | instants…]"""
from lot21 import *
import lot21 as L21, lot1 as L1, lot3 as L3, lot9 as L9, lot10 as L10
from affiche import _f
OUT = 'out/camus-lot22'


# ------------------------------------------------------------ 9 : la mer vue du ciel
def mouette(x, y, k, t, c=CR, o='#195da8'):
    a = 9*S(5*t+x); d = lambda c_: p(f'M0 -9Q-22 {-26+a:.1f} -66 {-6-a:.1f}Q-28 {-6+a*.3:.1f} -7 8L0 22L7 8Q28 {-6+a*.3:.1f} 66 {-6-a:.1f}Q22 {-26+a:.1f} 0 -9Z', c_)
    return (g(f'translate({x-40*k:.1f} {y+70*k:.1f}) scale({k})', d(o)) if o else '')+g(f'translate({x:.1f} {y:.1f}) scale({k})', d(c)+(p('M-66 -6L-46 -13L-44 -7ZM66 -6L46 -13L44 -7Z', INK) if o else ''))
@lru_cache(None)
def roche(x, y, k, seed):
    r = random.Random(seed); P = [(math.cos(2*math.pi*i/11)*r.uniform(70, 110), math.sin(2*math.pi*i/11)*r.uniform(52, 82)) for i in range(11)]; f = lambda s_: poly(lissage([(a*s_, b*s_) for a, b in P], 6))
    return g(f'translate({x} {y}) scale({k})', p(f(1.42), '#3f86d6')+p(f(1.24), CR)+p(f(1.10), BL)+p(f(1), INK)+g('translate(-8 -10)', p(f(.70), '#4a4448'))+g('translate(-20 -18)', p(f(.34), '#6a6268')))
def barque(x, y, k, a, t):
    c = 'M0 -120Q52 -50 46 40Q40 104 24 112H-24Q-40 104 -46 40Q-52 -50 0 -120Z'
    q = p(c, CR)+g('translate(0 4) scale(.80 .86)', p(c, JF))+''.join(p(f'M{-w} {y_}H{w}V{y_+17}H{-w}Z', SAB) for y_, w in ((-34, 33), (22, 36), (74, 32)))+tr('M-30 -8L-104 34M30 -8L104 34', INK, 5)+p('M-92 22L-122 38L-116 50L-86 34ZM92 22L122 38L116 50L86 34Z', CR)+tr('M0 -120V-150', CR, 4)
    return g(f'translate({x-26:.1f} {y+34:.1f}) rotate({a}) scale({k})', p(c, '#195da8'))+g(f'translate({x:.1f} {y+4*S(1.3*t):.1f}) rotate({a+2*S(1.1*t):.2f}) scale({k})', q)
def poissons(x, y, t):
    r = random.Random(7); return ''.join(g(f'translate({x+r.uniform(-90, 90)+18*t % 60:.1f} {y+r.uniform(-60, 60):.1f}) rotate({-18+8*S(3*t+i):.1f}) scale(.8)', p('M-20 0Q0 -12 20 0Q0 12 -20 0ZM-17 0L-32 -9V9Z', '#195da8')) for i in range(13))
_mer = L1.mer
def mer(t):
    r = random.Random(31); s = _mer(t)
    for i in range(34): x, y, l = r.uniform(-60, 1120), r.uniform(-20, 1380), r.uniform(22, 48); d = 9*S(1.3*t+2*i); s += tr(f'M{x+d:.0f} {y:.0f}q{l/4:.0f} -8 {l/2:.0f} 0t{l/2:.0f} 0', '#195da8' if i % 3 else '#4a8ad6', 4)
    return s+poissons(860, 800, t)+roche(1010, 1235, 1.0, 3)+roche(886, 1322, .55, 5)+roche(40, 1330, .9, 8)+barque(178, 610, 1.0, 24, t)+el(934, 566, 17, 17, '#195da8')+el(944, 552, 17, 17, JA)+el(944, 552, 8, 8, CR)+mouette(232, 250, .9, t)+mouette(120, 356, .62, t+1)
L1.mer = mer


# ------------------------------------------------------------ 10 : le cinéma
_film = L1.film
def film(t, w, h):
    """La rue du film : des boutiques, un réverbère, et un chien qui court après le chapeau lui aussi."""
    s = p(f'M0 0H{w}V{h}H0Z', CR); d = (t-19.4)*250; T2 = '#d3bd88'
    for i in range(6): x = (i*240-d*.35) % 1440-260; H = 250+50*(i % 3); s += p(f'M{x:.0f} {h-70}V{h-H}h150V{h-70}Z', '#f1e4c6')+''.join(p(f'M{x+22+44*a:.0f} {h-H+26+52*b}h22v30h-22Z', SAB) for a in range(3) for b in range((H-150)//52))
    for i in range(5):
        x = (i*290-d*.8) % 1450-300; s += p(f'M{x:.0f} {h-70}V{h-206}H{x+176:.0f}V{h-70}Z', SAB)+p(f'M{x+14:.0f} {h-76}V{h-140}h84v64Z', CR)+p(f'M{x+112:.0f} {h-70}V{h-146}h44v76Z', T2)+''.join(p(f'M{x-8+32*j:.0f} {h-178}h32v20q-16 12 -32 0Z', T2 if j % 2 else PAP) for j in range(6))+p(f'M{x+10:.0f} {h-200}h156v14h-156Z', T2)
    x = (560-d*.8) % 1700-200; s += tr(f'M{x:.0f} {h-70}V{h-270}', INK, 7)+p(f'M{x-16:.0f} {h-270}h32l-7 -40h-18Z', INK)+p(f'M{x-9:.0f} {h-276}h18l-4 -26h-10Z', PAP)
    s += p(f'M0 {h-72}H{w}V{h}H0Z', T2)+tr(f'M0 {h-72}H{w}', INK, 6)+''.join(tr(f'M{(j*110-d) % 990-100:.0f} {h-30}h46', SAB, 5) for j in range(9)); x = 210+26*S(3*t)
    s += g(f'translate({x:.1f} {h-52}) scale(-.40 .40)', homme(t=t, allure=L1.FILM.corps(t), vide=INK)); u = (t*2.1) % 1
    b = S(13*t); dog = p(poly(lissage([(-50, -44), (20, -46), (34, -66), (44, -84, 1), (50, -70), (74, -62), (76, -52), (52, -46), (44, -30), (20, -24), (-34, -24), (-52, -30)], 6)), INK)+''.join(tr(f'M{a} -30L{a+e*b*20:.0f} 0', INK, 9) for a, e in ((-42, 1), (-30, -1), (24, -1), (36, 1)))+tr(f'M-50 -40Q-74 {-56+8*b:.0f} -78 {-78+8*b:.0f}', INK, 7)
    s += g(f'translate({x-118+14*S(4*t+1):.1f} {h-50-9*abs(b):.1f}) scale(.92)', dog)
    s += g(f'translate({x+215+22*S(4*t):.1f} {h-66-190*u*(1-u)*2:.1f}) rotate({360*u*.5+20*S(5*t):.0f}) scale(.62)', L1.chapeau())
    return s+''.join(el(a, b_, 3, 3, SAB) for a, b_ in [(random.Random(int(t*15)*7+j).uniform(0, w), random.Random(int(t*15)*5+j).uniform(0, h)) for j in range(7)])      # poussières de la pellicule
L1.film = film
@lru_cache(None)
def salle10():
    """Le rideau ouvert de chaque côté, le fronton, les appliques."""
    A, B_, D = '#15396d', '#0f2c57', '#1d4a8a'; s = carre(-60, -60, 1200, 730, '#0a1a33')
    for sg in (-1, 1):
        X = lambda v: 540+sg*v
        for i in range(6): a, b = 408+30*i, 440+30*i; s += p(f'M{X(a)} 60C{X(a+4)} 260 {X(a+3)} 430 {X(a)} 640H{X(b)}V60Z', (A, B_, D)[i % 3])
        s += p(f'M{X(404)} 430Q{X(470)} 446 {X(600)} 420V450Q{X(470)} 474 {X(404)} 456Z', JF)+p(f'M{X(412)} 452l{sg*-10} 60h{sg*26}l{sg*-4} -60Z', JF)
    s += ''.join(p(f'M{x} 0H{x+136}V52Q{x+68} 108 {x} 52Z', (A, D)[i % 2])+tr(f'M{x} 52Q{x+68} 108 {x+136} 52', JF, 6) for i, x in enumerate(range(-4, 1080, 136)))+carre(-60, -60, 1200, 74, B_)+carre(-60, 12, 1200, 6, JF)
    return s+carre(120, 80, 840, 550, JF)+carre(127, 87, 826, 536, '#7d4a12')
_p1011 = L10.plan1011
def plan1011(t): a = carre(136, 96, 808, 518, INK); return _p1011(t).replace(a, (salle10() if t < 21.4 else '')+a, 1)
L10.plan1011 = plan1011


# ------------------------------------------------------------ 11 à 13 : la plage
def voile(x, k, t, c, d): return g(f'translate({x:.1f} {L9.HZ+6+1.5*S(1.5*t+x):.1f}) rotate({1.5*S(1.2*t+x):.2f}) scale({k})', p('M-34 -8H36L22 6H-22Z', d)+p('M2 -12V-96L40 -14Z', c)+p('M-3 -14V-84L-30 -14Z', c))
@lru_cache(None)
def cote():
    """La ville au loin, au bout de la baie : celle des plans 1 et 2."""
    H = L9.HZ-2; s = p(poly(lissage([(-80, H, 1), (-80, H-96), (10, H-104), (90, H-70), (170, H-58), (250, H-26), (318, H, 1)], 8)), JO); r = random.Random(9)
    for i in range(24): x = r.uniform(-30, 220); y = H-6-r.uniform(0, 1)*max(4, (262-x)*.30); w, h = r.uniform(12, 22), r.uniform(10, 18); s += p(f'M{x:.0f} {y:.0f}h{w:.0f}v{-h:.0f}h{-w:.0f}Z', CR if i % 3 else PAP)+p(f'M{x+w-4:.0f} {y:.0f}h4v{-h:.0f}h-4Z', OMB_)+p(f'M{x+4:.0f} {y-4:.0f}h3v-5h-3Z', BF)
    return s+carre(92, H-112, 7, 44, CR)+p(f'M90 {H-112}h11l-5.500 -12Z', BL)+carre(306, H-34, 9, 34, CR)+carre(303, H-38, 15, 5, INK)+carre(250, H-6, 70, 8, OMB_)
@lru_cache(None)
def affaires():
    """Leurs affaires, sur le sable : deux serviettes, un panier, ses espadrilles."""
    s = p('M838 1322L1010 1262L1090 1330L906 1400Z', JF)+p('M830 1316L1000 1256L1080 1322L898 1392Z', CR)+''.join(p(f'M{830+a*170:.0f} {1316-a*60:.0f}l68 76l{170*.07:.0f} {-60*.07:.0f}l-68 -76Z', BL) for a in (.12, .30, .48, .66, .84))
    s += p('M960 1262Q962 1206 1010 1200Q1056 1206 1058 1262Q1010 1282 960 1262Z', JO)+tr('M970 1232Q1010 1246 1050 1232M968 1250Q1010 1264 1054 1250', JF, 4)+tr('M978 1210Q1008 1150 1042 1210', JF, 7)
    s += ''.join(g(f'translate({x} {y}) rotate({a})', p('M-26 0Q-24 -12 0 -11Q26 -12 28 2Q20 12 -2 9Q-24 10 -26 0Z', BF)+p('M-20 -1Q-16 -7 -4 -6Q-2 4 -8 5Q-18 6 -20 -1Z', INK)) for x, y, a in ((806, 1290, -24), (800, 1322, -14)))
    et = lambda x, y, k, a: g(f'translate({x} {y}) rotate({a}) scale({k})', p(poly([(30*(1 if i % 2 == 0 else .42)*S(math.pi*i/5), -30*(1 if i % 2 == 0 else .42)*C(math.pi*i/5)) for i in range(10)]), JF))
    return s+et(92, 1246, 1, 14)+et(150, 1300, .6, 50)+''.join(p(f'M{x} {y}q12 -18 24 0q-12 9 -24 0Z', CR)+tr(f'M{x+12} {y-8}v9M{x+7} {y-6}v6M{x+17} {y-6}v6', SAB, 2) for x, y in ((60, 1340), (250, 1366), (700, 1372)))
_decor9 = L9.decor9
def decor9(t, nuit):
    v = rampe(24.55, 25.30, t)-rampe(25.42, 26.25, t); Y = mix(888, 1430, v); f = lambda q: nuit_(q, nuit)
    s = _decor9(t, nuit)+f(cote())+voile(690+3*(t-21), .62, t, teinte(CR, '#5b87bf', nuit), teinte(BF, '#0a1a33', nuit))+voile(806+2*(t-21), .42, t+1, teinte(CR, '#5b87bf', nuit), teinte(INK, '#0a1a33', nuit))
    return s+clip(L9.onde9(Y, t)+'V1700H-60Z', f(affaires()))+(''.join(mouette(x+16*(t-22), y, k, t+x, teinte(CR, '#2c568a', nuit), '') for x, y, k in ((180, 300, .5), (262, 246, .36), (880, 350, .42))) if nuit < .5 else '')
NUIT9_ = [(JA, '#16376a'), (JO, '#10294e'), (JF, '#0e2549'), (CR, '#4a72a8'), (PAP, '#3d6296'), (OMB_, '#24487c'), (SAB, '#24487c'), (BL, '#123a70'), (BF, '#0a1f3f'), (INK, '#0a1a33')]
def nuit_(s, k): return nuit(s, k, NUIT9_)
L9.decor9 = decor9


# ------------------------------------------------------------ 14 : l'immeuble, la nuit
_facade = L1.facade
@lru_cache(None)
def details14():
    r = random.Random(12); M, L_1, V, N_1 = '#1b3d6b', '#2a5592', '#143258', '#081528'; s = ''
    for y in (310, 830, 1350): s += carre(-600, y-8, 2300, 5, L_1)+''.join(carre(x, y+17, 12, 12, M) for x in range(-600, 1700, 26))      # la moulure sous chaque étage
    for y0 in (-190, 330, 850):
        for x in (404, 884, -76):                              # chaînage de pierre entre les fenêtres
            for j in range(9): s += carre(x+(0 if j % 2 else 14), y0+14+50*j, 128-(0 if j % 2 else 28), 42, '#11294b')
    for x, y in ((80, 330), (560, 850), (560, -190)):          # garde-corps en fer et pots
        s += carre(x-24, y+430, 348, 12, L_1)+tr(f'M{x-18} {y+318}H{x+318}', L_1, 8)+''.join(tr(f'M{a} {y+320}V{y+430}', M, 5) for a in range(x-14, x+320, 24))+''.join(el(a, y+374, 9, 9, 'none', L_1, 4) for a in range(x-2, x+310, 48))
    P_ = lambda x, y, k: g(f'translate({x} {y}) scale({k})', ''.join(p(f'M-3 -26Q{a*.4:.0f} -60 {a} {-b}Q{a*.4+8:.0f} -46 4 -26Z', c) for a, b, c in ((-34, 60, V), (30, 66, V), (-14, 86, L_1), (15, 90, V), (0, 98, L_1)))+p('M-20 -30H20L14 0H-14Z', L_1)+carre(-23, -34, 46, 7, '#3b6cad'))
    s += P_(120, 758, .9)+P_(196, 758, .72)+P_(812, 1278, .9)+P_(620, 1278, .7)
    s += carre(474, -400, 13, 2300, M)+''.join(carre(468, y, 25, 12, L_1) for y in (120, 430, 640, 960, 1210))      # la gouttière
    s += tr('M392 196Q470 224 548 200', L_1, 3)+''.join(p(f'M{x} {y}h{w}l{-2} {h}h{-w+3}Z', c) for x, y, w, h, c in ((398, 199, 30, 62, '#3b6cad'), (436, 208, 24, 44, L_1), (506, 210, 32, 70, '#5279ad')))
    s += g('translate(948 824) scale(.72)', chat(0, 0, .6)).replace(BF, N_1)+el(944.5, 779, 2.6, 2.6, JA)+el(952, 779, 2.6, 2.6, JA)
    return s
def facade(t): return _facade(t)+details14()
L1.facade = facade


# ------------------------------------------------------------ 15 : la chambre de Raymond
@lru_cache(None)
def chambre():
    """Papier peint, plinthe, parquet ; des photos de champions au mur, du vin et du boudin sur la table, comme dans le roman."""
    s = ''.join(carre(x, -2900, 10, 3790, '#f0e2c0') for x in range(-880, 2000, 78))+carre(-900, 884, 3000, 96, SAB)+carre(-900, 878, 3000, 10, OMB_)+''.join(carre(x, 902, 118, 58, '#dcc895')+carre(x+7, 909, 104, 44, SAB) for x in range(-880, 2000, 150))+carre(-900, 980, 3000, 18, INK)
    s += ''.join(tr(f'M-900 {y}H2100', '#a86a00', 4) for y in (1040, 1104, 1186, 1290, 1420))+''.join(tr(f'M{540+(x-540)*a:.0f} {y0}L{540+(x-540)*b:.0f} {y1}', '#a86a00', 4) for j, (y0, y1, a, b) in enumerate(((998, 1040, 1, 1.06), (1040, 1104, 1.06, 1.16), (1104, 1186, 1.16, 1.30), (1186, 1290, 1.30, 1.48), (1290, 1420, 1.48, 1.7))) for x in range(-300+90*(j % 2), 1500, 180))
    def cadre_(x, y, w, h, a): return g(f'translate({x} {y}) rotate({a})', carre(-w/2-9, -h/2-3, w+22, h+22, OMB_)+carre(-w/2-10, -h/2-10, w+20, h+20, INK)+carre(-w/2, -h/2, w, h, CR)+clip(f'M{-w/2} {-h/2}h{w}v{h}h{-w}Z', carre(-w/2, h/2-24, w, 30, SAB)+g(f'translate(0 {h/2-6}) scale({h/900:.3f})', homme(t=0, vide='#6b6266', mav=(-120, -560), mar=(-70, -520))+el(-128, -566, 40, 40, JF)+el(-78, -526, 40, 40, JF))))
    s += cadre_(92, 420, 104, 142, -2)+cadre_(66, 610, 84, 110, 2.5)+cadre_(1010, 360, 100, 134, 2)
    s += p('M856 1156L1120 1156L1080 1180H820Z', '#a86a00')+tr('M880 1006V1150M1064 1006V1150', INK, 13)+carre(850, 986, 260, 20, INK)+p('M842 976H1120V992H842Z', '#4a4448')      # la table
    s += p('M906 976V900Q906 884 914 876V846H930V876Q938 884 938 900V976Z', BF)+carre(908, 916, 28, 34, CR)+carre(912, 838, 20, 12, JO)
    for x in (966, 1006): s += p(f'M{x-13} 934H{x+13}L{x+9} 976H{x-9}Z', PAP)+p(f'M{x-11.5} 948H{x+11.5}L{x+9} 976H{x-9}Z', BL)
    return s+el(1066, 974, 34, 7, CR)+p('M1042 970Q1054 950 1080 956Q1092 962 1084 970Q1066 962 1056 972Z', INK)
_p15 = L3.plan15
def plan15(t, *a, **k):
    s, sol = _p15(t, *a, **k); c = carre(-900, 980, 3000, 18, INK); return s.replace(c, chambre(), 1), sol
L3.plan15 = plan15


episode = L21.episode
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, *A) if len(A) == 2 else rendre(episode, OUT, 0, 0, instants=A)
