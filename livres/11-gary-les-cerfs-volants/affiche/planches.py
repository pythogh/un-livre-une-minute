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
def bois(cy=500, figs='', soleil=I, tons=('#7aa01c', '#4d7a18', VS, VN, VX), g_=3, near=1, lum=(I, VP, V), sol=VN, chem='#4d7a18', h=(V, VP), feu=None, fut=None, loin='', r=128, ecorce=0, ouvert=0):
    R = random.Random(g_); s = fond(tons[1])+halo(540, cy, 640, h[0], 7, .16)+halo(540, cy, 380, h[1], 5, .2)+el(540, cy, r, r, soleil); feu = feu or VTV; fut = fut or tons[1:]
    s += D([(-20, 800), (1100, 800), (1100, 1400), (-20, 1400)], sol)+S([(470, 800, 1), (610, 800, 1), (700, 1000), (930, 1400, 1), (150, 1400, 1), (380, 1000)], chem)+loin
    for i in range(150):                                                     # la lumière passe entre les feuilles et tache le chemin
        v = R.random()**.7; y = 806+590*v; w = 60+330*v; x = 540+R.gauss(0, .42)*w; k = 6+44*v; s += el(x, y, k*R.uniform(.6, 1.5), k*.30, lum[min(2, int(abs(x-540)/w*2.6))], op=R.uniform(.55, .95))
    for i in range(210):                                                     # le feuillage, facette par facette
        a = R.uniform(math.pi*.98, math.pi*2.02); q = R.uniform(150, 470); s += feuille(540+q*math.cos(a)*1.05, cy+q*math.sin(a), R.uniform(15, 34), R.uniform(0, 360), feu[R.randrange(9 if q > 260 else 3)], .95)
    for n, (d, w, yb, m, t) in enumerate(((150+ouvert, 22, 830, 3, fut[0]), (235+ouvert, 38, 890, 3, fut[1]), (350+ouvert*.7, 62, 990, 2, fut[2]), (500, 110, 1150, 1, fut[3]))):
        for z in (-1, 1):
            for i in range(m):
                x = 540+z*(d+i*w*3.1+R.uniform(-10, 10)); L = z*(90+40*n)
                s += S([(x-w*.9, yb+8, 1), (x-w*.5, yb-w), (x-w*.42, cy+60), (x-w*.4-L*.3, 180), (x-w*.5-L, -40, 1), (x+w*.5-L, -40, 1), (x+w*.4-L*.3, 180), (x+w*.42, cy+60), (x+w*.55, yb-w), (x+w, yb+8, 1)], t)
                s += tr(f'M{x-z*w*.46:.0f} {yb-w*1.2:.0f}Q{x-z*w*.36:.0f} {cy+60} {x-z*w*.40-L*.32:.0f} 180', (VP, V, V, '#5f8a1c')[n], (3, 4, 5, 6)[n])+hachures(x+z*w*.05-w*.25, 260, x+z*w*.05+w*.35, yb-60, 3+n*2, teinte(t, DN, .45), 3, i+n*5)
                if ecorce and n < 3: s += ''.join(S([(xx+q*w*.34, yy), (xx+q*w*R.uniform(-.1, .1), yy+4), (xx+q*w*.34, yy+min(11, w*.3))], DN) for yy, q in ((R.uniform(cy-40, yb-w*1.2), R.choice((-1, 1))) for _ in range(9)) for xx in (x,))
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
def lila_assise(x, y, k): return au(x, y, k, elle_chaise(1))
def meches(n, x, y0, y1, e, g_=1, k=(.12, .3)): R = random.Random(g_); return ''.join(au(R.gauss(x, e), R.uniform(y0, y1), R.uniform(*k), S([(0, -60), (18, -30), (6, 10), (24, 50), (8, 90, 1), (-2, 48), (-18, 8), (-10, -30)], I), R.uniform(0, 360)) for _ in range(n))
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
def manoir(x, y, k):
    """Le manoir de Pologne, de la même main que la ferme de Ludo : toit souple, murs un peu de guingois, fenêtres qui veillent."""
    R = random.Random(3); s = S([(-150, 0, 1), (-146, -90), (-138, -132, 1), (140, -132, 1), (148, -88), (152, 0, 1)], '#1d140e')+S([(-52, 0, 1), (-54, -150, 1), (54, -150, 1), (52, 0, 1)], '#2a1a10')
    s += S([(-176, -118), (-140, -170), (-116, -214), (0, -222), (118, -212), (142, -168), (178, -116), (90, -126), (0, -130), (-90, -126)], '#0b0705')+S([(-84, -140), (-40, -190), (0, -262), (40, -190), (84, -138), (0, -150)], '#120b07')+tr('M-172 -122Q-136 -172 -114 -213Q-60 -220 -24 -222M-80 -144Q-36 -190 0 -260', VP, 4)
    s += ''.join(tr(f'M{a:.0f} {b:.0f}q{a*.05:.0f} 8 {a*.12:.0f} {R.uniform(14, 26):.0f}', '#2a1a10', 3) for a, b in ((R.uniform(-116, 116), R.uniform(-206, -160)) for _ in range(46)))+S([(-96, -200, 1), (-94, -254), (-70, -254), (-68, -200, 1)], '#0b0705')+S([(72, -200, 1), (74, -250), (98, -250), (100, -200, 1)], '#0b0705')
    for a in (-116, -78, 62, 100): s += p(f'M{a} -44V-78Q{a+1} -92 {a+9} -94Q{a+17} -92 {a+18} -78V-44Z', BL)+tr(f'M{a+9} -94V-44', '#33200f', 2.4)
    s += p('M-12 -166Q0 -186 12 -166V-150H-12Z', BL)+p('M-20 0V-58Q-18 -80 0 -82Q18 -80 20 -58V0Z', BL)+''.join(bloc(a, -112, 7, 112, IO, a=0) for a in (-46, -30, 24, 40))
    return au(x, y, k, s)
