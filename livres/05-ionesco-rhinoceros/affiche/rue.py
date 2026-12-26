"""Livre 05, la rue des plans 8 et 9 : à hauteur de chat, un matin à contre-jour. Le soleil est au bout de la rue ; toutes les ombres viennent vers nous.
Échelle : un étage fait 1150, une porte 950, le rhinocéros 700, le chat 300 (unités du premier plan)."""
from commun import *

X0, Y0, SOLY, MUR, TROT = 540, 400, 480, 1250, 930                    # point de fuite, hauteur de l'œil, murs, bord du trottoir
CAM, PRES = [0, 0, 0], .10                                            # la caméra (x, y, z) : immobile aux 8 et 9 ; au 20, elle avance et monte
def P(x, y, z): d = max(PRES, z-CAM[2]); return X0+(x-CAM[0])/d, Y0+(y-CAM[1])/d
def q(*a):
    """Un polygone de l'espace ; ce qui passe derrière la caméra est coupé net."""
    m = CAM[2]+PRES
    if min(b[2] for b in a) >= m: return poly([P(*b) for b in a])
    o = []
    for b, c in zip(a, a[1:]+a[:1]):
        if b[2] >= m: o.append(P(*b))
        if (b[2] >= m) != (c[2] >= m): u = (m-b[2])/(c[2]-b[2]); o.append(P(mix(b[0], c[0], u), mix(b[1], c[1], u), m))
    return poly(o) if len(o) > 2 else 'M0 0Z'
SOLEIL = (566, 300)


