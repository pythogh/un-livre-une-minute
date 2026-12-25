"""Seconde direction : la lumière traverse (vitre, papier, feuillage, vitrail). Cadre sombre, fuite vers le clair, figure minuscule."""
from commun import *
DN = '#0d0a08'
class Cam:
    """Un seul point de fuite, pour poser sol, murs et plafond ; le dessin reste en aplats."""
    def __init__(s, vx, vy, f, h): s.vx, s.vy, s.f, s.h = vx, vy, f, h
    def __call__(s, X, Y, Z): return (s.vx+s.f*X/Z, s.vy+s.f*(s.h-Y)/Z)
def halo(x, y, r, c, n=6, op=.10, ry=1., graine=1):
    """Une lueur en anneaux découpés à la main, pas un dégradé."""
    R = random.Random(graine); s = ''
    for i in range(n):
        q = r*(1-i/n*.82); s += S([(x+q*(1+R.uniform(-.03, .03))*math.cos(a*math.pi/9), y+ry*q*(1+R.uniform(-.03, .03))*math.sin(a*math.pi/9)) for a in range(18)], c, op, 5)
    return s
def poussiere(n, zone, c=I, graine=2, r=(1.6, 4.2), op=.8):
    R = random.Random(graine); a, b, d, e = zone; return ''.join(el(R.uniform(a, d)+onde(.6+.3*(i % 3), i*1.7, 14), R.uniform(b, e)-6*tt()+onde(.8, i*2.3, 7), q, q, c, op=op*R.uniform(.4, 1)) for i, q in enumerate([R.uniform(*r) for _ in range(n)]))
def hachures(x0, y0, x1, y1, n, c, w=3, graine=1, dx=0):
    """Tailles de gravure, irrégulières, pour modeler une ombre."""
    R = random.Random(graine); d = ''
    for i in range(n):
        u = (i+.5)/n+R.uniform(-.3, .3)/n; x = mix(x0, x1, u); a, b = sorted((R.uniform(0, .25), R.uniform(.55, 1))); d += f'M{x:.0f} {mix(y0, y1, a):.0f}q{R.uniform(-4, 4):.0f} {(y1-y0)*(b-a)/2:.0f} {dx+R.uniform(-3, 3):.0f} {(y1-y0)*(b-a):.0f}'
    return tr(d, c, w)

def chapeau(k, c):
    if k == 'beret': return S([(-27, -4), (-33, -17), (-10, -31), (18, -31), (35, -16), (28, -3), (0, 1)], c)
    return S([(-18, -6, 1), (-20, -34), (-7, -42), (0, -37), (7, -42), (20, -34), (18, -6, 1)], c)+S([(-40, -5), (-20, -12), (20, -12), (40, -5), (20, 2), (-20, 2)], c)
