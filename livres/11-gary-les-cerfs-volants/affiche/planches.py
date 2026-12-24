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
def p06(): return bois(500, ombre(548, 862, 12, 552, 930, 22, VN)+au(548, 862, 1.45, fillette_n(I, VX, vent=5))+ombre(540, 1130, 28, 552, 1400, 70, VX)+au(540, 1130, 2.6, enfant_n(VP, DN)))
def ciel(cx, cy, r=130, so=I, t='#4d7a18', n=6, op=.17, g_=3):
    s = fond(t)+halo(cx, cy, 760, V, 7, op)+halo(cx, cy, 400, VP, 5, op)+(el(cx, cy, r, r, so) if r else ''); R = random.Random(g_)
    for i in range(n):
        y = 120+i*150+R.uniform(-40, 40); x = 540+(-1)**i*R.uniform(200, 420); w = R.uniform(500, 900); h = w*.11; P = [(x-w/2+w*q/8, y-h*(.2+.8*math.sin(math.pi*q/8))*R.uniform(.7, 1.1)) for q in range(9)]
        s += S([(a, b-7) for a, b in P]+[(x+w*.4, y+h*.1), (x-w*.4, y+h*.1)], VP if abs(y-cy) < 330 else V)+S(P+[(x+w*.42, y+h*.2), (x, y+h*.3), (x-w*.42, y+h*.2)], teinte(t, DN, .35+.06*i))
    return s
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
def p19():
    s = fond(DN)+halo(540, 520, 620, VS, 6, .13); dd = re.search(r'd="([^"]+)"', tete_dos(N)).group(1); s += g('translate(0 -7)', tete_dos(V)+oreilles(V))+oreilles(DN)
    m = g('translate(97 40) scale(.82)', bois(500, au(545, 880, 2.0, fillette_n(I, VX, vent=6)), near=0))
    s += clip(dd, fond(DN)+m+S([(-20, 960, 1), (240, 990), (390, 930), (540, 960), (690, 930), (840, 990), (1100, 960, 1), (1100, 1400, 1), (-20, 1400, 1)], DN))
    R = random.Random(4); return s+''.join(feuille(540+R.uniform(-1, 1)*250, 930+R.uniform(-20, 60), R.uniform(24, 44), R.uniform(0, 360), DN) for _ in range(26))+tr('M70 1060Q200 960 380 900M1010 1060Q880 960 700 900', '#5f8a1c', 6)
def assise_h2(c): return S([(0, -114), (7, -115), (15.5, -110), (17.6, -94), (16, -64), (17, -30, 1), (-17, -30, 1), (-16, -64), (-17.6, -94), (-15.5, -110), (-7, -115)], c)+S([(-3.8, -110, 1), (-3.6, -121, 1), (3.6, -121, 1), (3.8, -110, 1)], c)+S([(0, -140), (5, -139), (8.6, -134.6), (9, -127), (7, -119.6), (3, -116.6), (-3, -116.6), (-7, -119.6), (-9, -127), (-8.8, -134), (-5, -139.4)], c)
def p23(): return bois(500, ombre(548, 872, 14, 552, 950, 26, VN)+au(548, 872, 1.7, fillette_n(I, VX, vent=5))+ombre(400, 1250, 52, 330, 1400, 80, DN)+au(400, 1250, 3.6, ludo_n(VP, DN)))
def p24():
    """Deux dos devant la grande fenêtre ; le cerf-volant est là, et sa couleur tombe à leurs pieds."""
    c = Cam(540, 660, 720, 1.5); s = boite(c, 1.9, 3.6, 5.6, fnd='#24150e', sol=lambda x, z, k: VTV[int(abs(math.floor(x*3.2)*3+math.floor(z*2.6)*7)) % 10] if abs(x) < .8+.09*(5.6-z) and z > 2.15 and abs(((x/(1+.12*(5.6-z)))+.8) % .53-.265) < .235 else ('#241610' if k % 2 else '#1a100b'))
    d = 'M318 852V420Q330 210 540 170Q750 210 762 420V852Z'; m = fond('#4d7a18')+halo(620, 420, 420, V, 6, .2)+el(640, 380, 96, 96, I)+nuage(420, 300, 260, V)+nuage(700, 560, 300, '#5f8a1c')+colline(740, VS, 20)+''.join(D([(q, 800), (q, 736-h), (q+16, 720-h), (q+32, 736-h), (q+32, 800)], VX) for q, h in ((340, 0), (380, 12), (680, 6), (720, 0)))+colline(790, VN, 10)+tr('M470 780Q500 600 452 440', I, 4)+au(452, 420, .92, oiseau_v(), 12)
    s += halo(540, 520, 470, '#5f8a1c', 6, .08, 1.1)+clip(d, m)+tr(d, AC, 16)+tr('M466 190V852M614 190V852M318 430H762M318 640H762', '#5a2c14', 11)
    s += S([(240, 130, 1), (350, 130, 1), (330, 420), (286, 640), (262, 880, 1), (200, 880, 1)], '#5a2c14')+S([(840, 130, 1), (730, 130, 1), (750, 420), (794, 640), (818, 880, 1), (880, 880, 1)], '#5a2c14')+tr('M200 132H880', AC, 14)
    x, y = c(0, 0, 3.6); return s+rais(540, 400, ((-120, 60, 110), (-40, 380, 80), (40, 700, 80), (120, 1020, 110)), VP, .10)+ombre(x-44, y, 30, 330, 1360, 90)+ombre(x+44, y, 30, 750, 1360, 90)+au(x-42, y, 2.35, ludo_n(VP, DN))+au(x+42, y, 2.2, lila_n(VP, .06, corps=DN))+poussiere(80, (240, 360, 840, 1160), I)
HV = [[], [], []]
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
    c = Cam(540, 640, 760, 1.5)
    s += D([(-20, 912), (1100, 912), (1100, 1400), (-20, 1400)], '#1a100b'); z0 = 1.2
    j = 0
    while z0 < 4.15:
        z1 = min(4.2, z0*1.1)
        for i in range(-6, 6): xm = (i+.5)*.33; q = abs(xm)/(.95+.12*(4.2-z0)); s += D([c(i*.33+.01, 0, z0*1.005), c(i*.33+.32, 0, z0*1.005), c(i*.33+.32, 0, z1), c(i*.33+.01, 0, z1)], ((I, VP)[(i+j) % 2] if q < .75 else (V, '#5f8a1c')[(i+j) % 2]) if q < 1 else ('#33200f', '#24150e')[(i+j) % 2])
        z0 = z1; j += 1
    return s+ombre(492, 916, 26, 420, 1360, 88)+ombre(588, 916, 26, 660, 1360, 88)+au(492, 918, 2.05, ludo_n(VP, DN))+au(588, 916, 1.95, lila_r(I, IO, DN, I, 0))+rais(540, 430, ((-200, -20, 120), (-60, 380, 80), (60, 700, 80), (200, 1100, 120)), I, .08)+poussiere(90, (260, 420, 820, 1180), I)
# ------------------------------------------------------------ outils souples
def ruban(P, w, c, op=1, n=16, pointe=.0):
    """Une mèche : une courbe qui s'épaissit puis finit en pointe."""
    a, b, d, e = [np.array(q, float) for q in P]; L, R_ = [], []
    for i in range(n+1):
        u = i/n; q = (1-u)**3*a+3*u*(1-u)**2*b+3*u*u*(1-u)*d+u**3*e; t = -3*(1-u)**2*a+3*(1-u)*(1-3*u)*b+3*u*(2-3*u)*d+3*u*u*e; t = t/(math.hypot(*t) or 1); k = w*(.35+.65*math.sin(math.pi*min(1, u*1.15+.12)))*(1-u**5)
        L.append((q[0]-t[1]*k/2, q[1]+t[0]*k/2)); R_.append((q[0]+t[1]*k/2, q[1]-t[0]*k/2))
    return D(L+R_[::-1], c, op)
def smoke(x, y, h, w, c=I, op=.25, g_=1):
    R = random.Random(g_); return ''.join(tr('M'+'L'.join(f'{x+w*u*math.sin(u*7+i*1.3+g_)*(.4+.25*i)+R.uniform(-1, 1):.1f} {y-h*u:.1f}' for u in [q/24 for q in range(25)]), c, 5-i*.8, op) for i in range(4))

