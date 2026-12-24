"""Livre 1 · plans 23 à 26 en affiche, raccords compris, et une variante du plan 9 (9b : le chef traverse le salon en courant).
PYTHONPATH=outils python3 livres/01-kafka-la-metamorphose/affiche/lot3.py [instants…]"""
from lot2 import *
import lot1 as L1, lot2 as L2, pilotes as P
from affiche import _f
from corps import pli
from marche import en_marche
from shapely.geometry import Polygon
from shapely.ops import unary_union
OUT = 'out/kafka-lot3'
CIEL = '#fdf0d8'


# ------------------------------------------------------------ 23 : la bonne
def bonne(t, b, pas=0):
    """La bonne, de profil vers la gauche, 700 de haut. b : position du balai (x) ; pas : elle marche."""
    h = 7*abs(S(9*t))*pas; q = ''
    for x, ph in ((-26, 0), (34, 1.6)): d = 46*S(9*t+ph)*pas; q += membre([(x, -150), (x+d, -28)], (24, 19))+g(f'translate({x+d+6:.1f} {-max(0, 18*C(9*t+ph))*pas:.1f}) scale(.72)', soulier(0, 0, -1))
    tx, ty = -44+.18*(b+200), -560; hd = lambda f: (mix(tx, b, f), mix(ty, -46, f)); a = math.degrees(math.atan2(-46-ty, b-tx))
    balai = tr(f'M{tx:.1f} {ty}L{b:.1f} -46', INK, 19)+tr(f'M{tx:.1f} {ty}L{b:.1f} -46', '#c98a4b', 10)
    balai += g(f'translate({b:.1f} -52) rotate({(a-90)*.8:.1f})', p('M-46 -26H46L52 6H-52Z', INK)+p('M-40 -20H40L45 0H-45Z', ORF)+p('M-50 4H50L78 62Q0 76 -78 62Z', INK)+p('M-44 8H44L68 58Q0 68 -68 58Z', OR)+''.join(tr(f'M{x} 12L{x*1.5:.0f} 60', ORF, 5) for x in (-32, -16, 0, 16, 32)))
    c = L_([(-60, -390, 1), (-96, -270), (-132, -92, 1), (0, -78), (138, -92, 1), (104, -280), (62, -390, 1), (76, -470), (62, -548), (20, -578, 1), (-20, -578, 1), (-70, -530), (-84, -456)], INK)
    c += L_([(-62, -392, 1), (-94, -290), (-122, -128, 1), (-40, -112, 1), (-18, -250), (-24, -392, 1)], '#fdf5e2')+tr('M-62 -392Q0 -376 62 -392', '#fdf5e2', 13)+L_([(62, -396, 1), (118, -420), (106, -378), (124, -340), (62, -384, 1)], '#fdf5e2')
    c += membre([(0, -566), (-6, -616)], (22, 22))+L_([(-8, -684), (-44, -668), (-54, -640), (-72, -618, 1), (-54, -608), (-54, -590), (-34, -574), (0, -576), (40, -600), (50, -650), (28, -682)], INK)
    c += L_([(-46, -664, 1), (-8, -700), (40, -688), (62, -640), (40, -596), (6, -590, 1), (-6, -640)], OR)+L_([(40, -606, 1), (84, -596), (98, -560), (62, -578), (52, -546), (34, -588, 1)], OR)+tr('M-6 -640Q22 -660 46 -652', ORF, 5)
    q += g(f'translate(0 {-h:.1f}) rotate({-3+.02*(b+200):.2f} 0 -80)', c)
    for f, ep, co_ in ((.60, (14, -520), -1), (.22, (-10, -528), -1)):
        m = hd(f); k = pli(ep, m, 128, 128, co_); q += (balai if f == .60 else '')+membre([ep, k, m], (30, 24, 16))+membre([((k[0]+m[0])/2, (k[1]+m[1])/2), m], (17, 14), PAP)+el(*m, 17, 17, PAP)
    return q


def pattes_mortes(n):
    """Au jour, on voit ce que les manches cachaient."""
    q = ''
    for i, (x, a) in enumerate(((P.HX-150, (-112, -58, -10)), (P.HX+70, (-80, -128, -176)), (P.HX+190, (-60, -112, -165)), (P.HX-40, (-100, -50, 0)))):                            # elles se déplient hors du tas, l'une après l'autre
        k = rampe(.12*i, .64+.12*i, n)
        if k > 0: q += g(f'translate({x} {1690+40*(1-k):.1f}) scale({k:.3f}) translate({-x} -1690)', patte(x, 1690, tuple(v+(55 if j else 0)*(1-k)*(1 if a[0] < a[2] else -1) for j, v in enumerate(a)), .92, INK))
    return q


EC = 2.12; EX0 = 1420                                       # la rue, posée à droite de la chambre ; son échelle dans la chambre
PASS = 58.40                                                 # à partir de là, la caméra marche avec eux
ZR, CX0, CY0 = .5, 1066, 390                                 # le plan large sur la rue : échelle, et point de la rue au centre du cadre
GM = 1.65                                                    # les maisons, à l'échelle des promeneurs ; le tramway doit les cacher entièrement
X0 = 820                                                     # la rue, vue du tramway : décalage de leurs repères
def tas_seul(chapeau=True):
    return pattes_mortes(1)+P.costume(P.chute(55.88))


