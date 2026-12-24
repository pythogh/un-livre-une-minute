"""Les 32 plans dans la direction validée : une lumière traverse quelque chose, tombe jusqu'à nous, et le reste s'enfonce dans le noir."""
from lumiere import *
from fixes1 import fraise, panier, avion, bouleau
from fixes2 import parachute, casquette_, tete_dos, oreilles, bol, chaise
VTV = [V, VP, I, VS, '#5f8a1c', BL, VP, V, VS, AC]
M = lambda *P: 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in P)
def ombre(x, y, w, x2, y2, w2, c=DN, op=.8): return D([(x-w, y), (x+w, y), (x2+w2, y2), (x2-w2, y2)], c, op)
def rais(x, y, L, c=I, op=.12, w=16, yb=1400): return ''.join(D([(x+dx-w, y), (x+dx+w, y), (xb+wb, yb), (xb-wb, yb)], c, op) for dx, xb, wb in L)
def pavage(c, zmin, zmax, col, pas=1.075, l=.27, bord=600, graine=4):
    R = random.Random(graine); s = ''; z0 = zmin; j = 0
    while z0 < zmax:
        z1 = z0*pas; n = int(bord/760*z1/l)+2
        for i in range(-n, n+1):
            a = i*l+(j % 2)*l/2; q = col(a, (z0+z1)/2, R)
            if not q: continue
            (xa, ya), (xb, yb), (xc, yc), (xd, yd) = c(a-l*.46, 0, z0*1.006), c(a+l*.46, 0, z0*1.006), c(a+l*.46, 0, z1), c(a-l*.46, 0, z1)
            if xb < -30 or xa > 1110: continue
            m = .12*(xb-xa); s += S([(xa+m, ya), (xb-m, yb), (xb, mix(yb, yc, .4)), (xc-m, yc), (xd+m, yd), (xa, mix(ya, yd, .4))], q, n=3)
        z0 = z1; j += 1
    return s
def boite(c, w, h, Zf, mur='#22160f', mur2='#170f0b', plaf='#1a120d', fnd=AF, poutre='#2c1b12', sol=None, l=.31, bois=1):
    """Une pièce tout en longueur ; sol(x, z, k) donne la couleur de chaque carreau."""
    s = fond(DN)+D([c(-w, h, Zf), c(w, h, Zf), c(w, h, .8), c(-w, h, .8)], plaf)+D([c(-w, 0, Zf), c(-w, h, Zf), c(-w, h, .7), c(-w, 0, .7)], mur)+D([c(w, 0, Zf), c(w, h, Zf), c(w, h, .7), c(w, 0, .7)], mur2)
    if bois:
        z = Zf
        while z > 1.4: s += D([c(-w, h, z), c(w, h, z), c(w, h-.18, z), c(-w, h-.18, z)], poutre)+D([c(-w, h, z), c(-w, 0, z), c(-w, 0, z*.975), c(-w, h, z*.975)], mur2)+D([c(w, h, z), c(w, 0, z), c(w, 0, z*.975), c(w, h, z*.975)], DN); z *= .82
    z0 = 1.05; j = 0
    while z0 < Zf:
        z1 = min(Zf, z0*1.1); n = round(2*w/l)
        for i in range(n): x0 = -w+i*2*w/n; s += D([c(x0+.008, 0, z0*1.004), c(x0+2*w/n-.008, 0, z0*1.004), c(x0+2*w/n-.008, 0, z1), c(x0+.008, 0, z1)], sol(x0+w/n, (z0+z1)/2, i+j))
        z0 = z1; j += 1
    return s+D([c(-w, 0, Zf), c(w, 0, Zf), c(w, h, Zf), c(-w, h, Zf)], fnd)
def oiseau_v(t=0., T=(I, VP, V, BL, AC, VS), os=DN):
    """Le cerf-volant oiseau en papier translucide : des facettes, comme un vitrail."""
    b = 9*math.sin(t*2.1); s = ''
    for z in (1, -1):
        P = [(z*8, -34), (z*46, -62-b*.6), (z*90, -66-b), (z*136, -54-b), (z*106, -18-b*.6), (z*76, -26), (z*62, 6), (z*36, -4), (z*14, 34)]
        for k, (a, d, e, f) in enumerate(((0, 1, 7, 8), (1, 6, 7, 7), (1, 2, 5, 6), (2, 4, 5, 5), (2, 3, 4, 4))): s += D([P[a], P[d], P[e], P[f]], T[(k+(z < 0)*2) % 6])
        s += tr(M(*P, P[0]), os, 5)+tr(M(P[1], P[7])+M(P[1], P[6])+M(P[2], P[5])+M(P[2], P[4]), os, 3.4)
    return s+S([(0, -84), (11, -64), (13, -20), (9, 42), (26, 100, 1), (0, 82, 1), (-26, 100, 1), (-9, 42), (-13, -20), (-11, -64)], os)+S([(0, -66), (5, -52), (5, -20), (0, 20), (-5, -20), (-5, -52)], T[1])
def feuille(x, y, r, a, c, op=1): return au(x, y, r, S([(0, -1.3, 1), (.55, -.3), (.4, .7), (0, 1.2, 1), (-.4, .7), (-.55, -.3)], c, op, 4), a)

# ------------------------------------------------------------ le sous-bois : une nef, le feuillage en guise de vitrail
def bois(cy=500, figs='', soleil=I, tons=('#7aa01c', '#4d7a18', VS, VN, VX), g_=3, near=1, lum=(I, VP, V)):
    R = random.Random(g_); s = fond(tons[1])+halo(540, cy, 640, V, 7, .16)+halo(540, cy, 380, VP, 5, .2)+el(540, cy, 128, 128, soleil)
    s += D([(-20, 800), (1100, 800), (1100, 1400), (-20, 1400)], VN)+S([(470, 800, 1), (610, 800, 1), (700, 1000), (930, 1400, 1), (150, 1400, 1), (380, 1000)], '#4d7a18')
    for i in range(150):                                                     # la lumière passe entre les feuilles et tache le chemin
        v = R.random()**.7; y = 806+590*v; w = 60+330*v; x = 540+R.gauss(0, .42)*w; k = 6+44*v; s += el(x, y, k*R.uniform(.6, 1.5), k*.30, lum[min(2, int(abs(x-540)/w*2.6))], op=R.uniform(.55, .95))
    for i in range(210):                                                     # le feuillage, facette par facette
        a = R.uniform(math.pi*.98, math.pi*2.02); q = R.uniform(150, 470); s += feuille(540+q*math.cos(a)*1.05, cy+q*math.sin(a), R.uniform(15, 34), R.uniform(0, 360), VTV[R.randrange(9 if q > 260 else 3)], .95)
    for n, (d, w, yb, m, t) in enumerate(((150, 22, 830, 3, tons[1]), (235, 38, 890, 3, tons[2]), (350, 62, 990, 2, tons[3]), (500, 110, 1150, 1, tons[4]))):
        for z in (-1, 1):
            for i in range(m):
                x = 540+z*(d+i*w*3.1+R.uniform(-10, 10)); L = z*(90+40*n)
                s += S([(x-w*.9, yb+8, 1), (x-w*.5, yb-w), (x-w*.42, cy+60), (x-w*.4-L*.3, 180), (x-w*.5-L, -40, 1), (x+w*.5-L, -40, 1), (x+w*.4-L*.3, 180), (x+w*.42, cy+60), (x+w*.55, yb-w), (x+w, yb+8, 1)], t)
                s += tr(f'M{x-z*w*.46:.0f} {yb-w*1.2:.0f}Q{x-z*w*.36:.0f} {cy+60} {x-z*w*.40-L*.32:.0f} 180', (VP, V, V, '#5f8a1c')[n], (3, 4, 5, 6)[n])+hachures(x+z*w*.05-w*.25, 260, x+z*w*.05+w*.35, yb-60, 3+n*2, teinte(t, DN, .45), 3, i+n*5)
        s += S([(-20, yb-26, 1), (540-d*1.15, yb-6), (540-d*.75, yb+26), (540-d*1.1, yb+90), (-20, yb+130, 1)], tons[min(4, n+1)])+S([(1100, yb-26, 1), (540+d*1.15, yb-6), (540+d*.75, yb+26), (540+d*1.1, yb+90), (1100, yb+130, 1)], tons[min(4, n+1)])
    s += rais(540, cy, ((-100, -60, 90), (-40, 230, 70), (10, 470, 60), (50, 720, 70), (110, 1130, 100)), I, .10)+figs+poussiere(80, (240, 340, 840, 1150), I, g_)
    if near:
        for i in range(74): z = R.choice((-1, 1)); a = R.random(); s += feuille(540+z*(560-a*300*(1-R.random()*.4)), -10+a*a*60+R.uniform(0, 330)*(1-a), R.uniform(38, 74), R.uniform(0, 360), DN if R.random() < .75 else VX)
        s += ''.join(feuille(R.choice((R.uniform(-20, 210), R.uniform(870, 1100))), R.uniform(1240, 1400), R.uniform(40, 80), R.uniform(-50, 50), DN) for _ in range(34))+herbe(1220, 1390, DN, 60, g_, 80)
    return s