def miroir(dedans):
    """L'ovale du salon : le même au 3 et au 29. Rien d'autre n'est éclairé."""
    s = fond(DN)+''.join(bloc(x, 0, 60, 1040, '#130d0a', a=1) for x in range(-20, 1100, 120))
    ov = lambda r: poly(lissage([(540+r*math.sin(a*math.pi/12), 520-r*1.26*math.cos(a*math.pi/12)) for a in range(24)], 5)); s += halo(540, 520, 540, '#5f8a1c', 5, .05, 1.2)+p(ov(396), AF)+p(ov(380), AC)+p(ov(352), '#5a2c14')
    s += clip(ov(336), dedans)+clip(ov(336), D([(250, 60), (360, 60), (250, 1000), (90, 1000)], I, .08)+D([(400, 60), (430, 60), (320, 1000), (280, 1000)], I, .07))
    s += D([(-20, 1040), (1100, 1040), (1100, 1080), (-20, 1080)], A)+bloc(-20, 1080, 1120, 330, '#1d110b')+S([(330, 1040), (750, 1040), (900, 1080), (180, 1080)], VP, .7)
    for x, w, h, cc in ((88, 74, 210, VS), (176, 54, 130, AC), (250, 62, 170, V), (842, 62, 184, VS), (922, 54, 120, BL), (1002, 78, 220, '#5f8a1c')):
        b = 1052; z = -1 if x > 540 else 1; s += S([(x-w/2, b, 1), (x-w*.54, b-h*.6), (x-w*.18, b-h*.74), (x-w*.16, b-h, 1), (x+w*.16, b-h, 1), (x+w*.18, b-h*.74), (x+w*.54, b-h*.6), (x+w/2, b, 1)], teinte(cc, DN, .6))+S([(x+z*w*.40, b-8), (x+z*w*.44, b-h*.52), (x+z*w*.14, b-h*.6), (x+z*w*.02, b-12)], cc)+S([(x+z*w*.34, b-14), (x+z*w*.38, b-h*.5), (x+z*w*.26, b-h*.5), (x+z*w*.24, b-14)], I)+bloc(x-w*.22, b-h-16, w*.44, 20, AF)
        s += D([(x-w/2, 1056), (x+w/2, 1056), (mix(540, x, 1.35)+w*.6, 1240), (mix(540, x, 1.35)-w*.6, 1240)], cc, .26)
    t = S([(-20, -8, 1), (-30, -44, 1), (30, -44, 1), (20, -8, 1)], IO)+D([(-36, -60)]+[(x, -60-(14 if i % 2 else 0)) for i, x in enumerate(range(-36, 37, 6))]+[(36, -44), (-36, -44)], I)+S([(-16, -10), (-28, 40), (-46, 120), (-34, 128), (-12, 60), (-2, 0)], IO)+S([(16, -10), (28, 40), (46, 120), (34, 128), (12, 60), (2, 0)], '#a89a78')+el(0, -18, 8, 8, AF)
    return s+el(590, 1066, 130, 12, DN, op=.5)+au(560, 1050, 1.5, t, 84)
def p03(): return miroir(g('translate(0 -110) scale(1)', place(0, 1.5)))
def place(elle=1, kc=1.25):
    """La place, prise de loin et de haut : un grand vide de pavés, elle seule au milieu, le village tout autour."""
    s = fond(VS); cx = 540; c = Cam(cx, 330, 760, 6.4); z0 = 14.2
    s += halo(cx, 230, 640, V, 7, .15)+halo(cx, 230, 320, VP, 5, .2)+el(cx, 206, 96, 96, I)+''.join(nuage(*q) for q in ((210, 190, 520, VN), (900, 290, 460, VN), (760, 100, 420, '#1c4210')))
    for i, (x, w, h) in enumerate(((-40, 170, 300), (110, 130, 215), (225, 120, 160), (335, 110, 120), (640, 110, 125), (738, 120, 165), (846, 130, 220), (962, 170, 310))):
        t = (VX, '#0a1f07', '#0d280a', '#12330b')[min(i, 7-i)]; z = 1 if x < 540 else -1; b = 560; s += S([(x, b, 1), (x-5, b-h*.62, 1), (x+w*.2, b-h*.92), (x+w*.5, b-h), (x+w*.8, b-h*.92), (x+w+5, b-h*.62, 1), (x+w, b, 1)], t)+tr(f'M{x+w/2+z*w*.04:.0f} {b-h:.0f}Q{x+w/2+z*w*.36:.0f} {b-h*.94:.0f} {x+w/2+z*(w/2+5):.0f} {b-h*.62:.0f}V{b-h*.2:.0f}', V, 4)+bloc(x+w*.3, b-h*1.14, w*.1, h*.24, t)
    s += clocher(cx, 560, 330, '#0e2609', '#0a1606')+tr('M503 362L538 192', V, 4)+D([(-20, 545), (1100, 545), (1100, 1400), (-20, 1400)], '#0d280a')
    def col(a, z, R):
        e = math.hypot(a/6.6, (z-z0)/6.8)+R.uniform(-.05, .05); w = R.random()
        return (I if w < .6 else VP) if e < .34 else (VP if w < .6 else V) if e < .6 else (V if w < .7 else '#7aa01c') if e < .82 else ('#5f8a1c' if w < .6 else VS) if e < 1 else ('#1c4a0f' if w < .5 else '#143609')
    s += pavage(c, 4.8, 24, col, 1.042, .52, 700)+D([(cx-30, 230), (cx+30, 230), (cx+330, 1000), (cx-330, 1000)], I, .10)+D([(cx-12, 230), (cx+16, 230), (cx+150, 960), (cx-150, 960)], I, .12)
    x, y = c(0, 0, z0); fig = ombre(x, y, 22*kc, x, y+210, 46*kc, '#0a1d08', .85)+(lila_assise(x, y, kc) if elle else au(x, y, kc*.72, chaise(AF, A, BL))); L = [(z0, fig)]; R = random.Random(6)
    for n, r in enumerate((7.3, 8.05, 8.8, 9.6, 10.4)):
        m = 34+n*5
        for i in range(m):
            a = 2*math.pi*(i+(n % 2)*.5)/m+R.uniform(-.03, .03); X, Z = r*math.cos(a), z0+r*.93*math.sin(a)+R.uniform(-.1, .1)
            if Z < 3.2: continue
            x, y = c(X, 0, Z); k = 760/Z/118*R.uniform(.94, 1.06); f = max(0, min(1, (Z-6)/9)); cc = mix_(DN, '#12330b', f); lu = VP if n == 0 else V if n < 3 else '#5f8a1c'; z = -1 if X > 0 else 1; ty = TYPES[(i*4+n*2) % 9]
            if not -90 < x < 1170: continue
            co = lambda q, b=300: S([(-15, 30), (15, 30), (46, 44), (58, 78), (60, min(130, b), 1), (56, b, 1), (-56, b, 1), (-60, min(130, b), 1), (-58, 78), (-46, 44)], q)
            if Z > z0+3: lu = '#2f6414'
            L.append((Z, au(x, y-1.55*760/Z, k, g(f'translate({z*2.6*min(1, abs(X)/3):.1f} -3)', co(lu, 96 if Z > z0 else 300)+tete(ty, lu, lu))+co(cc, 520 if Z < z0-5 else 300)+tete(ty, cc, mix_(cc, AF, .5 if Z < z0 else .15)))))
    return s+''.join(q for _, q in sorted(L, key=lambda e: -e[0]))+poussiere(50, (330, 330, 760, 860), I, 7)