def p10():
    """La Pologne : une nef de bouleaux dans la nuit, le manoir tout au bout."""
    F = (I, '#d5dca0', '#7f9a4a', '#0d1f08'); Z = (I, VP, IO, '#8aa05a', '#5f8a1c', V, VS, '#8aa05a', IO, VP)
    f = ombre(548, 1010, 18, 552, 1330, 60, VX, .85)+au(548, 1010, 1.9, lila_n(VP, .3, corps=DN))
    return bois(430, f, tons=('#2f6414', '#1c4a0f', '#12330b', '#0d280a', VX), g_=6, sol='#0d280a', chem='#2f6414', h=('#5f8a1c', V), feu=Z, fut=F, r=150, ecorce=1, ouvert=30, loin=halo(540, 740, 260, BL, 5, .07)+manoir(540, 822, 1.02)+D([(500, 822), (580, 822), (760, 1400), (320, 1400)], BL, .12))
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
    """Une longue allée, le jour qui se lève entre les arbres, et lui, tout petit, qui rentre."""
    x, y = 540, 930; R = random.Random(2); bandes = ''
    for i, (yy, h) in enumerate(((838, 9), (872, 13), (918, 19), (984, 28), (1080, 42), (1220, 64))): w = 70+(yy-800)*.85; bandes += S([(540-w, yy+h*.6), (540-w*.3, yy), (540+w*.4, yy+h*.3), (540+w, yy-h*.2), (540+w, yy+h), (540+w*.3, yy+h*1.3), (540-w*.4, yy+h), (540-w, yy+h*1.5)], VN, .5)
    f = bandes+ombre(x, y, 17, x+6, 1360, 76, VX, .9)+au(x, y, 1.6, facteur_n(I, DN))
    return bois(610, f, g_=12, tons=('#a8a03a', '#6f8a1c', '#33200f', '#24130c', DN), sol='#24330c', chem=VP, h=(VP, I), feu=(I, BL, VP, AC, V, BL, A, VP, AC, V), fut=('#5a4a18', '#4a2716', '#24130c', DN), r=190, ouvert=46, lum=(I, I, BL))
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
    x, y = c(0, 0, z0); fig = ombre(x, y, 22*kc, x, y+210, 46*kc, '#0a1d08', .85)+(lila_assise(x, y, kc) if elle else au(x, y, kc, elle_chaise(0))); L = [(z0, fig)]; R = random.Random(6)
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
def trait(P, c, w, n=8): return tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in lissage([(*P[0], 1), *P[1:-1], (*P[-1], 1)], n)[:-n]), c, w)
def p05():
    """Lila, de profil, devant le soleil : la nuque longue, le chignon haut, le menton un peu levé."""
    s = bois(520, near=0, g_=8)+halo(600, 560, 440, I, 5, .10)+el(600, 560, 286, 286, I); PE = '#1b120d'
    corps = [(566, 700, 1), (540, 760), (538, 830), (556, 900), (610, 950), (700, 992), (776, 1050), (820, 1150), (846, 1410, 1), (70, 1410, 1), (96, 1210), (150, 1090), (250, 1016), (340, 960), (384, 880), (394, 790), (372, 690), (420, 640, 1), (566, 640, 1)]
    face = [(560, 330, 1), (636, 352), (664, 404), (668, 446), (658, 478), (668, 508), (694, 550), (704, 568), (696, 582), (674, 590), (670, 602), (684, 618), (682, 630), (670, 636), (681, 648), (678, 662), (664, 672), (668, 690), (662, 714), (638, 730), (590, 742), (548, 764), (470, 770, 1), (420, 600, 1)]
    robe = [(846, 1410, 1), (820, 1150), (776, 1050), (716, 1000, 1), (640, 1052), (520, 1076), (400, 1050), (300, 990, 1), (250, 1016), (150, 1090), (96, 1210), (70, 1410, 1)]
    chev = [(650, 376), (630, 326), (580, 282), (508, 256), (430, 262), (366, 304), (332, 372), (330, 460), (346, 550), (376, 630), (398, 716), (430, 700), (470, 640), (520, 590), (560, 540), (580, 470), (610, 416)]
    chi = [(306, 196), (366, 200), (408, 238), (416, 292), (388, 338), (330, 352), (270, 334), (238, 288), (250, 230)]
    T = 'rotate(-5 470 800)'
    tete_ = g('translate(5 -4)', S(face, I)+S(chi, I)+S(chev, I))+S(face, PE)+S([(522, 566), (546, 556), (562, 578), (554, 616), (534, 628), (520, 600)], '#130c08')+S(chi, DN)+S(chev, DN)
    fou = ruban(((394, 690), (420, 740), (386, 790), (420, 850)), 13, DN)+ruban(((380, 650), (352, 720), (372, 760), (340, 820)), 10, DN)+ruban(((594, 452), (622, 520), (588, 570), (610, 640)), 10, DN)+ruban(((250, 230), (200, 210), (190, 160), (150, 170)), 9, DN)+ruban(((404, 200), (450, 170), (470, 190), (500, 160)), 8, DN)
    s += S(corps, PE)+trait([(566, 700), (540, 760), (538, 830), (556, 900), (610, 950), (716, 998)], I, 6)+S(robe, DN)+trait([(716, 1000), (776, 1050), (820, 1150), (844, 1390)], I, 6)+trait([(300, 990), (400, 1050), (520, 1076), (640, 1052), (716, 1000)], '#5a2c14', 4)+g(T, tete_+fou)
    R = random.Random(6); s += ''.join(feuille(x, y, q, R.uniform(0, 360), c) for x, y, q, c in ((150, 640, 26, VP), (120, 860, 34, V), (900, 760, 30, V), (870, 330, 24, VP), (940, 960, 38, V), (230, 470, 22, VP)))
    R = random.Random(1); return s+poussiere(70, (300, 200, 1000, 1100), I, 8)+''.join(feuille(540+z*R.uniform(400, 580), R.uniform(-20, 250), R.uniform(40, 80), R.uniform(0, 360), DN) for z in (-1, 1) for _ in range(26))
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
def assis_dos(fille=0, lum=VP):
    """Un enfant assis sur un tronc, de dos, un peu voûté."""
    def f(q):
        c = q or DN; s = S([(0, -66), (9, -65), (15.6, -58), (18, -44), (18.6, -26), (17, -8), (22, 0, 1), (-22, 0, 1), (-17, -8), (-18.6, -26), (-18, -44), (-15.6, -58), (-9, -65)], c)+S([(-3.4, -63, 1), (-3, -73, 1), (3, -73, 1), (3.4, -63, 1)], c)
        if fille: return s+S([(17, -10), (27, 0, 1), (-27, 0, 1), (-17, -10)], c)+g('translate(0 24.5) scale(.86 .82)', cheveux(c=c)) if q else s+S([(17, -10), (27, 0, 1), (-27, 0, 1), (-17, -10)], c)+g('translate(0 24.5) scale(.86 .82)', cheveux(c=DN))
        return s+S([(0, -93), (7.6, -90), (9.4, -81), (6.8, -73), (0, -70), (-6.8, -73), (-9.4, -81), (-7.6, -90)], c)+S([(-10.6, -83.6), (-12, -91), (-4, -97), (5, -97), (12.6, -91), (11, -83.6), (0, -82)], c)
    return filet(f, lum, 1.5)