# ------------------------------------------------------------ 1-2 : le salon, tout en longueur
def salon(ouv=1., zq=6.9, vrais_pas=False):
    c = Cam(540, 520, 900, 1.45); s = fond(DN); Zf = 7.6
    # plafond et murs, planches qui filent vers la porte
    s += D([c(-2, 3.1, Zf), c(2, 3.1, Zf), c(2, 3.1, 1), c(-2, 3.1, 1)], '#0c0806')+D([c(-2, 0, Zf), c(-2, 3.1, Zf), c(-2, 3.1, .8), c(-2, 0, .8)], '#120b08')+D([c(2, 0, Zf), c(2, 3.1, Zf), c(2, 3.1, .8), c(2, 0, .8)], '#0c0806')
    z = Zf
    while z > 1.6: s += D([c(-2, 3.1, z), c(2, 3.1, z), c(2, 2.92, z), c(-2, 2.92, z)], '#1a110c')+D([c(-2, 3.1, z), c(-2, 1.0, z), c(-2, 1.0, z*.985), c(-2, 3.1, z*.985)], '#0c0806'); z *= .84
    # le carrelage : chaque carreau prend ou non la lumière de la porte
    xs = [-2+i*.4 for i in range(11)]; zs = [1.25+.4*j for j in range(22)]
    for j, z0 in enumerate(zs):
        for i, x0 in enumerate(xs[:-1]):
            z1 = min(z0+.4, Zf); mx, mz = x0+.2, (z0+z1)/2; l = .60+.20*(Zf-mz); q = abs(mx)/(l*mix(.8, 1.15, ouv)); cl = (i+j) % 2
            col = (I, V) if q < .55 else (VP, '#6f9a1a') if q < 1 else (V, VS) if q < 1.22 else ('#1d130d', '#0f0a08')
            if ouv < 1 and q < 1 and (i*7+j*5+i*j) % 5 < 2: col = (teinte(col[0], '#5f8a1c', 1-ouv), teinte(col[1], VS, 1-ouv))
            if mz > 6 and q >= 1: col = ('#2a1a11', '#140d09')
            s += D([c(x0+.012, 0, z0+.012), c(x0+.388, 0, z0+.012), c(x0+.388, 0, z1), c(x0+.012, 0, z1)], col[0] if cl else col[1])
    # au fond, une grande baie en arc et un rideau de perles : fermé, il fait vitrail ; écarté, la lumière entre
    s += D([c(-2, 0, Zf), c(2, 0, Zf), c(2, 3.1, Zf), c(-2, 3.1, Zf)], '#1a0f0a'); (x0, y1), (x1, y0) = c(-1.12, 0, Zf), c(1.12, 2.75, Zf); xm = (x0+x1)/2
    baie_d = f'M{x0:.0f} {y1:.0f}V{y0+110:.0f}Q{x0+6:.0f} {y0+6:.0f} {xm:.0f} {y0:.0f}Q{x1-6:.0f} {y0+6:.0f} {x1:.0f} {y0+110:.0f}V{y1:.0f}Z'
    s += halo(xm, (y0+y1)/2, 400, VP, 6, .07, 1.05); fx, fy = c(0, 0, zq); g0 = fy+4; kf = 1.86*6.9/zq
    vue = fond(I)+halo(xm, y0+130, 190, VP, 4, .16)+S([(x0, y1-74), (x0+70, y1-96), (xm+20, y1-80), (x1, y1-104), (x1, y1, 1), (x0, y1, 1)], VP)+S([(x0, y1-34), (xm, y1-50), (x1, y1-30), (x1, y1, 1), (x0, y1, 1)], V)
    R = random.Random(12); per = ''
    for i in range(19):
        u = (i+.5)/19; xt = mix(x0, x1, u); z = -1 if u < .5 else 1; bord = mix(x0, x1, .5+z*(.5-.17*(1-abs(u-.5)*2)-.02)); f = lambda v: mix(xt, bord, rampe(0, .62, ouv)*(1-(1-v)**5.5))+onde(2.1, i*.7, 5*v*v); per += tr('M'+'L'.join(f'{f(v):.1f} {mix(y0, y1, v):.1f}' for v in [q/8 for q in range(9)]), '#33190e', 1.2)
        for q in range(30):
            v = (q+.5)/30; m_ = (abs(i-9)+q) % 10; cc = (V, VP, BL, AC, VP, V, I, VP, BL, V)[m_]; per += el(f(v), mix(y0, y1, v)+R.uniform(-1, 1), 4.3, 4.8, cc)
    zz = mix(7.9, zq, rampe(.34, 1., ouv)); fx, fy = c(0, 0, zz); g0 = fy+4; kf = 1.86*6.9/zz; q_ = rampe(.1, .75, ouv)
    qui = au(fx, g0, kf, marche(lila_r(teinte(VX, '#ddd2b4', q_), teinte(VX, '#8a7f5e', q_), teinte(VX, '#14100b', q_), teinte(VX, I, q_), 1), rampe(.30, .42, ouv)*(1-rampe(.86, 1., ouv))))
    if vrais_pas:                                                                            # plan 29 : les jambes de la marche validée, un pas pour chaque pas de sol parcouru
        from vitrail import lila_marche, JOINT
        qui = au(fx, g0, kf, lila_marche(teinte(VX, '#ddd2b4', q_), teinte(VX, '#8a7f5e', q_), teinte(VX, '#14100b', q_), teinte(VX, I, q_), 1, JOINT-1.5*(7.9-zz)/(7.9-zq), rampe(.32, .44, ouv)*(1-rampe(.90, 1., ouv))))
    if zz > Zf-.05: s += clip(baie_d, vue+qui+per)+tr(baie_d, AC, 5)
    else: s += clip(baie_d, vue+per)+tr(baie_d, AC, 5)
    # les miroirs ovales, mur de gauche, qui prennent tour à tour la lumière
    s += COU('miroirs')
    for k, zc in enumerate((5.7, 4.35, 3.2, 2.3)):
        def ov(r, q=1.): return [c(-1.99, 1.72+.62*r*math.sin(t*math.pi/12), zc-(.62*r*zc**.25*math.cos(t*math.pi/12))*q) for t in range(24)]
        s += cadre(tour_(lissage(ov(.96), 6)), tour_(lissage(ov(1.115), 6)))+D(lissage(ov(.96), 4), '#0a1206'); d = poly(lissage(ov(.96), 4))
        X, Y = c(-1.99, 1.72, zc-.18); w = 150/zc; s += clip(d, D([(X-w*.1, Y-900/zc), (X+w*2.6, Y-900/zc), (X+w*1.2, Y+900/zc), (X-w*1.6, Y+900/zc)], V, .25+.55*ouv)+D([(X+w*.7, Y-900/zc), (X+w*1.7, Y-900/zc), (X+w*.2, Y+900/zc), (X-w*.8, Y+900/zc)], VP, .2+.6*ouv))
        s += D([c(-2, .92, zc+.8), c(-2, .92, zc-.62), c(-1.62, .92, zc-.62), c(-1.62, .92, zc+.8)], AC)+D([c(-1.62, .92, zc+.8), c(-1.62, .92, zc-.62), c(-1.62, .84, zc-.62), c(-1.62, .84, zc+.8)], AF)
        for dz, hh, cc in ((.45, .30, VS), (.12, .2, A), (-.2, .36, VN), (-.42, .17, IO)):
            bx, by = c(-1.76, .92, zc+dz); u = 900/(zc+dz); s += S([(bx-.05*u, by, 1), (bx-.055*u, by-hh*.6*u), (bx-.02*u, by-hh*.76*u), (bx-.02*u, by-hh*u, 1), (bx+.02*u, by-hh*u, 1), (bx+.02*u, by-hh*.76*u), (bx+.055*u, by-hh*.6*u), (bx+.05*u, by, 1)], cc, n=4)+tr(f'M{bx+.035*u:.1f} {by-.03*u:.1f}V{by-hh*.58*u:.1f}', VP, max(1.5, .012*u))
    # les globes, éteints, qui accrochent la lumière du fond
    s += COU('globes')
    for zc in (6.2, 4.7, 3.5, 2.6):
        x, y = c(0, 2.35, zc); r = 118/zc; s += tr(f'M{x:.1f} {y:.1f}L{c(0, 3.1, zc)[0]:.1f} {c(0, 3.1, zc)[1]:.1f}', '#3a2417', max(2, 14/zc))+el(x, y, r, r, '#2a3a14')+S([(x-r*.9, y+r*.3), (x-r*.4, y+r*.9), (x+r*.4, y+r*.9), (x+r*.9, y+r*.3), (x+r*.3, y+r*.6), (x-r*.3, y+r*.6)], VP)
    # à droite, le lambris, la patère et des chapeaux qui attendent
    s += D([c(1.99, 1.0, Zf), c(1.99, 1.0, .9), c(1.99, .93, .9), c(1.99, .93, Zf)], '#4a2716')+D([c(1.99, 1.92, 8), c(1.99, 1.92, 2.4), c(1.99, 1.82, 2.4), c(1.99, 1.82, 8)], '#5a2c14')
    for q in range(16): zc = 9.4*.87**q; s += tr('M%.1f %.1fL%.1f %.1f' % (*c(1.99, .93, zc), *c(1.99, 0, zc)), '#2c1b12', max(2, 18/zc))
    for zc, ty in ((7.0, 'feutre'), (5.2, 'beret'), (4.0, 'feutre')): x, y = c(1.88, 1.93, zc); s += au(x-6, y, 4.4/zc, g('translate(-3 -2)', chapeau(ty, V))+chapeau(ty, '#0b0806'))
    # l'ombre : sa silhouette couchée au sol, étirée vers nous
    s += COU('elle')
    if zz <= Zf-.05:
        L_ = rampe(0, 1, (Zf-.05-zz)/max(.01, Zf-.05-zq)); s += D([(fx-24, fy+2), (fx+24, fy+2), (mix(fx+30, 670, L_), mix(fy+30, 1400, L_)), (mix(fx-30, 440, L_), mix(fy+30, 1400, L_))], '#0f190a', .92*L_)+qui
    # les rais, puis le grand fauteuil noir au premier plan
    s += COU('air'); s += D([(x0, y0+40), (x1, y0+20), (1240, 1400), (-160, 1400)], I, .10*ouv)+D([(x0+10, y0+10), (x1-10, y0+10), (960, 1400), (120, 1400)], VP, .09*ouv)+D([(x0+20, y0+80), (x0+70, y0+60), (420, 1400), (120, 1400)], I, .09*ouv)+D([(x1-40, y0+60), (x1-8, y0+60), (1000, 1400), (800, 1400)], I, .08*ouv)+poussiere(70, (200, 330, 950, 1080), I)
    def f(col):
        k = col or DN; return S([(-150, 400, 1), (-176, 120), (-206, -60), (-196, -250), (-120, -330), (0, -350), (120, -330), (196, -250), (206, -60), (176, 120), (150, 400, 1)], k)+S([(-92, -372), (-104, -430), (-60, -470), (0, -480), (60, -470), (104, -430), (92, -372), (0, -352)], k)+tr('M-46 -380V-320M46 -380V-320', k, 18)+S([(-190, 60, 1), (-300, 56), (-324, 92), (-300, 128), (-180, 124, 1)], k)+S([(190, 60, 1), (300, 56), (324, 92), (300, 128), (180, 124, 1)], k)
    s += COU('fauteuil'); s += au(232, 1200, 1.02, g('translate(7 -6)', f(VP))+g('translate(3 -3)', f(V))+f(None)+''.join(el(x, y, 7, 7, '#3a2417') for x, y in ((-90, -230), (0, -250), (90, -230), (-110, -110), (0, -130), (110, -110), (-100, 10), (0, -6), (100, 10)))+tr('M-90 -230L0 -130L90 -230M-110 -110L0 -6L110 -110M0 -250L-110 -110M0 -250L110 -110M0 -130L-100 10M0 -130L100 10', '#21150e', 5))
    return s