def mix_(a, b, u): return teinte(a, b, u)
def p04(): return place()
def p05():
    """Sa tresse, de dos, dans la lumière du sous-bois : une seule forme nette, faite de brins qui se croisent."""
    s = bois(430, near=0, g_=8)+rais(540, 430, ((-60, 100, 90), (60, 980, 90)), I, .12)
    s += S([(120, 1410, 1), (150, 1130), (250, 1000), (410, 930), (470, 890, 1), (478, 760, 1), (602, 760, 1), (610, 890, 1), (670, 930), (830, 1000), (930, 1130), (960, 1410, 1)], DN)+tr('M152 1130Q190 1010 420 928M928 1130Q890 1010 660 928', VP, 7)
    s += S([(468, 700, 1), (482, 850), (490, 905, 1), (590, 905, 1), (598, 850), (612, 700, 1)], '#4a2716')+S([(376, 560), (362, 606), (380, 660), (404, 668, 1), (404, 560, 1)], '#4a2716')+S([(704, 560), (718, 606), (700, 660), (676, 668, 1), (676, 560, 1)], '#4a2716')
    # la tête : des mèches larges, de la raie jusqu'à la nuque, qui se rejoignent
    O = lissage([(540, 362), (636, 384), (700, 468), (706, 580), (668, 690), (596, 768), (540, 790), (484, 768), (412, 690), (374, 580), (380, 468), (444, 384)], 10); C_ = ('#a8792c', '#c9a04a', BL, '#dcbd6c', '#fbf3d2', BL, I)
    f = fond('#b98d38')
    for z in (-1, 1):
        B_ = lambda q: [(540+z*q*(1.18*math.sin(math.pi*min(1, u*.98)**.80))+z*3, mix(366-10*q/170, 800, u)) for u in [k/30 for k in range(31)]]
        for k in range(7): a, b = B_(k*27), B_((k+1)*27); f += D(a+b[::-1], C_[k])+tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in B_(k*27+11)), teinte(C_[k], '#8a5a1e', .35), 2.4)
    s += p(poly(O), DN, DN, 6)+clip(poly(O), f)
    # la tresse
    ax = lambda y: 540+34*math.sin((y-760)/150); n = 7; y = 780
    for k in range(n):
        w = mix(112, 78, k/n); h = w*1.02; z = 1 if k % 2 else -1; x = ax(y); r = -math.degrees(math.atan(34/150*math.cos((y-760)/150)))
        G = [(-34, -62), (42, -66), (98, -18), (92, 42), (30, 98), (-34, 124), (-42, 72), (-4, 20)]
        br = lambda c1, c2, c3: S(G, '#33200f')+g('scale(.94)', S(G, c1)+S([(20, -64), (66, -44), (97, -12), (90, 42), (34, 92), (-30, 120), (34, 66), (62, 10)], c2)+tr('M-6 -56Q56 -14 34 42Q10 84 -28 104M-22 -50Q30 -10 8 40', c3, 4))
        s += g(f'translate({x+z*w*.06:.1f} {y:.1f}) rotate({r:.1f}) scale({z*w/100:.3f} {w*.0092:.3f})', br('#c9a04a' if z < 0 else '#dcbd6c', BL if z < 0 else I, '#a8792c')); y += h*.66
    x = ax(y); s += S([(x-26, y+20, 1), (x-46, y+90), (x-30, y+170), (x-6, y+214, 1), (x+4, y+180), (x+22, y+206, 1), (x+44, y+130), (x+40, y+70), (x+26, y+20, 1)], BL)+S([(x+4, y+20, 1), (x+20, y+90), (x+22, y+206, 1), (x+44, y+130), (x+40, y+70), (x+26, y+20, 1)], I)+tr(f'M{x-14} {y+30}Q{x-28} {y+110} {x-8} {y+200}M{x+2} {y+30}Q{x-4} {y+110} {x+4} {y+170}', '#c9a04a', 3)
    s += S([(x, y+22), (x-74, y-10), (x-86, y+34), (x-58, y+56)], AC)+S([(x, y+22), (x+74, y-6), (x+88, y+36), (x+60, y+58)], A)+S([(x-4, y+24), (x-44, y+116, 1), (x-14, y+120, 1), (x+6, y+30)], A)+bloc(x-24, y+6, 48, 32, AC)
    R = random.Random(4)
    for i in range(14): z = R.choice((-1, 1)); a = R.uniform(.2, 2.2); x, y = 540+z*166*math.sin(a), 560-196*math.cos(a); s += ruban(((x-z*10, y), (x+z*20, y-24), (x+z*R.uniform(30, 60), y+R.uniform(-20, 30)), (x+z*R.uniform(50, 100), y+R.uniform(0, 90))), R.uniform(3, 5), I)
    R = random.Random(1); return s+poussiere(60, (300, 200, 1000, 1100), I, 8)+''.join(feuille(540+z*R.uniform(380, 580), R.uniform(-20, 250), R.uniform(40, 80), R.uniform(0, 360), DN) for z in (-1, 1) for _ in range(20))
def fraisier(x, y, k, r=0, c1=V, c2=VP, g_=1):
    """Un plant de fraises des bois, contre la lumière : feuilles à trois lobes, fruits qui pendent."""
    R = random.Random(g_); s = ''
    for a, l in ((-58, 200), (-24, 290), (14, 260), (50, 190)):
        a += R.uniform(-8, 8); bx, by = l*math.sin(math.radians(a)), -l*math.cos(math.radians(a)); s += tr(f'M0 0Q{bx*.2:.0f} {by*.7:.0f} {bx:.0f} {by:.0f}', VS, 7)
        for d in (-68, 0, 68):
            q = [(0, 0)]+[(z*w_, -h_) for z in (1,) for w_, h_ in ((20, 14), (30, 30), (37, 34), (38, 52), (43, 60), (34, 74), (30, 92), (14, 100))]+[(0, 114)]+[(-w_, -h_) for w_, h_ in ((14, 100), (30, 92), (34, 74), (43, 60), (38, 52), (37, 34), (30, 30), (20, 14))]; q[9] = (0, -114)
            s += au(bx, by, .82, D(q, c1)+D([(0, 0)]+q[1:9]+[(0, -114)], c2)+tr('M0 0V-104'+''.join(f'M0 {-h_}L{z*30} {-h_-20}' for h_ in (18, 40, 62) for z in (-1, 1)), VS, 3), a*.6+d)
    for a, l, q in ((-40, 230, 1.), (4, 330, 1.25), (34, 250, .95)):
        bx, by = l*math.sin(math.radians(a)), -l*math.cos(math.radians(a)); s += tr(f'M0 0Q{bx*.3:.0f} {by*1.25:.0f} {bx:.0f} {by*1.02:.0f}q{12 if a >= 0 else -12} 6 {16 if a >= 0 else -16} 34', '#5f8a1c', 5)+baie(bx+(16 if a >= 0 else -16), by*1.02+34, q)
    return au(x, y, k, s, r)
def baie(x, y, k): return au(x, y, k, S([(0, 62, 1), (-22, 40), (-31, 14), (-20, -4), (0, -8), (20, -4), (31, 14), (22, 40)], '#8a2f16')+S([(2, 54), (20, 36), (27, 14), (17, 0), (4, 6), (8, 30)], '#d2683a')+S([(14, 34), (21, 16), (16, 6), (11, 18)], '#f3b98a')+''.join(el(a, b, 2, 3.2, BL) for a, b in ((-18, 12), (-8, 22), (-14, 32), (-2, 40), (-4, 6), (8, 14), (4, 28), (16, 24), (-6, 50)))+S([(0, -4), (-28, 6), (-14, -10), (-20, -24), (0, -14), (20, -24), (14, -10), (28, 6)], V))
def p07():
    """Accroupis dans l'herbe, on les voit entre les fraisiers ; le panier est posé entre eux."""
    pn = el(0, 2, 40, 6, DN, op=.6)+tr('M-27 -26C-24 -74 24 -74 27 -26', DN, 5)+S([(-32, -28, 1), (32, -28, 1), (25, 0), (-25, 0)], DN)+tr('M-32 -28H32', AC, 4)+''.join(el(q, -31, 7, 6, '#b5482a') for q in (-20, -8, 4, 16))
    f = ombre(440, 960, 22, 390, 1200, 40, VN)+ombre(640, 960, 22, 690, 1200, 40, VN)+au(440, 960, 2.7, enfant_n(VP, DN))+au(642, 960, 2.6, fillette_n(I, DN, vent=4))+au(540, 966, 1.5, pn)
    s = bois(470, f, g_=5, near=0)+rais(540, 470, ((-50, 160, 90), (50, 920, 90)), I, .09)+S([(-20, 1180, 1), (300, 1230), (800, 1230), (1100, 1170, 1), (1100, 1400, 1), (-20, 1400, 1)], VX)
    s += fraisier(890, 1370, 1.45, 8, V, VP, 2)+fraisier(150, 1390, 1.65, -6, V, VP, 5)+fraisier(500, 1470, 1.0, 4, '#5f8a1c', V, 7)
    R = random.Random(2); return s+''.join(feuille(R.uniform(-20, 1100), R.uniform(1330, 1410), R.uniform(50, 90), R.uniform(-60, 60), DN) for _ in range(26))+''.join(feuille(540+z*R.uniform(300, 580), R.uniform(-20, 260), R.uniform(40, 80), R.uniform(0, 360), DN) for z in (-1, 1) for _ in range(20))