def p07():
    """Le même sous-bois. Assis sur un tronc, de dos, le panier entre eux : le soleil est au milieu."""
    s = bois(560, '', g_=3, near=0, r=170); y = 960; pn = tr('M-34 -44C-30 -104 30 -104 34 -44', DN, 6)+S([(-34, -46), (-22, -60), (-6, -66), (10, -64), (26, -57), (35, -46)], '#b5402a')+S([(-20, -56), (-6, -63), (6, -62), (0, -54)], '#d86a45')+S([(-40, -46, 1), (40, -46, 1), (31, 2), (-31, 2)], DN)+tr('M-40 -46H40', AC, 4)
    s += D([(250, y+30), (830, y+30), (1010, 1400), (70, 1400)], VN, .55)
    s += au(380, y+4, 3.7, assis_dos(0))+au(706, y+4, 3.5, assis_dos(1, I))+au(543, y+4, 1.45, pn)
    s += S([(150, y+30), (176, y-4), (420, y-10), (700, y-6), (900, y-14), (940, y+20), (934, y+74), (900, y+100), (640, y+94), (380, y+104), (190, y+96), (156, y+70)], '#1d110b')+trait([(170, y), (420, y-9), (700, y-5), (900, y-13)], VP, 6)+el(912, y+42, 34, 56, '#5a2c14')+el(912, y+42, 24, 42, A)+el(912, y+42, 12, 22, AC)+''.join(tr(f'M{x} {y+q}q60 {z} 130 0', '#33200f', 5) for x, q, z in ((210, 40, 8), (420, 60, -8), (600, 34, 6), (330, 80, 5), (690, 72, -6)))
    R = random.Random(9)
    for i in range(130): x = R.uniform(0, 1080); q = R.uniform(1050, 1400); h = 22+(q-1020)*.16; s += tr(f'M{x:.0f} {q:.0f}q{R.uniform(-4, 4):.0f} -{h*.6:.0f} {R.uniform(-12, 12):.0f} -{h:.0f}', DN if q > 1200 and R.random() < .75 else VS if R.random() < .5 else VN, 6)
    return s+''.join(feuille(R.choice((R.uniform(-20, 200), R.uniform(880, 1100))), R.uniform(1280, 1400), R.uniform(40, 80), R.uniform(-50, 50), DN) for _ in range(34))+''.join(feuille(540+z*R.uniform(350, 580), R.uniform(-20, 240), R.uniform(40, 80), R.uniform(0, 360), DN) for z in (-1, 1) for _ in range(20))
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
    s += au(*P[0], 1.6, D([(0, 0), (-46, -26), (-42, 26)], V)+D([(0, 0), (46, -26), (42, 26)], VP)+el(0, 0, 9, 9, VS), -14)+au(*P[1], 1.5, D([(0, 0), (-46, -26), (-42, 26)], BL)+D([(0, 0), (46, -26), (42, 26)], I)+el(0, 0, 9, 9, A), 16)+feuille(*P[2], 48, 24, VP)+tr(M((P[2][0]-16, P[2][1]-46), (P[2][0]+16, P[2][1]+46)), VS, 4)+au(*P[3], 1.4, D([(0, 0), (-46, -26), (-42, 26)], AC)+D([(0, 0), (46, -26), (42, 26)], A), -12)+au(*P[4], 1.1, D([(0, 0), (-46, -26), (-42, 26)], V)+D([(0, 0), (46, -26), (42, 26)], VP), 20)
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
def flamme(x, y, w, h, c, g_=1):
    """Une flamme en papier découpé : ventre large, pointe qui se courbe."""
    R = random.Random(g_); z = R.choice((-1, 1)); return S([(x-w*.50, y), (x-w*.60, y-h*.22), (x-w*.34, y-h*.46), (x-w*.20+z*w*.06, y-h*.70), (x+z*w*.34, y-h, 1), (x+w*.16+z*w*.10, y-h*.72), (x+w*.36, y-h*.48), (x+w*.60, y-h*.22), (x+w*.50, y)], c)
def p18():
    """La page brûle, les lettres s'envolent et vont se ranger dans sa tête : il n'en restera rien ailleurs."""
    s = fond('#140b07')+halo(800, 620, 860, A, 8, .13)+halo(800, 620, 480, AC, 6, .14)+halo(800, 640, 260, BL, 5, .12); R = random.Random(8)
    s += ''.join(bloc(x, 0, 74, 1400, '#33190e', .35, a=1) for x in range(-20, 1100, 150))
    face = [(330, 236), (430, 246), (500, 292), (536, 360), (540, 420), (530, 456), (544, 490), (580, 540), (588, 560), (576, 576), (548, 584), (548, 598), (562, 612), (560, 626), (546, 634), (558, 648), (554, 664), (538, 676), (544, 700), (538, 734), (508, 756), (452, 764), (410, 790), (404, 860), (424, 930), (520, 986), (610, 1040), (664, 1150), (690, 1410, 1), (-40, 1410, 1), (-40, 1040), (60, 990), (130, 920), (146, 820), (124, 720), (92, 600), (96, 440), (150, 320), (232, 256)]
    s += g('translate(8 -3)', S(face, BL))+S(face, DN)+S([(300, 520), (330, 506), (352, 530), (346, 580), (322, 602), (302, 570)], '#1d110b')
    let = lambda ch, x, y, t, c, r=0, op=1: g(f'translate({x:.1f} {y:.1f}) rotate({r:.1f})', lettres(ch, 0, 0, t, c), op)
    MO = ('chemins', 'maisons', 'villages', 'signaux', 'heures', 'ponts', 'noms'); TX = ''.join(MO)
    def mot(m, x, y, t, c, keep=lambda i: 1): return ''.join(let(ch, x+i*t*.62, y, t, c) for i, ch in enumerate(m) if keep(i))
    # dans sa tête : la page, bien rangée, qui s'allume
    s += halo(320, 430, 230, BL, 5, .07)+''.join(mot(m, (206, 196, 190, 190, 190, 200, 214)[j], 352+j*50, 50, I if j % 2 else BL) for j, m in enumerate(MO))
    # la page, tenue par le feu
    Pg = [(-150, -230, 1), (150, -240, 1), (156, 70, 1), (124, 96), (132, 140), (84, 128), (52, 178), (10, 142), (-26, 190), (-66, 146), (-110, 160), (-154, 104, 1)]
    pg = g('translate(0 26)', S(Pg, '#c9622a'))+g('translate(0 13)', S(Pg, DN))+S(Pg, I)+S([(-154, 60), (-90, 40), (-30, 84), (40, 50), (100, 60), (156, 30), (156, 70), (124, 96), (132, 140), (84, 128), (52, 178), (10, 142), (-26, 190), (-66, 146), (-110, 160), (-154, 104)], '#8a5a2a', .8)
    for j, m in enumerate(MO[:6]):                                           # sur la page, les mêmes mots, qui se vident
        pg += mot(m, -112, -176+j*46, 46, '#33190e', lambda i: i > 3-j*.55)
    fl = ''.join(flamme(x, 1440, w*1.25, h+190, c, q) for x, w, h, c, q in ((760, 260, 620, '#8a3d16', 3), (960, 260, 560, '#8a3d16', 5), (850, 300, 520, A, 8), (720, 180, 400, A, 9), (1010, 190, 440, AC, 2), (880, 210, 380, AC, 11), (780, 150, 290, BL, 12), (930, 150, 300, BL, 15), (860, 110, 190, I, 17)))
    s += au(858, 470, 1.12, pg, 5)+fl
    # entre les deux, les lettres en vol
    for i in range(17):
        u = (i+.5)/17; a, b, c_, e = (742, 330), (700, 60), (520, 60), (420, 250); q = [(1-u)**3*a[z]+3*u*(1-u)**2*b[z]+3*u*u*(1-u)*c_[z]+u**3*e[z] for z in (0, 1)]; w = 34*math.sin(math.pi*u)*(-1)**i
        s += let(TX[(i*3) % len(TX)], q[0]+w*.3, q[1]+w, 60-12*u, I if i % 3 else BL, (-1)**i*32*(1-u))
    for i in range(60): x, y = R.gauss(850, 150), R.uniform(60, 900); q = R.uniform(3, 8); s += D([(x-q, y), (x, y-q*1.4), (x+q, y), (x, y+q)], (BL, AC, I)[i % 3], R.uniform(.5, 1))
    return s