def poubelle(devant):
    if not devant: return el(0, -262, 122, 26, INK)+el(0, -262, 108, 18, '#081d16')
    q = p('M-116 -262Q0 -222 116 -262L98 -4Q0 18 -98 -4Z', INK)+p('M-104 -248Q0 -212 104 -248L88 -12Q0 6 -88 -12Z', '#0b6b46')
    for x in (-66, -34, 0, 34, 66): q += tr(f'M{x} {-226+abs(x)*.12:.0f}L{x*.84:.0f} -14', VF, 7)
    return q+tr('M-108 -196Q0 -160 108 -196', INK, 8)+tr('M-116 -262Q0 -222 116 -262', INK, 11)+tr('M-86 -232L-76 -40', '#6fcf9b', 6)


def jete(t):
    """Le tas vole jusqu'à la poubelle ; le chapeau retombe dessus, comme un couvercle. Coordonnées de la rue."""
    f = _f(57.60, 58.04, t); X = mix((770-EX0)/EC, 176, f); Y = mix(1150, 958, f)-300*S(math.pi*f)+amorti(t-58.04, 16, 9, 30); k = mix(1, .60, f)/EC*1.0
    a = g(f'translate({X:.1f} {Y:.1f}) rotate({mix(0, 372, f):.1f}) scale({k:.4f}) translate(-430 -1665)', tas_seul())
    h = _f(57.62, 58.22, t); Xh, Yh = mix((960-EX0)/EC, 184, h), mix(1150, 922, h)-520*S(math.pi*h**.9)+amorti(t-58.22, 14, 8, 28)
    return a, g(f'translate({Xh:.1f} {Yh:.1f}) rotate({mix(20, 728, h):.1f}) scale({mix(.47, .62, h):.3f})', P.melon(0, 0))


def plan23(t):
    """La bonne balaie le tas dehors ; la caméra le suit jusqu'à la poubelle, et la famille passe devant."""
    j = douce(55.90, 56.70, t); arr = sort(56.24, 56.92, t); mx = mix(-1250, -250, arr)+190*rampe(57.34, 57.52, t); pas = (1-arr)*(t > 56.2)+S(math.pi*_f(57.34, 57.52, t))
    b = -110
    for u, d in ((57.18, .20), (57.56, .18)): b = b+66*rampe(u-.16, u-.02, t)*(1-rampe(u, u+.05, t))-250*sort(u, u+d, t)*(1-rampe(u+d+.02, u+d+.16, t)*(u < 57.5))
    po = 330*sort(57.20, 57.42, t) if t < 57.60 else 9000; r = random.Random(3); d_ = ''
    for u0, x0 in ((57.22, 260), (57.60, 620)):
        for i in range(16):
            v = t-u0-.012*i; A = [r.uniform(0, 1) for _ in range(5)]
            if 0 < v < .7: d_ += el(x0+A[0]*150-60+(300+800*A[1])*v, P.SOL-10-(60+360*A[2])*v+620*v*v, (9+17*A[3])*(1-v/.7), (8+12*A[4])*(1-v/.7), SAB)
    dessus = el(mx, P.SOL+44, 330, 26, '#241410', op=.6)+g(f'translate({mx:.1f} {P.SOL+40}) scale(-2.16 2.16)', bonne(t, b, pas))+d_
    k = douce(57.62, 58.36, t); z0 = mix(.665, .70, _f(52.24, 58.6, t)*1.7); z = zoom(z0, ZR/EC, k); gx, gy = mix(454, EX0+CX0*EC, k**.9), mix(975, P.SOL-(1190-CY0)*EC, k)
    dehors = ''
    if t > 57.55:
        dehors = g(f'translate({EX0} {P.SOL}) scale({EC}) translate(0 -1190)', rue(0, t)+p('M-90 -2500H-14V700H-90Z', INK)+p('M-90 700H10V728H-90Z', INK)+contenu(t))
    return P.plan22(t, j, po, po*.05 if po < 5000 else 0, dessus if t > 56.2 else '', pattes_mortes(j) if j > 0 else '', dehors, f'translate(540 640) scale({z:.4f}) translate({-gx:.1f} {-gy:.1f})')


# ------------------------------------------------------------ 24 : la famille, de l'autre côté du mur
def canotier(k=1):
    return g(f'scale({k})', p('M-104 0Q0 26 104 0L100 -12Q0 10 -100 -12Z', INK)+p('M-96 -6Q0 14 96 -6Q0 -22 -96 -6Z', '#fdf5e2')+p('M-58 -12L-54 -66Q0 -78 54 -66L58 -12Q0 2 -58 -12Z', '#fdf5e2')+p('M-58 -12L-56 -36Q0 -24 56 -36L58 -12Q0 2 -58 -12Z', OR)+tr('M-58 -12L-54 -66Q0 -78 54 -66L58 -12', INK, 5))


def pere_ville(t, hop=0, bal=0):
    """Le père en promenade : canotier, main sur la canne. bal : balancement du bras, donné par la marche. Sans jambes : elles viennent de marche.py."""
    w = 26*bal; can = lambda m: canne(m[0]-8, m[1]-10, m[0]-26-2.6*w, -6-max(0, 1.1*w), .9)
    return pere_pose(0, .3*S(2.2*t), can, -262, avec_jambes=False)+g(f'rotate(-9 0 -400) translate(-12 {-880-hop:.1f}) rotate({-6-.22*hop:.1f})', canotier(1.02))