# ------------------------------------------------------------ 14 : sept étoiles comme des vitraux
JT = ['#ffd83a', '#f5c518', '#dba40f', '#b97f0c', '#ffe680']
def etoile_v(t=0., os='#1a1206'):
    """Papier tendu, éclairé par derrière : chaque facette a son jaune."""
    r = 100; q = r/math.sqrt(3); s = ''; H_ = [(q*math.cos(math.pi/3*i), q*math.sin(math.pi/3*i)) for i in range(6)]; T_ = [(r*math.cos(math.pi/3*i+math.pi/6), r*math.sin(math.pi/3*i+math.pi/6)) for i in range(6)]
    for i in range(6): s += D([(0, 0), H_[i], H_[(i+1) % 6]], JT[(4, 0, 1, 2, 1, 0)[i]])+D([H_[i], T_[i], H_[(i+1) % 6]], JT[(1, 3, 2, 3, 1, 0)[i]])
    s += ''.join(tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in T_[z::2])+'Z', os, 4.5) for z in (0, 1))+''.join(tr(f'M0 0L{x:.1f} {y:.1f}', os, 2.4) for x, y in H_)
    return s+el(0, 0, 7, 7, os)
def etoiles7(haut=None, etat=None, c0=(560, 1105), passe=1., ctrl=None):
    """etat(i, x, y, k, r) déplace une étoile ; c0 : la main ; passe : 0, les fils nus du plan 13 ; 1, ceux du 14."""
    s = fond('#070604')
    E_ = [(300, 330, 3.0, -9), (835, 215, 2.05, 13), (900, 610, 1.5, -12), (140, 745, 1.3, 16), (585, 640, 1.15, 5), (735, 850, .74, -8), (385, 895, .66, 10)]
    # de grands nuages, dont le ventre prend le jaune
    s += COU('nuages')
    for x, y, w, h, gr in ((820, 470, 900, 150, 1), (170, 600, 820, 130, 5), (900, 780, 760, 90, 3), (250, 1000, 900, 70, 4), (640, 70, 1100, 120, 7)):
        R = random.Random(gr); P = [(x-w/2+w*i/9, y-h*(.25+.75*math.sin(math.pi*i/9))*R.uniform(.7, 1.15)) for i in range(10)]
        s += S(P+[(x+w*.42, y+h*.18), (x, y+h*.28), (x-w*.4, y+h*.16)], '#14100a')+S([(a, b+h*.34) for a, b in P]+[(x+w*.42, y+h*.18), (x, y+h*.28), (x-w*.4, y+h*.16)], '#2a1f0c')+S([(x-w*.34, y+h*.1), (x-w*.05, y+h*.02), (x+w*.33, y+h*.1), (x, y+h*.25)], '#5a420f', .9)
    E_ = [(x+onde(1.5, i*1.3, 20), y+onde(1.8, i*2.1, 18)-(haut(i) if haut else 0), k, r+onde(1.3, i*1.9, 10)) for i, (x, y, k, r) in enumerate(E_)]
    if etat: E_ = [etat(i, *q) for i, q in enumerate(E_)]
    s += COU('halos')
    for x, y, k, r in E_: s += halo(x, y, 178*k, '#f5c518', 4, .035, 1, round(k*100))
    for ie, (x, y, k, r, num) in enumerate(sorted(((*q, i) for i, q in enumerate(E_)), key=lambda e: e[2])):
        s += COU(f'e{ie}')
        Q0 = ctrl(num) if ctrl else (0, 0); Q1 = (mix(Q0[0], mix(x, c0[0], .35)-(c0[0]-x)*.10, passe), mix(Q0[1], mix(y, c0[1], .62), passe)); B = lambda u: tuple((1-u)**2*a+2*u*(1-u)*b+u*u*d for a, b, d in zip((x, y), Q1, c0))
        s += tr(f'M{x} {y}Q{Q1[0]:.0f} {Q1[1]:.0f} {c0[0]:.1f} {c0[1]:.1f}', teinte(JT[1], '#e9d9a0', passe), mix(6, 1.6+k*.9, passe))
        u0 = 0
        while math.dist(B(u0), (x, y)) < 122*k and u0 < .8: u0 += .01
        for j in range(3): bx, by = B(min(.93, u0+.075*j)); s += au(bx, by, .30*k**.8, D([(0, 0), (-40, -20), (-36, 24)], JT[2])+D([(0, 0), (40, -20), (36, 24)], JT[3])+el(0, 0, 7, 7, JT[4]), 14*(-1)**j)
        s += au(x, y, k, etoile_v(), r)
    # la colline, l'homme, le village dont les toits reçoivent la lumière
    s += COU('colline'); s += S([(-20, 1130, 1), (200, 1090), (470, 1112), (560, 1098), (660, 1116), (900, 1080), (1100, 1120, 1), (1100, 1400, 1), (-20, 1400, 1)], '#0f0c07')
    for i, (x, w, h) in enumerate(((40, 120, 84), (150, 96, 116), (246, 104, 78), (800, 112, 84), (896, 92, 124), (980, 116, 80), (1070, 100, 104))):
        z_ = 1 if x < 560 else -1; s += D([(x-w/2, 1160), (x-w/2, 1160-h*.52), (x+w/2, 1160-h*.52), (x+w/2, 1160)], '#17110a')+D([(x-w*.58, 1160-h*.5), (x-w*.34, 1160-h), (x+w*.34, 1160-h), (x+w*.58, 1160-h*.5)], '#6e4f10')+D([(x-w*.58, 1160-h*.5), (x-w*.34, 1160-h), (x+w*.05*z_, 1160-h), (x-w*.12, 1160-h*.5)] if z_ < 0 else [(x+w*.58, 1160-h*.5), (x+w*.34, 1160-h), (x-w*.05, 1160-h), (x+w*.12, 1160-h*.5)], '#a87a14')+bloc(x-w*.26, 1160-h*1.2, w*.12, h*.32, '#17110a')
    s += D([(684, 1160), (684, 1040), (740, 1040), (740, 1160)], '#17110a')+D([(676, 1044), (712, 930), (748, 1044)], '#6e4f10')+D([(676, 1044), (712, 930), (712, 1044)], '#a87a14')+tr('M712 934V906M704 916H720', '#a87a14', 4)
    s += COU('butte'); s += S([(-20, 1170, 1), (300, 1140), (560, 1104), (820, 1148), (1100, 1168, 1), (1100, 1400, 1), (-20, 1400, 1)], '#050403')
    return s+COU('lui')+au(556, 1112, .92, facteur_n(JT[1], '#050403', 2.2))+herbe(1140, 1240, '#2a1f0c', 60, 4, 26)

