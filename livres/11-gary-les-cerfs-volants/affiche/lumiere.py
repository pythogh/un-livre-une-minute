"""Seconde direction : la lumière traverse (vitre, papier, feuillage, vitrail). Cadre sombre, fuite vers le clair, figure minuscule."""
from commun import *
from fixes1 import fontaine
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
    R = random.Random(graine); a, b, d, e = zone; return ''.join(el(R.uniform(a, d), R.uniform(b, e), q, q, c, op=op*R.uniform(.4, 1)) for q in (R.uniform(*r) for _ in range(n)))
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
def salon(ouv=1.):
    c = Cam(540, 520, 900, 1.45); s = fond(DN); Zf = 9.6
    # plafond et murs, planches qui filent vers la porte
    s += D([c(-2, 3.1, Zf), c(2, 3.1, Zf), c(2, 3.1, 1), c(-2, 3.1, 1)], '#1a120d')+D([c(-2, 0, Zf), c(-2, 3.1, Zf), c(-2, 3.1, .8), c(-2, 0, .8)], '#22160f')+D([c(2, 0, Zf), c(2, 3.1, Zf), c(2, 3.1, .8), c(2, 0, .8)], '#150e0a')
    z = Zf
    while z > 1.6: s += D([c(-2, 3.1, z), c(2, 3.1, z), c(2, 2.92, z), c(-2, 2.92, z)], '#2c1b12')+D([c(-2, 3.1, z), c(-2, 1.0, z), c(-2, 1.0, z*.985), c(-2, 3.1, z*.985)], '#1a110c'); z *= .84
    # le carrelage : chaque carreau prend ou non la lumière de la porte
    xs = [-2+i*.4 for i in range(11)]; zs = [1.25+.4*j for j in range(22)]
    for j, z0 in enumerate(zs):
        for i, x0 in enumerate(xs[:-1]):
            z1 = min(z0+.4, Zf); mx, mz = x0+.2, (z0+z1)/2; l = .52+.115*(Zf-mz); q = abs(mx)/(l*mix(.45, 1, ouv)); cl = (i+j) % 2
            col = (I, V) if q < .55 else (VP, '#6f9a1a') if q < 1 else (V, VS) if q < 1.22 else ('#3a2417', '#17100c')
            if mz > 7 and q >= 1: col = ('#4a2d1c', '#1d130d')
            s += D([c(x0+.012, 0, z0+.012), c(x0+.388, 0, z0+.012), c(x0+.388, 0, z1), c(x0+.012, 0, z1)], col[0] if cl else col[1])
    # le mur du fond et la porte grande ouverte sur le village
    s += D([c(-2, 0, Zf), c(2, 0, Zf), c(2, 3.1, Zf), c(-2, 3.1, Zf)], AF); a, b = c(-.62, 0, Zf), c(.62, 2.42, Zf); x0, y1, x1, y0 = a[0], a[1], b[0], b[1]
    s += halo((x0+x1)/2, (y0+y1)/2, 330, VP, 6, .07, 1.05)
    vil = bloc(x0, y0, x1-x0, y1-y0, I)+S([(x0, y0+90), (x0+40, y0+76), (x1, y0+96, 1), (x1, y0+112, 1), (x0+30, y0+104)], VP)+au((x0+x1)/2+18, y1-26, .16, village(0, 1, V, VS, None, None, 0))+bloc(x0, y1-28, x1-x0, 28, VP)
    s += clip(f'M{x0} {y1}V{y0}H{x1}V{y1}Z', vil)+tr(f'M{x0-4} {y1}V{y0-4}H{x1+4}V{y1}', AC, 9)
    # le battant ouvert, sur la gauche, avec son chant
    p0, p1, p2, p3 = c(-.62, 0, Zf), c(-.62, 2.42, Zf), c(mix(.62, -1.2, ouv), 2.42, mix(Zf, 7.9, ouv)), c(mix(.62, -1.2, ouv), 0, mix(Zf, 7.9, ouv)); s += D([p0, p1, p2, p3], '#5a2c14')
    m = lambda u, v: (mix(mix(p0[0], p3[0], u), mix(p1[0], p2[0], u), v), mix(mix(p0[1], p3[1], u), mix(p1[1], p2[1], u), v)); s += D([m(.18, .5), m(.84, .5), m(.84, .92), m(.18, .92)], VP)+D([m(.5, .5), m(.84, .5), m(.84, .92), m(.7, .92)], V)+tr(f'M{p2[0]:.1f} {p2[1]:.1f}L{p3[0]:.1f} {p3[1]:.1f}', AC, 7)
    # les miroirs ovales, mur de gauche, qui prennent tour à tour la lumière
    for k, zc in enumerate((7.1, 5.3, 3.75, 2.55)):
        def ov(r, q=1.): return [c(-1.99, 1.72+.62*r*math.sin(t*math.pi/12), zc-(.62*r*zc**.25*math.cos(t*math.pi/12))*q) for t in range(24)]
        s += D(lissage(ov(1.18), 4), AC)+D(lissage(ov(1.06), 4), '#5a2c14')+D(lissage(ov(.96), 4), '#0e1a0a'); d = poly(lissage(ov(.96), 4))
        X, Y = c(-1.99, 1.72, zc-.18); w = 150/zc; s += clip(d, D([(X-w*.1, Y-900/zc), (X+w*2.6, Y-900/zc), (X+w*1.2, Y+900/zc), (X-w*1.6, Y+900/zc)], V)+D([(X+w*.7, Y-900/zc), (X+w*1.7, Y-900/zc), (X+w*.2, Y+900/zc), (X-w*.8, Y+900/zc)], VP))
        s += D([c(-2, .92, zc+.8), c(-2, .92, zc-.62), c(-1.62, .92, zc-.62), c(-1.62, .92, zc+.8)], AC)+D([c(-1.62, .92, zc+.8), c(-1.62, .92, zc-.62), c(-1.62, .84, zc-.62), c(-1.62, .84, zc+.8)], AF)
        for dz, hh, cc in ((.45, .30, VS), (.12, .2, A), (-.2, .36, VN), (-.42, .17, IO)):
            bx, by = c(-1.76, .92, zc+dz); u = 900/(zc+dz); s += S([(bx-.05*u, by, 1), (bx-.055*u, by-hh*.6*u), (bx-.02*u, by-hh*.76*u), (bx-.02*u, by-hh*u, 1), (bx+.02*u, by-hh*u, 1), (bx+.02*u, by-hh*.76*u), (bx+.055*u, by-hh*.6*u), (bx+.05*u, by, 1)], cc, n=4)+tr(f'M{bx+.035*u:.1f} {by-.03*u:.1f}V{by-hh*.58*u:.1f}', VP, max(1.5, .012*u))
    # les globes, éteints, qui accrochent la lumière du fond
    for zc in (7.4, 5.4, 3.9, 2.8):
        x, y = c(0, 2.35, zc); r = 118/zc; s += tr(f'M{x:.1f} {y:.1f}L{c(0, 3.1, zc)[0]:.1f} {c(0, 3.1, zc)[1]:.1f}', '#3a2417', max(2, 14/zc))+el(x, y, r, r, '#2a3a14')+S([(x-r*.9, y+r*.3), (x-r*.4, y+r*.9), (x+r*.4, y+r*.9), (x+r*.9, y+r*.3), (x+r*.3, y+r*.6), (x-r*.3, y+r*.6)], VP)
    # à droite, le lambris, la patère et des chapeaux qui attendent
    s += D([c(1.99, 1.0, Zf), c(1.99, 1.0, .9), c(1.99, .93, .9), c(1.99, .93, Zf)], '#4a2716')+D([c(1.99, 1.92, 8), c(1.99, 1.92, 2.4), c(1.99, 1.82, 2.4), c(1.99, 1.82, 8)], '#5a2c14')
    for q in range(16): zc = 9.4*.87**q; s += tr('M%.1f %.1fL%.1f %.1f' % (*c(1.99, .93, zc), *c(1.99, 0, zc)), '#2c1b12', max(2, 18/zc))
    for zc, ty in ((7.0, 'feutre'), (5.2, 'beret'), (4.0, 'feutre')): x, y = c(1.88, 1.93, zc); s += au(x-6, y, 4.4/zc, g('translate(-3 -2)', chapeau(ty, V))+chapeau(ty, '#0b0806'))
    # elle, dans la lumière, et son ombre qui vient jusqu'à nous
    fx, fy = c(0, 0, 8.7); g0 = fy+4
    if ouv < .5:
        s += clip(poly([m(.18, .5), m(.84, .5), m(.84, .92), m(.18, .92)]), fond(VP)+au(fx, g0, 1.46, lila_r('#5f8a1c', VS, VN, VN, 1)))
    # l'ombre : sa silhouette couchée au sol, étirée vers nous
    if ouv >= .5:
        OM = [(0, 12), (.06, 30), (.14, 47), (.30, 40), (.44, 30), (.56, 44), (.66, 58), (.72, 50), (.755, 20), (.79, 20), (.83, 38), (.90, 44), (.965, 30), (1, 0)]
        q = lambda v, w: (mix(fx, 548, v)+w, mix(fy+2, 1075, v**1.15)); s += D(lissage([q(v, w) for v, w in OM]+[q(v, -w) for v, w in OM[::-1]], 6), '#16240c', .92)
        s += au(fx, g0, 1.46, lila_r('#ddd2b4', '#8a7f5e', '#14100b', I, 1))
    # les rais, puis le grand fauteuil noir au premier plan
    s += D([(x0, y0+40), (x1, y0+20), (1040, 1400), (40, 1400)], I, .07*ouv)+D([(x0+20, y0+80), (x0+70, y0+60), (420, 1400), (120, 1400)], I, .09*ouv)+D([(x1-40, y0+60), (x1-8, y0+60), (1000, 1400), (800, 1400)], I, .08*ouv)+poussiere(70, (200, 330, 950, 1080), I)
    def f(col):
        k = col or DN; return S([(-150, 400, 1), (-176, 120), (-206, -60), (-196, -250), (-120, -330), (0, -350), (120, -330), (196, -250), (206, -60), (176, 120), (150, 400, 1)], k)+S([(-92, -372), (-104, -430), (-60, -470), (0, -480), (60, -470), (104, -430), (92, -372), (0, -352)], k)+tr('M-46 -380V-320M46 -380V-320', k, 18)+S([(-190, 60, 1), (-300, 56), (-324, 92), (-300, 128), (-180, 124, 1)], k)+S([(190, 60, 1), (300, 56), (324, 92), (300, 128), (180, 124, 1)], k)
    s += au(232, 1200, 1.02, g('translate(7 -6)', f(VP))+g('translate(3 -3)', f(V))+f(None)+''.join(el(x, y, 7, 7, '#3a2417') for x, y in ((-90, -230), (0, -250), (90, -230), (-110, -110), (0, -130), (110, -110), (-100, 10), (0, -6), (100, 10)))+tr('M-90 -230L0 -130L90 -230M-110 -110L0 -6L110 -110M0 -250L-110 -110M0 -250L110 -110M0 -130L-100 10M0 -130L100 10', '#21150e', 5))
    return s