def champs(y0=330, g_=4):
    """La Normandie vue de haut : une marqueterie de champs, de haies, un chemin."""
    R = random.Random(g_); c = Cam(540, 120, 900, 5.4); s = D([(-20, y0-60), (1100, y0-60), (1100, 1400), (-20, 1400)], VS); zs = [23]
    while zs[-1] > 3.4: zs.append(zs[-1]*R.uniform(.76, .86))
    T_ = (V, '#5f8a1c', VS, VP, '#7aa01c', VN, '#a9c43c', '#4d7a18')
    for j, (za, zb) in enumerate(zip(zs, zs[1:])):
        xs = [-16]
        while xs[-1] < 16: xs.append(xs[-1]+R.uniform(1.6, 3.6)*(.7+za/16))
        for i, (xa, xb) in enumerate(zip(xs, xs[1:])):
            o = lambda x, z: c(x+.5*math.sin(z*1.1+j), 0, z+.35*math.sin(x*.8)); P = [o(xa, za), o((xa+xb)/2, za), o(xb, za), o(xb, zb), o((xa+xb)/2, zb), o(xa, zb)]
            if max(q[0] for q in P) < -40 or min(q[0] for q in P) > 1120: continue
            cc = T_[R.randrange(8)]; s += D(P, cc)
            if R.random() < .55:
                n = R.randint(4, 8); s += ''.join(tr(M(*(tuple(np.array(P[0])*(1-u)+np.array(P[2])*u), tuple(np.array(P[5])*(1-u)+np.array(P[3])*u))), teinte(cc, VX, .22), 3) for u in [(q+.5)/n for q in range(n)])
            for q in range(int(26/za*4)+3): u = R.random(); a = np.array(P[5])*(1-u)+np.array(P[3])*u; r = R.uniform(40, 80)/zb; s += feuillage(a[0], a[1]-r*.4, r, VX if R.random() < .6 else VN, q+i)
    return s, c