# ------------------------------------------------------------ 30 : l'église, la lumière du vitrail tombe jusqu'à nous
VT = [V, VP, I, VS, AC, A, '#5f8a1c', BL, VP, V]
def rosace(cx, cy, r, plomb=DN):
    """Le vitrail : des oiseaux et des losanges, comme les cerfs-volants des Fleury."""
    R = random.Random(8); s = el(cx, cy, r*1.12, r*1.12, '#5a2c14')+el(cx, cy, r*1.06, r*1.06, AC)+el(cx, cy, r, r, plomb)
    P_ = lambda q, a: (cx+q*r*math.cos(a), cy+q*r*math.sin(a))
    for n, a0, a1, k in ((24, .80, .97, 0), (12, .52, .78, 1), (12, .27, .50, 2)):
        for i in range(n):
            t0, t1 = 2*math.pi*i/n+.02, 2*math.pi*(i+1)/n-.02; m = (t0+t1)/2
            if k == 1: s += D([P_(a0, m), P_(.65, t0), P_(a1, m), P_(.65, t1)], VT[(i*3) % 5])+D([P_(a0, t0), P_(a0, m), P_(.65, t0)], VT[(i+5) % 10])+D([P_(a1, t0), P_(a1, m), P_(.65, t0)], VT[(i*7+2) % 10])+D([P_(a1, t1), P_(a1, m), P_(.65, t1)], VT[(i*7+4) % 10])
            else: s += D([P_(a0, t0), P_(a0, t1), P_(a1, t1), P_(a1, t0)], VT[(i*(3 if k else 7)+k) % 10])
            s += tr(f'M{P_(a0, t0)[0]:.1f} {P_(a0, t0)[1]:.1f}L{P_(a1, t0)[0]:.1f} {P_(a1, t0)[1]:.1f}', plomb, 5)
    return s+''.join(el(cx, cy, r*q, r*q, 'none', plomb, 7) for q in (.51, .79))+el(cx, cy, r*.26, r*.26, I)+au(cx, cy+4, r*.0019, oiseau(V, VS, plomb))