# ------------------------------------------------------------ la rue de Cléry, bâtie comme l'église
def rue_nef(fan=1, lit=.35, veille=0, foule=0, figs='', ciel=V, soleil=I, nuit=0, dalle=None, sol_l=1.):
    c = Cam(540, 610, 760, 1.7); cf_ = Cam(540, 560, 760, 2.75); s = fond(VN if nuit else VS)+halo(540, 330, 560, ciel, 7, .10 if nuit else .2)+halo(540, 330, 300, VP, 5, .07 if nuit else .2)+el(540, 330, 96 if nuit else 116, 96 if nuit else 116, soleil)
    s += nuage(300, 200, 420, VN if nuit else '#4d7a18')+nuage(800, 440, 360, VN if nuit else '#4d7a18')+clocher(540, 700, 470, '#0e2609', VX)+tr('M487 420L537 178', V, 4)
    def col(a, z, R):
        e = abs(a)/(.75+.07*z); w = R.random()
        if fan and 2.0 < z < 8 and e < 1.05 and w < .62: return VT[int(abs(math.floor(a*2.2)*3+math.floor(z*1.3)*5)) % 10] if e < .9 else V
        if nuit: return ('#5f8a1c' if w < .3 else VS) if e < .35 else ('#1c4a0f' if w < .6 else '#163c0b') if e < .9 else ('#102c08' if w < .5 else '#0c2206')
        return (I if w < .2 else VP) if e < .5 else (V if w < .6 else VP) if e < .85 else ('#5f8a1c' if w < .6 else V) if e < 1.15 else (VS if w < .5 else '#1c4a0f') if e < 1.6 else '#143609'
    s += D([(-20, 740), (1100, 740), (1100, 1400), (-20, 1400)], '#0c2206')+pavage(c, 1.15, 9.5, dalle or col)
    R = random.Random(6); zs = [9.5, 7.4, 5.8, 4.5, 3.45, 2.6, 1.95, 1.4, .95]; T = [VS, '#1f4d10', '#183f0c', VN, '#0d280a', '#0a1f07', '#081805', DN]
    for i, (za, zb) in enumerate(zip(zs, zs[1:])):
        for z in (-1, 1):
            X = z*2.05; H_ = (4.3, 3.7, 4.8, 4.0, 4.6, 3.9, 4.7, 4.4)[(i+(z > 0)*3) % 8]; t = T[i]; Q = lambda u, v, d=0: c(X-z*d, v, za*(zb/za)**u)
            s += D([Q(0, 0), Q(0, H_), Q(1, H_), Q(1, 0)], t)+D([Q(0, H_), Q(1, H_), Q(1, H_, .22), Q(0, H_, .22)], teinte(t, DN, .5))+D([Q(0, H_), Q(0, H_+.9), Q(1, H_+.9), Q(1, H_)], teinte(t, DN, .35))
            s += tr(M(Q(0, 0), Q(0, H_), Q(0, H_, .22)), '#5f8a1c' if nuit else V, max(2, 11/za))
            for r in (.35, 1.75, 3.05):
                for u0, u1 in ((.14, .40), (.60, .86)):
                    o = R.random() < lit; P = [Q(u0, r), Q(u0, r+.92), Q(u1, r+.92), Q(u1, r)]; s += D(P, BL if o else teinte(t, DN, .75))
                    if o and veille:
                        x_ = (P[0][0]+P[2][0])/2; w_ = abs(P[2][0]-P[0][0]); hh = P[0][1]-P[1][1]; s += clip(poly(P), S([(x_-w_*.5, P[3][1]+30, 1), (x_-w_*.42, P[1][1]+hh*.66), (x_, P[1][1]+hh*.55), (x_+w_*.42, P[1][1]+hh*.66), (x_+w_*.5, P[3][1]+30, 1)], DN)+el(x_, P[1][1]+hh*.38, w_*.22, hh*.17, DN))
                    m = (u0+u1)/2; s += tr(M(Q(m, r), Q(m, r+.92))+M(Q(u0, r+.5), Q(u1, r+.5)), t, max(1.5, 7/zb))
                    for ua, ub in ((u0-.10, u0-.015), (u1+.015, u1+.10)): s += D([Q(ua, r-.03), Q(ua, r+.95), Q(ub, r+.95), Q(ub, r-.03)], AF if (i+(z > 0)) % 3 == 0 else teinte(t, '#5f8a1c', .28))
                    if o and nuit: a, b = Q(u0, 0), Q(u1, 0); s += D([a, b, (b[0]-z*230/zb*1.6, b[1]+70/zb), (a[0]-z*230/za*1.6, a[1]+70/za)], BL, .16)
    if fan:
        for j, z in enumerate((6.6, 5.0, 3.8, 2.9, 2.2, 1.7)):
            (xa, ya), (xb, yb) = c(-2.0, 3.55, z), c(2.0, 3.55, z); k = 760/z; sg = .5*k; s += tr(f'M{xa:.0f} {ya:.0f}Q540 {ya+2*sg:.0f} {xb:.0f} {yb:.0f}', DN, max(2, 9/z)); n = 9
            for i in range(n):
                u = (i+.5)/n; x = mix(xa, xb, u); y = ya+4*sg*u*(1-u); w = .155*k; h = .40*k; r = (u-.5)*-14; cc = VT[(i*3+j*4) % 10]
                s += au(x, y, 1, D([(-w, 0), (w, 0), (w*.96, h*.8), (0, h), (-w*.96, h*.8)], cc)+D([(-w, 0), (0, 0), (0, h), (-w*.96, h*.8)], teinte(cc, DN, .16))+tr(f'M{-w} 0H{w}L{w*.96:.1f} {h*.8:.1f}L0 {h}L{-w*.96:.1f} {h*.8:.1f}Z', DN, max(1.5, 5/z)), r)
        s += rais(540, 330, ((-60, 60, 80), (-25, 300, 60), (0, 480, 50), (25, 660, 60), (60, 1010, 80)), VP, .12)
    s += figs
    if foule:
        for z in (9.2, 7.9, 6.8, 5.8, 4.95, 4.2, 3.55, 3.0):
            for g_n in (-1, 1):
                for i in (3, 2, 1, 0):
                    x, y = cf_(g_n*(1.02+.47*i+R.uniform(-.09, .09)), 1.6+R.uniform(-.12, .1), z*(1+R.uniform(-.03, .03))); k = 5.1/z; t = teinte('#1c4a0f', DN, min(1, (9.4-z)/5.2)); ty = TYPES[R.randrange(9)]; lu = VP if i == 0 else V if i == 1 else '#5f8a1c'
                    if not -120 < x < 1200: continue
                    co = lambda q, h=420: S([(-15, 30), (15, 30), (50, 46), (66, 78), (72, 130, 1), (74, h, 1), (-74, h, 1), (-72, 130, 1), (-66, 78), (-50, 46)], q); b = 10*(foule-1); a_ = R.uniform(-7, 7)
                    s += au(x, y, k, g(f'translate({-g_n*4} -3)', co(lu, 132)+g(f'translate(0 {b}) rotate({a_:.1f})', tete(ty, lu, lu)))+co(t)+g(f'translate(0 {b}) rotate({a_:.1f})', tete(ty, t, teinte(t, AF, .5))))
    return s
def lila_assise(x, y, k): return au(x, y, k, tr('M-20 0L-18 -52M20 0L18 -52M-14 -8V-50M14 -8V-50', AF, 4.4)+assise(I, IO, DN, 1, I)+tr('M-17 -50L-19 -84M17 -50L19 -84', A, 4)+S([(-20.4, -84, 1), (-20, -77, 1), (20, -77, 1), (20.4, -84, 1), (0, -86)], A)+S([(-19.6, -70, 1), (-19, -64.6, 1), (19, -64.6, 1), (19.6, -70, 1), (0, -71.4)], A))
def meches(n, x, y0, y1, e, g_=1, k=(.12, .3)): R = random.Random(g_); return ''.join(au(R.gauss(x, e), R.uniform(y0, y1), R.uniform(*k), S([(0, -60), (18, -30), (6, 10), (24, 50), (8, 90, 1), (-2, 48), (-18, 8), (-10, -30)], BL), R.uniform(0, 360)) for _ in range(n))
def colline(y, c, d=60): return S([(-20, y+d, 1), (200, y+d*.5), (540, y), (880, y+d*.5), (1100, y+d, 1), (1100, 1400, 1), (-20, 1400, 1)], c)

def p01(): return salon(0)
def p02(): return salon(1)
def p03():
    """Le miroir : dedans, c'est la rue, la chaise et la lumière."""
    s = fond(DN)+''.join(bloc(x, 0, 60, 1040, '#17100c', a=1) for x in range(-20, 1100, 120))
    ov = lambda r: poly(lissage([(540+r*math.sin(a*math.pi/12), 520-r*1.26*math.cos(a*math.pi/12)) for a in range(24)], 5)); s += halo(540, 520, 560, '#5f8a1c', 5, .06, 1.2)+p(ov(396), AF)+p(ov(380), AC)+p(ov(352), '#5a2c14')
    s += clip(ov(336), g('translate(97 -60) scale(.82)', rue_nef(1, .25, 0, 1, ombre(540, 1040, 40, 550, 1300, 74)+au(540, 1030, 1.35, chaise(AF, A, IO)))))+clip(ov(336), D([(250, 60), (360, 60), (250, 1000), (90, 1000)], I, .13)+D([(400, 60), (430, 60), (320, 1000), (280, 1000)], I, .12))
    s += D([(-20, 1040), (1100, 1040), (1100, 1080), (-20, 1080)], AC)+bloc(-20, 1080, 1120, 330, '#2a160e')+S([(330, 1040), (750, 1040), (900, 1080), (180, 1080)], VP, .7)
    for x, w, h, cc in ((88, 74, 210, VS), (176, 54, 130, AC), (250, 62, 170, V), (842, 62, 184, VS), (922, 54, 120, BL), (1002, 78, 220, '#5f8a1c')):
        b = 1052; s += S([(x-w/2, b, 1), (x-w*.54, b-h*.6), (x-w*.18, b-h*.74), (x-w*.16, b-h, 1), (x+w*.16, b-h, 1), (x+w*.18, b-h*.74), (x+w*.54, b-h*.6), (x+w/2, b, 1)], teinte(cc, DN, .35))+S([(x-w*.40, b-8, 1), (x-w*.42, b-h*.5), (x+w*.42, b-h*.5), (x+w*.40, b-8, 1)], cc)+S([(x+(-1 if x > 540 else 1)*w*.34, b-14), (x+(-1 if x > 540 else 1)*w*.38, b-h*.56), (x+(-1 if x > 540 else 1)*w*.22, b-h*.5), (x+(-1 if x > 540 else 1)*w*.2, b-14)], I)+bloc(x-w*.22, b-h-16, w*.44, 20, AC)
        s += D([(x-w/2, 1056), (x+w/2, 1056), (mix(540, x, 1.35)+w*.6, 1240), (mix(540, x, 1.35)-w*.6, 1240)], cc, .30)
    return s+au(560, 1050, 1.5, S([(-20, -8, 1), (-30, -44, 1), (30, -44, 1), (20, -8, 1)], IO)+D([(-36, -60)]+[(x, -60-(14 if i % 2 else 0)) for i, x in enumerate(range(-36, 37, 6))]+[(36, -44), (-36, -44)], I)+S([(-16, -10), (-28, 40), (-46, 120), (-34, 128), (-12, 60), (-2, 0)], IO)+S([(16, -10), (28, 40), (46, 120), (34, 128), (12, 60), (2, 0)], '#a89a78')+el(0, -18, 8, 8, AF), 84)