def p08():
    """On vole avec le cerf-volant ; tout en bas, un petit garçon tient le fil."""
    s, c = champs(); s = fond(VP)+halo(790, 90, 520, I, 6, .25)+el(790, 100, 84, 84, I)+nuage(300, 110, 460, I)+nuage(620, 200, 380, '#e3e9b4')+s; R = random.Random(3)
    for q, w, h in ((150, 40, 0), (196, 30, 12), (232, 44, 4), (320, 38, 8)): s += D([(q, 470), (q, 446-h), (q+w*.5, 430-h), (q+w, 446-h), (q+w, 470)], VX)
    s += D([(286, 470), (286, 420), (297, 372), (308, 420), (308, 470)], VX)
    x, y = 800, 1010; s += D([(x-10, y), (x+10, y), (x-150, y+150), (x-196, y+140)], VX, .75)+au(x, y, .95, enfant_n(I, DN))
    s += tr(f'M{x+3} {y-62}Q720 820 470 640', I, 4)
    P = [(470, 790), (560, 870), (500, 960), (590, 1040), (548, 1130)]; s += tr('M450 700'+''.join(f'Q{(a[0]+b[0])/2+30} {(a[1]+b[1])/2-20} {b[0]} {b[1]}' for a, b in zip([(450, 700)]+P, P)), DN, 6)
    s += baie(P[0][0], P[0][1]-10, 1.4)+au(*P[1], 1.5, D([(0, 0), (-46, -26), (-42, 26)], BL)+D([(0, 0), (46, -26), (42, 26)], I)+el(0, 0, 9, 9, A), 16)+feuille(*P[2], 48, 24, VP)+tr(M((P[2][0]-16, P[2][1]-46), (P[2][0]+16, P[2][1]+46)), VS, 4)+au(*P[3], 1.4, D([(0, 0), (-46, -26), (-42, 26)], AC)+D([(0, 0), (46, -26), (42, 26)], A), -12)+au(*P[4], 1.1, D([(0, 0), (-46, -26), (-42, 26)], V)+D([(0, 0), (46, -26), (42, 26)], VP), 20)
    return s+au(450, 470, 4.3, re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{float(m[1])*.5:.2f}"', oiseau_v(0, (I, VP, V, BL, AC, V))), -16)
def p11():
    """Une chaumière sous un grand arbre ; deux petites fenêtres veillent, et leur lumière descend dans l'herbe."""
    s = fond(DN)+halo(760, 300, 640, VS, 8, .13)+halo(760, 300, 300, '#5f8a1c', 5, .12)+el(760, 300, 104, 104, I)+poussiere(90, (0, 0, 1080, 620), VP, 3)+nuage(250, 250, 520, '#0d280a')+nuage(900, 470, 520, '#0d280a')
    s += S([(-20, 700), (200, 640), (520, 690), (820, 650), (1100, 700, 1), (1100, 1400, 1), (-20, 1400, 1)], '#0d280a')+S([(-20, 900), (220, 800), (560, 770), (860, 830), (1100, 900, 1), (1100, 1400, 1), (-20, 1400, 1)], VN)
    # le toit de chaume, souple, de guingois
    s += S([(300, 830, 1), (306, 720), (330, 690), (700, 684), (744, 716), (748, 834, 1)], '#1d140e')+''.join(tr(f'M{x} {700+(i % 2)*6}L{x+dx} 830', '#33200f', 11) for i, (x, dx) in enumerate(((372, -6), (420, 26), (500, 2), (560, -22), (628, 4), (690, 12))))
    s += S([(246, 742), (300, 620), (372, 540), (520, 520), (668, 536), (744, 612), (806, 736), (770, 748), (640, 716), (520, 722), (400, 716), (284, 756)], '#0b0705')+tr('M250 738Q304 618 374 540Q520 516 668 536Q746 612 802 732', V, 7)
    R = random.Random(5); s += ''.join(tr(f'M{x:.0f} {y:.0f}q{(x-525)*.05:.0f} 20 {(x-525)*.14:.0f} {R.uniform(34, 60):.0f}', '#2a1a10', 5) for x, y in ((R.uniform(330, 720), R.uniform(560, 680)) for _ in range(70)))+S([(620, 560, 1), (624, 480), (668, 478), (674, 562, 1)], '#0b0705')+smoke(648, 470, 250, 60, VP, .3, 2)
    for x, w, f in ((390, 84, au(420, 830, .62, facteur_n(I, DN))+au(462, 762, .20, oiseau_v(0, (V, I, VP, AC, BL, V), DN), -8)), (590, 80, au(630, 832, .66, ludo_n(I, DN)))):
        d = f'M{x} 812V768Q{x+4} 742 {x+w/2} 738Q{x+w-4} 742 {x+w} 768V812Z'; s += halo(x+w/2, 780, 150, AC, 5, .09)+p(d, BL, '#33200f', 9)+clip(d, f)+tr(f'M{x+w/2} 740V812M{x} 776H{x+w}', '#33200f', 5)
        xb = x+w/2+(x+w/2-540)*1.5; s += S([(x+6, 836, 1), (x+w-6, 836, 1), (xb+130, 1130), (xb+30, 1210), (xb-110, 1170)], BL, .16)+S([(x+14, 836, 1), (x+w-14, 836, 1), (xb+80, 1070), (xb, 1120), (xb-70, 1090)], BL, .22)
    # le grand arbre penché
    s += S([(110, 1010, 1), (150, 900), (160, 740), (120, 560), (60, 440), (100, 430), (166, 540), (190, 420), (214, 420), (210, 580), (300, 470), (320, 484), (232, 650), (226, 780), (236, 910), (290, 1010, 1)], DN)
    for i in range(130): a, q = R.uniform(0, 2*math.pi), math.sqrt(R.random()); x, y = 170+280*q*math.cos(a), 330+190*q*math.sin(a); s += feuille(x, y, R.uniform(22, 44), R.uniform(0, 360), DN if R.random() < .8 else VN if x < 300 else V)
    for i in range(170): x, y = R.uniform(0, 1080), R.uniform(850, 1390); h = 14+(y-840)*.13; lit = abs(x-430+(y-840)*.25) < 80 or abs(x-630-(y-840)*.3) < 80; s += tr(f'M{x:.0f} {y:.0f}q{R.uniform(-4, 4):.0f} -{h*.6:.0f} {R.uniform(-12, 12):.0f} -{h:.0f}', BL if lit and y < 1130 and R.random() < .6 else (DN if y > 1150 else '#0d280a') if R.random() < .7 else VS, 5)
    return s
def p18():
    """La neige : ses pas s'effacent derrière lui."""
    s = fond(VX)+halo(620, 330, 700, VS, 8, .16)+halo(620, 330, 360, V, 5, .12)+el(620, 320, 116, 116, I); R = random.Random(8)
    s += S([(-20, 640), (260, 590), (620, 630), (900, 584), (1100, 620, 1), (1100, 900, 1), (-20, 900, 1)], '#0d280a')+''.join(arbre(-20+i*58, 690+12*math.sin(i), 130+50*(i % 3), '#081805', i+2) for i in range(20) if not 9 < i < 12)
    s += S([(-20, 720), (240, 680), (600, 700), (880, 672), (1100, 710, 1), (1100, 1400, 1), (-20, 1400, 1)], '#a9b98a')+S([(330, 690), (640, 698), (820, 690), (1000, 900), (1100, 1160, 1), (1100, 1400, 1), (120, 1400, 1), (210, 1010)], VP)+S([(500, 694), (660, 698), (760, 860), (840, 1120), (900, 1400, 1), (300, 1400, 1), (380, 1080)], I)
    for x, y, w, z in ((120, 1010, 58, 1), (300, 860, 34, 1), (905, 900, 40, -1), (1000, 1120, 74, -1)):          # des troncs noirs, leurs ombres couchées vers nous
        s += D([(x-w*.4, y), (x+w*.4, y), (x+(x-620)*.9+w*.9, y+560), (x+(x-620)*.9-w*.9, y+560)], VS, .75)+S([(x-w*.9, y+10, 1), (x-w*.42, y-w), (x-w*.34, 420), (x-w*.3+z*w*.4, -30, 1), (x+w*.3+z*w*.4, -30, 1), (x+w*.36, 420), (x+w*.44, y-w), (x+w*.9, y+10, 1)], DN)+tr(f'M{x+z*w*.42:.0f} {y-w}Q{x+z*w*.34:.0f} 420 {x+z*w*.3+z*w*.4:.0f} 0', V, 4)
        for q in range(4): h = R.uniform(120, 560); zz = R.choice((-1, 1)); s += tr(f'M{x} {h:.0f}q{zz*w*1.2:.0f} {-w*.6:.0f} {zz*w*2.6:.0f} {-w*2:.0f}', DN, max(4, w*.14))
    for i in range(11):                                                      # les pas : nets près de lui, comblés près de nous
        u = i/10; y = 1010+360*u**1.2; k = .55+1.25*u; o = max(0, 1-u*1.25); x = 584-34*u+(-1)**i*17*k
        if o > .04: s += el(x, y, 11*k, 7*k, '#5f7a4a', op=o)+el(x, y-3*k, 9*k, 4*k, VS, op=o)
    s += D([(576, 984), (612, 984), (566, 1330), (430, 1320)], VS, .5)+au(594, 988, 2.05, ludo_n(VP, DN))
    for i in range(70): x, y = R.uniform(0, 1080), R.uniform(0, 1390); q = R.uniform(2.5, 7); s += el(x, y, q, q, I, op=R.uniform(.5, 1))
    return s+S([(-20, 1330), (200, 1290), (420, 1340), (700, 1300), (1100, 1350, 1), (1100, 1400, 1), (-20, 1400, 1)], '#c3cfa0')
def p20():
    """Le soir couche la fenêtre sur le mur. Deux ombres ; un seul homme."""
    s = fond('#160d09')+halo(560, 500, 640, A, 7, .12); R = random.Random(6)
    q = lambda u, v: (mix(230, 930, u)+90*(v-.5)+8*math.sin(v*5), mix(120, 850, v)-90*(u-.5)-40*math.sin(math.pi*u)*(1-v))
    for i in range(3):
        for j in range(4):
            e = .022; P = [q(u, v) for u, v in [((i+t)/3+(e if t == 0 else 0), j/4+e) for t in (0, .5)]+[((i+1)/3-e, j/4+e), ((i+1)/3-e, (j+1)/4-e), ((i+.5)/3, (j+1)/4-e), (i/3+e, (j+1)/4-e)]]; s += D(P, teinte(BL, AC, min(1, .16*abs(i-1)+.17*abs(j-1.2)+R.uniform(0, .22))))
    m = poly([q(u, 0) for u in (0, .33, .66, 1)]+[q(1, 1), q(.5, 1), q(0, 1)]); o = '#33170c'
    f = au(440, 1010, 5.4, assise_h2(o))+au(742, 1016, 5.0, S([(0, -112), (12, -109), (14, -101), (10.6, -88), (15, -40), (-15, -40), (-10.6, -88), (-14, -101), (-12, -109)], o)+S([(0, -137), (7, -134.5), (9, -127), (7, -118), (0, -113), (-7, -118), (-9, -127), (-7, -134.5)], o)+cheveux(.2, c=o))
    for i in range(46): x, y = 860+R.gauss(0, 90), 210+R.gauss(0, 90); f += feuille(x, y, R.uniform(20, 38), R.uniform(0, 360), o, .85)      # l'ombre d'une branche
    s += clip(m, f+tr('M960 60Q880 200 760 300M900 160L820 170', o, 9))
    s += rais(1160, -60, ((0, 160, 190), (0, 560, 150)), BL, .07)+bloc(-20, 1010, 1120, 400, DN)
    # tout le premier plan en contre-jour : une table ronde, deux bols qui fument, une chaise vide, lui
    s += S([(190, 1016), (330, 984), (560, 974), (800, 984), (930, 1016), (800, 1046), (560, 1056), (320, 1046)], '#24130c')+tr('M192 1014Q300 980 560 974Q820 980 928 1014', AC, 6)+S([(520, 1050, 1), (600, 1050, 1), (584, 1200), (660, 1400, 1), (460, 1400, 1), (536, 1200)], '#170d08')
    for x in (440, 742): s += S([(x-46, 962, 1), (x+46, 962, 1), (x+34, 1000), (x+14, 1008), (x-14, 1008), (x-34, 1000)], DN)+tr(f'M{x-46} 962H{x+46}', BL, 5)+smoke(x, 952, 150, 40, BL, .35, x)
    s += S([(700, 1400, 1), (704, 1130), (716, 1096), (828, 1096), (840, 1130), (846, 1400, 1), (818, 1400, 1), (812, 1210), (732, 1210), (728, 1400, 1)], DN)+S([(700, 1110), (724, 1092), (820, 1092), (846, 1110), (852, 1230, 1), (870, 1262), (858, 1290, 1), (846, 1420, 1), (822, 1420, 1), (816, 1296, 1), (728, 1296, 1), (722, 1420, 1), (698, 1420, 1), (686, 1290, 1), (674, 1262), (692, 1230, 1)], '#4a2716')+S([(728, 1130, 1), (816, 1130, 1), (820, 1220, 1), (724, 1220, 1)], DN)+tr('M702 1112Q712 1092 728 1090H818Q836 1092 844 1112M676 1262Q772 1240 868 1262', AC, 6)
    return s+g('translate(330 1500) scale(4.3)', filet(lambda k: assise_h2(k or DN), BL, 1.2))+S([(230, 1400, 1), (238, 1262), (330, 1240), (424, 1262), (432, 1400, 1)], '#120a07')+tr('M238 1262Q330 1236 424 1262', AC, 6)
def p21():
    """Elle revient par les blés, dans le soleil. Pas de seuil : un chemin, et son ombre qui arrive la première."""
    s = fond(A)+halo(560, 600, 900, AC, 6, .22)+halo(560, 600, 560, BL, 6, .16)+el(560, 590, 236, 236, I)
    for x, y, w, cc in ((190, 250, 620, AF), (930, 170, 560, AF), (860, 400, 420, '#6b3813')): s += nuage(x, y, w, cc)
    s += S([(-20, 770), (230, 730), (420, 752), (700, 744), (900, 722), (1100, 760, 1), (1100, 900, 1), (-20, 900, 1)], '#6b3813')+''.join(arbre(x, 760, h, '#33190e', i+2) for i, (x, h) in enumerate(((60, 120), (150, 80), (960, 110), (1040, 150))))
    s += D([(-20, 770), (1100, 770), (1100, 1400), (-20, 1400)], AF)+S([(530, 770, 1), (592, 770, 1), (640, 900), (570, 1060), (700, 1400, 1), (230, 1400, 1), (380, 1060), (520, 900)], BL)+S([(552, 770, 1), (574, 770, 1), (596, 900), (500, 1060), (520, 1400, 1), (380, 1400, 1), (440, 1060), (560, 900)], I, .8)
    x, y = 562, 836; s += S([(x-16, y, 1), (x+16, y, 1), (x+26, 930), (530, 1080), (530, 1400, 1), (340, 1400, 1), (430, 1080), (x-26, 930)], AF, .95)+au(x, y, 1.95, lila_n(I, .9, corps=DN))
    R = random.Random(7); bd = lambda y, z: (lambda u: 556+z*mix(26, 250, u**1.2)+(-70*math.sin(math.pi*u)*u-90*u*u*.9))((y-770)/630)
    for j in range(26):                                                      # les blés, rang après rang, l'épi pris par le soleil
        u = (j+.5)/26; yb = 782+640*u**1.45; k = .16+1.15*u**1.3
        for i in range(int(130-84*u)):
            xb = R.uniform(-30, 1110); z = -1 if xb < bd(min(1400, yb), 0) else 1
            if (xb-bd(min(1400, yb), z))*z < 0: continue
            pr = 1-min(1, abs(xb-540)/640); cc = teinte(teinte((BL, AC, '#dcae5a')[R.randrange(3)], '#6b2f10', min(.85, u*1.0)), '#33190e', .45*(1-pr)); h = 120*k*R.uniform(.8, 1.15); q = (18+R.uniform(-8, 8))*k
            s += tr(f'M{xb:.0f} {yb:.0f}q{q*.1:.0f} {-h*.6:.0f} {q:.0f} {-h:.0f}', teinte(cc, '#33190e', .35), max(1.6, 4*k))
            if k < .55: s += S([(xb+q*.9, yb-h*.92), (xb+q-7*k, yb-h*1.12), (xb+q*1.4, yb-h*1.36), (xb+q+9*k, yb-h*1.12)], cc, n=3)
            else: s += au(xb+q, yb-h, k, tr('M0 4L0 -78M0 -20L-22 -84M0 -20L22 -84M0 -40L-10 -96M0 -40L10 -96', teinte(cc, '#33190e', .3), 2)+''.join(S([(0, -y_), (z_*13, -y_-8), (z_*12, -y_-22), (z_*2, -y_-16)], cc if z_ > 0 else teinte(cc, '#33190e', .3), n=3) for y_ in (0, 14, 28, 42) for z_ in (-1, 1))+S([(0, -54), (-6, -64), (0, -78), (6, -64)], cc, n=3), 10)
    return s+poussiere(80, (150, 420, 1000, 1200), I)
def p22():
    """La nuit, la neige, une voiture allemande. Elle marche vers les phares ; les siens restent derrière elle."""
    s = fond(VX)+halo(540, 610, 700, VS, 6, .16)+halo(540, 610, 420, '#5f8a1c', 5, .14); R = random.Random(9)
    s += ''.join(arbre(x, 640, h, '#0a1f07', i) for i, (x, h) in enumerate(((60, 260), (190, 190), (330, 150), (740, 160), (880, 200), (1030, 270))))
    s += S([(-20, 640), (300, 622), (780, 624), (1100, 644, 1), (1100, 1400, 1), (-20, 1400, 1)], '#1c4a0f')
    s += D([(405, 640), (440, 640), (520, 1400), (-260, 1400)], VP, .55)+D([(640, 640), (675, 640), (1340, 1400), (560, 1400)], VP, .55)+D([(412, 640), (434, 640), (400, 1400), (-60, 1400)], I, .75)+D([(646, 640), (668, 640), (1140, 1400), (680, 1400)], I, .75)
    # la voiture, de face, une masse ; les deux phares
    s += S([(430, 540), (460, 462), (490, 446), (590, 446), (620, 462), (650, 540)], DN)+D([(474, 470), (606, 470), (626, 532), (454, 532)], '#12330b')+S([(352, 660, 1), (346, 590), (380, 548), (470, 530), (610, 530), (700, 548), (734, 590), (728, 660, 1)], DN)+bloc(338, 636, 404, 20, '#0a0605')+bloc(366, 646, 50, 44, DN)+bloc(664, 646, 50, 44, DN)
    for x in (423, 657): s += halo(x, 594, 210, VP, 6, .10)+halo(x, 594, 110, I, 4, .22)+el(x, 594, 36, 36, I)
    # les officiers, de chaque côté
    of = lambda k: S([(-11, 0, 1), (-9, -54, 1), (9, -54, 1), (11, 0, 1), (3, 0, 1), (0, -40), (-3, 0, 1)], k)+S([(-19, -34, 1), (-13, -78), (-17, -106), (-8, -113), (8, -113), (17, -106), (13, -78), (19, -34, 1)], k)+S([(0, -136), (7, -132), (7, -120), (0, -114), (-7, -120), (-7, -132)], k)+S([(-8, -130, 1), (-15, -138), (-6, -146), (8, -146), (15, -138), (8, -130, 1)], k)
    for x, k in ((540, 1.62), (286, 1.5), (800, 1.5)): s += au(x, 706, k, filet(lambda q: of(q or DN), VP, 1.6 if x > 540 else -1.6))
    s += ombre(540, 706, 22, 540, 900, 40, VX, .8)
    # elle, seule dans la neige, entre eux et les siens
    x, y = 548, 926; s += D([(x-26, y), (x+26, y), (x+88, 1400), (x-88, 1400)], VX, .88)+au(x, y, 2.05, lila_n(I, .25, corps=DN))
    for i in range(7): q = i/7; s += el(548+(-1)**i*13, 950+q*190, 8+q*6, 5+q*3, '#0a1f07', op=.7)
    # sa famille, de dos, au premier plan
    for x, y, k, ty in ((150, 1130, 2.7, 'feutre'), (330, 1190, 2.45, 'chignon'), (890, 1220, 2.1, 'nu')):
        co = lambda q: S([(-15, 26), (15, 26), (46, 42), (60, 74), (68, 130, 1), (72, 400, 1), (-72, 400, 1), (-68, 130, 1), (-60, 74), (-46, 42)], q); z = 1 if x < 540 else -1
        s += au(x, y, k, g(f'translate({z*2.2} -1.8)', co(VP)+tete(ty, VP, VP))+co(DN)+tete(ty, DN, '#1d110b'))
    return s+poussiere(150, (0, 60, 1080, 1300), I, 4, (2, 6))
def p25():
    """Derrière le rideau : ils la regardent passer."""
    s = fond(DN); d = 'M190 1010V250Q196 150 540 128Q884 150 890 250V1010Z'
    c = Cam(540, 560, 700, 2.4); m = fond(VS)+halo(540, 330, 520, V, 7, .17)+halo(540, 330, 260, VP, 5, .2)+el(540, 330, 78, 78, I)+nuage(330, 260, 300, '#1c4a0f')+nuage(760, 420, 300, '#1c4a0f')
    m += clocher(690, 640, 300, VN, VX)+''.join(S([(x, 660, 1), (x+4, 560-h), (x+w*.2, 530-h), (x+w*.5, 500-h), (x+w*.86, 534-h), (x+w, 562-h), (x+w, 660, 1)], cc)+tr(f'M{x+4} {560-h}Q{x+w*.24} {522-h} {x+w*.5} {500-h}T{x+w} {562-h}', V, 4) for x, w, h, cc in ((180, 130, 60, VX), (300, 110, 10, '#0d280a'), (400, 90, 24, VX), (560, 90, 0, '#0d280a'), (740, 160, 50, VX)))
    m += D([(150, 640), (930, 640), (930, 1100), (150, 1100)], '#12330b')+pavage(c, 2.6, 16, lambda a, z, R: ((I if R.random() < .4 else VP) if R.random() < .8 else V) if abs(a+.05) < .75 else (VS if R.random() < .5 else '#1c4a0f') if abs(a) < 1.8 else '#143609', 1.09, .42, 420)
    m += ombre(462, 812, 13, 440, 980, 28, VX, .85)+au(462, 812, 1.5, lila_n(I, .3, corps=DN)); s += halo(540, 560, 600, '#5f8a1c', 6, .09)+clip(d, m)
    # le voilage, brodé, que la lumière traverse
    R = random.Random(4); fd = s; s = ''
    for z in (1, -1):
        X = lambda a: 540+z*a; P = [(X(356), 120, 1), (X(110), 128, 1), (X(140), 380), (X(230), 640), (X(300), 850), (X(330), 1020, 1), (X(370), 1020, 1)]; s += S(P, I, .34)+clip(poly(lissage(P, 8)), ''.join(tr(f'M{X(120+i*30):.0f} 120Q{X(170+i*24):.0f} 560 {X(322+i*8):.0f} 1020', I, 9-(i % 3)*3, .30) for i in range(9))+''.join(g(f'translate({X(R.uniform(140, 340)):.0f} {R.uniform(160, 960):.0f})', ''.join(feuille(0, 0, 13, a, I, .55) for a in range(0, 360, 72))) for _ in range(34)))+tr(f'M{X(110)} 128Q{X(140)} 380 {X(230)} 640T{X(330)} 1020', I, 5)
    s = fd+clip(d, s)+tr(d, '#33190e', 34)+tr(d, A, 8)+tr('M540 128V1010', '#24130c', 15)+S([(130, 1010, 1), (950, 1010, 1), (980, 1050), (960, 1066), (120, 1066), (100, 1050)], '#24130c')+tr('M130 1010H950', V, 5)
    # eux, tout près de nous, noirs, tournés vers elle
    co = lambda q: S([(-15, 30), (15, 30), (50, 46), (66, 78), (72, 130, 1), (80, 420, 1), (-80, 420, 1), (-72, 130, 1), (-66, 78), (-50, 46)], q)
    for x, y, k, ty, r in ((250, 900, 3.7, 'beret', 7), (560, 1080, 2.9, 'chignon', -3), (862, 880, 3.9, 'foulard', -7)): s += au(x, y, k, g('translate(0 -2.4)', co(VP)+g(f'rotate({r})', tete(ty, VP, VP)))+co(DN)+g(f'rotate({r})', tete(ty, DN, '#1d110b')))
    return s
def p26():
    """Une salle noire, une seule lampe. Eux dans l'ombre, elle dans la lumière ; les verres disent que c'est un dîner."""
    s = fond('#070504')+halo(540, 760, 620, A, 7, .06, .8)+tr('M540 -20V236', '#33200f', 6)
    s += D([(470, 330), (610, 330), (1010, 1010), (70, 1010)], BL, .10)+D([(500, 330), (580, 330), (860, 1010), (220, 1010)], BL, .14)+smoke(330, 760, 460, 90, BL, .16, 3)+smoke(760, 740, 420, 110, BL, .13, 5)
    of = lambda q, v: S([(-24, 60), (24, 60), (74, 84), (104, 150), (116, 330, 1), (-116, 330, 1), (-104, 150), (-74, 84)], q)+S([(-20, 66, 1), (-19, 20, 1), (19, 20, 1), (20, 66, 1)], q)+S([(0, -46), (25, -34), (29, -6), (20, 22), (0, 34), (-20, 22), (-29, -6), (-25, -34)], q)+S([(-31, -26, 1), (-52, -56), (-30, -84), (6, -92), (38, -80), (54, -52), (31, -26, 1)], q)+S([(-34, -28), (0, -38), (34, -28), (30, -16), (0, -20), (-30, -16)], v)
    for x, y, k, z in ((236, 660, 1.45, 1), (842, 640, 1.5, -1), (540, 570, 1.12, 1)):
        q = of('#140d0a' if x != 540 else '#0f0a08', '#24170f'); s += au(x, y, k, g(f'translate({z*5} -3)', of('#8a5a2a' if x != 540 else '#5a3a1c', '#8a5a2a'))+q)+au(x, y, k, tr('M-24 -30Q0 -39 24 -30', BL if x != 540 else AC, 4)+el(0, -52, 5, 5, BL if x != 540 else AC))
    s += S([(90, 960), (240, 900), (540, 880), (840, 900), (990, 960), (840, 1030), (540, 1056), (240, 1030)], '#d8c79a')+S([(200, 962), (320, 924), (540, 910), (760, 924), (880, 962), (760, 1004), (540, 1020), (320, 1004)], I)+S([(90, 962), (240, 1030), (540, 1056), (840, 1030), (990, 962), (960, 1180), (860, 1400, 1), (220, 1400, 1), (120, 1180)], '#6b5a38')+''.join(tr(f'M{x} {1010+40*(1-abs(x-540)/420)**.6:.0f}Q{x+(x-540)*.02:.0f} 1200 {x+(x-540)*-.05:.0f} 1400', '#4a3d24', 9) for x in range(170, 940, 76))
    v = lambda x, y, k: au(x, y, k, el(0, 0, 20, 5, '#8a7f5e')+tr('M0 0V-34', IO, 4)+S([(-18, -76, 1), (18, -76, 1), (14, -46), (0, -34), (-14, -46)], AC, .9)+tr('M-18 -76H18', I, 3)+tr('M10 -70L8 -48', I, 3))
    s += v(336, 956, 1.)+v(752, 950, 1.)+v(446, 918, .8)+S([(616, 930, 1), (616, 856), (628, 836), (628, 800, 1), (644, 800, 1), (644, 836), (656, 856), (656, 930, 1)], VX)+tr('M650 924V858', V, 4)
    s += S([(470, 330, 1), (484, 268), (516, 236), (564, 236), (596, 268), (610, 330, 1)], '#1d110b')+tr('M472 326L486 268L516 238', AC, 6)+el(540, 331, 70, 11, I)
    return s+au(540, 1500, 4.7, tr('M-16 -20V-50M16 -20V-50', AF, 4)+filet(lambda q: assise(q or DN, q or DN, q or DN, 1, q or DN), BL, 1.3)+cheveux(.05)+tr('M-19 -44Q-21 -62 -19 -70Q0 -75 19 -70Q21 -62 19 -44M-18 -58Q0 -62 18 -58', '#4a2716', 3.4))+poussiere(50, (260, 360, 820, 900), BL)
def p27():
    """Vue d'en haut : elle est seule dans la lumière. Du village, on ne voit que les ombres qui entrent dans le cercle."""
    c = Cam(540, -220, 900, 7.2); R = random.Random(3); s = fond(VX)
    def col(a, z, R):
        e = math.hypot(a/2.75, (z-7.5)/2.75)+R.uniform(-.05, .05); w = R.random()
        return (I if w < .55 else VP) if e < .62 else (VP if w < .5 else V) if e < .84 else ('#7aa01c' if w < .5 else V) if e < 1. else (VS if w < .5 else '#1c4a0f') if e < 1.13 else ('#12330b' if w < .4 else '#0d280a')
    s += pavage(c, 3.9, 40, col, 1.045, .36)
    s += D([(690, -20), (920, -20), (1010, 800), (120, 900)], I, .07)+D([(760, -20), (860, -20), (820, 760), (260, 820)], I, .09)
    # les ombres de la foule, couchées, tournées vers elle
    cx, cy = 560, 700; T_ = ['beret', 'feutre', 'foulard', 'chignon', 'casquette', 'nu', 'feutre', 'beret', 'foulard', 'chignon', 'feutre', 'beret', 'casquette', 'foulard', 'feutre', 'chignon', 'beret']
    for i, (ty, a, q, k) in enumerate((('nu', 8, 335, 1.75), ('nu', 36, 300, 1.9), ('nu', 62, 330, 2.0), ('casquette', 88, 300, 2.05), ('feutre', 115, 330, 2.0), ('casquette', 141, 305, 1.9), ('beret', 168, 345, 1.75), ('nu', 192, 415, 1.5), ('nu', -14, 395, 1.5))):
        a = math.radians(a); X, Y = cx+q*1.12*math.cos(a), cy+40+q*math.sin(a); r = math.degrees(math.atan2(cy-Y, cx-X))+90
        s += au(X, Y, k, S([(-13, 26), (13, 26), (44, 46), (58, 84), (74, 160), (96, 640, 1), (-96, 640, 1), (-74, 160), (-58, 84), (-44, 46)], '#071404')+tete(ty, '#071404', '#071404'), r)
    s += ombre(cx, cy+6, 34, cx-150, cy+170, 44, VS, .8)+meches(16, cx, cy-10, cy+100, 120, 6, (.16, .34))
    return s+au(cx, cy+10, 1.75, tr('M-20 0L-18 -52M20 0L18 -52M-14 -8V-50M14 -8V-50', AF, 4.4)+assise(I, IO, DN, 1, I)+tr('M-17 -50L-19 -84M17 -50L19 -84', A, 4)+S([(-20.4, -84, 1), (-20, -77, 1), (20, -77, 1), (20.4, -84, 1), (0, -86)], A)+S([(-19.6, -70, 1), (-19, -64.6, 1), (19, -64.6, 1), (19.6, -70, 1), (0, -71.4)], A))+poussiere(50, (250, 200, 900, 800), I)
def drap(x0, x1, y0, y1, c, g_, plis=6, lum=I, corps=''):
    """Un drap sur la corde, contre le soleil : plis souples, bas qui ondule."""
    R = random.Random(g_); w = x1-x0; h = [(mix(x0, x1, i/8), y0+16*math.sin(math.pi*i/8)) for i in range(9)]; b = [(mix(x1+22, x0-16, i/10), y1+22*math.sin(i*1.5+g_)) for i in range(11)]; P = [(*h[0], 1), *h[1:-1], (*h[-1], 1), (x1+10, (y0+y1)/2), (*b[0], 1), *b[1:-1], (*b[-1], 1), (x0-6, (y0+y1)/2)]
    s = corps
    for i in range(plis): u = (i+R.uniform(.25, .75))/plis; x = x0+w*u; s += D(lissage([(x, y0, 1), (x+12+R.uniform(-8, 8), mix(y0, y1, .5)), (x+R.uniform(-20, 20), y1+40, 1), (x+34, y1+40, 1), (x+30, mix(y0, y1, .5))], 8), lum if i % 2 else teinte(c if c != 'none' else '#d5dca0', DN, .22), .35)
    return S(P, c)+clip(poly(lissage(P, 8)), s)
def p28():
    """Le linge sèche au soleil. Derrière un drap, sa silhouette : les cheveux reviennent. Elle pourrait rester cachée."""
    s = ciel(640, 430, 0, t='#5f8a1c', n=4, op=.18, g_=5)+halo(610, 480, 420, I, 5, .10)
    s += S([(-20, 900), (300, 850), (700, 860), (1100, 900, 1), (1100, 1400, 1), (-20, 1400, 1)], VS)+S([(-20, 990), (400, 940), (1100, 990, 1), (1100, 1400, 1), (-20, 1400, 1)], VN)
    c1 = '#d5dca0'; o = '#4d5f2c'
    def f(k): return S([(0, -112), (7, -113), (14, -109), (15.6, -101), (11, -86), (10, -76), (17, -40), (24, 6, 1), (-24, 6, 1), (-17, -40), (-10, -76), (-11, -86), (-15.6, -101), (-14, -109), (-7, -113)], k)+S([(-3.8, -108, 1), (-3.4, -121, 1), (3.4, -121, 1), (3.8, -108, 1)], k)+S([(0, -139), (6.4, -136.6), (8.8, -129), (7.6, -120), (0, -114.6), (-7.6, -120), (-8.8, -129), (-6.4, -136.6)], k)+S([(-8.4, -128), (-10.6, -127), (-9.8, -121.4), (-7.8, -121)], k)+S([(8.4, -128), (10.6, -127), (9.8, -121.4), (7.8, -121)], k)
    R = random.Random(5); du = ''.join(f'M{8.4*math.sin(a):.2f} {-129.4-8.6*math.cos(a):.2f}l{R.uniform(.7, 1.5)*math.sin(a+R.uniform(-.3, .3)):.2f} {-R.uniform(.7, 1.5)*math.cos(a+R.uniform(-.3, .3)):.2f}' for a in [mix(-1.75, 1.75, i/52) for i in range(53)])
    s += drap(-60, 330, 330, 900, '#a9c43c', 2, 5, VP)+drap(770, 1140, 326, 880, '#b9cc6a', 7, 5, I)
    s += drap(300, 800, 300, 1010, c1, 4, 0, I, halo(560, 560, 330, I, 5, .22)+au(552, 1096, 4.6, f(o)+tr(du, o, 1.1)))+drap(300, 800, 300, 1010, 'none', 4, 7, I)
    s += tr('M-20 300Q540 352 1100 296', DN, 6)+''.join(S([(x-7, y-16, 1), (x+7, y-16, 1), (x+5, y+22, 1), (x-5, y+22, 1)], AC) for x, y in ((20, 312), (200, 324), (322, 328), (550, 330), (776, 326), (872, 318), (1040, 306)))
    s += D([(300, 1040), (800, 1040), (900, 1400), (120, 1400)], '#5f8a1c', .45)+D([(500, 1040), (610, 1040), (640, 1400), (430, 1400)], VX, .55); R = random.Random(2)
    return s+''.join(tr(f'M{x:.0f} {y:.0f}q{R.uniform(-5, 5):.0f} -{h*.6:.0f} {R.uniform(-14, 14):.0f} -{h:.0f}', DN if y > 1230 else VX if R.random() < .6 else V, 6) for x, y, h in ((R.uniform(0, 1080), y, 20+(y-990)*.17) for y in (R.uniform(1000, 1400) for _ in range(200))))+poussiere(60, (150, 300, 950, 1000), I)
def p29(): return miroir(g('translate(-251 -395) scale(1.465)', salon(1., 5.6)))
def p32():
    """Le cerf-volant devant le soleil ; ses couleurs tombent sur eux, et toutes les têtes se baissent."""
    s = ciel(540, 380, 230, t=VS, n=6, op=.15, g_=6)
    for i, (a, xb, wb, cc) in enumerate(((-330, -40, 90, I), (-210, 170, 80, BL), (-90, 390, 70, VP), (70, 640, 70, AC), (200, 880, 80, I), (330, 1130, 90, V))): s += D([(540+a-26, 380), (540+a+26, 380), (xb+wb, 1200), (xb-wb, 1200)], cc, .16)
    s += S([(-20, 980), (220, 930), (540, 850), (860, 930), (1100, 980, 1), (1100, 1400, 1), (-20, 1400, 1)], VN)+S([(-20, 1040), (300, 1000), (780, 1000), (1100, 1040, 1), (1100, 1400, 1), (-20, 1400, 1)], VX)+tr('M200 936Q400 890 540 852Q680 890 880 936', V, 5)
    s += tr('M530 762Q600 600 548 480', I, 5)+ombre(520, 862, 12, 480, 980, 30, DN, .7)+ombre(560, 862, 12, 590, 980, 30, DN, .7)+au(520, 864, 1.0, ludo_n(VP, DN))+au(562, 864, .95, lila_r(I, IO, DN, I, 0))+tr('M524 790L530 762', DN, 6)
    s += au(540, 350, 3.7, re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{float(m[1])*.55:.2f}"', oiseau_v(0, (I, VP, V, BL, AC, V))), 5); R = random.Random(8); T_ = (I, BL, VP, AC, I, V)
    for n, (yb, k, m, t) in enumerate(((1060, 1.0, 13, '#0d280a'), (1150, 1.5, 9, '#081805'), (1275, 2.3, 6, DN))):
        for i in range(m):
            x = -40+1160*(i+.5)/m+R.uniform(-12, 12); ty = TYPES[(i*2+n*3) % 9]; lu = T_[max(0, min(5, int(x/180)))]; r = R.uniform(-9, 9); co = lambda q, h=500: S([(-15, 30), (15, 30), (50, 46), (66, 78), (72, 130, 1), (74, h, 1), (-74, h, 1), (-72, 130, 1), (-66, 78), (-50, 46)], q)
            s += au(x, yb+R.uniform(-14, 14), k, g('translate(0 -4)', co(lu, 133)+g(f'translate(0 26) rotate({r:.1f}) scale(1 .86)', tete(ty, lu, lu)))+co(t)+g(f'translate(0 26) rotate({r:.1f}) scale(1 .86)', tete(ty, t, teinte(t, AF, .5))))
    return s+poussiere(70, (100, 300, 980, 1000), I)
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