def p20():
    """Le soir couche la fenêtre sur le mur. Deux ombres ; un seul homme."""
    s = fond('#160d09')+halo(560, 500, 640, A, 7, .12); R = random.Random(6)
    q = lambda u, v: (mix(230, 930, u)+90*(v-.5)+8*math.sin(v*5), mix(120, 850, v)-90*(u-.5)-40*math.sin(math.pi*u)*(1-v))
    for i in range(3):
        for j in range(4):
            e = .022; P = [q(u, v) for u, v in [((i+t)/3+(e if t == 0 else 0), j/4+e) for t in (0, .5)]+[((i+1)/3-e, j/4+e), ((i+1)/3-e, (j+1)/4-e), ((i+.5)/3, (j+1)/4-e), (i/3+e, (j+1)/4-e)]]; s += D(P, teinte(BL, AC, min(1, .16*abs(i-1)+.17*abs(j-1.2)+R.uniform(0, .22))))
    m = poly([q(u, 0) for u in (0, .33, .66, 1)]+[q(1, 1), q(.5, 1), q(0, 1)]); o = '#33170c'
    f = au(452, 1010, 5.2, assise_h2(o), 7)+au(730, 1016, 4.9, S([(0, -112), (12, -109), (14, -101), (10.6, -88), (15, -40), (-15, -40), (-10.6, -88), (-14, -101), (-12, -109)], o)+S([(0, -137), (7, -134.5), (9, -127), (7, -118), (0, -113), (-7, -118), (-9, -127), (-7, -134.5)], o)+cheveux(0, c=o), -8)
    for i in range(46): x, y = 860+R.gauss(0, 90), 210+R.gauss(0, 90); f += feuille(x, y, R.uniform(20, 38), R.uniform(0, 360), o, .85)      # l'ombre d'une branche
    s += clip(m, f+tr('M960 60Q880 200 760 300M900 160L820 170', o, 9))
    s += rais(1160, -60, ((0, 160, 190), (0, 560, 150)), BL, .07)+bloc(-20, 1010, 1120, 400, DN)
    # tout le premier plan en contre-jour : une table ronde, deux bols qui fument, une chaise vide, lui
    s += S([(190, 1016), (330, 984), (560, 974), (800, 984), (930, 1016), (800, 1046), (560, 1056), (320, 1046)], '#24130c')+tr('M192 1014Q300 980 560 974Q820 980 928 1014', AC, 6)+S([(520, 1050, 1), (600, 1050, 1), (584, 1200), (660, 1400, 1), (460, 1400, 1), (536, 1200)], '#170d08')
    for x in (440, 742): s += S([(x-46, 962, 1), (x+46, 962, 1), (x+34, 1000), (x+14, 1008), (x-14, 1008), (x-34, 1000)], DN)+tr(f'M{x-46} 962H{x+46}', BL, 5)+smoke(x, 952, 150, 40, BL, .35, x)
    s += S([(700, 1400, 1), (704, 1130), (716, 1096), (828, 1096), (840, 1130), (846, 1400, 1), (818, 1400, 1), (812, 1210), (732, 1210), (728, 1400, 1)], DN)+S([(700, 1110), (724, 1092), (820, 1092), (846, 1110), (852, 1230, 1), (870, 1262), (858, 1290, 1), (846, 1420, 1), (822, 1420, 1), (816, 1296, 1), (728, 1296, 1), (722, 1420, 1), (698, 1420, 1), (686, 1290, 1), (674, 1262), (692, 1230, 1)], '#4a2716')+S([(728, 1130, 1), (816, 1130, 1), (820, 1220, 1), (724, 1220, 1)], DN)+tr('M702 1112Q712 1092 728 1090H818Q836 1092 844 1112M676 1262Q772 1240 868 1262', AC, 6)
    return s+g('translate(330 1500) scale(4.3)', filet(lambda k: assise_h2(k or DN), BL, 1.2))+S([(230, 1400, 1), (238, 1262), (330, 1240), (424, 1262), (432, 1400, 1)], '#120a07')+tr('M238 1262Q330 1236 424 1262', AC, 6)