# ------------------------------------------------------------ 14 : sept étoiles comme des vitraux
JT = ['#ffd83a', '#f5c518', '#dba40f', '#b97f0c', '#ffe680']
def etoile_v(t=0., os='#1a1206'):
    """Papier tendu, éclairé par derrière : chaque facette a son jaune."""
    r = 100; q = r/math.sqrt(3); s = ''; H_ = [(q*math.cos(math.pi/3*i), q*math.sin(math.pi/3*i)) for i in range(6)]; T_ = [(r*math.cos(math.pi/3*i+math.pi/6), r*math.sin(math.pi/3*i+math.pi/6)) for i in range(6)]
    for i in range(6): s += D([(0, 0), H_[i], H_[(i+1) % 6]], JT[(4, 0, 1, 2, 1, 0)[i]])+D([H_[i], T_[i], H_[(i+1) % 6]], JT[(1, 3, 2, 3, 1, 0)[i]])
    s += ''.join(tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in T_[z::2])+'Z', os, 4.5) for z in (0, 1))+''.join(tr(f'M0 0L{x:.1f} {y:.1f}', os, 2.4) for x, y in H_)
    return s+el(0, 0, 7, 7, os)
def etoiles7():
    s = fond('#070604'); c0 = (560, 1105)
    E_ = [(300, 330, 3.0, -9), (835, 215, 2.05, 13), (900, 610, 1.5, -12), (140, 745, 1.3, 16), (585, 640, 1.15, 5), (735, 850, .74, -8), (385, 895, .66, 10)]
    # de grands nuages, dont le ventre prend le jaune
    for x, y, w, h, gr in ((820, 470, 900, 150, 1), (170, 600, 820, 130, 5), (900, 780, 760, 90, 3), (250, 1000, 900, 70, 4), (640, 70, 1100, 120, 7)):
        R = random.Random(gr); P = [(x-w/2+w*i/9, y-h*(.25+.75*math.sin(math.pi*i/9))*R.uniform(.7, 1.15)) for i in range(10)]
        s += S(P+[(x+w*.42, y+h*.18), (x, y+h*.28), (x-w*.4, y+h*.16)], '#14100a')+S([(a, b+h*.34) for a, b in P]+[(x+w*.42, y+h*.18), (x, y+h*.28), (x-w*.4, y+h*.16)], '#2a1f0c')+S([(x-w*.34, y+h*.1), (x-w*.05, y+h*.02), (x+w*.33, y+h*.1), (x, y+h*.25)], '#5a420f', .9)
    for x, y, k, r in E_: s += halo(x, y, 178*k, '#f5c518', 4, .035, 1, int(x))
    for x, y, k, r in sorted(E_, key=lambda e: e[2]):
        Q1 = (mix(x, c0[0], .35)-(c0[0]-x)*.10, mix(y, c0[1], .62)); B = lambda u: tuple((1-u)**2*a+2*u*(1-u)*b+u*u*d for a, b, d in zip((x, y), Q1, c0))
        s += tr(f'M{x} {y}Q{Q1[0]:.0f} {Q1[1]:.0f} {c0[0]} {c0[1]}', '#e9d9a0', 1.6+k*.9)
        u0 = 0
        while math.dist(B(u0), (x, y)) < 122*k and u0 < .8: u0 += .01
        for j in range(3): bx, by = B(min(.93, u0+.075*j)); s += au(bx, by, .30*k**.8, D([(0, 0), (-40, -20), (-36, 24)], JT[2])+D([(0, 0), (40, -20), (36, 24)], JT[3])+el(0, 0, 7, 7, JT[4]), 14*(-1)**j)
        s += au(x, y, k, etoile_v(), r)
    # la colline, l'homme, le village dont les toits reçoivent la lumière
    s += S([(-20, 1130, 1), (200, 1090), (470, 1112), (560, 1098), (660, 1116), (900, 1080), (1100, 1120, 1), (1100, 1400, 1), (-20, 1400, 1)], '#0f0c07')
    for i, (x, w, h) in enumerate(((40, 120, 84), (150, 96, 116), (246, 104, 78), (800, 112, 84), (896, 92, 124), (980, 116, 80), (1070, 100, 104))):
        z_ = 1 if x < 560 else -1; s += D([(x-w/2, 1160), (x-w/2, 1160-h*.52), (x+w/2, 1160-h*.52), (x+w/2, 1160)], '#17110a')+D([(x-w*.58, 1160-h*.5), (x-w*.34, 1160-h), (x+w*.34, 1160-h), (x+w*.58, 1160-h*.5)], '#6e4f10')+D([(x-w*.58, 1160-h*.5), (x-w*.34, 1160-h), (x+w*.05*z_, 1160-h), (x-w*.12, 1160-h*.5)] if z_ < 0 else [(x+w*.58, 1160-h*.5), (x+w*.34, 1160-h), (x-w*.05, 1160-h), (x+w*.12, 1160-h*.5)], '#a87a14')+bloc(x-w*.26, 1160-h*1.2, w*.12, h*.32, '#17110a')
    s += D([(684, 1160), (684, 1040), (740, 1040), (740, 1160)], '#17110a')+D([(676, 1044), (712, 930), (748, 1044)], '#6e4f10')+D([(676, 1044), (712, 930), (712, 1044)], '#a87a14')+tr('M712 934V906M704 916H720', '#a87a14', 4)
    s += S([(-20, 1170, 1), (300, 1140), (560, 1104), (820, 1148), (1100, 1168, 1), (1100, 1400, 1), (-20, 1400, 1)], '#050403')+tr('M330 1136Q560 1072 800 1144', '#7a5a12', 4)
    return s+au(556, 1112, .92, facteur_n(JT[1], '#050403', 2.2))+herbe(1140, 1240, '#2a1f0c', 60, 4, 26)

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
        s_ = ''.join(bloc(a[0]+(q % 3)*17, b[1]-50+(q//3)*22, 16, 21, VT[(q*3+int(x*4)) % 10], a=0) for q in range(27)); mur += p(dd, DN)+clip(dd, s_)+tr(dd, AC, 5)
    s = mur
    # le dallage, avec la rosace qui s'y couche en taches de couleur
    R = random.Random(5); sol = ''
    for j in range(17):
        z0 = 1.35*1.115**j; z1 = z0*1.115
        for i in range(12):
            x0 = -1.86+i*.31; mx, mz = x0+.155, (z0+z1)/2; e = math.hypot(mx/ .98, (mz-3.0)/1.7); base = ('#2a180f', '#20120b')[(i+j) % 2]
            col = base if e > 1 else (VT[(i*3+j*7) % 10] if e < .86 else AC); sol += D([c(x0+.008, 0, z0*1.004), c(x0+.302, 0, z0*1.004), c(x0+.302, 0, z1), c(x0+.008, 0, z1)], col)
            if e < 1: sol += D([c(x0+.008, 0, z0*1.004), c(x0+.302, 0, z0*1.004), c(x0+.302, 0, z1), c(x0+.008, 0, z1)], DN, .10+.5*e**3)
    s += sol
    for z, d, t, A0, A1, B0, B1, T, k in ST[::-1]:
        s += f'<path d="{d}" fill="{t}" fill-rule="evenodd"/>'
        for z_, (a, b) in ((1, (A0, A1)), (-1, (B0, B1))):                     # colonnettes et chapiteaux
            for q, lum in ((0, teinte(t, V, .42)), (.10, teinte(t, DN, .5)), (.20, teinte(t, V, .16)), (.31, teinte(t, DN, .45))): s += tr(f'M{a[0]-z_*q*k:.1f} {a[1]:.1f}V{b[1]:.1f}', lum, max(2, .035*k))
            s += D([(b[0]+z_*.05*k, b[1]), (b[0]+z_*.02*k, b[1]+.12*k), (b[0]-z_*.42*k, b[1]+.12*k), (b[0]-z_*.5*k, b[1])], teinte(t, AC, .3))
        q = d.split('Z', 1)[1].split(f'L{B0[0]:.1f} {B0[1]:.1f}')[0]; s += tr(q, teinte(t, V, .35), max(2, .03*k))
    ST.clear()
    # les bancs, en masses, et des dos qui attendent
    for z in (4.6, 3.6, 2.85, 2.25, 1.8):
        for g_ in (1, -1):
            a, b = c(g_*.78, .0, z), c(g_*2.3, .86, z); k = 620/z; X0, X1 = sorted((a[0], b[0])); s += bloc(X0, b[1], X1-X0, a[1]-b[1], '#0f0a07', a=1)+bloc(X0, b[1]-.03*k, X1-X0, .05*k, teinte('#3a2012', AC, .5 if z > 2.5 else .15), a=1)
            s += S([(a[0]-g_*.03*k, a[1], 1), (a[0]-g_*.05*k, b[1]-.02*k), (a[0], b[1]-.13*k), (a[0]+g_*.08*k, b[1]-.02*k), (a[0]+g_*.08*k, a[1], 1)], '#1d110a')+tr(f'M{a[0]-g_*.05*k:.1f} {mix(a[1], b[1], .1):.1f}V{b[1]:.1f}', '#5f8a1c' if z > 2.5 else VS, max(2, .010*k))
    # les rais de couleur, de la rosace au sol
    for a, w0, x1, w1, cc, o in ((-120, 26, 60, 110, V, .17), (-75, 18, 250, 80, BL, .15), (-30, 18, 400, 70, I, .13), (15, 18, 560, 70, VP, .16), (60, 18, 720, 80, AC, .20), (115, 26, 960, 110, V, .16)): s += D([(cx+a-w0, 372), (cx+a+w0, 372), (x1+w1, 1400), (x1-w1, 1400)], cc, o)
    R = random.Random(9)
    for z_, x_ in ((3.0, -1.86), (3.0, 1.86), (2.15, -1.86), (2.15, 1.86)):          # des éclats de couleur sur les piliers
        for q in range(11): px, py = c(x_, R.uniform(.9, 3.0), z_); k = 620/z_; px += (-1 if x_ < 0 else 1)*R.uniform(.03, .28)*k; s += D([(px-9, py), (px, py-15), (px+9, py+2), (px-1, py+17)], VT[(q*3) % 10], .75)
    s += poussiere(110, (180, 420, 900, 1180), I, 3)
    # eux, minuscules
    x, y = c(0, 0, 3.55); s += D([(x-34, y), (x-6, y), (x-52, 1300), (x-190, 1290)], DN, .72)+D([(x+8, y), (x+40, y), (x+170, 1290), (x+36, 1300)], DN, .72)+au(x-24, y, 1.72, ludo_n(VP, DN))+au(x+27, y, 1.62, lila_r(I, IO, DN, VP, 0))
    return s
ST = []

# ------------------------------------------------------------ 27 : la place, vue du porche
def place_nuit():
    s = fond(VS); cx = 560; c = Cam(cx, 560, 760, 1.7)
    s += halo(cx+40, 250, 620, V, 7, .15)+halo(cx+40, 250, 300, VP, 5, .2)+el(cx+40, 250, 92, 92, I)
    for x, y, w, cc in ((250, 210, 520, VN), (900, 330, 460, VN), (700, 130, 420, '#1c4210')): s += nuage(x, y, w, cc)
    # les maisons se serrent en rond autour de la place, penchées
    T_ = [(-40, 640, 230, 520, 9), (130, 640, 180, 430, 6), (270, 636, 140, 350, 4), (380, 632, 112, 280, 2), (690, 632, 120, 290, -3), (800, 636, 150, 380, -5), (930, 640, 220, 500, -8)]
    for i, (x, y, w, h, pen) in enumerate(T_):
        t = VX if i in (0, 6) else '#0e2609' if i in (1, 5) else VN; m = '#0a1606'; e = h*math.sin(math.radians(pen)); P = lambda u, v: (x+w*u+e*v, y-h*v)
        s += D([P(0, 0), P(0, .7), P(1, .7), P(1, 0)], t)+D([P(-.07, .69), P(.2, 1.), P(.82, .98), P(1.07, .69)], m)+D([P(.62, .9), P(.62, 1.14), P(.76, 1.14), P(.76, .9)], m)+tr('M%.0f %.0fL%.0f %.0f' % (*P(1.05 if pen > 0 else -.05, .7), *P(.82 if pen > 0 else .2, .98)), V, 5)
        for a in (.16, .56):
            for b in (.12, .4): s += D([P(a, b), P(a, b+.17), P(a+.26, b+.17), P(a+.26, b)], BL if (i+int(a*10)+int(b*10)) % 3 == 0 else '#060d04')+tr('M%.0f %.0fL%.0f %.0f' % (*P(a+.13, b), *P(a+.13, b+.17)), t, 4)+D([P(a-.09, b-.01), P(a-.09, b+.18), P(a-.01, b+.18), P(a-.01, b-.01)], VS)+D([P(a+.27, b-.01), P(a+.27, b+.18), P(a+.35, b+.18), P(a+.35, b-.01)], VS)
    s += clocher(560, 640, 330, '#0e2609', '#0a1606')+tr('M523 442L558 272', V, 4)
    # le sol : pavés en arcs, un rond de lumière
    s += D([(-20, 636), (1100, 636), (1100, 1400), (-20, 1400)], '#0f2a08'); R = random.Random(4)
    for j in range(30):
        z0 = 1.3*1.075**j; z1 = z0*1.075
        for i in range(-12, 13):
            a = i*.27+(j % 2)*.135; mz = (z0+z1)/2; e = math.hypot(a/1.2, (mz-4.35)/1.75)
            if abs(a)*760/mz > 620: continue
            w = R.random(); q = (I if w < .35 else VP) if e < .55 else (VP if w < .3 else V) if e < .8 else ('#5f8a1c' if w < .6 else V) if e < 1.02 else (VS if w < .6 else '#5f8a1c') if e < 1.25 else ('#1a420d' if w < .5 else '#143609')
            (xa, ya), (xb, yb) = c(a-.125, 0, z0*1.006), c(a+.125, 0, z0*1.006); (xc, yc), (xd, yd) = c(a+.125, 0, z1), c(a-.125, 0, z1); m = .12*(xb-xa); s += S([(xa+m, ya), (xb-m, yb), (xb, mix(yb, yc, .4)), (xc-m, yc), (xd+m, yd), (xa, mix(ya, yd, .4))], q, n=3)
    s += au(300, 770, .82, fontaine(0, 0, 1, '#8aa05a', '#4d6a2c', '#0a1d08'))
    s += D([(cx+18, 250), (cx+66, 250), (cx+330, 860), (cx-280, 860)], I, .13)+D([(cx+30, 250), (cx+56, 250), (cx+190, 860), (cx-150, 860)], I, .12)
    # les guirlandes de la fête
    for a, b, d in (((-20, 300), (420, 470), (1100, 250)), ((-20, 190), (600, 420), (1100, 130))):
        s += tr(f'M{a[0]} {a[1]}Q{b[0]} {b[1]} {d[0]} {d[1]}', DN, 3)
        for i in range(17): u = (i+.5)/17; x = (1-u)**2*a[0]+2*u*(1-u)*b[0]+u*u*d[0]; y = (1-u)**2*a[1]+2*u*(1-u)*b[1]+u*u*d[1]; s += D([(x-17, y), (x+17, y+2), (x+R.uniform(-8, 8), y+40)], (IO, A, VN)[i % 3])
    # elle, son ombre, ses cheveux qui tombent dans la lumière
    s += D([(cx-34, 862), (cx+34, 862), (cx+96, 1180), (cx-150, 1190)], '#0a1d08', .85)
    s += au(cx, 868, 1.75, tr('M-20 0L-18 -52M20 0L18 -52M-14 -8V-50M14 -8V-50', AF, 4.4)+assise(I, IO, DN, 1, I)+tr('M-17 -50L-19 -84M17 -50L19 -84', A, 4)+S([(-20.4, -84, 1), (-20, -77, 1), (20, -77, 1), (20.4, -84, 1), (0, -86)], A)+S([(-19.6, -70, 1), (-19, -64.6, 1), (19, -64.6, 1), (19.6, -70, 1), (0, -71.4)], A))
    for i in range(15): x, y = R.gauss(cx, 120), R.uniform(500, 900); k = R.uniform(.12, .34); s += au(x, y, k, S([(0, -60), (18, -30), (6, 10), (24, 50), (8, 90, 1), (-2, 48), (-18, 8), (-10, -30)], BL), R.uniform(0, 360))
    s += poussiere(60, (330, 330, 800, 860), I, 7)
    # la foule en cercle, à contre-jour, chaque épaule prend un filet de lumière
    for n, (yb, k, ec, cc) in enumerate(((930, .8, 330, '#0c1f07'), (1050, 1.2, 270, '#080f05'), (1220, 1.9, 0, DN))):
        m = (9, 7, 5)[n]
        for g_ in (-1, 1):
            for i in range(m):
                x = cx+g_*(ec+i*92*k*(.86 if n < 2 else .98)+(40 if n == 2 else 0)*(1 if g_ > 0 else 1.6)); y = yb-(26*i if n == 0 else 12*i if n == 1 else -6*i)+R.uniform(-14, 14)
                if not -160 < x < 1240: continue
                ty = TYPES[(i*2+n+(g_ > 0)) % 9]; co = lambda q: S([(-15, 30), (15, 30), (50, 46), (66, 78), (72, 130, 1), (74, 900, 1), (-74, 900, 1), (-72, 130, 1), (-66, 78), (-50, 46)], q)
                s += au(x, y, k, g(f'translate({-g_*3.4} -2.6)', co(V if n < 2 else VP)+tete(ty, V if n < 2 else VP, V if n < 2 else VP))+co(cc)+tete(ty, cc, teinte(cc, AF, .5)))
    # le porche d'où l'on regarde
    d = 'M-20 -20H1100V1420H-20ZM70 1420V520Q90 90 560 40Q1010 90 1030 520V1420Z'; s += f'<path d="{d}" fill="{DN}" fill-rule="evenodd"/>'+tr('M70 1420V520Q90 90 560 40Q1010 90 1030 520V1420', VS, 7)
    for i in range(15):
        a = math.pi*(1+(i+.5)/15); x, y = 550+480*math.cos(a), 520+478*math.sin(a); s += tr(f'M{x:.0f} {y:.0f}L{550+650*math.cos(a):.0f} {520+640*math.sin(a):.0f}', '#23180f', 6)
    return s
PLANCHES = [('1-2', salon), ('14', etoiles7), ('27', place_nuit), ('30', eglise)]
if __name__ == '__main__':
    import cv2, os
    os.chdir(Path(__file__).resolve().parents[3]); from scene import matiere_lecteur
    M_ = matiere_lecteur(); Path('out/gary').mkdir(parents=True, exist_ok=True); L = []
    for n, f in PLANCHES: im = M_(cv2.cvtColor(image(f()), cv2.COLOR_RGB2BGR), 0); cv2.imwrite(f'out/gary/L{n}.jpg', im, [1, 95]); L.append(cv2.resize(im, (810, 1020), interpolation=cv2.INTER_AREA))
    cv2.imwrite(sys.argv[1], cv2.copyMakeBorder(np.vstack([np.hstack([cv2.copyMakeBorder(x, 8, 8, 8, 8, 0, value=(221, 238, 244)) for x in L[i:i+2]]) for i in (0, 2)]), 8, 8, 8, 8, 0, value=(221, 238, 244)), [1, 92])