def p04(): return place_nuit()
def p05():
    """Sa chevelure prend toute la lumière."""
    s = bois(460, near=0, g_=8)+rais(540, 460, ((-60, 100, 90), (60, 980, 90)), I, .12)
    c_ = [(540, 380), (668, 410), (738, 520), (752, 660), (800, 800), (900, 880), (1040, 870, 1), (1000, 960), (930, 1010), (960, 1100, 1), (820, 1070), (770, 1180, 1), (650, 1120), (560, 1200, 1), (470, 1120), (370, 1160, 1), (340, 980), (326, 800), (330, 660), (342, 520), (412, 410)]
    s += S([(200, 1400, 1), (236, 1190), (380, 1080), (700, 1080), (850, 1190), (890, 1400, 1)], DN)+g('translate(0 -9)', S(c_, I))+S(c_, '#c9ae66'); R = random.Random(3); d = clip_ = poly(lissage(c_, 8)); t = ''
    for i in range(46):
        u = i/45; x0 = mix(400, 680, u); xb = mix(330, 760, u)+R.uniform(-16, 16); e = max(0, u-.55)*620; w = R.uniform(7, 17); cc = (BL, I, '#c9ae66', '#a8843a', BL, '#f6ecc4')[i % 6]
        t += D(lissage([(x0, 372, 1), (xb+w*.3, 640), (mix(xb, 560, .10)+e*.5, 900), (xb+e, 1190-e*.4, 1), (xb+e*.92-w, 1180-e*.4, 1), (mix(xb, 560, .10)+e*.46-w, 900), (xb-w, 640)], 8), cc)
    s += clip(d, t)+S([(334, 600), (540, 648), (750, 590), (756, 632), (540, 694), (330, 642)], A)+S([(334, 600), (540, 648), (750, 590), (751, 600), (540, 660), (333, 610)], AC)
    R = random.Random(1); return s+''.join(feuille(540+z*R.uniform(330, 580), R.uniform(-20, 420), R.uniform(40, 80), R.uniform(0, 360), DN) for z in (-1, 1) for _ in range(26))
def p06(): return bois(500, ombre(548, 862, 12, 552, 930, 22, VN)+au(548, 862, 1.45, fillette_n(I, VX, vent=5))+ombre(540, 1130, 28, 552, 1400, 70, VX)+au(540, 1130, 2.6, enfant_n(VP, DN)))
def p07():
    f = ombre(492, 960, 20, 470, 1100, 34, VN)+au(492, 960, 2.0, enfant_n(VP, DN))+ombre(592, 960, 22, 612, 1100, 36, VN)+au(592, 960, 1.95, fillette_n(I, DN, vent=4))
    s = bois(470, f, g_=5, near=0)+S([(-20, 1130, 1), (300, 1160), (800, 1160), (1100, 1120, 1), (1100, 1400, 1), (-20, 1400, 1)], VX)
    b = panier().replace(A, '#6b3813').replace(AC, A); s += halo(540, 1060, 330, VP, 5, .10, .6)+au(540, 1310, 1.32, b)
    for i, (x, y) in enumerate([(-150, -186), (-90, -214), (-28, -204), (34, -226), (96, -208), (150, -188)]): s += S([(540+x*1.32-16, 1310+y*1.32-6), (540+x*1.32-4, 1310+y*1.32-22), (540+x*1.32+8, 1310+y*1.32-18), (540+x*1.32-4, 1310+y*1.32-6)], I, .85)
    s += tr('M264 1078C300 690 780 690 816 1078', VP, 5)
    R = random.Random(2); return s+''.join(feuille(R.choice((R.uniform(-20, 180), R.uniform(900, 1100))), R.uniform(1120, 1400), R.uniform(50, 90), R.uniform(-60, 60), DN) for _ in range(30))+''.join(feuille(540+z*R.uniform(300, 580), R.uniform(-20, 260), R.uniform(40, 80), R.uniform(0, 360), DN) for z in (-1, 1) for _ in range(20))
def ciel(cx, cy, r=130, so=I, t='#4d7a18', n=6, op=.17, g_=3):
    s = fond(t)+halo(cx, cy, 760, V, 7, op)+halo(cx, cy, 400, VP, 5, op)+(el(cx, cy, r, r, so) if r else ''); R = random.Random(g_)
    for i in range(n):
        y = 120+i*150+R.uniform(-40, 40); x = 540+(-1)**i*R.uniform(200, 420); w = R.uniform(500, 900); h = w*.11; P = [(x-w/2+w*q/8, y-h*(.2+.8*math.sin(math.pi*q/8))*R.uniform(.7, 1.1)) for q in range(9)]
        s += S([(a, b-7) for a, b in P]+[(x+w*.4, y+h*.1), (x-w*.4, y+h*.1)], VP if abs(y-cy) < 330 else V)+S(P+[(x+w*.42, y+h*.2), (x, y+h*.3), (x-w*.42, y+h*.2)], teinte(t, DN, .35+.06*i))
    return s
def p08():
    s = ciel(560, 420, 210, g_=4)+rais(560, 420, ((-90, -40, 110), (0, 420, 60), (90, 1080, 110)), I, .09)
    B = [(560, 560), (610, 660), (556, 750), (600, 842), (560, 920)]; s += tr(M((560, 520), *B), DN, 5)+fraise(*B[0], 1.5, 8)+au(*B[1], 1.15, D([(0, 0), (-46, -26), (-42, 26)], BL)+D([(0, 0), (46, -26), (42, 26)], I)+el(0, 0, 9, 9, A))+feuille(*B[2], 40, 20, V)+tr(M((B[2][0]-12, B[2][1]-40), (B[2][0]+12, B[2][1]+40)), DN, 3)+au(B[3][0], B[3][1]+18, .42, fillette(DN, I, BL, 5))+au(*B[4], .95, D([(0, 0), (-46, -26), (-42, 26)], AC)+D([(0, 0), (46, -26), (42, 26)], A))
    s += tr('M560 440Q470 860 420 1085', I, 4)+colline(1090, VN)+colline(1150, DN, 70)+''.join(D([(q, 1140), (q, 1100-h), (q+w*.5, 1076-h), (q+w, 1100-h), (q+w, 1140)], VX) for q, w, h in ((760, 60, 0), (830, 50, 24), (900, 70, 6), (985, 60, 16)))+D([(728, 1130), (728, 1050), (742, 980), (756, 1050), (756, 1130)], VX)
    s += au(400, 1124, 1.25, enfant_n(VP, DN))+tr('M407 1056L421 1084', DN, 8)+herbe(1130, 1390, '#1c4a0f', 120, 5, 46)
    return s+au(560, 400, 2.5, oiseau_v(), 6)
def p09():
    s = ciel(560, 420, 210, so=VP, t=VN, op=.10, g_=4); s += rais(560, 420, ((-150, -140, 80), (-60, 210, 50), (40, 640, 60), (150, 1200, 90)), V, .13)
    for k, x, y in ((.5, 330, 520), (.5, 760, 500), (.8, 230, 400), (.8, 880, 370), (1.25, 330, 250), (1.25, 800, 210), (2.6, 560, 330)): s += avion(k, x, y, DN)+g(f'translate(0 {-3*k})', '')
    s += tr('M560 330m-230 -30l228 -20l240 50', '#5f8a1c', 0)+colline(1090, '#0d280a')+colline(1150, DN, 70)+''.join(D([(q, 1140), (q, 1100-h), (q+w*.5, 1076-h), (q+w, 1100-h), (q+w, 1140)], DN) for q, w, h in ((760, 60, 0), (830, 50, 24), (900, 70, 6), (985, 60, 16)))+D([(728, 1130), (728, 1050), (742, 980), (756, 1050), (756, 1130)], DN)
    return s+au(400, 1124, 1.25, enfant_n('#5f8a1c', DN))+herbe(1130, 1390, VN, 120, 5, 46)