def p21():
    """Un petit pont en arc sur une rivière. Elle revient ; il l'attend. Le soleil est au ras de l'eau, et l'eau le brise."""
    yw = 800; R = random.Random(15); s = fond('#7aa01c')+halo(540, 640, 760, VP, 7, .15)+halo(540, 640, 420, I, 5, .16)
    for i in range(300):                                                     # la voûte de feuillage
        a = R.uniform(math.pi*.96, math.pi*2.04); q = R.uniform(470, 860); s += feuille(540+q*math.cos(a)*.86, 700+q*math.sin(a), R.uniform(16, 36), R.uniform(0, 360), VTV[R.randrange(9 if q > 580 else 3)], .95)
    s += el(540, 690, 150, 150, I)
    # l'autre rive, sombre, avec ses arbres : l'horizon
    s += ''.join(arbre(x, yw-8, h, c_, i+3) for i, (x, h, c_) in enumerate(((40, 330, '#2f6414'), (150, 260, '#4d7a18'), (250, 190, '#4d7a18'), (330, 120, '#5f8a1c'), (760, 130, '#5f8a1c'), (840, 200, '#4d7a18'), (940, 280, '#4d7a18'), (1050, 340, '#2f6414'))))+S([(-20, yw-26), (200, yw-20), (420, yw-8), (660, yw-8), (880, yw-20), (1100, yw-28, 1), (1100, yw+6, 1), (-20, yw+6, 1)], VS)
    # l'eau : une nappe sombre et froide, le reflet du soleil en lames
    s += D([(-20, yw), (1100, yw), (1100, 1400), (-20, 1400)], '#12382a')
    for i in range(30):
        u = i/29; y = yw+6+590*u**1.25; h = 5+15*u; w = (150-30*u)*(1+.35*math.sin(i*2.3))+R.uniform(-16, 16); x = 540+26*math.sin(i*1.7)*(.3+u); s += S([(x-w, y+h*.4), (x-w*.4, y), (x+w*.5, y+h*.1), (x+w, y+h*.5), (x+w*.4, y+h), (x-w*.5, y+h*.9)], I if i % 3 else VP)
    for i in range(110):
        u = R.random()**.7; y = yw+10+580*u; x = R.uniform(-40, 1120); w = 30+120*u*R.random(); h = 2+6*u; s += S([(x-w, y+h*.5), (x, y), (x+w, y+h*.4), (x+w*.2, y+h)], ('#1f5a42', '#0c2a1f', '#2f7a58', '#0c2a1f', '#1f5a42')[i % 5], .9)
    # le pont : un arc de bois, sa rambarde
    dy = lambda x: 640-168*math.cos((x-540)/600*math.pi/2)**1.0 if abs(x-540) < 600 else 640
    X = list(range(-30, 1111, 18)); arc = lambda o_, i_: 'M'+'L'.join(f'{x} {dy(x)+o_:.1f}' for x in X)+'L'+'L'.join(f'{x} {dy(x)+i_(x):.1f}' for x in X[::-1])+'Z'
    ep = lambda x: 40+150*(abs(x-540)/560)**3.2
    q = p(arc(0, ep), DN)+tr('M'+'L'.join(f'{x} {dy(x)+ep(x):.1f}' for x in X), VP, 5)+''.join(tr(f'M{x} {dy(x)+6:.1f}V{dy(x)+ep(x)-6:.1f}', '#2a1a10', 5) for x in X[1::2])
    ramb = lambda c_, w_, o_: tr('M'+'L'.join(f'{x} {dy(x)-74+o_:.1f}' for x in X), c_, w_)
    fig = au(372, dy(372)+3, 1.85, lila_n(I, 0, corps=DN))+au(742, dy(742)+3, 1.95, ludo_n(I, DN))
    bar = ''.join(tr(f'M{x} {dy(x)+4:.1f}V{dy(x)-74:.1f}', DN, 13 if i % 3 == 0 else 5) for i, x in enumerate(range(-20, 1111, 47)))+ramb(DN, 15, 0)+tr('M'+'L'.join(f'{x} {dy(x)-38:.1f}' for x in X), DN, 6)+ramb(I, 4, -8)
    # son reflet : une masse coupée par les rides
    refl = ''.join(S([(x-90, y), (x, y-6), (x+90, y+1), (x+10, y+9)], '#071a12', .9) for x in range(-20, 1111, 70) for y in [2*yw-dy(x)-40+R.uniform(-22, 26)]+[2*yw-dy(x)-ep(x)*.8+R.uniform(-12, 20)])
    s += refl+q+fig+bar
    # les berges, devant, où le pont s'appuie ; roseaux, nénuphars
    for z in (-1, 1):
        s += S([(540+z*600, 690, 1), (540+z*470, 730), (540+z*400, 810), (540+z*440, 900), (540+z*600, 960, 1)], VX)+tr(f'M{540+z*560} 700Q{540+z*450} 740 {540+z*402} 812', V, 5)
        for i in range(17): x = 540+z*R.uniform(330, 560); y = R.uniform(1240, 1410); h = R.uniform(190, 420); b_ = -z*R.uniform(0, 50); s += tr(f'M{x:.0f} {y:.0f}Q{x:.0f} {y-h*.6:.0f} {x+b_:.0f} {y-h:.0f}', DN, 7)+(S([(x+b_-9, y-h+4), (x+b_, y-h-46), (x+b_+9, y-h+4), (x+b_, y-h+22)], AF) if i % 3 == 0 else '')
    for x, y, k in ((330, 1060, 1.), (420, 1190, 1.5), (720, 1120, 1.2), (640, 1270, 1.8), (270, 960, .7), (800, 980, .75)): s += S([(x+62*k*math.cos(a*math.pi/8), y+17*k*math.sin(a*math.pi/8)) for a in range(1, 16)]+[(x, y, 1)], '#0a2418')+S([(x+58*k*math.cos(a*math.pi/8), y-4*k+15*k*math.sin(a*math.pi/8)) for a in range(1, 16)]+[(x, y-4*k, 1)], V if k > 1 else '#5f8a1c')
    s += ''.join(feuille(540+z*(560-300*a*a), -10+a*240*R.random(), R.uniform(38, 74), R.uniform(0, 360), DN if R.random() < .8 else VX) for z, a in ((R.choice((-1, 1)), R.random()) for _ in range(60)))
    return s+poussiere(60, (200, 260, 880, 760), I, 5)