def baie(sg, za, zb, h, c, o, genre, cl):
    """Une travée de façade en fuite. genre : 'store', 'porte' ou 'vitrine'. h : hauteur en étages ; cl : la teinte claire de ses pierres."""
    X = sg*MUR; f = lambda u: mix(za, zb, u); Q = lambda u0, u1, y0, y1, e=0: q((X-e*sg, y0, f(u0)), (X-e*sg, y0, f(u1)), (X-e*sg, y1, f(u1)), (X-e*sg, y1, f(u0))); H = SOLY-1150*h
    s = p(Q(0, 1, SOLY, H), c)+p(Q(0, .05, SOLY, H), o)
    for k in range(int(h*1150/92)):                                   # quelques briques, jamais toutes
        r = random.Random(int(za*100)+k*7+sg); u = r.uniform(.06, .86); y = SOLY-160-k*92
        if r.random() < .5: s += p(Q(u, u+.09, y, y-40), teinte(c, o, .55))
    s += p(Q(0, 1, SOLY, SOLY-120), teinte(o, NO, .35))
    def fen(u0, u1, y, hh, volets=1):
        t_ = p(Q(u0-.02, u1+.02, y+30, y-hh-46), teinte(o, NO, .3))+p(Q(u0, u1, y, y-hh), '#2a0d08')+p(Q(u0, mix(u0, u1, .46), y, y-hh*.48), '#6e2415')+p(Q(mix(u0, u1, .47), mix(u0, u1, .53), y, y-hh), cl)+p(Q(u0, u1, y-hh*.50, y-hh*.54), cl)
        if volets:
            for a, b in ((u0-.10, u0-.015), (u1+.015, u1+.10)): t_ += p(Q(a, b, y+6, y-hh-6), '#3a120b')+''.join(p(Q(a+.012, b-.012, y-hh*i/9-10, y-hh*i/9-26), teinte(c, cl, .12)) for i in range(9))
        return t_+p(Q(u0-.12, u1+.12, y+44, y+12, 34), cl)+p(Q(u0-.12, u1+.12, y+66, y+44, 34), NO)
    if genre == 'porte':
        s += p(Q(.26, .74, SOLY, -560), cl)+p(Q(.31, .69, SOLY, -500), '#2a0d08')+p(Q(.33, .67, SOLY, -330), RM)+''.join(p(Q(a, b, y0, y1), RN) for a, b in ((.36, .48), (.52, .64)) for y0, y1 in ((420, 120), (60, -270)))+p(Q(.33, .67, -350, -480), '#e58a68')+p(Q(.22, .78, SOLY, SOLY-46, 90), cl)+p(Q(.22, .78, -560, -610, 60), cl)+p(Q(.22, .78, -545, -560, 60), NO)
    else:
        s += p(Q(.08, .92, 380, -360), '#2a0d08')+p(Q(.11, .60, 330, -320), '#7d2b1b')+p(Q(.11, .34, 330, -320), '#a5432c')+p(Q(.66, .89, SOLY, -320), RN)+p(Q(.69, .86, 60, -280), '#a5432c')+p(Q(.60, .64, SOLY, -340), cl)
        for i in range(5): u = .14+i*.09; s += p(Q(u, u+.05, 330, 330-(150, 210, 110, 240, 170)[i]), ('#2a0d08', RN)[i % 2])      # ce qu'on vend
        s += p(Q(.04, .96, -400, -560, 30), RN)+p(Q(.04, .96, -560, -590, 46), cl)+''.join(p(Q(.16+i*.09, .16+i*.09+(.05, .03)[i % 2], -450, -510, 32), cl) for i in range(8))      # l'enseigne
        if genre == 'store':
            n = 8
            for i in range(n):
                a, b = mix(.03, .97, i/n), mix(.03, .97, (i+1)/n); co, cd = ((CR, OM), (RO, RM))[i % 2]; za_, zb_ = f(a), f(b); e = 330
                s += p(q((X, -390, za_), (X, -390, zb_), (X-e*sg, -190, zb_), (X-e*sg, -190, za_)), co)+p(poly([P(X-e*sg, -190, za_), P(X-e*sg, -190, zb_), P(X-e*sg, -120, zb_), P(X-e*sg, -96, (za_+zb_)/2), P(X-e*sg, -120, za_)]), cd)
    for e_ in range(1, int(h)): 
        y = SOLY-1150*e_; s += p(Q(0, 1, y, y-44, 40), cl)+p(Q(0, 1, y+26, y, 40), NO)+fen(.18, .40, y-230, 620)+fen(.62, .84, y-230, 620)
        if e_ == 1 and genre != 'store':                              # un balcon de fer
            s += p(Q(.08, .94, y-190, y-214, 150), NO)+''.join(p(Q(u, u+.012, y-200, y-420, 150), NO) for u in np.arange(.08, .94, .055))+p(Q(.08, .94, y-420, y-444, 150), NO)
    s += p(Q(0, 1, H, H-70, 70), cl)+p(Q(0, 1, H+40, H, 70), NO)
    return s+p(q((X, H-70, za), (X, H-70, zb), (X+260*sg, H-520, zb), (X+260*sg, H-520, za)), NO)+p(Q(.62, .74, H-300, H-760, -120), o)+p(Q(.60, .76, H-760, H-810, -110), NO)


def reverbere(sg, z):
    if z-CAM[2] < .3: return ''
    x = sg*(TROT+110); a, b = P(x, SOLY, z); k = 1/(z-CAM[2])
    return p(f'M{a-26*k:.1f} {b:.1f}L{a-11*k:.1f} {b-120*k:.1f}V{b-900*k:.1f}H{a+11*k:.1f}V{b-120*k:.1f}L{a+26*k:.1f} {b:.1f}Z', NO)+p(f'M{a-44*k:.1f} {b-1080*k:.1f}H{a+44*k:.1f}L{a+28*k:.1f} {b-910*k:.1f}H{a-28*k:.1f}Z', CR)+p(f'M{a+6*k:.1f} {b-1080*k:.1f}H{a+44*k:.1f}L{a+28*k:.1f} {b-910*k:.1f}H{a+6*k:.1f}Z', OM)+p(f'M{a-58*k:.1f} {b-1076*k:.1f}L{a:.1f} {b-1170*k:.1f}L{a+58*k:.1f} {b-1076*k:.1f}ZM{a-34*k:.1f} {b-915*k:.1f}H{a+34*k:.1f}V{b-890*k:.1f}H{a-34*k:.1f}Z', NO)