def p10():
    """La Pologne : une nef de bouleaux, un manoir, la lune basse."""
    s = fond(VX)+halo(540, 560, 620, '#5f8a1c', 7, .12)+halo(540, 560, 330, VP, 5, .10)+el(540, 540, 150, 150, I)+D([(-20, 700), (1100, 700), (1100, 1400), (-20, 1400)], '#0d280a')
    s += D([(430, 706), (430, 640), (412, 640), (460, 596), (620, 596), (668, 640), (650, 640), (650, 706)], DN)+D([(505, 640), (540, 606), (575, 640)], VX)+''.join(bloc(446+i*34, 654, 15, 34, BL, a=0) for i in range(6))+bloc(604, 572, 16, 30, DN)
    c = Cam(540, 640, 700, 1.5); s += pavage(c, 1.2, 9, lambda a, z, R: (I if R.random() < .25 else VP) if abs(a) < .22 and R.random() < .8 else ('#5f8a1c' if R.random() < .5 else VS) if abs(a) < .5 else None, 1.09, .2)
    R = random.Random(5)
    for i, z in enumerate((7.5, 6.0, 4.8, 3.8, 3.0, 2.35, 1.8)):
        for g_ in (-1, 1):
            x, y = c(g_*(.95+.16*(i % 2)), 0, z); w = 100/z; cl = teinte(IO, VX, max(0, .62-.10*i)); L = g_*w*1.4
            s += D([(x-w*.5, y), (x+w*.5, y), (x+g_*w*7+w, y+190/z*2.2), (x+g_*w*7-w, y+190/z*2.2)], DN, .5)+S([(x-w*.62, y+6, 1), (x-w*.42, y-w*1.4), (x-w*.36-L*.3, 300), (x-w*.30-L, -30, 1), (x+w*.30-L, -30, 1), (x+w*.36-L*.3, 300), (x+w*.42, y-w*1.4), (x+w*.62, y+6, 1)], cl)
            s += tr(f'M{x-g_*w*.36:.0f} {y-w:.0f}Q{x-g_*w*.32-L*.1:.0f} 500 {x-g_*w*.3-L*.3:.0f} 300', I, max(3, w*.14))
            for _ in range(13): h = R.uniform(.05, .95); xx = x-L*.3*h*h; q = R.choice((-1, 1)); yy = mix(y, 60, h); s += S([(xx+q*w*.38, yy), (xx+q*w*R.uniform(-.1, .2), yy+w*.06), (xx+q*w*.38, yy+w*.17)], DN)
            for _ in range(5): h = R.uniform(.5, .98); yy = mix(y, 0, h); s += tr(f'M{x-L*.25:.0f} {yy:.0f}q{-g_*w*1.5:.0f} {-w*.8:.0f} {-g_*w*2.6:.0f} {-w*2.4:.0f}', DN, max(2, w*.07))
    x, y = c(0, 0, 4.0); return s+rais(540, 540, ((-50, 160, 80), (0, 520, 60), (50, 900, 80)), VP, .08)+ombre(x, y, 18, x+4, 1330, 60, DN, .8)+au(x, y, 1.55, lila_n(VP, .8, corps=DN))+herbe(1270, 1390, DN, 60, 2, 60)
def vitre_sol(x0, x1, y0, xa, xb, y1, nx=2, ny=3, c=BL, op=.85, e=.06):
    """Les carreaux d'une fenêtre, couchés au sol par la lumière."""
    s = ''
    for i in range(nx):
        for j in range(ny):
            u0, u1, v0, v1 = (i+e)/nx, (i+1-e)/nx, ((j+e)/ny)**1.35, ((j+1-e)/ny)**1.35; q = lambda u, v: (mix(mix(x0, x1, u), mix(xa, xb, u), v), mix(y0, y1, v)); s += D([q(u0, v0), q(u1, v0), q(u1, v1), q(u0, v1)], c, op*(1-.22*j))
    return s
def p11():
    """La ferme : deux fenêtres, deux façons de veiller."""
    s = fond(DN)+halo(540, 80, 520, VS, 6, .16)+poussiere(70, (0, 0, 1080, 360), VP, 3)+el(540, 150, 74, 74, I)+el(572, 134, 68, 68, '#12290b')
    s += D([(60, 480), (230, 260), (850, 260), (1020, 480)], '#1a100b')+tr('M62 478L231 262H849L1018 478', V, 5)+''.join(tr(f'M{90+i*20} {460-i*34}H{990-i*20}', '#29190f', 5) for i in range(6))+bloc(700, 180, 70, 120, '#1a100b')+bloc(110, 476, 860, 460, '#241610')
    for x in (110, 330, 530, 730, 944): s += bloc(x, 476, 26, 460, '#120b08')
    s += bloc(110, 476, 860, 22, '#120b08')+bloc(110, 716, 860, 20, '#120b08', a=1)+tr('M136 716L330 500M944 716L756 500', '#120b08', 20)
    for x, f in ((200, au(286, 800, .78, oiseau_v(0, (V, I, VP, AC, BL, V)), -8)+au(330, 930, 1.75, facteur_n(I, DN))), (590, au(712, 934, 1.9, ludo_n(I, DN)))):
        s += halo(x+145, 730, 330, AC, 5, .08)+bloc(x-18, 562, 326, 330, '#5a2c14')+clip(f'M{x} 580H{x+290}V874H{x}Z', fond(BL)+halo(x+145, 640, 160, I, 4, .3)+f)+bloc(x+139, 580, 12, 294, '#3a1d10', a=0)+bloc(x, 690, 290, 9, '#3a1d10', a=0)
    s += S([(-20, 940, 1), (540, 926), (1100, 940, 1), (1100, 1400, 1), (-20, 1400, 1)], '#0b1f07')+vitre_sol(200, 490, 946, 20, 470, 1290, 2, 3, BL)+vitre_sol(590, 880, 946, 610, 1060, 1290, 2, 3, BL)
    R = random.Random(4); return s+''.join(tr(f'M{x:.0f} {y:.0f}q{R.uniform(-4, 4):.0f} -{h*.6:.0f} {R.uniform(-9, 9):.0f} -{h:.0f}', DN if R.random() < .6 else VS, 5) for x, y, h in ((R.uniform(0, 1080), y, 16+(y-950)*.12) for y in (R.uniform(970, 1390) for _ in range(190))))
def p12():
    """L'atelier : ses cerfs-volants devant la lucarne, leurs couleurs au sol."""
    c = Cam(540, 640, 720, 1.5); s = boite(c, 1.9, 3.6, 7.4, fnd='#3a1d10', sol=lambda x, z, k: VT[int(abs(math.floor(x*2.6)*3+math.floor(z*2.2)*7)) % 10] if abs(x) < .28+.13*(7.6-z) and z > 2.2 else ('#4a2716' if k % 2 else '#3a1d10') if z > 1.7 else '#1d110b')
    s += halo(540, 470, 330, VP, 6, .12)+el(540, 480, 158, 158, AC)+el(540, 480, 142, 142, I)+tr('M540 338V622M398 480H682', '#5a2c14', 9)
    for x, y, k, f, r in ((205, 520, 1.15, oiseau_v(0, (V, VP, I, VS, BL, V)), 16), (880, 540, 1.1, oiseau_v(0, (AC, BL, I, A, VP, AC)), -14), (330, 250, 1.35, losange_v((VP, V, I, BL)), -16), (775, 230, 1.45, losange_v((BL, AC, VP, I)), 14)): s += tr(f'M{x} {y-70*k:.0f}V-10', IO, 2.4)+au(x, y, k, f, r)
    s += tr('M540 100V-10', IO, 3)+au(540, 235, 2.05, penseur(I, '#c98a4a', A, BL), 0)
    s += D([c(-.85, .8, 5.3), c(.85, .8, 5.3), c(.95, .8, 4.6), c(-.95, .8, 4.6)], VP)+D([c(-.95, .8, 4.6), c(.95, .8, 4.6), c(.95, .7, 4.6), c(-.95, .7, 4.6)], '#5a2c14')+''.join(D([c(x, .7, 4.6), c(x+.08, .7, 4.6), c(x+.08, 0, 4.6), c(x, 0, 4.6)], DN) for x in (-.92, .84))
    x, y = c(0, 0, 3.7); s += au(430, 772, .4, losange_v((I, VP, V, BL)), 76)+rais(540, 480, ((-90, 60, 110), (-30, 380, 70), (30, 700, 70), (90, 1020, 110)), I, .09)+ombre(x, y, 24, x, 1330, 96)+au(x, y, 1.72, facteur_n(VP, DN))
    return s+poussiere(90, (220, 420, 860, 1150), I, 4)
def losange_v(T, h=100, os=DN):
    P = [(0, -h), (h*.72, -h*.18), (0, h), (-h*.72, -h*.18)]; O = (0, -h*.18); s = ''.join(D([P[i], P[(i+1) % 4], O], T[i]) for i in range(4))+D([(0, h), (h*.36, h*.41), O], teinte(T[1], DN, .15))
    return s+tr(M(*P, P[0], P[2])+M(P[1], P[3]), os, 5)
def p13():
    s = fond(DN)+halo(540, 1000, 780, VS, 8, .15)+halo(540, 1000, 430, V, 6, .12, .7); R = random.Random(2)
    for i, (x, y, w) in enumerate(((240, 240, 760), (860, 400, 700), (160, 560, 620), (900, 690, 560), (330, 800, 480))): s += nuage(x, y+8, w, '#5f8a1c')+nuage(x, y, w, ('#0b1f07', '#0d280a', VN, '#1c4a0f', VS)[i])
    s += D([(-20, 960), (1100, 960), (1100, 1120), (-20, 1120)], VS)+el(540, 1010, 150, 150, VP)+el(540, 1010, 118, 118, I)
    s += ''.join(D([(q, 1080), (q, 1010-h), (q+w*.5, 984-h), (q+w, 1010-h), (q+w, 1080)], '#0d280a') for q, w, h in ((40, 80, 0), (130, 60, 26), (200, 90, 8), (800, 70, 10), (880, 90, 30), (985, 70, 0)))
    for i, x in enumerate((-90, 110, 320, 540, 760, 970, 1170)): s += ficelle(546, 958, x, -30, JT[1], 6, .05*(1 if x > 540 else -1))
    return s+colline(1070, DN, 90)+tr('M330 1096Q540 1052 750 1096', V, 5)+au(540, 1074, 1.45, facteur_n(VP, DN))+tr('M552 966L543 984', DN, 11)+herbe(1100, 1390, '#0d280a', 90, 5, 40)