def mere_ville(t, bal=0, traine=0, genou=0):
    """La mère, chapeau à large bord et petit sac. Même taille que dans le salon. Vers la gauche. traine : l'ourlet, en retard sur le pas ; genou : jusqu'où le genou pousse la robe."""
    w = 14*bal; o = 5*traine; f = max(0, genou+42-100)
    q = L_([(-40, -372, 1), (-78-.55*f, -230), (-100-f, -142), (-118+o-.5*f, -34, 1), (124+o, -34, 1), (84, -230), (42, -372, 1), (58, -440), (52, -520), (20, -556, 1), (-20, -556, 1), (-54, -512), (-60, -440)], INK)+''.join(tr(f'M{x*.3:.0f} -350L{x+o:.0f} -46', CAR, 6) for x in (-70, 0, 74))
    q += membre([(0, -548), (-4, -590)], (18, 18))+p('M-24 -566H24L18 -546H-22Z', '#fdf5e2')+g('translate(-4 -626)', el(0, 0, 50, 54, INK)+L_([(-40, -20), (-66, 8, 1), (-52, 14), (-52, 30), (-34, 48), (0, 54), (20, 0)], INK)+el(46, 10, 27, 26, INK))
    q += g('translate(-4 -668) rotate(-7)', L_([(-126, 6), (-60, -8), (0, -12), (70, -8), (128, 8), (60, 24), (-60, 24)], INK)+L_([(-56, -4, 1), (-46, -52), (0, -68), (50, -52), (58, -4, 1)], INK)+p('M-55 -8Q0 6 57 -8L54 -26Q0 -12 -53 -26Z', VT)+el(48, -34, 21, 21, OR)+el(48, -34, 9, 9, PAP))
    ep = (-4, -510); m = (-92+1.6*w, -330+3*S(3*t)); q += membre([ep, pli(ep, m, 118, 108, -1), m], (27, 22, 14))+el(*m, 16, 16, PAP)+tr(f'M{m[0]} {m[1]}V{m[1]+34}', INK, 6)+p(f'M{m[0]-40} {m[1]+34}H{m[0]+40}L{m[0]+48} {m[1]+100}H{m[0]-48}Z', OR)+tr(f'M{m[0]-42} {m[1]+56}H{m[0]+42}', ORF, 5)
    return q


def grete_ville(t, bal=0):
    a = .10+.34*bal; return grete([(-2-212*S(a), -530+212*C(a), -1)], t=t, bat=1.8, avec_jambes=False)


F24 = ((770, 1190, .84*1.02), (508, 1190, 1.02), (276, 1190, 1.02))      # père, mère, Grete, une fois dans le tramway (repère du tramway) ; ils regardent à droite
MARCHE = (57.10, 59.62); CHEMIN = 620                        # une promenade : la marche de la série, un peu plus d'un pas par seconde
MONTE = (59.16, 59.66)                                       # la marche du tramway, derrière la carrosserie
def famille(t, hop=0, ombres=False):
    """Repère du tramway. Ils se promènent sur le trottoir, s'arrêtent pieds joints quand le tramway est là, puis se laissent bercer."""
    s = ''; m = 136*rampe(*MONTE, t); calme = rampe(59.60, 60.2, t)
    bal = lambda q: (math.degrees(q['bras'][1]['angles'][0])-8*(1-q['face']))/21
    for i, ((x, _, k), h, art) in enumerate(zip(F24, (890, 680, 690), (lambda q: pere_ville(t, hop, bal(q)), lambda q: mere_ville(t, bal(q), q['pan'][0], max(j['genou'][0] for j in q['jambes'])*680/138), lambda q: grete_ville(t, bal(q))))):
        loc = (890, 680, 690)[i]/138; costume = lambda q, a=art, l=loc: g(f'scale({-1/l:.5f} {1/l:.5f})', a(q))
        X, svg = en_marche(t, x-CHEMIN, x, *MARCHE, 0, h*k, elan=0, frein=.8, costume=costume, c=INK)
        ber = (2.6*S(3.1*t+i*1.3)+1.3*S(7.3*t+i*2))*calme
        if ombres: s += el(X, 1312, (150, 140, 100)[i], 14, '#a98d5c')
        s += g(f'translate(0 {1300-m-5*abs(S(5.2*t+i))*calme:.1f}) rotate({ber:.2f} {X:.1f} 0)', svg)
    return s