@lru_cache(None)
def cote(sg, face=False, saute=0):
    """face : le soleil est exactement dans l'axe ; les deux côtés reçoivent la même lumière. saute : nombre de maisons retirées au bout, pour ouvrir une rue transversale."""
    Z = [7.3, 6.0, 4.9, 3.95, 3.1, 2.35, 1.72, 1.2, .78, .5]; L = [(2, 'vitrine'), (3, 'porte'), (2, 'store'), (3, 'vitrine'), (3, 'porte'), (2, 'store'), (3, 'vitrine'), (3, 'porte'), (3, 'store')]
    if sg > 0: L = [(3, 'porte'), (2, 'store'), (3, 'vitrine'), (2, 'porte'), (3, 'store'), (3, 'vitrine'), (3, 'porte'), (3, 'store'), (3, 'porte')]
    T = ((RM, RF, OM), ('#a52c1a', RM, CR), ('#7a1f13', RF, OM)) if sg < 0 or face else (('#5a160c', RN, '#a98a68'), (RF, '#4a130b', '#b8987a'), ('#4f140b', '#33100a', '#a98a68')); s = ''
    for i, (h, ge) in list(enumerate(L))[saute:]: s += baie(sg, Z[i+1], Z[i], h, *T[i % 3][:2], ge, T[i % 3][2])
    for z in (5.4, 3.3, 1.95):
        if z < Z[saute]: s += reverbere(sg, z)
    return s