def p14(): return etoiles7()
def p15():
    """Le grenier : dehors, des phares ; la lumière passe entre les planches et raye les enfants."""
    c = Cam(540, 640, 720, 1.5); s = boite(c, 2., 3.6, 6.2, fnd='#120b08', sol=lambda x, z, k: '#1a100b' if k % 2 else '#140c08'); f = [540+math.copysign(1, i)*abs(i)**1.05*46 for i in range(-5, 6)]
    A_ = [(326, 900), (326, 470), (540, 268), (754, 470), (754, 900)]; m = fond('#1d110b')+halo(540, 760, 420, BL, 6, .14)
    for i in range(12): x = 330+i*37; m += D([(x, 240), (x+7+(i % 3)*3, 240), (x+8+(i % 2)*5, 910), (x, 910)], I if 2 < i < 9 else BL)
    s += clip(poly(A_), m+D([(326, 640), (754, 640), (754, 668), (326, 668)], '#120b08')+D([(326, 440), (754, 440), (754, 462), (326, 462)], '#120b08'))+tr(M(*A_)+'Z', '#33200f', 12)
    for i in range(12):
        x = 330+i*37; xb = 540+(x-540)*3.1; w = 7+(i % 3)*3; s += D([(x, 850), (x+w, 850), (xb+w*3.4, 1400), (xb, 1400)], BL if i % 2 else VP, .75)+D([(x, 300+abs(i-5.5)*30), (x+w, 300+abs(i-5.5)*30), (xb+w*3.4, 1400), (xb, 1400)], I, .07)
    for x, k in ((452, 1.75), (545, 2.15), (640, 1.6)): s += ombre(x, 1000, 14*k, 540+(x-540)*1.9, 1330, 30*k, DN, .85)+au(x, 1000, k, enfant_n(I, DN) if x != 640 else fillette_n(I, DN, teinte(BL, DN, .4)))
    s += S([(-20, 1400, 1), (-20, 1000), (90, 940), (230, 1020), (270, 1180), (330, 1400, 1)], DN)+S([(1100, 1400, 1), (1100, 960), (970, 930), (850, 1040), (820, 1200), (760, 1400, 1)], DN); R = random.Random(3)
    return s+''.join(tr(f'M{x:.0f} {y:.0f}l{R.uniform(-30, 30):.0f} {R.uniform(-46, -14):.0f}', '#5a4a1c', 4) for x, y in ((R.choice((R.uniform(0, 250), R.uniform(860, 1080))), R.uniform(1000, 1330)) for _ in range(50)))+poussiere(90, (260, 420, 820, 1200), I, 5)
def p16():
    """Une longue allée, le jour qui se lève, et lui, tout petit, qui rentre."""
    s = ciel(540, 610, 170, so=I, t='#5f8a1c', n=4, op=.2, g_=9); c = Cam(540, 700, 700, 1.5); s += D([(-20, 760), (1100, 760), (1100, 1400), (-20, 1400)], VN)+colline(740, VS, 14)
    s += D([c(-.55, 0, 11), c(.55, 0, 11), c(.55, 0, 1), c(-.55, 0, 1)], '#5f8a1c')+D([c(-.22, 0, 11), c(.22, 0, 11), c(.3, 0, 1), c(-.3, 0, 1)], VP)
    for i, z in enumerate((9.5, 7.6, 6.1, 4.9, 3.9, 3.1, 2.4, 1.85)):
        t = teinte(VS, DN, i/7)
        for g_ in (-1, 1):
            x, y = c(g_*1.0, 0, z); k = 700/z; R = random.Random(i*2+(g_ > 0)); s += D([(x-.05*k, y), (x+.05*k, y), (x+g_*.9*k+.12*k, y+.55*k), (x+g_*.9*k-.16*k, y+.55*k)], DN, .45); P = [(x+(.17+.05*R.random())*k*sgn*math.sin(math.pi*min(1, v*1.15))**.6, y-(.35+2.9*v)*k) for sgn, V_ in ((1, (0, .15, .3, .45, .6, .75, .9)), (-1, (.9, .75, .6, .45, .3, .15, 0))) for v in V_]
            s += g(f'translate({-g_*.02*k:.1f} 0)', S(P, V if i < 5 else '#5f8a1c'))+S(P, t)+bloc(x-.03*k, y-.42*k, .06*k, .44*k, t)
    x, y = c(0, 0, 5.4); return s+rais(540, 610, ((-60, 60, 90), (0, 540, 70), (60, 1020, 90)), I, .10)+ombre(x, y, 16, x, 1300, 66, VN, .9)+au(x, y, 1.3, facteur_n(I, DN))+poussiere(50, (250, 500, 830, 1100), I)+herbe(1240, 1390, DN, 70, 4, 70)
def parachute_v(x, y, k, r=0, T=(I, VP, BL, I, IO, VP)):
    n = 6; s = tr(''.join(f'M{-124+i*248/n:.0f} {8+(i % 2)*10}L0 176' for i in range(n+1)), IO, 2.4); X = lambda i, v: (-124+i*248/n)*math.sin(math.acos(max(-1, min(1, 1-v))))
    for i in range(n):
        L = [(X(i, v), mix(-122, 6, v)) for v in (0, .15, .35, .6, .85, 1)]; R_ = [(X(i+1, v), mix(-122, 6, v)) for v in (1, .85, .6, .35, .15, 0)]; s += D(lissage([(*L[0], 1), *L[1:-1], (*L[-1], 1), ((L[-1][0]+R_[0][0])/2, -10), (*R_[0], 1), *R_[1:]], 5), T[i % 6])+tr(M(*R_), DN, 2.6)
    return au(x, y, k, s+S([(-8, 176), (8, 176), (12, 200), (8, 236), (10, 262, 1), (-10, 262, 1), (-8, 236), (-12, 200)], DN)+el(0, 170, 9, 10, DN), r)
def p17():
    s = fond(DN)+halo(540, 360, 680, VS, 8, .15)+halo(540, 360, 380, V, 5, .12)+el(540, 350, 196, 196, I); R = random.Random(2)
    for i, (x, y, w) in enumerate(((180, 160, 560), (930, 250, 520), (120, 560, 620), (960, 640, 600))): s += nuage(x, y-7, w, V)+nuage(x, y, w, '#0d280a')
    s += rais(540, 350, ((-120, -60, 110), (-40, 330, 70), (40, 760, 70), (120, 1140, 110)), VP, .09)
    s += parachute_v(230, 300, .85, 8, (V, VP, '#5f8a1c', V, VP, VS))+parachute_v(880, 440, .7, -7, (V, VP, '#5f8a1c', V, VP, VS))+parachute_v(720, 690, .42, 5)+parachute_v(540, 400, 1.75, -3)
    s += ''.join(arbre(-10+i*66, 960+10*abs(i-8), 130+44*(i % 3)+10*abs(i-8), '#0a1f07', i+3) for i in range(18) if not 6 < i < 10)+colline(990, '#0d280a', 40)+colline(1080, DN, 70)+el(540, 1106, 220, 30, BL, op=.18)+el(540, 1106, 120, 17, BL, op=.35)
    return s+ombre(552, 1104, 14, 640, 1230, 44)+au(524, 1108, 1.55, ludo_n(BL, DN))+au(566, 1108, .55, bloc(-14, -60, 28, 50, AC)+bloc(-9, -54, 18, 38, I)+tr('M-14 -60Q0 -96 14 -60', AC, 5))+herbe(1100, 1390, '#12330b', 120, 5, 50)
def p18():
    """L'âtre au fond de la pièce : il sait par cœur, le papier peut brûler."""
    c = Cam(540, 640, 720, 1.5); T = [AC, BL, A, '#c98a4a']; s = boite(c, 1.9, 3.4, 5.6, fnd='#3a1d10', sol=lambda x, z, k: T[k*3 % 4] if abs(x) < .35+.12*(5.6-z) and z > 2.6 else (A if k % 2 else '#6b3813') if abs(x) < .6+.2*(5.6-z) and z > 1.9 else ('#2a160e' if k % 2 else '#1d110b'))
    s += halo(540, 760, 420, AC, 7, .12)+D([(300, 838), (300, 470), (780, 470), (780, 838)], '#5a2c14')
    for j in range(8):
        for i in range(8): R = random.Random(i*9+j); s += bloc(304+i*60-(j % 2)*24, 476+j*45, 54, 39, teinte('#5a2c14', AC, R.uniform(0, .35)), a=2) if not (400 < 330+i*60-(j % 2)*24 < 680 and j > 1) else ''
    s += bloc(270, 440, 540, 40, AC)+S([(392, 840, 1), (392, 620), (450, 560), (540, 544), (630, 560), (688, 620), (688, 840, 1)], DN)
    F_ = lambda k, cc: S([(540-140*k, 838, 1), (540-150*k, 780), (540-90*k, 838-170*k), (540-70*k, 838-90*k), (540-14*k, 838-290*k, 1), (540+30*k, 838-140*k), (540+76*k, 838-210*k, 1), (540+112*k, 780), (540+140*k, 838, 1)], cc)
    s += F_(1., A)+F_(.8, AC)+F_(.58, '#e8b85c')+F_(.34, I)+tr('M420 838L660 816M428 818L652 840', DN, 22)
    s += au(556, 640, .62, D([(-78, -108), (62, -120), (78, 40), (60, 96), (40, 62), (16, 110), (-8, 70), (-34, 104), (-58, 60), (-70, 30)], I)+S([(78, 40), (60, 96), (40, 62), (16, 110), (-8, 70), (-34, 104), (-58, 60), (-70, 30), (-40, 44), (0, 34), (40, 42)], A)+''.join(tr(f'M-58 {-84+i*24}L{44-(i % 3)*16} {-94+i*24}', DN, 7) for i in range(5)), 9)
    for x, w, h, cc in ((330, 34, 60, V), (390, 26, 40, BL), (700, 40, 74, VS), (756, 26, 48, IO)): s += S([(x-w/2, 442, 1), (x-w/2, 442-h*.6), (x-w*.15, 442-h*.76), (x-w*.15, 442-h, 1), (x+w*.15, 442-h, 1), (x+w*.15, 442-h*.76), (x+w/2, 442-h*.6), (x+w/2, 442, 1)], cc)
    x, y = c(0, 0, 3.2); s += rais(540, 760, ((-90, -60, 130), (0, 540, 110), (90, 1140, 130)), AC, .09)+ombre(430, y, 28, 300, 1380, 120)+au(430, y, 2.25, ludo_n(BL, DN))
    return s+poussiere(60, (380, 260, 720, 760), '#e8b85c', 6)+poussiere(30, (280, 300, 800, 1100), AC, 8)