def p22():
    """Une chambre. L'uniforme d'un officier sur la chaise, ses bottes par terre. Elle, de dos, au bord du lit. Dehors, les siens s'éloignent."""
    s = fond('#2a150c'); R = random.Random(6)
    for i in range(20): s += bloc(-20+i*58, -10, 30, 900, '#33190e' if i % 2 else '#24120a', a=1)
    s += ''.join(au(x+(j % 2)*29, y, .5, S([(0, -26), (9, -8), (0, 8), (-9, -8)], '#4a2716')) for j, y in enumerate(range(40, 860, 74)) for x in range(-10, 1100, 58))
    # la fenêtre : le jour, la neige, sa famille sur le chemin
    x0, x1, y0, y1 = 262, 690, 150, 640
    v = fond(VP)+halo(480, 330, 420, I, 6, .22)+el(560, 268, 56, 56, I)+S([(200, 420), (340, 380), (520, 410), (760, 372), (760, 700), (200, 700)], V)+''.join(arbre(x, 430, h, c_, i+2) for i, (x, h, c_) in enumerate(((290, 130, VS), (350, 90, '#4d7a18'), (640, 140, VS), (680, 110, '#4d7a18'))))+S([(200, 470), (420, 430), (760, 450), (760, 700), (200, 700)], '#dfe6b8')+S([(610, 440), (640, 440), (630, 520), (680, 700, 1), (520, 700, 1), (572, 520)], I)
    for x, y, k, f in ((572, 512, .62, ludo_n(I, DN)), (606, 516, .58, lila_n(I, 0, corps=DN)), (634, 516, .5, enfant_n(I, DN))): v += D([(x-5, y), (x+5, y), (x-14, y+42), (x-28, y+40)], VS, .5)+au(x, y, k, f)
    s += halo(476, 400, 520, VP, 6, .06)+clip(f'M{x0} {y0}H{x1}V{y1}H{x0}Z', v)+tr(f'M{x0} {y0}H{x1}V{y1}H{x0}Z', '#120a07', 30)+tr(f'M{x0} {y0}H{x1}V{y1}H{x0}Z', A, 7)+tr(f'M476 {y0}V{y1}M{x0} 312H{x1}', '#120a07', 13)
    for z, xa in ((1, x0), (-1, x1)): s += S([(xa-z*76, 96, 1), (xa+z*44, 96, 1), (xa+z*26, 300), (xa-z*10, 480), (xa-z*20, 700, 1), (xa-z*96, 700, 1), (xa-z*84, 400)], '#5a2c14')+''.join(tr(f'M{xa-z*(60-q*26)} 100Q{xa-z*(66-q*18)} 400 {xa-z*(82-q*17)} 696', '#33190e', 6) for q in range(4))+trait([(xa+z*44, 98), (xa+z*26, 300), (xa-z*10, 480), (xa-z*20, 698)], VP, 4)
    s += tr('M150 92H806', '#120a07', 16)
    # le lit, en travers ; la lumière de la fenêtre dessus
    s += S([(-20, 900), (1100, 900), (1100, 1410, 1), (-20, 1410, 1)], '#160c07')
    s += ''.join(tr(f'M{x} 650V900', '#0c0705', 9) for x in range(8, 150, 34))+tr('M-20 700Q70 600 160 660V900', '#0c0705', 16)+trait([(-20, 690), (70, 620), (156, 652)], AC, 4)
    s += S([(-20, 842), (120, 806), (420, 800), (740, 806), (806, 836), (820, 930), (812, 1130), (-20, 1150)], '#8a7f5e')+S([(150, 822), (420, 806), (720, 814), (770, 850), (650, 900), (420, 916), (180, 900), (110, 862)], I)+S([(-20, 800), (60, 776), (150, 792), (176, 834), (120, 872), (-20, 880)], IO)+trait([(-20, 800), (60, 776), (150, 792)], I, 5)
    s += S([(-20, 960), (180, 930), (420, 946), (640, 926), (818, 900), (824, 1010), (806, 1210), (560, 1180), (300, 1226), (-20, 1200)], '#6b2f10')+''.join(tr(f'M{x} {940+q}Q{x+w} 1060 {x-w*.4:.0f} {1186+q}', '#431f14', 9) for x, w, q in ((90, 24, 8), (210, -18, 0), (340, 26, 6), (470, -20, 2), (600, 22, -10), (720, -16, -20)))+trait([(-20, 960), (180, 930), (420, 946), (640, 926), (816, 902)], AC, 5)
    # elle, assise au bord du lit, de dos, la tête basse
    hx, hy, k = 392, 868, 4.4; PE = '#1b120d'
    b = lambda q=None: S([(0, -52), (6, -53), (12, -49.6), (13.4, -43), (10.6, -31), (9.6, -20), (15, -9), (18, 2, 1), (-18, 2, 1), (-15, -9), (-9.6, -20), (-10.6, -31), (-13.4, -43), (-12, -49.6), (-6, -53)], q or IO)
    br = lambda z, q=None: S([(z*8, -51), (z*12.8, -49), (z*15.8, -40), (z*17.6, -26), (z*19.6, -12), (z*21, 0), (z*18, 1.6), (z*15.6, -11), (z*13, -26), (z*10.4, -40)], q or PE)
    s += S([(hx-130, 872), (hx, 850), (hx+130, 872), (hx+70, 912), (hx-90, 912)], '#8a7f5e', .8)
    s += au(hx, hy, k, g('translate(1.4 -.8)', br(1, VP)+br(-1, VP)+b(I))+br(1)+br(-1)+b()+S([(-13.4, -43), (-12, -49.6), (-6, -53), (0, -52), (-4, -30), (-3, 0, 1), (-18, 2, 1), (-15, -9), (-9.6, -20), (-10.6, -31)], '#a89a78')+S([(-3.8, -50, 1), (-2.8, -58), (-1.6, -64, 1), (4, -63, 1), (3.2, -57), (4.4, -50, 1)], PE)+g('translate(3 41) rotate(13 0 -118) scale(.86)', S([(0, -137), (7, -134), (8.6, -126), (6, -118), (0, -114.6), (-6, -118), (-8.6, -126), (-7, -134)], PE)+cheveux()))
    # l'uniforme : la casquette sur le drap ; la veste au dossier de la chaise ; les bottes
    cx, cy = 892, 1262; s += '<!--lit-->'
    s += D([(cx-150, cy+60), (cx+130, cy+60), (cx+260, 1410), (cx-120, 1410)], '#070403', .8)+tr(f'M{cx-88} {cy+90}L{cx-80} {cy-500}M{cx+92} {cy+90}L{cx+84} {cy-500}', '#5a2c14', 17)+S([(cx-86, cy-508, 1), (cx, cy-520), (cx+90, cy-508, 1), (cx+88, cy-470, 1), (cx, cy-482), (cx-84, cy-470, 1)], '#6b3813')+trait([(cx-86, cy-508), (cx, cy-520), (cx+90, cy-508)], AC, 4)+tr(f'M{cx-84} {cy-60}H{cx+88}M{cx-86} {cy+20}H{cx+90}', '#5a2c14', 12)
    V_ = [(cx-20, cy-452), (cx+26, cy-452), (cx+92, cy-436), (cx+138, cy-396), (cx+150, cy-250), (cx+158, cy-110), (cx+134, cy-66), (cx+112, cy-110), (cx+100, cy-24, 1), (cx+20, cy-8), (cx-104, cy-18, 1), (cx-112, cy-110), (cx-132, cy-50), (cx-158, cy-96), (cx-152, cy-250), (cx-136, cy-396), (cx-88, cy-436)]
    s += g('translate(-7 -5)', S(V_, BL))+S(V_, '#1c2414')+S([(cx-40, cy-458, 1), (cx+42, cy-458, 1), (cx+26, cy-370), (cx+4, cy-300, 1), (cx-22, cy-370)], '#33190e')+S([(cx-40, cy-458, 1), (cx-58, cy-420), (cx-30, cy-396), (cx-20, cy-366, 1), (cx-24, cy-410)], '#2c3a20')+S([(cx+42, cy-458, 1), (cx+60, cy-420), (cx+32, cy-396), (cx+24, cy-366, 1), (cx+28, cy-410)], '#2c3a20')+tr(f'M{cx+4} {cy-300}V{cy-12}', '#0d120a', 5)+''.join(el(cx-12, cy-276+q*62, 6, 6, BL) for q in range(4))
    s += tr(f'M{cx-112} {cy-396}Q{cx-104} {cy-240} {cx-110} {cy-84}M{cx+112} {cy-396}Q{cx+104} {cy-240} {cx+110} {cy-84}', '#0d120a', 5)+''.join(D([(cx+z*116-26, cy-430), (cx+z*116+22, cy-430), (cx+z*112+24, cy-408), (cx+z*112-24, cy-408)], '#8a7f5e') for z in (-1, 1))+''.join(S([(cx+z*62-32, cy-300, 1), (cx+z*62+32, cy-300, 1), (cx+z*62+30, cy-244), (cx+z*62-30, cy-244)], '#0d120a')+el(cx+z*62, cy-282, 4, 4, BL) for z in (-1, 1))
    s += tr(f'M{cx+60} {cy-506}Q{cx+74} {cy-360} {cx+66} {cy-170}T{cx+78} {cy+30}', DN, 30)+tr(f'M{cx+60} {cy-506}Q{cx+74} {cy-360} {cx+66} {cy-170}T{cx+78} {cy+30}', '#5a2c14', 22)+au(cx+80, cy+44, 1, D([(-22, -24), (22, -24), (22, 24), (-22, 24)], AC)+D([(-11, -13), (11, -13), (11, 13), (-11, 13)], '#160c07'), 8)
    cq = lambda q, u: S([(-66, -16, 1), (-112, -58), (-92, -100), (-30, -128), (40, -122), (104, -92), (114, -56), (68, -16, 1)], q)+S([(-68, -30, 1), (70, -30, 1), (66, 10, 1), (-64, 10, 1)], u)+S([(-66, 6), (0, 0), (68, 6), (50, 34), (0, 44), (-50, 34)], '#070403')
    casq = S([(560, 880), (760, 868), (800, 884), (700, 902), (580, 900)], '#8a7f5e', .9)+au(676, 846, .92, g('translate(-6 -5)', cq(BL, BL))+cq('#1c2414', '#0d120a')+tr('M-62 6Q0 -4 64 6', BL, 5)+el(0, -14, 9, 9, BL)+D([(-30, -84), (-6, -76), (0, -84), (6, -76), (30, -84), (8, -62), (0, -56), (-8, -62)], BL)+tr('M-54 34Q0 46 52 33', '#8a7f5e', 4), 6)
    s = s.replace('<!--lit-->', casq)
    for x, r in ((610, -4), (700, 4)):
        bt = lambda q: S([(-34, -230, 1), (32, -234, 1), (28, -120), (26, -50), (58, -28), (74, -8), (72, 8, 1), (-34, 8, 1), (-38, -40), (-30, -120)], q)
        s += S([(x-50, 1350), (x+90, 1346), (x+120, 1366), (x-20, 1376)], '#070403', .8)+au(x, 1350, 1.05, g('translate(-5 -3)', bt(BL))+bt('#0d0a08')+el(-1, -231, 33, 9, '#33190e')+tr('M-14 -200Q-20 -110 -16 -40', '#6b3813', 6), r)
    s += D([(x0+20, y1), (x1-20, y1), (820, 1400), (60, 1400)], VP, .07)+D([(x0+120, y1), (x0+240, y1), (420, 1400), (200, 1400)], I, .06)
    return s+poussiere(60, (180, 300, 760, 1100), I, 4)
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
    """La nuit, un café allumé. Derrière le vitrail, elle trinque avec des officiers. Dehors, quelqu'un l'a vue."""
    s = fond('#0f1a08')+halo(540, 620, 760, '#5f8a1c', 7, .07); R = random.Random(21); yb = 884
    for j in range(17):
        for i in range(11): s += bloc(-40+i*112-(j % 2)*54, -20+j*56, 106, 50, teinte('#120b08', '#33190e', R.uniform(0, .7)), a=3)
    s += halo(540, 560, 640, BL, 6, .06); d = f'M150 {yb}V470Q160 210 540 176Q920 210 930 470V{yb}Z'
    m = fond('#dcae5a')+halo(540, 520, 520, BL, 6, .22)+halo(540, 560, 320, I, 5, .2)+''.join(bloc(150, y_, 780, 9, '#a8662e')+''.join(S([(x_-w_, y_, 1), (x_-w_, y_-h_*.6), (x_-w_*.3, y_-h_*.75), (x_-w_*.3, y_-h_, 1), (x_+w_*.3, y_-h_, 1), (x_+w_*.3, y_-h_*.75), (x_+w_, y_-h_*.6), (x_+w_, y_, 1)], c_) for x_, w_, h_, c_ in ((R.uniform(160, 920), R.uniform(8, 14), R.uniform(38, 66), R.choice(('#a8662e', AC, '#7aa01c', '#5f8a1c', '#c98a3c'))) for _ in range(30))) for y_ in (560, 650))
    # la salle, en ombres : une lampe, trois casquettes, elle, des verres
    m += tr('M540 160V452', '#4a2716', 6)+S([(462, 500, 1), (484, 460), (520, 440), (560, 440), (596, 460), (618, 500, 1)], A)+D([(470, 500), (610, 500), (760, 900), (320, 900)], I, .45)
    of = lambda q: S([(-15, 20), (15, 20), (42, 34), (54, 70), (60, 220, 1), (-60, 220, 1), (-54, 70), (-42, 34)], q)+S([(-9, 28, 1), (-9, 6, 1), (9, 6, 1), (9, 28, 1)], q)+S([(0, -24), (13, -18), (15, -3), (10, 12), (0, 18), (-10, 12), (-15, -3), (-13, -18)], q)+S([(-16, -13, 1), (-27, -29), (-15, -44), (4, -48), (20, -42), (28, -27), (16, -13, 1)], q)
    v = lambda x, y, k: au(x, y, k, tr('M0 0V-26M-12 0H12', DN, 4)+S([(-14, -58, 1), (14, -58, 1), (11, -36), (0, -26), (-11, -36)], A)+tr('M-14 -58H14', I, 3))
    m += ''.join(tr(f'M{x_} 160V{y_}', '#4a2716', 4)+S([(x_-40, y_+34, 1), (x_-28, y_+10), (x_, y_), (x_+28, y_+10), (x_+40, y_+34, 1)], A)+el(x_, y_+35, 38, 6, I) for x_, y_ in ((286, 430), (794, 430)))+au(262, 640, 1.3, of('#1d110b'))+au(806, 630, 1.36, of('#1d110b'))+tr('M322 760Q384 740 424 700M746 760Q700 742 668 706', '#1d110b', 28)+v(428, 700, 1.05)+v(664, 704, 1.05)
    m += au(546, 1064, 3.0, filet(lambda k: lila(0, 1, *[k or DN]*3, jambe=k or DN).replace('#cf9f63', k or DN).replace(A, k or DN), I, 1.)+cheveux(.05))+bloc(150, 838, 780, 60, '#4a2716')+tr('M150 838H930', AC, 6)+v(376, 838, .9)+S([(736, 838, 1), (736, 770), (746, 752), (746, 720, 1), (762, 720, 1), (762, 752), (772, 770), (772, 838, 1)], VN)
    # l'imposte en vitrail, courbe
    for i in range(12):
        a0, a1 = math.pi*(1+i/12), math.pi*(1+(i+1)/12); P_ = lambda r_, a: (540+r_*400*math.cos(a), 470+r_*300*math.sin(a))
        for r0, r1, z in ((1.12, .86, 0), (.86, .62, 1)): am = (a0+a1)/2; m += D([P_(r0, a0), P_(r0, a1), P_(r1, am)], VTV[(i*3+z*4) % 10])+D([P_(r0, a0), P_(r1, a0), P_(r1, am)], VTV[(i*7+z+2) % 10])+D([P_(r0, a1), P_(r1, a1), P_(r1, am)], VTV[(i*5+z+5) % 10])+tr(M(P_(r0, a0), P_(r1, am), P_(r0, a1))+M(P_(r0, a0), P_(r1, a0), P_(r1, a1)), DN, 5)
    s += clip(d, m)+tr(f'M352 440V{yb}M728 440V{yb}', DN, 9)+tr(d, DN, 34)+tr(d, AC, 8)+S([(110, yb, 1), (970, yb, 1), (1000, yb+44), (80, yb+44)], '#24130c')+tr(f'M110 {yb}H970', BL, 5)
    # la lumière sur les pavés mouillés
    c = Cam(540, 700, 760, 1.7)
    def col(a, z, R):
        e = abs(a)/(1.75+.28*(5.6-z))+R.uniform(-.06, .06); w = R.random()
        return ((I if w < .4 else BL) if w < .74 else VTV[R.randrange(10)]) if e < .62 else (AC if w < .3 else V if w < .6 else '#5f8a1c') if e < .95 else ('#1c2a0c' if w < .5 else '#14200a')
    s += D([(-20, yb+44), (1100, yb+44), (1100, 1400), (-20, 1400)], DN)+pavage(c, 1.7, 5.6, col, 1.075, .30, 700)
    s += rais(540, 560, ((-250, -120, 140), (0, 540, 150), (250, 1200, 140)), BL, .06, 60)
    # celui qui passe
    x, y = 830, 1262; s += D([(x-34, y), (x+34, y), (x+230, 1420), (x+60, 1420)], DN, .85)
    return s+au(x, y, 3.0, ludo_n(BL, DN)+au(0, -131, .32, g('translate(-3 -3)', chapeau('beret', BL))+chapeau('beret', DN)))+poussiere(60, (150, 500, 950, 1250), BL)