def eglise():
    s = fond(DN); cx = 540; c = Cam(cx, 640, 620, 1.5)
    # travées : du plus proche, presque noir, au plus lointain, chaud
    ton = ['#120c09', '#1b110c', '#26160e', '#351d11', '#4a2716', '#633418']
    for i, z in enumerate((1.5, 2.15, 3.0, 4.1, 5.5, 7.2)):
        w = 1.86; A0 = c(-w, 0, z); A1 = c(-w, 3.1, z); T = c(0, 6.1, z); B1 = c(w, 3.1, z); B0 = c(w, 0, z); k = 620/z
        d = f'M-20 -20H1100V1420H-20ZM{A0[0]:.1f} {A0[1]:.1f}L{A1[0]:.1f} {A1[1]:.1f}Q{A1[0]+.05*k:.1f} {mix(A1[1], T[1], .72):.1f} {T[0]:.1f} {T[1]:.1f}Q{B1[0]-.05*k:.1f} {mix(B1[1], T[1], .72):.1f} {B1[0]:.1f} {B1[1]:.1f}L{B0[0]:.1f} {B0[1]:.1f}L{c(w, 0, 1.0)[0]:.1f} 1420L{c(-w, 0, 1.0)[0]:.1f} 1420Z'
        ST.append((z, d, ton[i], A0, A1, B0, B1, T, k))
    mur = fond('#7a411c')+rosace(cx, 372, 172)
    for x in (-1.0, 0, 1.0):
        a, b = c(x-.34, .9, 8.6), c(x+.34, 2.5, 8.6); mx = (a[0]+b[0])/2; dd = f'M{a[0]:.1f} {a[1]:.1f}V{b[1]:.1f}Q{a[0]:.1f} {b[1]-26:.1f} {mx:.1f} {b[1]-46:.1f}Q{b[0]:.1f} {b[1]-26:.1f} {b[0]:.1f} {b[1]:.1f}V{a[1]:.1f}Z'
        s_ = ''.join(bloc(a[0]+(q % 3)*17, b[1]-50+(q//3)*22, 16, 21, VT[(q*3+int(x*4)) % 10], a=0) for q in range(19)); mur += p(dd, DN)+clip(dd, s_)+tr(dd, AC, 5)
    s = COU('mur')+mur
    # le dallage, avec la rosace qui s'y couche en taches de couleur
    R = random.Random(5); sol = ''
    for j in range(17):
        z0 = 1.35*1.115**j; z1 = z0*1.115
        for i in range(12):
            x0 = -1.86+i*.31; mx, mz = x0+.155, (z0+z1)/2; e = math.hypot(mx/ .98, (mz-3.0)/1.7); base = ('#2a180f', '#20120b')[(i+j) % 2]
            col = base if e > 1 else (VT[(i*3+j*7) % 10] if e < .86 else AC); sol += D([c(x0+.008, 0, z0*1.004), c(x0+.302, 0, z0*1.004), c(x0+.302, 0, z1), c(x0+.008, 0, z1)], col)
            if e < 1: sol += D([c(x0+.008, 0, z0*1.004), c(x0+.302, 0, z0*1.004), c(x0+.302, 0, z1), c(x0+.008, 0, z1)], DN, .10+.5*e**3)
    s += COU('sol'); s += sol
    for z, d, t, A0, A1, B0, B1, T, k in ST[::-1]:
        s += COU(f'n{int(z*10)}')
        s += f'<path d="{d}" fill="{t}" fill-rule="evenodd"/>'
        for z_, (a, b) in ((1, (A0, A1)), (-1, (B0, B1))):                     # colonnettes et chapiteaux
            for q, lum in ((0, teinte(t, V, .42)), (.10, teinte(t, DN, .5)), (.20, teinte(t, V, .16)), (.31, teinte(t, DN, .45))): s += tr(f'M{a[0]-z_*q*k:.1f} {a[1]:.1f}V{b[1]:.1f}', lum, max(2, .035*k))
            s += D([(b[0]+z_*.05*k, b[1]), (b[0]+z_*.02*k, b[1]+.12*k), (b[0]-z_*.42*k, b[1]+.12*k), (b[0]-z_*.5*k, b[1])], teinte(t, AC, .3))
        q = d.split('Z', 1)[1].split(f'L{B0[0]:.1f} {B0[1]:.1f}')[0]; s += tr(q, teinte(t, V, .35), max(2, .03*k))
    ST.clear()
    # les bancs, en masses, et des dos qui attendent
    for z in (4.6, 3.6, 2.85, 2.25, 1.8):
        s += COU(f'banc{int(z*10)}')
        for g_ in (1, -1):
            a, b = c(g_*.78, .0, z), c(g_*2.3, .86, z); k = 620/z; X0, X1 = sorted((a[0], b[0])); s += bloc(X0, b[1], X1-X0, a[1]-b[1], '#0f0a07', a=1)+bloc(X0, b[1]-.03*k, X1-X0, .05*k, teinte('#3a2012', AC, .5 if z > 2.5 else .15), a=1)
            s += S([(a[0]-g_*.03*k, a[1], 1), (a[0]-g_*.05*k, b[1]-.02*k), (a[0], b[1]-.13*k), (a[0]+g_*.08*k, b[1]-.02*k), (a[0]+g_*.08*k, a[1], 1)], '#1d110a')+tr(f'M{a[0]-g_*.05*k:.1f} {mix(a[1], b[1], .1):.1f}V{b[1]:.1f}', '#5f8a1c' if z > 2.5 else VS, max(2, .010*k))
    # les rais de couleur, de la rosace au sol
    s += COU('rais')
    for a, w0, x1, w1, cc, o in ((-120, 26, 60, 110, V, .17), (-75, 18, 250, 80, BL, .15), (-30, 18, 400, 70, I, .13), (15, 18, 560, 70, VP, .16), (60, 18, 720, 80, AC, .20), (115, 26, 960, 110, V, .16)): s += D([(cx+a-w0, 372), (cx+a+w0, 372), (x1+w1+onde(.7, a, 26), 1400), (x1-w1+onde(.7, a, 26), 1400)], cc, o)
    R = random.Random(9)
    for z_, x_ in ((3.0, -1.86), (3.0, 1.86), (2.15, -1.86), (2.15, 1.86)):          # des éclats de couleur sur les piliers
        for q in range(11): px, py = c(x_, R.uniform(.9, 3.0), z_); k = 620/z_; px += (-1 if x_ < 0 else 1)*R.uniform(.03, .28)*k; s += D([(px-9, py), (px, py-15), (px+9, py+2), (px-1, py+17)], VT[(q*3) % 10], .75)
    s += COU('air'); s += poussiere(110, (180, 420, 900, 1180), I, 3)
    # eux, minuscules
    x, y = c(0, 0, 3.55); s += COU('eux')+ __import__('planches').ombre(x-44, y, 26, 420, 1400, 80, DN, .72)+__import__('planches').ombre(x+40, y, 26, 640, 1400, 80, DN, .72)+au(x-44, y, 1.72, ludo_n(VP, DN))+au(x+40, y, 1.62, lila_r(I, IO, DN, VP, 0))
    return s
ST = []

PLANCHES = [('1-2', salon), ('14', etoiles7), ('30', eglise)]
if __name__ == '__main__':
    import cv2, os
    os.chdir(Path(__file__).resolve().parents[3]); from scene import matiere_lecteur
    M_ = matiere_lecteur(); Path('out/gary').mkdir(parents=True, exist_ok=True); L = []
    for n, f in PLANCHES: im = M_(cv2.cvtColor(image(f()), cv2.COLOR_RGB2BGR), 0); cv2.imwrite(f'out/gary/L{n}.jpg', im, [1, 95]); L.append(cv2.resize(im, (810, 1020), interpolation=cv2.INTER_AREA))
    cv2.imwrite(sys.argv[1], cv2.copyMakeBorder(np.vstack([np.hstack([cv2.copyMakeBorder(x, 8, 8, 8, 8, 0, value=(221, 238, 244)) for x in L[i:i+2]]) for i in (0,)]), 8, 8, 8, 8, 0, value=(221, 238, 244)), [1, 92])