def p19():
    s = fond(DN)+halo(540, 520, 620, VS, 6, .13); dd = re.search(r'd="([^"]+)"', tete_dos(N)).group(1); s += g('translate(0 -7)', tete_dos(V)+oreilles(V))+oreilles(DN)
    m = g('translate(97 40) scale(.82)', bois(500, au(545, 880, 2.0, fillette_n(I, VX, vent=6)), near=0))
    s += clip(dd, fond(DN)+m+S([(-20, 960, 1), (240, 990), (390, 930), (540, 960), (690, 930), (840, 990), (1100, 960, 1), (1100, 1400, 1), (-20, 1400, 1)], DN))
    R = random.Random(4); return s+''.join(feuille(540+R.uniform(-1, 1)*250, 930+R.uniform(-20, 60), R.uniform(24, 44), R.uniform(0, 360), DN) for _ in range(26))+tr('M70 1060Q200 960 380 900M1010 1060Q880 960 700 900', '#5f8a1c', 6)
def p20():
    """Le soleil du soir couche la fenêtre sur le mur : deux ombres. Une seule personne à table."""
    s = fond('#1a0f0a')+''.join(bloc(x, 0, 4, 900, '#24150e', a=0) for x in range(-10, 1100, 72))+halo(560, 480, 560, A, 6, .14)
    q = lambda u, v: (mix(210, 900, u)+60*(v-.5), mix(130, 800, v)-70*(u-.5)); W = [AC, '#d49a55', BL, AC, '#c98a4a', AC, BL, '#d49a55']
    for i in range(4):
        for j in range(4): e = .035; s += D([q(i/4+e/2, j/4+e/2), q((i+1)/4-e/2, j/4+e/2), q((i+1)/4-e/2, (j+1)/4-e/2), q(i/4+e/2, (j+1)/4-e/2)], W[(i*3+j*5) % 8])
    s += clip(poly([q(0, 0), q(1, 0), q(1, 1), q(0, 1)]), au(395, 1010, 5.0, assise_h2('#2a130b'))+au(720, 1010, 4.8, S([(0, -112), (13, -109.5), (14.5, -103), (10.8, -90), (16, -40), (-16, -40), (-10.8, -90), (-14.5, -103), (-13, -109.5)], '#2a130b')+g('translate(0 3)', cheveux(.35, c='#2a130b'))))
    s += bloc(-20, 860, 1120, 560, '#120a07')+D([(170, 900), (910, 900), (1010, 1010), (70, 1010)], '#d49a55')+D([(560, 900), (910, 900), (1010, 1010), (600, 1010)], BL)+D([(70, 1010), (1010, 1010), (1010, 1040), (70, 1040)], '#5a2c14')+bloc(120, 1040, 30, 330, '#24130c')+bloc(930, 1040, 30, 330, '#24130c')
    s += ombre(400, 960, 50, 250, 1008, 60, '#5a2c14', .7)+ombre(720, 960, 50, 850, 1008, 60, '#8a4a1e', .6)+bol(400, 966)+bol(720, 966)+S([(520, 962, 1), (512, 922), (556, 900), (602, 922), (592, 962, 1)], A)+S([(556, 900), (602, 922), (592, 962, 1), (570, 962, 1)], AF)
    s += rais(1140, -40, ((0, 200, 150), (0, 620, 120)), BL, .08)+au(742, 1400, 2.4, chaise('#2a1610', A, BL))
    return s+au(330, 1560, 5.6, filet(lambda k: assise_h2(k or DN), BL, 1.1))+tr('M232 1420L222 1160M428 1420L438 1160', '#3a1d10', 24)+S([(212, 1156, 1), (216, 1206, 1), (444, 1206, 1), (448, 1156, 1), (330, 1138)], '#5a2c14')
def assise_h2(c): return S([(0, -114), (7, -115), (15.5, -110), (17.6, -94), (16, -64), (17, -30, 1), (-17, -30, 1), (-16, -64), (-17.6, -94), (-15.5, -110), (-7, -115)], c)+S([(-3.8, -110, 1), (-3.6, -121, 1), (3.6, -121, 1), (3.8, -110, 1)], c)+S([(0, -140), (5, -139), (8.6, -134.6), (9, -127), (7, -119.6), (3, -116.6), (-3, -116.6), (-7, -119.6), (-9, -127), (-8.8, -134), (-5, -139.4)], c)
def p21():
    """La même cuisine, la porte au fond : cette fois, c'est elle."""
    c = Cam(540, 600, 800, 1.5); s = boite(c, 1.75, 3.1, 7.6, fnd='#4a2716', sol=lambda x, z, k: (I if k % 2 else VP) if abs(x) < .3+.10*(7.6-z) else (V if k % 2 else '#5f8a1c') if abs(x) < .5+.13*(7.6-z) else ('#33200f' if k % 2 else '#1d110b'))
    (x0, y1), (x1, y0) = c(-.62, 0, 7.6), c(.62, 2.3, 7.6); s += halo(540, 500, 330, VP, 6, .10)+clip(poly([(x0, y1), (x0, y0), (x1, y0), (x1, y1)]), fond(I)+S([(x0, y1-66), (540, y1-84), (x1, y1-60), (x1, y1, 1), (x0, y1, 1)], VP)+arbre(x0+22, y1-44, 110, V, 2)+S([(x0, y1-30), (540, y1-44), (x1, y1-26), (x1, y1, 1), (x0, y1, 1)], V))+tr(M((x0-5, y1), (x0-5, y0-5), (x1+5, y0-5), (x1+5, y1)), AC, 10)
    P = [c(-.62, 0, 7.6), c(-.62, 2.3, 7.6), c(-1.2, 2.3, 6.2), c(-1.2, 0, 6.2)]; s += D(P, '#5a2c14')+tr(M(P[2], P[3]), AC, 8); m = lambda u, v: (mix(mix(P[0][0], P[3][0], u), mix(P[1][0], P[2][0], u), v), mix(mix(P[0][1], P[3][1], u), mix(P[1][1], P[2][1], u), v)); s += ''.join(D([m(.18, a), m(.82, a), m(.82, b), m(.18, b)], '#3a1d10') for a, b in ((.08, .42), (.52, .92)))
    x, y = c(0, 0, 6.6); s += ombre(x, y, 24, 552, 1400, 120, DN, .8)+au(x, y, 1.75, lila_n(I, .3, corps=DN))+rais(540, 480, ((-70, 60, 100), (0, 470, 60), (70, 1020, 100)), I, .09)
    return s+poussiere(70, (250, 380, 830, 1050), I)+D([(-20, 1130), (330, 1100), (300, 1190), (-20, 1230)], '#d8c79a')+D([(-20, 1230), (300, 1190), (300, 1226), (-20, 1270)], '#33200f')+bloc(250, 1220, 30, 190, DN)+bol(150, 1160, 1.15)+tr('M-20 1130L330 1100', I, 5)
def p22():
    s = fond(DN)+''.join(bloc(x, 0, 60, 1400, '#150e0a', a=1) for x in range(-20, 1100, 120)); lum = [(470, -20), (640, -20), (760, 1400), (300, 1400)]; s += D(lum, '#4a2716')+D([(510, -20), (600, -20), (670, 1400), (400, 1400)], '#6b3813')
    s += bloc(-20, 330, 1120, 24, '#33200f')+clip(poly(lum), bloc(-20, 330, 1120, 24, AC))+bloc(-20, 452, 1120, 50, '#24150e')+clip(poly(lum), bloc(-20, 452, 1120, 50, A))
    def mant(x, k, cc, o, lu, w=1.3, l=720):
        P = [(0, 0), (16, 22), (62*w, 74), (84*w, 150), (96*w, l*.6), (110*w, l, 1), (40*w, l+10), (0, l-6), (-46*w, l+8), (-108*w, l-4, 1), (-94*w, l*.6), (-82*w, 150), (-60*w, 74), (-16, 22)]; z = 1 if x < 540 else -1
        t = g(f'translate({z*7} -2)', S(P, lu))+S(P, cc)+''.join(tr(f'M{q*w} {a}Q{q*w*1.08} {l*.6} {q*w*1.2} {l-10}', o, 9) for q, a in ((-52, 190), (-18, 230), (34, 210), (66, 180)))
        for g_ in (1, -1): t += S([(g_*50*w, 64), (g_*88*w, 118), (g_*104*w, 240), (g_*106*w, 420), (g_*92*w, 470, 1), (g_*62*w, 466, 1), (g_*66*w, 300), (g_*56*w, 170)], teinte(cc, o, .4))
        return au(x, 494, k, t+S([(-26*w, 20), (0, 60), (26*w, 20), (44*w, 60), (10*w, 170, 1), (0, 130), (-10*w, 170, 1), (-44*w, 60)], o)+''.join(el(g_*20*w, 210+i*70, 8, 8, lu) for i in range(4) for g_ in (-1, 1)))
    s += mant(190, 1.12, '#1d2a14', '#121a0c', '#5f8a1c')+mant(890, 1.12, '#1d2a14', '#121a0c', '#5f8a1c')+casquette_(190, 320, 1.4)+casquette_(890, 320, 1.4)
    s += D([(-20, 150), (330, 150), (330, 335), (-20, 335)], DN, .45)+D([(750, 150), (1100, 150), (1100, 335), (750, 335)], DN, .45)+mant(540, .8, I, IO, AC, .95, 640)+S([(520, 508), (540, 534), (562, 508), (574, 540), (556, 562), (586, 780, 1), (530, 796, 1), (530, 562), (508, 540)], V)
    s += au(540, 330, 1.25, S([(-92, -4, 1), (-60, -14), (-50, -58), (0, -74), (50, -58), (60, -14), (92, -4, 1), (0, 6)], I)+S([(-56, -22, 1), (0, -14), (56, -22, 1), (58, -10, 1), (0, -2), (-58, -10, 1)], V)); s += D([(300, 1240), (760, 1240), (800, 1400), (250, 1400)], AC, .5)
    return s+rais(556, -20, ((-60, 340, 60), (40, 700, 70)), BL, .10)+poussiere(70, (400, 200, 700, 1200), I)