@lru_cache(None)
def fond_rue():
    """Le bout de la rue : la place, ses maisons, et la même tour qu'au plan 3. Tout pose sur le sol."""
    b = P(0, SOLY, 7.3)[1]+3; s = ''; r = random.Random(9); x = 330
    while x < 760:
        w = r.uniform(34, 58); h = r.uniform(62, 104); s += p(f'M{x:.0f} {b}V{b-h:.0f}L{x+w/2:.0f} {b-h-20:.0f}L{x+w:.0f} {b-h:.0f}V{b}Z', ('#b13a22', '#a3331e')[int(x) % 2])+''.join(p(carre(x+w*u, b-h+14+j*24, 6, 11), '#6e1e12') for u in (.22, .62) for j in range(int(h//30))); x += w-1
    X = 462; s += p(f'M{X-33} {b}V232H{X+33}V{b}Z', RN)+p(f'M{X+8} {b}V232H{X+33}V{b}Z', '#55200f')+p(f'M{X-40} 232L{X} 128L{X+40} 232Z', NO)+p(f'M{X-2} 128h4v-26h-4Z', NO)+p(f'M{X-15} 276V256Q{X} 238 {X+15} 256V276Z', NO)+el(X, 266, 6, 7, JF)
    s += ''.join(p(carre(X-38, y, 76, 6), OM) for y in (230, 282, 356, 410))+el(X, 319, 25, 25, NO)+el(X, 319, 21, 21, CR)+tr(f'M{X} 319V303M{X} 319V307', NO, 3)+p(carre(X-7, 372, 14, 24), NO)+p(f'M{X-11} {b}V{b-30}Q{X} {b-42} {X+11} {b-30}V{b}Z', NO)
    return s


@lru_cache(None)
def sol():
    """La chaussée pavée, bombée de lumière dans l'axe du soleil, ses trottoirs et ses caniveaux."""
    s = p(f'M-1200 {P(0, SOLY, 7.6)[1]:.1f}H2300V1700H-1200Z', '#8f2a17'); r = random.Random(3); Z = [7.6*.925**i for i in range(38)]
    for i, (a, b) in enumerate(zip(Z, Z[1:])):
        n = 12; w = 2*TROT/n; dec = .5*(i % 2); zc = (a+b)/2; g_ = min(5+.05*a, (1/b-1/a)*SOLY*.10)*zc
        for j in range(-1, n+1):
            x0, x1 = max(-TROT, -TROT+(j+dec)*w), min(TROT, -TROT+(j+dec+1)*w)
            if x1-x0 < 12: continue
            m = (x0+x1)/2-40; e = max(0, 1-abs(m)/(170+150/zc**.3+260*(1/zc)**.6)); c = teinte(teinte('#c5452a', '#d9593a', r.random()), '#f6b592', .80*e**.8*(.75+.25*r.random())); c = teinte(c, '#8f2a17', r.choice((0, 0, .10, .22)))
            y = SOLY; s += p(q((x0+5, y, a), (x1-5, y, a), (x1-5, y, b*1.012), (x0+5, y, b*1.012)), c)
    for sg in (-1, 1):
        c, d, k = (('#b5381f', '#7a2112', '#ee9a78'), ('#7a2112', '#4a130b', '#c5553a'))[sg > 0]
        s += p(q((sg*TROT, SOLY, 7.6), (sg*TROT, SOLY, .3), (sg*TROT, SOLY-52, .3), (sg*TROT, SOLY-52, 7.6)), d)+p(q((sg*TROT, SOLY-52, 7.6), (sg*TROT, SOLY-52, .3), (sg*1300, SOLY-52, .3), (sg*1300, SOLY-52, 7.6)), c)
        s += p(q((sg*TROT, SOLY-52, 7.6), (sg*TROT, SOLY-52, .3), (sg*(TROT+46), SOLY-52, .3), (sg*(TROT+46), SOLY-52, 7.6)), k)+''.join(p(q((sg*TROT, SOLY-52, z), (sg*1300, SOLY-52, z), (sg*1300, SOLY-52, z*.985), (sg*TROT, SOLY-52, z*.985)), d) for z in [7*.84**i for i in range(17)])+p(q((sg*1100, SOLY-52, 7.6), (sg*1100, SOLY-52, .3), (sg*1110, SOLY-52, .3), (sg*1110, SOLY-52, 7.6)), d)
    return s


def sol_vivant(tour=0, fin=7.6):
    """Le même pavage, en rangs réguliers : quand la caméra avance, il vient vers nous sans glisser. La lumière reste dans l'axe du soleil.
    tour : demi-largeur d'une tour qui cache le soleil au bout de la rue ; son ombre vient jusqu'à nous, et la lumière passe de chaque côté.
    fin : là où les trottoirs s'arrêtent ; au-delà, c'est la rue transversale, pavée d'un bord à l'autre."""
    c0 = CAM[2]; h = (SOLY-CAM[1])/SOLY; s = p(carre(-1200, P(0, SOLY, 9.4)[1], 3500, 5000), '#8f2a17'); n, w, D = 12, 2*TROT/12, .15
    for i in range(int(7.6/D), int((c0+.2)/D)-1, -1):
        a, b = (i+1)*D, i*D+.012; zc = (a+b)/2-c0
        if zc <= .05: continue
        net = max(0, min(1, (4.6-zc)/2.4)); r = random.Random(i*7+3); dec = .5*(i % 2)
        large = i*D >= fin; J = range(-1, n+1) if not large else range(max(-60, int((TROT-640*zc)/w)-1), min(72, int((TROT+640*zc)/w)+2)); lim = 1e5 if large else TROT
        for j in J:
            x0, x1 = max(-lim, -TROT+(j+dec)*w), min(lim, -TROT+(j+dec+1)*w); u1, u2 = r.random(), r.random(); u3 = r.choice((0, 0, .10, .22))
            if x1-x0 < 12: continue
            m = (x0+x1)/2-CAM[0]-40; e = max(0, 1-abs(m)/(170+150/zc**.3+260*(1/zc)**.6))
            if tour: e = (.46 if large else .30)+(.46 if large else 1)*.62*max(0, 1-abs(abs((x0+x1)/2)-tour-60)/420)
            k = teinte(teinte('#c5452a', '#d9593a', mix(.5, u1, net)), '#f6b592', .80*e**.8*(.75+.25*mix(.5, u2, net))); k = teinte(k, '#8f2a17', u3*net+.10*(1-net)); j_ = 5*net
            s += p(q((x0+j_, SOLY, a+.013*(1-net)), (x1-j_, SOLY, a+.013*(1-net)), (x1-j_, SOLY, b), (x0+j_, SOLY, b)), k)
    if tour: s += p(q((-tour, SOLY, 7.6), (tour, SOLY, 7.6), (tour, SOLY, max(.05, c0+.05)), (-tour, SOLY, max(.05, c0+.05))), '#7a1d11', op=.62)
    lampes = ''.join(p(q((sg*(TROT+102), SOLY-52, z), (sg*(TROT+118), SOLY-52, z), (sg*(TROT+118), SOLY-52, z-1.3), (sg*(TROT+102), SOLY-52, z-1.3))+q((sg*(TROT+110), SOLY-52, z-1.22), (sg*(TROT+152), SOLY-52, z-1.3), (sg*(TROT+138), SOLY-52, z-1.62), (sg*(TROT+82), SOLY-52, z-1.62), (sg*(TROT+68), SOLY-52, z-1.3)), '#7a2112') for sg in (-1, 1) for z in (5.4, 3.3, 1.95) if z < fin) if tour else ''      # les réverbères portent leur ombre du même côté
    for sg in (-1, 1):
        c, d, k = (('#b5381f', '#7a2112', '#ee9a78'), ('#7a2112', '#4a130b', '#c5553a'))[sg > 0 and not tour]; z0 = max(.05, c0+.05); B = lambda x0, y0, x1, y1: q((sg*x0, y0, fin), (sg*x0, y0, z0), (sg*x1, y1, z0), (sg*x1, y1, fin))
        s += p(B(TROT, SOLY, TROT, SOLY-52), d)+p(B(TROT, SOLY-52, 1300, SOLY-52), c)+p(B(TROT, SOLY-52, TROT+46, SOLY-52), k)
        s += ''.join(p(q((sg*TROT, SOLY-52, z+.02), (sg*1300, SOLY-52, z+.02), (sg*1300, SOLY-52, z), (sg*TROT, SOLY-52, z)), d) for z in np.arange(7.2, .3, -.5) if c0+.1 < z < fin)
    return s+lampes


def rue(t, v, disque):
    """v : 0, la nappe ronde remplit l'image ; 1, la rue est en place. Le disque blanc de la table devient le soleil."""
    w_ = 1-v; R = zoom(disque, 150, v); x, y = mix(540, SOLEIL[0], v), mix(640, SOLEIL[1], v); s = p(carre(-1200, -1300, 3500, 2900), '#c5432a')
    for k, c in ((2.9, '#cf4f31'), (2.1, '#da6140'), (1.45, '#e88463')): s += el(f'{x:.1f}', f'{y:.1f}', f'{R*k:.1f}', f'{R*k:.1f}', c)
    s += el(f'{x:.1f}', f'{y:.1f}', f'{R:.1f}', f'{R:.1f}', CR)
    for i, (a, b, w) in enumerate(((430, 196, 74), (690, 262, 60), (600, 120, 90))): X = a+7*(t-17)+(-700, 700, 700)[i]*w_; s += p(f'M{X-w:.1f} {b}Q{X-w*.5:.1f} {b-15} {X-w*.1:.1f} {b-9}Q{X+w*.3:.1f} {b-20} {X+w:.1f} {b}Z', '#f3c3a4')
    return s+g(f'translate(0 {1000*w_:.1f})', fond_rue())+g(f'translate({-900*w_:.1f} 0)', cote(-1))+g(f'translate({900*w_:.1f} 0)', cote(1))+g(f'translate(0 {1000*w_:.1f})', sol())


# ------------------------------------------------------------ le chat, de dos, à contre-jour
CHAT = [(-70, 0, 1), (-84, -26), (-80, -62), (-60, -100), (-46, -132), (-38, -152), (38, -152), (46, -132), (60, -100), (80, -62), (84, -26), (70, 0, 1)]
TETE_C = [(-54, -192), (-58, -222), (-62, -272, 1), (-24, -240), (0, -245), (24, -240), (62, -272, 1), (58, -222), (54, -192), (32, -158), (0, -148), (-32, -158)]
def chat(t, peur=0, ombre=None):
    """Assis de dos, 260 de haut. peur : il se hérisse, ses oreilles se couchent, sa queue double de volume."""
    c = ombre or NO; r = random.Random(2); qx = 24*S(2.6*t)*(1-peur); q_ = [(40, -16), (108, -4), (142, -40), (132+qx*.5, -92-20*peur), (112+qx, -128-50*peur)]
    def heriss(L, amp):
        o = lissage(L, 8); n = len(o); return poly([(a[0]*(1+amp*(i % 2)*.09), a[1]*(1+amp*(i % 2)*.035)) for i, a in enumerate(o)])
    Q = [a[:2] for a in lissage(q_+[(q_[-1][0]+1, q_[-1][1]-1)], 7)][:29]; W = [(11+12*S(PI*min(1, i/26))*peur+3*(i % 2)*peur)*(1 if i < 24 else .8) for i in range(len(Q))]
    s = ''.join(tr(f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}', c, 2*w) for a, b, w in zip(Q, Q[1:], W))
    corps = heriss(CHAT, peur); s += p(corps, c)
    te = [(a[0]*(1+(.42*peur if len(a) > 2 else 0)), a[1]+(17*peur if len(a) > 2 else 0))+tuple(a[2:]) for a in TETE_C]; ro = 5*S(1.7*t)*(1-peur)
    tc = lisse(te, 8); h = p(tc, c)
    if ombre: return s+g(f'rotate({ro:.1f} 0 -150)', h)
    h += ''.join(tr(f'M{sg*46} {-186+i*9}L{sg*(98+6*i)} {-198+i*17}', c, 3) for sg in (-1, 1) for i in range(3))
    s += clip(corps, g('translate(5 0)', p('M-200 -170H0V10H-200Z', '#e88463')+p(corps, c))+g('translate(-5 0)', clip('M30 -170H200V10H30Z', p('M0 -170H200V10H0Z', '#c5553a')+p(corps, c))))+tr('M0 -132C5 -90 4 -50 0 -8', '#3d2a20', 5)+tr('M-52 0C-60 -34 -40 -60 -18 -62M52 0C60 -34 40 -60 18 -62', '#3d2a20', 5)      # la lumière le borde ; l'échine, les cuisses
    s += p('M-38 -158Q0 -140 38 -158L41 -142Q0 -122 -41 -142Z', RO)+p('M4 -150Q24 -151 38 -158L41 -142Q24 -134 6 -132Z', RM)+el(0, -139, 5, 5, CR)
    return s+g(f'rotate({ro:.1f} 0 -150)', h+p('M-54 -240L-59 -260L-38 -243ZM54 -240L59 -260L38 -243Z', '#5a2a1c')*(peur < .02)+clip(tc, g('translate(5 0)', p('M-120 -290H-30V-150H-120Z', '#e88463')+p(tc, c))+g('translate(-5 0)', clip('M35 -290H120V-150H35Z', p('M0 -290H120V-150H0Z', '#c5553a')+p(tc, c)))))


def collier(u, x0, y0):
    """Le collier du chat et son grelot : tout ce qui reste. Il jaillit de dessous la patte, rebondit et se couche."""
    if u <= 0: return ''
    v = min(1, u/.62); x = x0-250*(1-(1-v)**2); y = y0+44*v-150*abs(S(PI*min(1, v*1.0)*1.5))*(1-v)**.8; a = -420*(1-v)**1.5; e = mix(.95, .42, rampe(.5, 1, v))
    return el(f'{x:.1f}', f'{y0+58*v:.1f}', 66, 11, '#8f2a17')+g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale(1 {e:.3f})', el(0, 0, 52, 52, 'none', NO, 23)+el(0, 0, 52, 52, 'none', RO, 15)+tr('M-46 -24A52 52 0 0 1 30 -43', '#e2704f', 6)+g('translate(0 58)', el(0, 6, 22, 22, NO)+el(0, 5, 17, 17, CR)+p('M3 -12A17 17 0 0 1 3 22C12 14 12 -4 3 -12Z', OM)+tr('M-16 5H16', NO, 3.5)+el(0, 13, 4, 4, NO)))


def ride(x0, y0, cx, cy, x1, y1, w, c):
    """Un pli de peau : un croissant effilé aux deux bouts."""
    n = math.hypot(x1-x0, y1-y0) or 1; nx, ny = -(y1-y0)/n*w, (x1-x0)/n*w; return p(f'M{x0} {y0}Q{cx+nx:.1f} {cy+ny:.1f} {x1} {y1}Q{cx-nx:.1f} {cy-ny:.1f} {x0} {y0}Z', c)


# ------------------------------------------------------------ la bête de face, plus travaillée
def cuir_face():
    """Par-dessus la tête de `face()` : l'arcade, les poches, le mufle, les plis, la corne striée. Même repère."""
    s = ''
    for sg in (-1, 1): s += g(f'scale({sg} 1)', p('M58 -36C78 -56 104 -46 114 -24C98 -40 78 -44 58 -36Z', NO)+ride(62, -4, 90, 16, 112, -10, 5, NO)+ride(68, 10, 90, 27, 108, 6, 4, JF)+ride(111, 36, 124, 72, 106, 108, 5, JF)+p('M70 74C84 66 100 76 98 96C94 84 84 78 70 74Z', JF)+p('M36 -122C48 -110 60 -106 76 -108C62 -98 44 -102 36 -122Z', JF)+''.join(el(x, y, a, a*.8, JF) for x, y, a in ((96, 58, 3), (88, 46, 2.4), (104, 74, 2.2), (92, -72, 2.4), (100, -62, 1.8)))+tr('M98 -128L94 -150M106 -126L108 -150M90 -124L84 -142', CR, 2.4))
    s += p('M-62 132Q0 154 62 132Q60 150 0 156Q-60 150 -62 132Z', JO)+ride(-86, 120, -100, 136, -90, 150, 4, NO)+ride(86, 120, 100, 136, 90, 150, 4, NO)
    return s


def corne_striee():
    d = 'M-58 92C-52 40 -44 -40 -52 -120Q-54 -190 -22 -236C-4 -170 50 -60 58 92Q0 128 -58 92Z'
    s = p('M-70 84C-60 70 -56 60 -54 46Q0 74 54 46C56 60 60 70 70 84Q74 104 58 108Q0 140 -58 108Q-74 104 -70 84Z', JF)+p(d, CR)
    return s+clip(d, p('M-22 -240C0 -120 14 0 4 140H90V-250Z', OM)+''.join(ride(*f, w, '#a8946b') for f, w in (((-36, 88, -34, -10, -42, -140), 4), ((-14, 100, -14, -20, -30, -180), 3.4), ((28, 98, 18, -20, -8, -140), 4), ((44, 88, 34, 20, 14, -54), 3.4)))+ride(-60, 70, -20, 102, 20, 92, 5, '#8f7d55')+ride(-57, 44, -30, 70, -4, 66, 4, '#8f7d55')+ride(8, 84, 40, 86, 60, 66, 4, '#8f7d55')+ride(20, 60, 42, 58, 56, 40, 3.5, '#8f7d55')+p('M-54 -150Q-40 -158 -26 -240H-70Z', '#fffaf0'))