def p27():
    """Vue d'en haut : elle est seule dans la lumière. Du village, on ne voit que les ombres qui entrent dans le cercle."""
    c = Cam(540, -220, 900, 7.2); R = random.Random(3); s = fond(VX)
    def col(a, z, R):
        e = math.hypot(a/2.75, (z-7.5)/2.75)+R.uniform(-.05, .05); w = R.random()
        if abs(a) < .75 and z > 7.35 and e < .84: return V if w < .5 else '#7aa01c'      # derrière elle, plus sombre : la robe se détache
        return (I if w < .55 else VP) if e < .62 else (VP if w < .5 else V) if e < .84 else ('#7aa01c' if w < .5 else V) if e < 1. else (VS if w < .5 else '#1c4a0f') if e < 1.13 else ('#12330b' if w < .4 else '#0d280a')
    s += pavage(c, 3.9, 40, col, 1.045, .36)
    s += D([(690, -20), (920, -20), (1010, 800), (120, 900)], I, .07)+D([(760, -20), (860, -20), (800, 790), (280, 830)], I, .09)
    # les ombres de la foule, couchées, tournées vers elle
    cx, cy = 540, 730; T_ = ['beret', 'feutre', 'foulard', 'chignon', 'casquette', 'nu', 'feutre', 'beret', 'foulard', 'chignon', 'feutre', 'beret', 'casquette', 'foulard', 'feutre', 'chignon', 'beret']
    for i, (ty, a, q, k) in enumerate((('nu', 8, 335, 1.75), ('nu', 36, 300, 1.9), ('nu', 62, 330, 2.0), ('casquette', 88, 300, 2.05), ('feutre', 115, 330, 2.0), ('casquette', 141, 305, 1.9), ('beret', 168, 345, 1.75), ('nu', 192, 415, 1.5), ('nu', -14, 395, 1.5))):
        a = math.radians(a); X, Y = cx+q*1.12*math.cos(a), cy+40+q*math.sin(a); r = math.degrees(math.atan2(cy-Y, cx-X))+90
        s += au(X, Y, k, S([(-13, 26), (13, 26), (44, 46), (58, 84), (74, 160), (96, 640, 1), (-96, 640, 1), (-74, 160), (-58, 84), (-44, 46)], '#071404')+tete(ty, '#071404', '#071404'), r)
    s += D([(cx-46, cy-8), (cx+48, cy+8), (cx-70, cy+190), (cx-170, cy+176)], VS, .8)+meches(16, cx, cy-10, cy+100, 120, 6, (.16, .34))
    return s+au(cx, cy+10, 2.25, elle_chaise(1))+poussiere(50, (250, 200, 900, 800), I)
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
    if len(sys.argv) > 1 and sys.argv[1] == 'fixe':                          # images brutes pour « decoupe.py cerfs out/gary-fixe --fixe »
        Path('out/gary-fixe').mkdir(parents=True, exist_ok=True)
        for n in range(1, 33): Image.fromarray(image(globals()[f'p{n:02}']())).save(f'out/gary-fixe/p{n:02}.jpg', quality=95)
        sys.exit()
    L = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else list(range(1, 33)); C = int(sys.argv[3]) if len(sys.argv) > 3 else 6; w, h = (int(sys.argv[4]) if len(sys.argv) > 4 else 380), 0; h = round(w*H/W)
    def une(n): return n, image(globals()[f'p{n:02}']())
    with cf.ProcessPoolExecutor(2) as ex: R_ = list(ex.map(une, L))
    M_ = matiere_lecteur(); Path('out/gary').mkdir(parents=True, exist_ok=True); im = Image.new('RGB', (C*(w+12)+12, -(-len(L)//C)*(h+36)+10), '#f4eedd'); d = ImageDraw.Draw(im); f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
    for k, (n, x) in enumerate(R_): x = cv2.cvtColor(M_(cv2.cvtColor(x, cv2.COLOR_RGB2BGR), 0), cv2.COLOR_BGR2RGB); x = Image.fromarray(x); x.save(f'out/gary/p{n:02}.jpg', quality=95); X, Y = 12+k % C*(w+12), 6+k//C*(h+36); d.text((X, Y), f'{n:02}', fill=N, font=f); im.paste(x.resize((w, h), Image.LANCZOS), (X, Y+26))
    im.save(sys.argv[1], quality=90)