def p23(): return bois(500, ombre(548, 872, 14, 552, 950, 26, VN)+au(548, 872, 1.7, fillette_n(I, VX, vent=5))+ombre(400, 1250, 52, 330, 1400, 80, DN)+au(400, 1250, 3.6, ludo_n(VP, DN)))
def p24():
    """Deux dos devant la grande fenêtre ; le cerf-volant est là, et sa couleur tombe à leurs pieds."""
    c = Cam(540, 660, 720, 1.5); s = boite(c, 1.9, 3.6, 5.6, fnd='#24150e', sol=lambda x, z, k: VTV[int(abs(math.floor(x*3.2)*3+math.floor(z*2.6)*7)) % 10] if abs(x) < .8+.09*(5.6-z) and z > 2.15 and abs(((x/(1+.12*(5.6-z)))+.8) % .53-.265) < .235 else ('#241610' if k % 2 else '#1a100b'))
    d = 'M318 852V420Q330 210 540 170Q750 210 762 420V852Z'; m = fond('#4d7a18')+halo(620, 420, 420, V, 6, .2)+el(640, 380, 96, 96, I)+nuage(420, 300, 260, V)+nuage(700, 560, 300, '#5f8a1c')+colline(740, VS, 20)+''.join(D([(q, 800), (q, 736-h), (q+16, 720-h), (q+32, 736-h), (q+32, 800)], VX) for q, h in ((340, 0), (380, 12), (680, 6), (720, 0)))+colline(790, VN, 10)+tr('M470 780Q500 600 452 440', I, 4)+au(452, 420, .92, oiseau_v(), 12)
    s += halo(540, 520, 470, '#5f8a1c', 6, .08, 1.1)+clip(d, m)+tr(d, AC, 16)+tr('M466 190V852M614 190V852M318 430H762M318 640H762', '#5a2c14', 11)
    s += S([(240, 130, 1), (350, 130, 1), (330, 420), (286, 640), (262, 880, 1), (200, 880, 1)], '#5a2c14')+S([(840, 130, 1), (730, 130, 1), (750, 420), (794, 640), (818, 880, 1), (880, 880, 1)], '#5a2c14')+tr('M200 132H880', AC, 14)
    x, y = c(0, 0, 3.6); return s+rais(540, 400, ((-120, 60, 110), (-40, 380, 80), (40, 700, 80), (120, 1020, 110)), VP, .10)+ombre(x-44, y, 30, 330, 1360, 90)+ombre(x+44, y, 30, 750, 1360, 90)+au(x-42, y, 2.35, ludo_n(VP, DN))+au(x+42, y, 2.2, lila_n(VP, .06, corps=DN))+poussiere(80, (240, 360, 840, 1160), I)
def p25(): return rue_nef(0, .62, 1, 0, ombre(540, 1000, 24, 552, 1330, 62)+au(540, 1000, 1.7, lila_n(VP, .3, corps=DN)), nuit=1, soleil=VP)
def p26():
    """À travers les volets : la lumière passe entre les lames, et on la voit."""
    s = fond('#c98a4a')+halo(540, 380, 560, BL, 6, .16)+''.join(bloc(x, 150, 4, 800, '#a5652f', a=0) for x in range(230, 870, 58))+tr('M540 0V250', DN, 6)+S([(430, 340, 1), (464, 246), (616, 246), (650, 340, 1)], AF)+el(540, 340, 110, 18, I)+D([(430, 340), (650, 340), (930, 1050), (150, 1050)], I, .28)
    from fixes2 import officier
    s += officier(318, 570, 1.45)+officier(762, 570, 1.45)+D([(240, 820), (840, 820), (930, 930), (150, 930)], I)+D([(150, 930), (930, 930), (930, 1400), (150, 1400)], IO)+''.join(tr(f'M{170+i*62} 934L{160+i*64} 1400', '#b9aa7c', 5) for i in range(13))
    for x in (424, 658): s += au(x, 884, 1.1, S([(-20, -74, 1), (20, -74, 1), (16, -40), (4, -30), (4, -4), (18, 0, 1), (-18, 0, 1), (-4, -4), (-4, -30), (-16, -40)], V))
    s += au(541, 1500, 5.0, tr('M-15 0L-15 -50M15 0L15 -50', AF, 4)+assise('#3a5a14', VN, DN, 0, BL)+tr('M-17 -48L-18 -74M17 -48L18 -74', AF, 3.6)+S([(-20, -74, 1), (-19.4, -66, 1), (19.4, -66, 1), (20, -74, 1), (0, -76.5)], A)+S([(-19, -58, 1), (-18.6, -52, 1), (18.6, -52, 1), (19, -58, 1), (0, -59.5)], A))
    for z in (1, -1):
        X = lambda a: 540+z*a
        for i in range(23):
            y = -10+i*62; s += D([(X(560), y-6), (X(262), y+10), (X(262), y+38), (X(560), y+34)], DN)+tr(M((X(262), y+38), (X(560), y+34)), AC, 5)
        s += D([(X(262), -20), (X(222), -20), (X(222), 1400), (X(262), 1400)], '#120b08')+tr(M((X(221), -20), (X(221), 1400)), BL, 6)+D([(X(560), -20), (X(500), -20), (X(500), 1400), (X(560), 1400)], DN)
    return s+poussiere(40, (330, 340, 750, 1050), I)
def p27(): return rue_nef(1, .2, 0, 1, ombre(540, 985, 40, 548, 1330, 96)+lila_assise(540, 985, 2.05)+meches(15, 540, 640, 1080, 84, 3, (.10, .24)))
def p28():
    """Contre le soleil, le duvet s'allume tout autour de sa tête."""
    s = ciel(540, 560, 0, t=VN, n=6, op=.09, g_=12)+halo(540, 560, 470, V, 6, .16)+halo(540, 560, 330, VP, 4, .22)+colline(1010, '#0d280a', 20)+''.join(D([(q, 1060), (q, 1010-h), (q+w*.5, 984-h), (q+w, 1010-h), (q+w, 1060)], DN) for q, w, h in ((20, 70, 0), (100, 56, 22), (165, 80, 6), (850, 60, 10), (920, 80, 26), (1010, 60, 0)))+colline(1050, VX, 14)
    T = [(540, 330), (660, 356), (734, 460), (742, 590), (712, 710), (640, 800), (560, 830), (440, 800), (368, 710), (338, 590), (346, 460), (420, 356)]; R = random.Random(5); d = d2 = ''
    for x, y in lissage(T, 60):
        dx, dy = x-540, y-560; n = math.hypot(dx, dy); q = R.uniform(12, 34)
        if y < 760: d += f'M{x-dx/n*8:.0f} {y-dy/n*8:.0f}L{x+dx/n*q+R.uniform(-5, 5):.0f} {y+dy/n*q+R.uniform(-3, 7):.0f}'
    s += tr(d, I, 4.2)+S([(150, 1410, 1), (190, 1160), (320, 1020), (452, 950), (464, 760, 1), (616, 760, 1), (628, 950), (760, 1020), (890, 1160), (930, 1410, 1)], '#4a2716')+S([(330, 580), (290, 556), (286, 632), (314, 700), (350, 706)], '#6b3a1c')+S([(750, 580), (790, 556), (794, 632), (766, 700), (730, 706)], '#6b3a1c')+S(T, '#8a6a30')
    for _ in range(1500):
        th, q = R.uniform(0, 2*math.pi), math.sqrt(R.random()); x, y = 540+190*q*math.cos(th), 565+232*q*math.sin(th); e = q**5
        d2 += '' ; cc = 2 if e > .34 else 1 if e > .06 else 0; HV[cc].append(f'M{x:.0f} {y:.0f}l{(x-540)*.05:.0f} {9+(y-420)*.02:.0f}')
    for k_, cc in enumerate(('#a8843a', '#c9ae66', '#f6ecc4')): s += tr(''.join(HV[k_]), cc, 3.6); HV[k_].clear()
    s += tr('M296 566Q292 640 318 696M784 566Q788 640 762 696', AC, 7)+tr('M192 1156Q236 1066 452 950L462 830M888 1156Q844 1066 628 950L618 830', AC, 9)
    s += S([(146, 1410, 1), (184, 1190), (330, 1110), (540, 1160), (750, 1110), (896, 1190), (934, 1410, 1)], '#8a7f5e')+tr('M184 1190Q250 1110 330 1112Q440 1160 540 1160Q640 1160 750 1112Q830 1110 896 1190', I, 10)
    return s+rais(540, 560, ((-300, -80, 110), (300, 1160, 110)), VP, .10)+poussiere(50, (200, 200, 880, 800), I)