MAISONS = [(300, 520, '#f3dfb4', 0), (240, 400, '#cfe9cf', 1), (330, 600, '#ffd3ae', 0), (260, 460, '#f3dfb4', 1), (290, 350, '#cfe9cf', 0), (230, 560, '#ffd3ae', 1), (320, 430, '#f7e9c8', 0)]
def rue(d, t, cx=CX0):
    """La rue au matin ; d : le chemin parcouru ; cx : le point de la rue au centre du cadre. Le soleil et les oiseaux sont loin : ils restent à leur place à l'écran, la même qu'à la campagne."""
    s = p('M-60 -3500H6000V2500H-60Z', CIEL)+el(cx+(800-540)/ZR, CY0+(236-640)/ZR, 172/ZR, 172/ZR, OR)+clip('M-14 -3500H6000V2500H-14Z', g(f'translate({cx-540/ZR:.1f} {CY0-640/ZR:.1f}) scale({1/ZR})', oiseaux(t, [(130, 230, .95), (250, 170, .7), (330, 262, .6), (60, 330, .55)], t0=60, vitesse=62)))
    x = -d/GM-73
    for n in range(14):
        w, h, c, toit = MAISONS[n % 7]; y = 1118-h; m = ''
        if x*GM < 3400 and (x+w)*GM > -200:
            m += p(f'M{x:.0f} 1120V{y}H{x+w:.0f}V1120Z', c)+(p(f'M{x-14:.0f} {y}L{x+w/2:.0f} {y-110}L{x+w+14:.0f} {y}Z', ORF) if toit else p(f'M{x-12:.0f} {y-26}H{x+w+12:.0f}V{y}H{x-12:.0f}Z', VF))
            for a in range(3):
                for b in range(int(h//150)): m += p(f'M{x+w*(.16+.29*a):.0f} {y+44+b*146}h{w*.13:.0f}v74h{-w*.13:.0f}Z', '#0b6b46' if (a+b+n) % 4 else OR)
            s += g(f'translate(0 1120) scale({GM}) translate(0 -1120)', m)
        x += w
    s += p('M-60 1120H6000V1196H-60Z', '#e6d0a4')+p('M-60 1190H6000V2500H-60Z', '#c9ae7c')+tr('M-56 1190H6000', INK, 7)
    for i in range(24): X = i*170-(d % 170); s += tr(f'M{X:.0f} 1196L{X-70:.0f} 1262', '#a98d5c', 6)
    s += p('M-60 1262H6000V2500H-60Z', '#3b3134')+tr('M-14 1262H6000', INK, 8)+tr('M-14 1348H6000M-14 1384H6000', '#c9ae7c', 9)
    for i in range(5):                                       # les réverbères
        X = 384+i*1560-d
        if -80 < X < 3400: s += g(f'translate({X:.0f} 1190) scale(1.3) translate({-X:.0f} -1190)', p(f'M{X-8:.0f} 1190V470H{X+8:.0f}V1190Z', INK)+p(f'M{X-34:.0f} 470L{X-24:.0f} 396H{X+24:.0f}L{X+34:.0f} 470Z', INK)+p(f'M{X-20:.0f} 460L{X-14:.0f} 408H{X+14:.0f}L{X+20:.0f} 460Z', PAP)+p(f'M{X-22:.0f} 1190H{X+22:.0f}L{X+14:.0f} 1130H{X-14:.0f}Z', INK))
    return s


def contenu(t):
    """La poubelle au bord du trottoir ; la famille s'en éloigne sans un regard."""
    a, h = jete(t); bac = el(176, 1192, 130, 12, '#a98d5c')+g('translate(176 1190)', poubelle(False))+(a if t > 58.0 else '')+g(f'translate(176 1190) rotate({amorti(t-58.04, 5, 8, 30):.2f})', poubelle(True))+(a if t <= 58.0 else '')+h
    return clip('M-14 -400H6000V1700H-14Z', g(f'translate({X0} -110)', famille(t, ombres=True)))+bac


# le tramway : orange, trois grandes baies ; la famille est dans celle du milieu
TW, TH = 960, 0
BAIE = (66, 262, 948, 668)                                   # x, y, largeur, hauteur
@lru_cache(None)
def tram(devant=True):
    x0, x1 = 540-1560, 540+1560; s = ''
    s += p(f'M{x0+40} 80Q{x0+60} 20 {x0+160} 14H{x1-160}Q{x1-60} 20 {x1-40} 80Z', INK)+p(f'M{x0} 86H{x1}V130H{x0}Z', INK)
    s += tr('M430 14L300 -190L620 -330M650 14L300 -190M480 -330H770', INK, 24)
    trous = ''.join(f'M{BAIE[0]+k*1010} {BAIE[1]}h{BAIE[2]}v{BAIE[3]}h{-BAIE[2]}Z' for k in (-1, 0, 1))
    s += f'<path d="M{x0} 120H{x1}V1200Q{x1-20} 1300 {x1-120} 1300H{x0+120}Q{x0+20} 1300 {x0} 1200Z{trous}" fill="{OR}" fill-rule="evenodd" stroke="{INK}" stroke-width="16"/>'
    for k in (-1, 0, 1):
        a = BAIE[0]+k*1010; s += tr(f'M{a} {BAIE[1]}h{BAIE[2]}v{BAIE[3]}h{-BAIE[2]}Z', INK, 26)+tr(f'M{a+18} {BAIE[1]+18}h{BAIE[2]-36}v{BAIE[3]-36}h{36-BAIE[2]}Z', '#fdf5e2', 12)
        s += tr(f'M{a+20} {BAIE[1]+BAIE[3]+100}H{a+BAIE[2]-20}V{BAIE[1]+BAIE[3]+270}H{a+20}Z', ORF, 10)
    s += p(f'M{x0+10} {BAIE[1]+BAIE[3]+44}H{x1-10}V{BAIE[1]+BAIE[3]+70}H{x0+10}Z', '#fdf5e2')+p(f'M{x0-30} 1290H{x1+30}V1336H{x0-30}Z', INK)
    return s+el(x1-40, 1130, 46, 46, INK)+el(x1-40, 1130, 32, 32, PAP)


def interieur_tram(gens=True, t=0):
    q = ''
    for k in (-1, 0, 1):
        a = BAIE[0]+k*1010; c = f'M{a} {BAIE[1]}h{BAIE[2]}v{BAIE[3]}h{-BAIE[2]}Z'; q += p(c, PAP)+clip(c, p(f'M{a} {BAIE[1]}h{BAIE[2]}v110L{a} {BAIE[1]+360}Z', SAB, op=.8))
        if k and gens: q += clip(c, g(f'translate({a+300} {886+7*S(4.3*t+k):.1f}) rotate({3*S(3.1*t+k):.1f}) scale(1.25)', P.passager(1 if k < 0 else 3))+g(f'translate({a+660} {886+7*S(4.9*t+2*k):.1f}) rotate({3*S(2.7*t+k+1):.1f}) scale(1.2)', P.passager(0 if k < 0 else 1)))
    return q


def roues(t, v):
    q = ''
    for x in (-700, -330, 1410, 1780):
        q += el(x, 1370, 122, 122, INK)+el(x, 1370, 84, 84, ORF)+g(f'translate({x} 1370) rotate({v:.1f})', tr('M-78 0H78M0 -78V78', INK, 16))+el(x, 1370, 24, 24, INK)
    return q


# ------------------------------------------------------------ 25 : la campagne
def arbre(x, y, k, c=INK):
    return g(f'translate({x:.1f} {y:.1f}) scale({k})', p('M-7 0V-70H7V0Z', INK)+p('M0 -330Q52 -200 34 -60Q0 -34 -34 -60Q-52 -200 0 -330Z', c))
def boule(x, y, k, c): return g(f'translate({x:.1f} {y:.1f}) scale({k})', p('M-7 0V-70H7V0Z', INK)+el(0, -118, 66, 70, c)+el(38, -92, 44, 42, c)+el(-40, -90, 40, 40, c))


def campagne(d, t, bas=0):
    """d : distance parcourue. Trois plans de collines qui défilent à des vitesses différentes. bas : elles se lèvent quand la caméra recule."""
    s = fond(CIEL)+el(800, 236, 172, 172, OR)
    def colline(y, amp, per, v, c, ph): return p('M-10 '+f'{y:.0f}'+''.join(f'L{x} {y+amp*S((x+d*v)/per+ph)+amp*.4*S((x+d*v)/per*2.3+ph):.1f}' for x in range(-10, 1111, 20))+'V1400H-10Z', c)
    s += oiseaux(t, [(130, 230, .95), (250, 170, .7), (330, 262, .6), (60, 330, .55)], t0=60, vitesse=62)
    ciel, s = s, colline(470, 44, 250, .10, '#6fcf9b', 1)
    for i in range(9): x = (i*330-d*.10*1.6) % 2900-300; s += arbre(x, 500+20*S(i*2), .42, '#0b6b46')
    s += colline(560, 52, 210, .22, VT, 2.2)
    for i in range(8): x = (i*420+90-d*.34) % 3300-300; s += (boule if i % 3 else arbre)(x, 640+16*S(i*1.7), .74, VF)
    return ciel+g(f'translate(0 {bas:.1f})', s+colline(700, 26, 300, .42, '#078a4c', .4))


def talus(d, t):
    s = p('M-10 838H1100V1400H-10Z', VF)+p('M-10 834H1100V850H-10Z', INK)
    for i in range(20): x = (i*62-d*1.0) % 1240-60; s += p(f'M{x:.0f} 850h34v13h-34Z', INK)
    q = 'M-10 930'+''.join(f'Q{x+55} {905+22*S((x+d*1.3)*.011):.0f} {x+110} {935+18*S((x+110+d*1.3)*.017):.0f}' for x in range(-10, 1100, 110))+'V1400H-10Z'; s += p(q, INK)
    r = random.Random(9)
    for i in range(46):
        a, y, k = r.uniform(0, 1500), r.uniform(980, 1340), r.uniform(.7, 1.35); x = (a-d*1.5*(.7+(y-960)/700)) % 1500-200; v = 7*S(2.6*t+i)
        s += tr(f'M{x:.0f} {y+70*k:.0f}Q{x+v:.0f} {y+30*k:.0f} {x+v:.0f} {y:.0f}', '#0b5a3c', 6)+el(x+v, y, 15*k, 13*k, OR if i % 4 else '#fdf5e2')+el(x+v, y, 5*k, 5*k, INK)
    return s


def voile(t, ax, ay):
    """Le ruban de Grete s'échappe, s'allonge et blanchit : un voile. Puis il passe devant nous, et c'est la route."""
    L = 60+900*sort(62.52, 63.5, t); w = 10+92*rampe(62.7, 63.4, t); e = _f(63.38, 63.98, t)**1.5; c = teinte(OR, '#fffaf0', rampe(62.62, 62.95, t)); H_ = np.linspace(0, 1, 46)
    cx = lambda h: (ax-L*h, ay-330*h**1.1+(64*S(5.2*h-5.4*t)+26*S(9*h-8*t))*h); wd = lambda h: (w*h**.75+5)*(1+.18*S(11*h-7*t))
    up, dn = [(cx(h)[0], cx(h)[1]-wd(h)) for h in H_], [(cx(h)[0], cx(h)[1]+wd(h)) for h in H_]
    s = p(poly(up+dn[::-1]), c)+''.join(fil([(cx(h)[0], cx(h)[1]+wd(h)*f) for h in H_[4:]], '#d9bd86', 4) for f in (-.5, 0, .5))+fil(dn, INK, 6)+fil(up, INK, 6)
    if e > 0:                                                # l'étoffe se gonfle et balaie le cadre dans le sens du vent
        Y = np.linspace(-20, 1400, 50); fr = lambda y, k=0: mix(-260, 1420, e)-k+(120*S(y/210+5*t+k*.004)+46*S(y/90-7*t))*S(math.pi*min(1, e+.12))
        s += p(poly([(-10, -20)]+[(fr(y), y) for y in Y]+[(-10, 1400)]), '#fffaf0')+fil([(fr(y), y) for y in Y], INK, 7)
        o = 1-rampe(63.80, 63.98, t)
        for k in (110, 260, 450, 690, 960): s += fil([(fr(y, k), y) for y in Y], '#e6d0a4', 9*o) if o > .05 else ''
    return s


PART = 59.62                                                 # le tramway est là ; il cache toutes les maisons : derrière lui, la ville devient la campagne
def plan2425(t):
    """Dans le livre, ils sont seuls dans la voiture : pas d'autres voyageurs. Plan large. Ils se promènent, le tramway arrive et s'arrête à leur hauteur, ils sont dedans ; il repart, et la caméra recule."""
    arr = -3050*(1-sort(58.78, 59.60, t)); q = douce(59.68, 60.50, t); z = zoom(ZR, .285, q); gx = mix(CX0-X0, 540, douce(58.36, 60.2, t)); gy = mix(CY0+110, 750, q)
    T = max(0, t-PART); d = 420*(T*T if T < .5 else T-.25)+520*max(0, t-59.7)**1.25; hop = 120*S(math.pi*_f(61.00, 61.70, t)); cah = 3*S(13*t)*rampe(58.9, 59.6, t); X, Y = 540, mix(640, 660, q)
    cam = lambda q_, dx=0, c=0: g(f'translate({X} {Y+c:.1f}) scale({z:.4f}) translate({-gx+dx:.1f} {-gy:.1f})', q_); ville = lambda d_=0: cam(g(f'translate({-X0} 110)', rue(d_, t, gx+X0)+(contenu(t) if t < PART else '')))
    s = ville() if t < PART else campagne(d, t, 120*(1-q))
    b = 1100-1500*_f(PART, PART+.42, t)**1.7                  # la chaussée file sous les roues, l'herbe la suit
    if t >= PART and b > -10: s += clip(f'M-10 960H{b:.0f}V1400H-10Z', ville((1100-b)/z))
    s += cam(roues(t, .47*arr+1.1*d)+interieur_tram(False, t), arr, cah)
    vit = ''.join(f'M{BAIE[0]+k*1010+arr:.1f} {BAIE[1]}h{BAIE[2]}v{BAIE[3]}h{-BAIE[2]}Z' for k in (-1, 0, 1)); s += cam(clip(vit, famille(t, hop)), 0, cah)      # on les voit par les vitres
    s += cam(tram(), arr, cah)
    if t >= PART: s += g(f'translate(0 {32+900*(1-q):.0f})', talus(d, t))
    if t > 62.5:
        ber = math.radians(2.6*S(3.1*t+2.6)+1.3*S(7.3*t+4)); gx, gy = F24[2][0]-44+640*S(ber), F24[2][1]-666; s += voile(t, X+z*(gx-540), Y+cah+z*(gy-750))
    return s


# ------------------------------------------------------------ 26 : trois humains, trois ombres
def _u(*P_): return contour(list(unary_union([Polygon([q[:2] for q in lissage(a, 8)]).buffer(0) for a in P_]).buffer(3).exterior.coords))
_LONG = [(-30, -560, 1), (-92, -520), (-104, -400), (-88, -300), (-112, -190, 1), (-84, 0, 1), (84, 0, 1), (112, -190, 1), (88, -300), (104, -400), (92, -520), (30, -560, 1)]
_ROBE = [(-20, -560, 1), (-66, -520), (-50, -380), (-104, -220), (-150, -4, 1), (150, -4, 1), (104, -220), (50, -380), (66, -520), (20, -560, 1)]
_JUPE = [(-18, -540, 1), (-56, -500), (-40, -380), (-90, -250), (-118, -120, 1), (-40, -112), (-38, 0, 1), (38, 0, 1), (40, -112), (118, -120, 1), (90, -250), (40, -380), (56, -500), (18, -540, 1)]
CORPS26 = [contour(lissage(a, 8)) for a in (_LONG, _ROBE, _JUPE)]
INS = contour([(x*.74, y-722) for x, y in P.OV])
def tete26(i, t, ombre_=1):
    if i == 0: return el(0, -612, 52, 58, INK)+L_([(-112, -640, 1), (0, -628), (112, -640, 1), (108, -656), (58, -664, 1), (54, -716), (0, -724), (-54, -716), (-58, -664, 1), (-108, -656)], INK)
    if i == 1: return el(0, -612, 50, 56, INK)+el(0, -650, 126, 24, INK)+L_([(-56, -650, 1), (-44, -706), (0, -718), (44, -706), (56, -650, 1)], INK)
    return el(0, -596, 48, 54, INK)


def dos26(i, t):
    """La famille de dos, au loin."""
    v = S(6.2*t+i); q = ''
    if i != 1: q += membre([(-26, -130), (-26, -8-26*max(0, v))], (24, 20))+membre([(26, -130), (26, -8-26*max(0, -v))], (24, 20))
    q += p(poly(CORPS26[i]), INK) if i != 2 else L_([(-18, -540, 1), (-56, -500), (-40, -380), (-90, -250), (-118, -120, 1), (118, -120, 1), (90, -250), (40, -380), (56, -500), (18, -540, 1)], INK)
    q += tete26(i, t)
    if i == 0: q += p('M-59 -668L-56 -690Q0 -680 56 -690L59 -668Q0 -656 -59 -668Z', OR)+tr(f'M108 -400L{128+16*v:.0f} -4', INK, 15)
    if i == 1: q += p('M-57 -656Q0 -642 57 -656L54 -676Q0 -664 -54 -676Z', VT)
    if i == 2: q += noeud(0, -610, .74, OR, 5*S(3*t))
    return g(f'translate(0 {-7*abs(S(6.2*t+i)):.1f}) rotate({1.4*S(6.2*t+i):.2f})', q)


PAT = [(1, -600, (-90, 60, 120), (-44, -84, -58)), (-1, -610, (-90, 60, 120), (-46, -80, -52)), (1, -400, (-90, 95, 170), (-20, 34, 8)), (-1, -390, (-90, 95, 170), (-24, 30, 6)), (1, -190, (-60, 120, 200), (24, 70, 46)), (-1, -200, (-60, 120, 200), (28, 68, 42))]
def ombre26(i, t):
    """Leur ombre, couchée vers nous : humaine, puis celle de Gregor au plan 4."""
    k = rampe(65.02+.05*i, 65.46+.04*i, t); q = ''
    for j, (sg, y, A0, A1) in enumerate(PAT):
        o = sort(65.34+.035*j+.03*i, 65.62+.035*j+.03*i, t)
        if o <= .01: continue
        b = [mix(a0, a1, o)+(5, 9, 14)[n]*S(5.2*t+y*.02+sg+n+i)*o for n, (a0, a1) in enumerate(zip(A0, A1))]
        if sg < 0: b = [180-u for u in b]
        q += patte(sg*(120-90*(1-o)), y, b, 1.02, INK, 1.15)
    q += p(poly(mix(CORPS26[i], INS, k)), INK)
    if k < 1: q += g(f'translate(0 {-600*k*.0:.0f}) scale({1-.0*k})', tete26(i, t)) if k < .5 else ''
    if k > .2: q += el(0, mix(-606, -800, k), mix(52, 92, k), mix(56, 78, k), INK)
    if k > .4:
        for sg in (-1, 1): q += fil([(sg*(34+(70*u+55*u*u)*(k-.4)/.6)+7*S(5*t+3*u+i)*u, mix(-606, -800, k)-52-170*u*(k-.4)/.6+50*u*u) for u in np.linspace(0, 1, 14)], INK, 13)
    return q


def cerne26(i, t):
    """Un liseré de route entre deux ombres, pour qu'on compte bien trois insectes."""
    k = rampe(65.02+.05*i, 65.46+.04*i, t)
    return tr(poly(mix(CORPS26[i], INS, k)), '#fffaf0', 34)+(el(0, mix(-606, -800, k), 92, 78, 'none', '#fffaf0', 34) if k > .5 else '') if i == 2 or k > .3 else ''


def plan26(t):
    e = douce(63.86, 64.40, t); HZ = 372; dy = -560*(1-e)
    s = fond('#fffaf0')
    s += p(f'M-10 -10H1100V{HZ+dy:.0f}H-10Z', OR)+(clip(f'M-10 -10H1100V{HZ+dy:.0f}H-10Z', el(540, HZ+dy-20, 232, 232, PAP)+p(f'M-10 {HZ+dy-46:.0f}Q200 {HZ+dy-120:.0f} 420 {HZ+dy-30:.0f}Q700 {HZ+dy-96:.0f} 1100 {HZ+dy-50:.0f}V{HZ+dy+10:.0f}H-10Z', VF)))
    a = rampe(64.1, 64.5, t); s += g('', p(f'M-10 {HZ+dy:.0f}H410L-10 {900+dy:.0f}ZM1100 {HZ+dy:.0f}H670L1100 {900+dy:.0f}Z', VT), 1)+p(f'M-10 {HZ+dy:.0f}H230L-10 {560+dy:.0f}ZM1100 {HZ+dy:.0f}H850L1100 {560+dy:.0f}Z', VF)
    loin = 1-.05*_f(64.1, 66.12, t); lg = sort(64.2, 64.95, t)
    for i, x, r_ in ((0, 318, 11), (1, 762, -11), (2, 540, 0)):
        X = 540+(x-540)*.98*loin; Y = 556+dy; o_ = ombre26(i, t); sc = f'translate({X:.1f} {Y:.1f}) rotate({r_*.75}) scale(.55 {-max(.02, .80*lg):.3f})'; s += g(sc, cerne26(i, t))+g(sc, o_)
    for i, x in ((0, 318), (1, 762), (2, 540)):
        X = 540+(x-540)*.98*loin; s += g(f'translate({X:.1f} {556+dy:.1f}) scale({.42*loin:.4f})', dos26(i, t))
    z = 1+.03*_f(64.4, 66.12, t); return g(f'translate(540 560) scale({z:.4f}) translate(-540 -560)', s)


# ------------------------------------------------------------ 9b : le chef traverse le salon en courant
def chef_court(t, tete=1):
    """Même homme qu'au plan 7, en pleine course vers la droite. Origine : le sol sous ses hanches."""
    ph = 15.5*t; rb = 24*abs(S(ph)); hip = (0, -318-rb); q = ''
    def jambe(f):
        x, y = 176*C(f), -44-150*max(0, S(f)); f_ = (x+10, y); k = pli(hip, f_, 158, 158, -1); return membre([hip, k, f_], (50, 40, 29))+soulier(f_[0]-4, f_[1]+44, 1, 46*max(0, S(f))*(-1 if C(f) > 0 else 1))
    q += jambe(ph+math.pi)
    fl = 34*S(ph*1.0)
    h = L_([(-30, -800, 1), (-96, -752), (-128, -620), (-150, -470), (-250, -330+fl), (-372, -330+fl*1.5, 1), (-250, -236+fl*.6), (-60, -230), (112, -252, 1), (140, -400), (170, -540), (146, -668), (84, -768), (44, -800, 1)], INK)+tr(f'M-108 -712Q-136 -600 -160 -470Q-200 -380 -330 {-330+fl*1.4:.0f}', '#ffb184', 7)+''.join(el(134-4*i, -590+76*i, 9, 9, OR) for i in range(4))
    h += L_([(-58, -812, 1), (-72, -880), (-56, -944), (0, -966), (54, -944), (66, -912), (94, -886), (90, -874, 1), (70, -872), (96, -856), (72, -846), (84, -806), (64, -784, 1), (36, -802), (20, -780, 1), (-40, -780, 1)], INK)+p('M-48 -806L52 -790L44 -768L-56 -782Z', '#fdf5e2')
    ep = (24, -690)
    for f, z_ in ((ph, 1),):
        m = (ep[0]+225*C(-.55+.35*S(f)), ep[1]+225*S(-.55+.35*S(f))); h += membre([ep, pli(ep, m, 150, 140, 1), m], (50, 40, 25))+L1.main_ouverte(m[0], m[1], -30, 1).replace('scale(1 1)', 'scale(1.5 1.5)')
    ar = (ep[0]-236*C(.5-.3*S(ph)), ep[1]+120*S(.5-.3*S(ph))); bras = membre([ep, pli(ep, ar, 150, 140, 1), ar], (48, 38, 24))+el(*ar, 27, 25, PAP)
    q += g(f'translate(0 {-rb:.1f}) rotate(11 0 -300)', bras+h); return q+jambe(ph)


def plan9b(t):
    """« Le chef s'enfuit » : il sort de la chambre, perd son chapeau et sa canne, et passe devant la mère. Une seule pièce, jusqu'au père."""
    k = douce(19.16, 20.34, t); x = -1080+2700*_f(19.0, 20.42, t)**1.12; dcx = mix(-930, 0, k)
    u = max(0, t-19.22); ch = (min(-640+430*u, -250), min(SOLS-12, SOLS-900-560*u+1750*u*u)); w = max(0, t-19.34); cn = (-520+260*min(w, .75), min(SOLS-18, SOLS-430-300*w+1500*w*w))
    d = ''
    if t < 21.0:
        d += g(f'translate({cn[0]:.1f} {cn[1]:.1f}) rotate({min(0, -520*(.75-min(w, .75))):.1f})', canne(-190, 0, 190, 0, .84)) if w > 0 else ''
        d += g(f'translate({ch[0]:.1f} {ch[1]:.1f}) rotate({-360*min(1, u/.95):.1f}) scale(.39 .47)', haut_de_forme()) if u > 0 else ''
        if x < 1500: d += el(x, SOLS+8, 190, 14, '#8f3515')+g(f'translate({x:.1f} {SOLS+4}) scale(.845)', chef_court(t)+(g('translate(-60 -960) rotate(8) scale(.46 .56)', haut_de_forme()) if u <= 0 else ''))
    s = L1.salon(t, dcx, d); v = _f(18.66, 19.22, t)**1.5
    if v < 1:
        L1.escalier, vieux = (lambda _t: s), L1.escalier
        try: return L1.plan8(t)
        finally: L1.escalier = vieux
    return s


def dessin(t):
    if t < 55.88: return L2.dessin(t)
    if t < PASS: return plan23(t)
    if t < 63.98: return plan2425(t)
    return plan26(t)


def image3(t, bis=True):
    if bis and 18.66 <= t < 21.6: return image(plan9b(t))
    return image(dessin(t))


def bords(im):
    """Le foulage déborde d'un bord à l'autre sur trois pixels : on reprend la rangée voisine."""
    im = im.copy(); im[:4] = im[4]; im[-4:] = im[-5]; im[:, :4] = im[:, 4:5]; im[:, -4:] = im[:, -5:-4]; return im


def _img3(a): i, o, bis = a; Image.fromarray(bords(image3(i/FPS, bis))).save(Path(o)/f'{i:04}.jpg', quality=96)
def rendu3(debut=0, fin=0, instants=None, sortie=None, bis=True):
    o = sortie or OUT; Path(o).mkdir(parents=True, exist_ok=True); ids = [round(t*FPS) for t in instants] if instants else range(round(debut*FPS), round(fin*FPS))
    with cf.ProcessPoolExecutor(os.cpu_count()) as ex: list(ex.map(_img3, [(i, o, bis) for i in ids], chunksize=4))


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]; bis = os.environ.get('BIS', '1') == '1'; o = OUT
    rendu3(instants=A, bis=bis, sortie=o) if A else rendu3(0, 66.12, bis=bis, sortie=o)