HV = [[], [], []]
def p29():
    """La devanture allumée : les lettres du mot COIFFEUR se couchent sur le trottoir, jusqu'à eux."""
    s = fond(DN)+halo(540, 560, 660, VS, 7, .13)+D([(-20, -20), (1100, -20), (1100, 860), (-20, 860)], '#0d280a')
    for j in range(15):
        for i in range(13): R = random.Random(i*17+j); s += bloc(-30+i*92-(j % 2)*40, -14+j*58, 86, 52, teinte('#0d280a', VS, R.uniform(0, .35)), a=2)
    s += bloc(130, 150, 820, 720, AF)+bloc(106, 128, 868, 40, A)+bloc(160, 190, 760, 130, DN)+lettres('COIFFEUR', 540, 294, 122, BL, 16)
    lum = [(176, 350, 236, 470), (668, 350, 236, 470), (440, 350, 200, 510)]
    for x, y, w, h in lum: s += bloc(x-12, y-12, w+24, h+24, '#5a2c14')+bloc(x, y, w, h, VP, a=0)+halo(x+w/2, y+h*.4, w*.45, I, 3, .3)
    s += clip('M176 350H412V820H176Z', au(300, 850, 1.25, fauteuil(DN, '#1a120d', DN, '#24150e')))+clip('M668 350H904V820H668Z', ''.join(S([(700+i*48, 700, 1), (700+i*48, 640-(i % 2)*24), (712+i*48, 620-(i % 2)*24), (712+i*48, 590-(i % 2)*24, 1), (724+i*48, 590-(i % 2)*24, 1), (724+i*48, 620-(i % 2)*24), (736+i*48, 640-(i % 2)*24), (736+i*48, 700, 1)], (VS, AC, V, A)[i]) for i in range(4))+bloc(668, 700, 236, 14, DN)+bloc(668, 540, 236, 10, DN)+''.join(S([(690+i*52, 540, 1), (690+i*52, 490), (706+i*52, 470), (722+i*52, 490), (722+i*52, 540, 1)], (A, VS, BL, AC)[i]) for i in range(4)))
    s += bloc(534, 350, 12, 510, '#5a2c14', a=0)+bloc(440, 640, 200, 220, '#5a2c14', a=0)+el(620, 660, 9, 13, AC)+bloc(-20, 860, 1120, 36, '#1c4a0f')
    c = Cam(540, 560, 800, 1.6); s += pavage(c, 1.1, 3.9, lambda a, z, R: '#12330b' if R.random() < .5 else '#0d280a')
    q = lambda x, v: (540+(x-540)*(1+1.25*v), 896+470*v**1.1)
    for x, y, w, h in lum: s += D([q(x, 0), q(x+w, 0), q(x+w, 1), q(x, 1)], V, .55)+D([q(x+w*.2, 0), q(x+w*.8, 0), q(x+w*.8, .8), q(x+w*.2, .8)], VP, .55)
    s += f'<g transform="translate(540 1165) scale(1.3 -1.4)">{lettres("COIFFEUR", 0, 0, 122, DN, 16, .62)}</g>'
    return s+ombre(480, 1010, 26, 440, 1130, 40, DN, .7)+ombre(594, 1010, 26, 640, 1130, 40, DN, .7)+au(486, 1012, 2.35, lila_r('#d9cfae', '#8a7f5e', DN, I, 1))+au(594, 1016, 2.5, ludo_n(VP, DN))+rais(540, 500, ((-240, 60, 130), (0, 540, 90), (240, 1020, 130)), VP, .08)
def p30(): return eglise()
def p31():
    """Du fond de l'église, les portes ouvertes : ils sortent, le village baisse la tête."""
    s = fond(DN); a = 'M250 900V430Q262 190 540 120Q818 190 830 430V900Z'; w = fond(I)+halo(540, 460, 460, VP, 5, .22)+clip('M250 900V120H830V900Z', nuage(400, 330, 340, VP)+nuage(700, 440, 300, VP))+colline(690, V, 10)+''.join(D([(q, 760), (q, 690-h), (q+w_*.5, 658-h), (q+w_, 690-h), (q+w_, 760)], cc) for q, w_, h, cc in ((250, 90, 40, V), (330, 80, 10, '#5f8a1c'), (680, 80, 14, '#5f8a1c'), (750, 90, 44, V)))+bloc(240, 750, 600, 160, VP)
    for y, k, tr_, cc in ((716, .42, 120, '#4d7a18'), (764, .62, 104, VS), (830, .92, 92, VN)):
        for z in (-1, 1):
            for i in range(6): x = 540+z*(tr_+i*88*k); ty = TYPES[(i*2+int(k*10)+(z > 0)) % 9]; w += au(x, y+(i % 2)*7, k, S([(-15, 30), (15, 30), (50, 46), (66, 78), (72, 130, 1), (74, 500, 1), (-74, 500, 1), (-72, 130, 1), (-66, 78), (-50, 46)], cc)+g(f'translate({-z*4} 15) rotate({-z*10})', tete(ty, cc, teinte(cc, AF, .4))))
    s += D([(-20, -20), (1100, -20), (1100, 920), (-20, 920)], '#1d110b')
    for j in range(16):
        for i in range(10): R = random.Random(i*13+j*3); s += bloc(-30+i*118-(j % 2)*56, -14+j*58, 112, 52, teinte('#1d110b', '#5a2c14', R.uniform(0, .4)), a=3)
    s += halo(540, 520, 540, VP, 6, .06)+tr(a, '#5a2c14', 60)+tr(a, AC, 26)+tr(a, '#5a2c14', 9)+clip(a, w)
    for z in (-1, 1): X = lambda q: 540+z*q; s += D([(X(290), 220), (X(290), 912), (X(430), 1010), (X(430), 120)], '#3a1d10')+''.join(D([(X(310), y0_), (X(310), y1_), (X(412), y3_), (X(412), y2_)], '#24130c') for y0_, y1_, y2_, y3_ in ((270, 520, 200, 530), (560, 870, 580, 950)))+tr(M((X(290), 440), (X(290), 912)), I, 7)
    c = Cam(540, 640, 760, 1.5)
    s += D([(-20, 912), (1100, 912), (1100, 1400), (-20, 1400)], '#1a100b'); z0 = 1.2
    j = 0
    while z0 < 4.15:
        z1 = min(4.2, z0*1.1)
        for i in range(-6, 6): xm = (i+.5)*.33; q = abs(xm)/(.95+.12*(4.2-z0)); s += D([c(i*.33+.01, 0, z0*1.005), c(i*.33+.32, 0, z0*1.005), c(i*.33+.32, 0, z1), c(i*.33+.01, 0, z1)], ((I, VP)[(i+j) % 2] if q < .75 else (V, '#5f8a1c')[(i+j) % 2]) if q < 1 else ('#33200f', '#24150e')[(i+j) % 2])
        z0 = z1; j += 1
    return s+ombre(492, 916, 26, 420, 1360, 88)+ombre(588, 916, 26, 660, 1360, 88)+au(492, 918, 2.05, ludo_n(VP, DN))+au(588, 916, 1.95, lila_r(I, IO, DN, I, 0))+rais(540, 430, ((-200, -20, 120), (-60, 380, 80), (60, 700, 80), (200, 1100, 120)), I, .08)+poussiere(90, (260, 420, 820, 1180), I)
def p32():
    """La rue vide, la chaise vide. Un cerf-volant y est attaché, ses couleurs couchées sur les pavés."""
    f = ombre(540, 1000, 40, 556, 1200, 70, VN, .8)+au(540, 1000, 1.85, chaise(AF, A, BL))+tr('M556 830Q700 700 716 420', I, 4)+rais(716, 300, ((-120, 330, 60), (-40, 480, 50), (40, 620, 50), (120, 800, 60)), BL, .10, 26, 1100)+au(716, 330, 1.7, oiseau_v(), 14)
    s = rue_nef(0, .12, 0, 0, f, dalle=lambda a, z, R: VT[int(abs(math.floor(a*3)*3+math.floor(z*3)*5)) % 10] if math.hypot(a/.95, (z-3.4)/1.1) < 1 else (V if R.random() < .5 else '#5f8a1c') if abs(a) < .9+.05*z else (VS if R.random() < .5 else '#1c4a0f') if abs(a) < 1.5 else '#143609')
    for (n, yb, k, m) in ((0, 1160, 1.35, 9), (1, 1270, 1.95, 7)):
        for i in range(m): x = -20+1120*(i+.5)/m+(-1)**i*10; ty = TYPES[(i*2+n*3) % 9]; co = lambda q: S([(-15, 30), (15, 30), (50, 46), (66, 78), (72, 130, 1), (74, 500, 1), (-74, 500, 1), (-72, 130, 1), (-66, 78), (-50, 46)], q); lu = V if n == 0 else VP; t = '#0a1f07' if n == 0 else DN; s += au(x, yb, k, g('translate(0 -4)', co(lu)+g(f'translate(0 20) rotate({(-1)**i*6})', tete(ty, lu, lu)))+co(t)+g(f'translate(0 20) rotate({(-1)**i*6})', tete(ty, t, teinte(t, AF, .5))))
    return s
if __name__ == '__main__':
    import cv2, os, concurrent.futures as cf
    from PIL import ImageDraw, ImageFont
    os.chdir(Path(__file__).resolve().parents[3]); from scene import matiere_lecteur
    L = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else list(range(1, 33)); C = int(sys.argv[3]) if len(sys.argv) > 3 else 6; w, h = (int(sys.argv[4]) if len(sys.argv) > 4 else 380), 0; h = round(w*H/W)
    def une(n): return n, image(globals()[f'p{n:02}']())
    with cf.ProcessPoolExecutor(2) as ex: R_ = list(ex.map(une, L))
    M_ = matiere_lecteur(); Path('out/gary').mkdir(parents=True, exist_ok=True); im = Image.new('RGB', (C*(w+12)+12, -(-len(L)//C)*(h+36)+10), '#f4eedd'); d = ImageDraw.Draw(im); f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
    for k, (n, x) in enumerate(R_): x = cv2.cvtColor(M_(cv2.cvtColor(x, cv2.COLOR_RGB2BGR), 0), cv2.COLOR_BGR2RGB); x = Image.fromarray(x); x.save(f'out/gary/p{n:02}.jpg', quality=95); X, Y = 12+k % C*(w+12), 6+k//C*(h+36); d.text((X, Y), f'{n:02}', fill=N, font=f); im.paste(x.resize((w, h), Image.LANCZOS), (X, Y+26))
    im.save(sys.argv[1], quality=90)
