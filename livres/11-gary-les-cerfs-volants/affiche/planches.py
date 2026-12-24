"""Les 32 plans dans la direction validée : une lumière traverse quelque chose, tombe jusqu'à nous, et le reste s'enfonce dans le noir."""
from lumiere import *
from fixes1 import fraise, panier, avion, bouleau
from fixes2 import parachute, casquette_, tete_dos, oreilles, bol, chaise
VTV = [V, VP, I, VS, '#5f8a1c', BL, VP, V, VS, AC]
M = lambda *P: 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in P)
def ombre(x, y, w, x2, y2, w2, c=DN, op=.8): return D([(x-w, y), (x+w, y), (x2+w2, y2), (x2-w2, y2)], c, op)
def rais(x, y, L, c=I, op=.12, w=16, yb=1400): return ''.join(D([(x+dx-w, y), (x+dx+w, y), (xb+wb+onde(.6, xb*.01, 22), yb), (xb-wb+onde(.6, xb*.01, 22), yb)], c, op) for dx, xb, wb in L)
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
def feuille(x, y, r, a, c, op=1): x += onde(1.1, y*.01+x*.004, 3.5); a += onde(1.7, x*.011+y*.013, 9); return au(x, y, r, S([(0, -1.3, 1), (.55, -.3), (.4, .7), (0, 1.2, 1), (-.4, .7), (-.55, -.3)], c, op, 4), a)

# ------------------------------------------------------------ le sous-bois : une nef, le feuillage en guise de vitrail
def envol(n, g_, T_=(V, VP, I), v=260, y0=200, y1=1250, k=(16, 34)):
    """Des feuilles emportées, qui traversent le cadre en tournant."""
    if TEMPS['u'] is None: return ''
    R = random.Random(g_); s = ''
    for i in range(n): x = (R.uniform(-80, 1240)+v*R.uniform(.7, 1.4)*tt()) % 1320-120; y = R.uniform(y0, y1)+60*math.sin(1.9*tt()+i*2.1)-x*.12; s += feuille(x, y, R.uniform(*k), R.uniform(0, 360)+(260+30*i)*tt(), T_[i % len(T_)])
    return s
def bois(cy=500, figs='', clair=0, soleil=I, tons=('#7aa01c', '#4d7a18', VS, VN, VX), g_=3, near=1, lum=(I, VP, V), sol=VN, chem='#4d7a18', h=(V, VP), feu=None, fut=None, loin='', r=128, ecorce=0, ouvert=0):
    R = random.Random(g_); s = COU('ciel')+fond(tons[1])+halo(540, cy, 640, h[0], 7, .16)+halo(540, cy, 380, h[1], 5, .2)+COU('soleil')+el(540, cy, r, r, soleil); feu = feu or VTV; fut = fut or tons[1:]
    s += COU('sol')+D([(-20, 800), (1100, 800), (1100, 1400), (-20, 1400)], sol)+S([(470, 800, 1), (610, 800, 1), (700, 1000), (930, 1400, 1), (150, 1400, 1), (380, 1000)], chem)+COU('loin')+loin+COU('taches')
    for i in range(150):                                                     # la lumière passe entre les feuilles et tache le chemin
        v = R.random()**.7; y = 806+590*v; w = 60+330*v; x = 540+R.gauss(0, .42)*w; k = 6+44*v; s += el(x+onde(1.1, i*1.3, 7), y, k*R.uniform(.6, 1.5), k*.30, lum[min(2, int(abs(x-540)/w*2.6))], op=R.uniform(.55, .95))
    s += COU('feuillage')
    for i in range(110 if clair else 210):                                   # le feuillage, facette par facette
        a = R.uniform(math.pi*.98, math.pi*2.02); q = R.uniform(150, 470); s += feuille(540+q*math.cos(a)*1.05, cy+q*math.sin(a), R.uniform(15, 34), R.uniform(0, 360), feu[R.randrange(9 if q > 260 else 3)], .95)
    for n, (d, w, yb, m, t) in enumerate(((150+ouvert, 22, 830, 3, fut[0]), (235+ouvert, 38, 890, 3, fut[1]), (350+ouvert*.7, 62, 990, 2, fut[2]), (500, 110, 1150, 1, fut[3]))):
        for z in (-1, 1):
            if clair and n in (0, 2): continue
            s += COU(f't{n}{"gd"[z > 0]}')
            for i in range(m):
                x = 540+z*(d+i*w*3.1+R.uniform(-10, 10)); L = z*(90+40*n)
                s += S([(x-w*.9, yb+8, 1), (x-w*.5, yb-w), (x-w*.42, cy+60), (x-w*.4-L*.3, 180), (x-w*.5-L, -40, 1), (x+w*.5-L, -40, 1), (x+w*.4-L*.3, 180), (x+w*.42, cy+60), (x+w*.55, yb-w), (x+w, yb+8, 1)], t)
                s += tr(f'M{x-z*w*.46:.0f} {yb-w*1.2:.0f}Q{x-z*w*.36:.0f} {cy+60} {x-z*w*.40-L*.32:.0f} 180', (VP, V, V, '#5f8a1c')[n], (3, 4, 5, 6)[n])+hachures(x+z*w*.05-w*.25, 260, x+z*w*.05+w*.35, yb-60, 3+n*2, teinte(t, DN, .45), 3, i+n*5)
                if ecorce and n < 3: s += ''.join(S([(xx+q*w*.34, yy), (xx+q*w*R.uniform(-.1, .1), yy+4), (xx+q*w*.34, yy+min(11, w*.3))], DN) for yy, q in ((R.uniform(cy-40, yb-w*1.2), R.choice((-1, 1))) for _ in range(9)) for xx in (x,))
        s += COU(f'b{n}g')+S([(-20, yb-26, 1), (540-d*1.15, yb-6), (540-d*.75, yb+26), (540-d*1.1, yb+90), (-20, yb+130, 1)], tons[min(4, n+1)])+COU(f'b{n}d')+S([(1100, yb-26, 1), (540+d*1.15, yb-6), (540+d*.75, yb+26), (540+d*1.1, yb+90), (1100, yb+130, 1)], tons[min(4, n+1)])
    s += COU('air')+rais(540, cy, ((-100, -60, 90), (-40, 230, 70), (10, 470, 60), (50, 720, 70), (110, 1130, 100)), I, .10)+COU('figs')+figs+COU('envol')+envol(5 if clair else 16, g_+40, feu[:3])+COU('poussiere')+poussiere(30 if clair else 80, (240, 340, 840, 1150), I, g_)
    if near:
        s += COU('pres')
        for i in range(22 if clair else 74): z = R.choice((-1, 1)); a = R.random(); s += feuille(540+z*(560-a*300*(1-R.random()*.4)), -10+a*a*60+R.uniform(0, 330)*(1-a), R.uniform(38, 74), R.uniform(0, 360), DN if R.random() < .75 else VX)
        s += COU('bas')+''.join(feuille(R.choice((R.uniform(-20, 210), R.uniform(870, 1100))), R.uniform(1240, 1400), R.uniform(40, 80), R.uniform(-50, 50), DN) for _ in range(34))+herbe(1220, 1390, DN, 60, g_, 80)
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
def panier7():
    """Un panier d'osier, et des fraises des bois que l'on compte une à une."""
    s = tr('M-52 -50C-46 -148 46 -148 52 -50', DN, 9)+tr('M-52 -50C-46 -148 46 -148 52 -50', '#5a2c14', 3.5)
    for x, y, k, r in ((-30, -78, .50, -14), (0, -90, .54, 6), (31, -77, .50, 18), (-44, -60, .48, -26), (-16, -66, .54, 10), (15, -67, .54, -8), (44, -60, .48, 24)): s += g(f'translate({x} {y}) rotate({r})', baie(0, 0, k))
    s += S([(-62, -46, 1), (62, -46, 1), (49, 4), (0, 9), (-49, 4)], '#24130c')
    for j in range(3): s += ''.join(S([(x-7, -34+j*13), (x, -39+j*13), (x+7, -34+j*13), (x, -29+j*13)], AC if (i+j) % 2 else A) for i, x in enumerate(range(-48+j*5, 50-j*5, 14)))
    return s+S([(-66, -50), (0, -44), (66, -50), (64, -38), (0, -31), (-64, -38)], AC)+el(-78, 2, 5, 3, DN, op=0)+g('translate(80 -5) rotate(64)', baie(0, 0, .40))
def tronc7(y=960):
    """Le tronc couché, l'écorce, et le panier posé dessus."""
    s = au(543, y-2, 1.22, panier7())+S([(150, y+30), (176, y-4), (420, y-10), (700, y-6), (900, y-14), (940, y+20), (934, y+74), (900, y+100), (640, y+94), (380, y+104), (190, y+96), (156, y+70)], '#1d110b')+trait([(170, y), (420, y-9), (700, y-5), (900, y-13)], VP, 6)+el(912, y+42, 34, 56, '#5a2c14')+el(912, y+42, 24, 42, A)+el(912, y+42, 12, 22, AC)
    return s+''.join(tr(f'M{x} {y+q}q60 {z} 130 0', '#33200f', 5) for x, q, z in ((210, 40, 8), (420, 60, -8), (600, 34, 6), (330, 80, 5), (690, 72, -6)))
K67 = 1.45/4.3                                                                   # au 6, tout est à cette échelle, autour de la petite fille
def loin7(x, y): return 548+(x-706)*K67, 862+(y-1066)*K67
def p06(cy=500, r=128, near=1): return bois(cy, r=r, near=near, figs=COU('fille')+au(548, 862, 1.45, fillette_n(I, VX, vent=5))+COU('tronc')+g(f'translate({548-706*K67:.2f} {862-1066*K67:.2f}) scale({K67:.5f})', tronc7())+COU('garcon')+ombre(540, 1130, 28, 552, 1400, 70, VX)+au(540, 1130, 2.6, enfant_n(VP, DN)))
def ciel(cx, cy, r=130, so=I, t='#4d7a18', n=6, op=.17, g_=3):
    s = COU('ciel')+fond(t)+halo(cx, cy, 760, V, 7, op)+halo(cx, cy, 400, VP, 5, op)+COU('soleil')+(el(cx, cy, r, r, so) if r else '')+COU('nuages'); R = random.Random(g_)
    for i in range(n):
        y = 120+i*150+R.uniform(-40, 40); x = 540+(-1)**i*R.uniform(200, 420)+(9+2*i)*tt(); w = R.uniform(500, 900); h = w*.11; P = [(x-w/2+w*q/8, y-h*(.2+.8*math.sin(math.pi*q/8))*R.uniform(.7, 1.1)) for q in range(9)]
        s += S([(a, b-7) for a, b in P]+[(x+w*.4, y+h*.1), (x-w*.4, y+h*.1)], VP if abs(y-cy) < 330 else V)+S(P+[(x+w*.42, y+h*.2), (x, y+h*.3), (x-w*.42, y+h*.2)], teinte(t, DN, .35+.06*i))
    return s
def p09():
    s = ciel(560, 420, 210, so=VP, t=VN, op=.10, g_=4); s += COU('rais'); s += rais(560, 420, ((-150, -140, 80), (-60, 210, 50), (40, 640, 60), (150, 1200, 90)), V, .13)
    for k, x, y in ((.5, 330, 520), (.5, 760, 500), (.8, 230, 400), (.8, 880, 370), (1.25, 330, 250), (1.25, 800, 210), (2.6, 560, 330)): s += COU(f'av{int(k*100)}')+avion(k, x+10*k*tt(), y+58*k*tt(), DN)+g(f'translate(0 {-3*k})', '')
    s += COU('colline'); s += tr('M560 330m-230 -30l228 -20l240 50', '#5f8a1c', 0)+colline(1090, '#0d280a')+colline(1150, DN, 70)+''.join(D([(q, 1140), (q, 1100-h), (q+w*.5, 1076-h), (q+w, 1100-h), (q+w, 1140)], DN) for q, w, h in ((760, 60, 0), (830, 50, 24), (900, 70, 6), (985, 60, 16)))+D([(728, 1130), (728, 1050), (742, 980), (756, 1050), (756, 1130)], DN)
    return s+COU('garcon')+au(400, 1124, 1.25, enfant_n('#5f8a1c', DN))+COU('herbe')+herbe(1130, 1390, VN, 120, 5, 46)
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
    s += COU('lucarne'); s += halo(540, 470, 330, VP, 6, .12)+el(540, 480, 158, 158, AC)+el(540, 480, 142, 142, I)+tr('M540 338V622M398 480H682', '#5a2c14', 9)
    s += COU('volants')
    for x, y, k, f, r in ((205, 520, 1.15, oiseau_v(tt(), (V, VP, I, VS, BL, V)), 16), (880, 540, 1.1, oiseau_v(tt(), (AC, BL, I, A, VP, AC)), -14), (330, 250, 1.35, losange_v((VP, V, I, BL)), -16), (775, 230, 1.45, losange_v((BL, AC, VP, I)), 14)): s += tr(f'M{x+onde(1.1, x*.01, 10):.1f} {y-70*k:.0f}L{x} -10', IO, 2.4)+au(x+onde(1.1, x*.01, 10), y, k, f, r+onde(1.1, x*.01+.3, 5))
    s += COU('pantin'); s += tr('M540 100V-10', IO, 3)+au(540, 235, 2.05, penseur(I, '#c98a4a', A, BL), onde(1., 0, 2.5))
    s += COU('table'); s += D([c(-.85, .8, 5.3), c(.85, .8, 5.3), c(.95, .8, 4.6), c(-.95, .8, 4.6)], VP)+D([c(-.95, .8, 4.6), c(.95, .8, 4.6), c(.95, .7, 4.6), c(-.95, .7, 4.6)], '#5a2c14')+''.join(D([c(x, .7, 4.6), c(x+.08, .7, 4.6), c(x+.08, 0, 4.6), c(x, 0, 4.6)], DN) for x in (-.92, .84))
    x, y = c(0, 0, 3.7); s += COU('air')+ au(430, 772, .4, losange_v((I, VP, V, BL)), 76)+rais(540, 480, ((-90, 60, 110), (-30, 380, 70), (30, 700, 70), (90, 1020, 110)), I, .09)+COU('lui')+ombre(x, y, 24, x, 1330, 96)+au(x, y, 1.72, facteur_n(VP, DN))
    return s+COU('air')+poussiere(90, (220, 420, 860, 1150), I, 4)
def losange_v(T, h=100, os=DN):
    P = [(0, -h), (h*.72, -h*.18), (0, h), (-h*.72, -h*.18)]; O = (0, -h*.18); s = ''.join(D([P[i], P[(i+1) % 4], O], T[i]) for i in range(4))+D([(0, h), (h*.36, h*.41), O], teinte(T[1], DN, .15))
    return s+tr(M(*P, P[0], P[2])+M(P[1], P[3]), os, 5)
def p13():
    s = COU('ciel')+fond(DN)+halo(540, 1000, 780, VS, 8, .15)+halo(540, 1000, 430, V, 6, .12, .7); R = random.Random(2)
    s += COU('nuages')
    for i, (x, y, w) in enumerate(((240, 240, 760), (860, 400, 700), (160, 560, 620), (900, 690, 560), (330, 800, 480))): s += nuage(x, y+8, w, '#5f8a1c')+nuage(x, y, w, ('#0b1f07', '#0d280a', VN, '#1c4a0f', VS)[i])
    s += COU('plaine'); s += D([(-20, 960), (1100, 960), (1100, 1120), (-20, 1120)], VS)+COU('soleil')+el(540, 1010, 150, 150, VP)+el(540, 1010, 118, 118, I)
    s += COU('maisons'); s += ''.join(D([(q, 1080), (q, 1010-h), (q+w*.5, 984-h), (q+w, 1010-h), (q+w, 1080)], '#0d280a') for q, w, h in ((40, 80, 0), (130, 60, 26), (200, 90, 8), (800, 70, 10), (880, 90, 30), (985, 70, 0)))
    s += COU('fils')
    for i, x in enumerate((-90, 110, 320, 540, 760, 970, 1170)): o_ = (3, 1, 5, 0, 6, 2, 4).index(i); q = K(.15+.17*o_, .60+.17*o_); s += '' if q <= 0 else ficelle(546, 958, mix(546, x+onde(1.1, i, 26), q), mix(958, -30, q), JT[1], 6, .05*(1 if x > 540 else -1)+onde(1.6, i*1.3, .018))
    return s+COU('colline')+colline(1070, DN, 90)+tr('M330 1096Q540 1052 750 1096', V, 5)+COU('lui')+au(540, 1074, 1.45, facteur_n(VP, DN))+tr('M552 966L543 984', DN, 11)+COU('herbe')+herbe(1100, 1390, '#0d280a', 90, 5, 40)
def p14(): return etoiles7()
def p15():
    """Le grenier : dehors, des phares ; la lumière passe entre les planches et raye les enfants."""
    c = Cam(540, 640, 720, 1.5); s = boite(c, 2., 3.6, 6.2, fnd='#120b08', sol=lambda x, z, k: '#1a100b' if k % 2 else '#140c08'); f = [540+math.copysign(1, i)*abs(i)**1.05*46 for i in range(-5, 6)]
    A_ = [(326, 900), (326, 470), (540, 268), (754, 470), (754, 900)]; m = fond('#1d110b')+halo(540, 760, 420, BL, 6, .14)
    for i in range(12): x = 330+i*37; m += D([(x, 240), (x+7+(i % 3)*3, 240), (x+8+(i % 2)*5, 910), (x, 910)], I if 2 < i < 9 else BL)
    s += COU('arche'); s += clip(poly(A_), m+D([(326, 640), (754, 640), (754, 668), (326, 668)], '#120b08')+D([(326, 440), (754, 440), (754, 462), (326, 462)], '#120b08'))+tr(M(*A_)+'Z', '#33200f', 12)
    s += COU('rais')
    for i in range(12):
        x = 330+i*37; xb = 540+(x-540)*3.1+(34*tt() if TEMPS['u'] is not None else 0); w = 7+(i % 3)*3; s += D([(x, 850), (x+w, 850), (xb+w*3.4, 1400), (xb, 1400)], BL if i % 2 else VP, .75)+D([(x, 300+abs(i-5.5)*30), (x+w, 300+abs(i-5.5)*30), (xb+w*3.4, 1400), (xb, 1400)], I, .07)
    fig = ''; s += COU('enfants')
    for x, k in ((452, 1.75), (545, 2.15), (640, 1.6)): fig += ombre(x, 1000, 14*k, 540+(x-540)*1.9, 1330, 30*k, DN, .85)+au(x, 1000, k, enfant_n(I, DN) if x != 640 else fillette_n(I, DN))
    if TEMPS.get('part') == 'figures': return fig
    if TEMPS.get('part') != 'decor': s += fig
    s += COU('foin'); s += S([(-20, 1400, 1), (-20, 1000), (90, 940), (230, 1020), (270, 1180), (330, 1400, 1)], DN)+S([(1100, 1400, 1), (1100, 960), (970, 930), (850, 1040), (820, 1200), (760, 1400, 1)], DN); R = random.Random(3)
    return s+''.join(tr(f'M{x:.0f} {y:.0f}l{R.uniform(-30, 30):.0f} {R.uniform(-46, -14):.0f}', '#5a4a1c', 4) for x, y in ((R.choice((R.uniform(0, 250), R.uniform(860, 1080))), R.uniform(1000, 1330)) for _ in range(50)))+COU('air')+poussiere(90, (260, 420, 820, 1200), I, 5)
def route16(t0=I):
    """La route qui descend la colline jusqu'à nous, et le soleil couché dessus en flaques."""
    s = S([(505, 1082, 1), (575, 1082, 1), (640, 1130), (760, 1230), (900, 1400, 1), (180, 1400, 1), (330, 1230), (450, 1130)], '#7aa01c'); R = random.Random(8)
    for i in range(90): v = R.random()**.8; y = 1092+300*v; w = 40+300*v; k = 7+36*v; s += el(540+R.gauss(0, .40)*w, y, k*R.uniform(.7, 1.6), k*.26, (I, VP, BL)[i % 3], op=R.uniform(.5, .95))
    return s
def p16():
    """Le jour se lève sur la colline ; il est là, tout petit, dans le soleil. Plus un arbre, plus une ombre."""
    s = COU('ciel')+fond('#7aa01c')+halo(540, 850, 900, VP, 7, .16)+halo(540, 850, 520, I, 6, .16)+COU('nuages')+nuage(250, 300, 620, VP)+nuage(860, 190, 520, I)+nuage(890, 520, 460, VP)
    s += COU('rayons')+rais(540, 850, ((-120, -420, 150), (-60, 40, 90), (60, 1040, 90), (120, 1500, 150)), I, .14, 20, -20)+COU('soleil')+el(540, 850, 236, 236, I)
    s += COU('collines')+colline(990, '#4d7a18', 40)+''.join(D([(q, 1030), (q, 984-h), (q+w*.5, 960-h), (q+w, 984-h), (q+w, 1030)], VS) for q, w, h in ((60, 74, 0), (142, 60, 22), (210, 84, 6), (800, 66, 8), (874, 86, 26), (968, 70, 2)))
    s += COU('figs')+au(540, 1086, 1.6, facteur_n(I, DN))+COU('coteau')+colline(1080, VS, 70)+COU('route')+route16()+ombre(540, 1086, 17, 540, 1400, 96, VX, .85)
    return s+COU('envol')+envol(9, 15, (AC, BL, I), 240, 500, 1250, (14, 28))+COU('herbe')+herbe(1100, 1390, VN, 120, 5, 50)+COU('air')+poussiere(60, (200, 500, 880, 1200), I, 4)
def parachute_v(x, y, k, r=0, T=(I, VP, BL, I, IO, VP), corps=1):
    n = 6; s = '' if not corps else tr(''.join(f'M{-124+i*248/n:.0f} {8+(i % 2)*10}L0 176' for i in range(n+1)), IO, 2.4); X = lambda i, v: (-124+i*248/n)*math.sin(math.acos(max(-1, min(1, 1-v))))
    for i in range(n):
        L = [(X(i, v), mix(-122, 6, v)) for v in (0, .15, .35, .6, .85, 1)]; R_ = [(X(i+1, v), mix(-122, 6, v)) for v in (1, .85, .6, .35, .15, 0)]; s += D(lissage([(*L[0], 1), *L[1:-1], (*L[-1], 1), ((L[-1][0]+R_[0][0])/2, -10), (*R_[0], 1), *R_[1:]], 5), T[i % 6])+tr(M(*R_), DN, 2.6)
    if not corps: return au(x, y, k, s, r)
    return au(x, y, k, s+S([(-8, 176), (8, 176), (12, 200), (8, 236), (10, 262, 1), (-10, 262, 1), (-8, 236), (-12, 200)], DN)+el(0, 170, 9, 10, DN), r)
def p17():
    s = COU('ciel')+fond(DN)+halo(540, 360, 680, VS, 8, .15)+halo(540, 360, 380, V, 5, .12)+COU('soleil')+el(540, 350, 196, 196, I); R = random.Random(2)
    s += COU('nuages')
    for i, (x, y, w) in enumerate(((180, 160, 560), (930, 250, 520), (120, 560, 620), (960, 640, 600))): s += nuage(x, y-7, w, V)+nuage(x, y, w, '#0d280a')
    s += COU('air'); s += rais(540, 350, ((-120, -60, 110), (-40, 330, 70), (40, 760, 70), (120, 1140, 110)), VP, .09)
    v_ = lambda i: 46*tt(); w_ = lambda i, a: a+onde(1.9, i*1.4, 9)
    s += COU('p0')+parachute_v(230, 300+v_(0), .85, w_(0, 8), (V, VP, '#5f8a1c', V, VP, VS))+COU('p1')+parachute_v(880, 440+v_(1)*.9, .7, w_(1, -7), (V, VP, '#5f8a1c', V, VP, VS))+COU('p2')+parachute_v(720, 690+v_(2)*.6, .42, w_(2, 5))+COU('p3')+parachute_v(540, 400+v_(3)*1.5, 1.75, w_(3, -3))
    s += COU('arbres'); s += ''.join(arbre(-10+i*66, 960+10*abs(i-8), 130+44*(i % 3)+10*abs(i-8), '#0a1f07', i+3) for i in range(18) if not 6 < i < 10)+COU('collines')+colline(990, '#0d280a', 40)+COU('coteau')+colline(1080, DN, 70)+COU('lueur')+el(540, 1106, 220, 30, BL, op=.18)+el(540, 1106, 120, 17, BL, op=.35)
    return s+COU('lui')+ombre(552, 1104, 14, 640, 1230, 44)+au(524, 1108, 1.55, ludo_n(BL, DN))+COU('lanterne')+au(566, 1108, .55, bloc(-14, -60, 28, 50, AC)+bloc(-9, -54, 18, 38, I)+tr('M-14 -60Q0 -96 14 -60', AC, 5))+COU('herbe')+herbe(1100, 1390, '#12330b', 120, 5, 50)
X19, Y19, K19, A19 = 540, 480+128*26, 26., .22
def dos19(X, Y, k, lum, a, ep=6.):
    """Ludo de dos, à n'importe quelle échelle : toujours la même silhouette, du plan 17 au plan 20."""
    FINESSE[0] = 3 if k > 6 else 1; s = au(X, Y, k, ludo_n(lum, DN, d=ep/k, a=a)); FINESSE[0] = 1; return s
def tete19(X, Y, k, a, dedans):
    """Ce qu'il a dans la tête : découpé dans la tête et la nuque, qui bougent avec lui."""
    FINESSE[0] = 3; c = vivre(S([(0, -139.2), (5, -138.2), (8, -134), (8.3, -127), (6.4, -120.2), (2.8, -117.4), (-2.8, -117.4), (-6.4, -120.2), (-8.3, -127), (-8.1, -133.6), (-5, -138.6)], N), .2, a); FINESSE[0] = 1
    d = re.search(r'd="([^"]+)"', c)[1]; return g(f'translate({X:.3f} {Y:.3f}) scale({k:.5f})', clip(d, g(f'scale({1/k:.6f}) translate({-X:.3f} {-Y:.3f})', dedans)))
def foret19(q=1.):
    """Le sous-bois du 6, en petit, dans la tête. q : il y pousse (le soleil d'abord, les arbres, le feuillage)."""
    m = bois(500, COU('elle')+au(545, 880, 2.0, fillette_n(I, VX, vent=6)), near=0)
    if q < 1:
        L = couches(m); o = ''
        for n, x in L:
            if n in ('ciel', 'soleil'): continue
            y0 = {'t0': 838, 't1': 898, 't2': 998, 't3': 1158, 'b0': 960, 'b1': 1020, 'b2': 1120, 'b3': 1280}.get(n[:2])
            if y0: v = rampe(.25+.06*int(n[1]), .85+.04*int(n[1]), q); o += pousse(x, v, y0)
            elif n == 'feuillage': o += eclore(x, q, .4, 1.)
            elif n == 'elle': o += pousse(x, rampe(.45, .9, q), 880)
            elif n == 'taches': o += grossir(x, rampe(.4, 1, q))
            elif n == 'sol': o += g(f'translate(0 {700*(1-rampe(.1, .6, q)):.1f})', x)
            else: o += g('scale(1)', x, rampe(.6, 1, q))
        r = 1100*rampe(0, .75, q); m = clip(rond(540, 500, max(.5, r)), dict(L)['ciel']+o)+el(540, 500, 128*rampe(0, .35, q), 128*rampe(0, .35, q), I)
    return g('translate(97 40) scale(.82)', m)
def p19():
    s = fond(DN)+COU('anneaux')+halo(540, 520, 620, VS, 6, .13)+halo(540, 480, 420, '#4d7a18', 4, .12)
    s += COU('tete')+dos19(X19, Y19, K19, V, A19)+COU('foret')+tete19(X19, Y19, K19, A19, foret19())
    return s+COU('envol')+envol(5, 31, (V, VP, I), 200, 250, 1100, (12, 22))+COU('air')+poussiere(36, (120, 200, 960, 900), VP, 4)
def pousse(s, v, y0, x0=None, w=0):
    """Une chose qui pousse du sol."""
    return '' if v <= .004 else s if v >= .9995 else g(f'translate(0 {y0}) scale(1 {v:.4f}) translate(0 {-y0})', s)
def eclore(s, q, a=0., b=1., graine=1):
    """Les feuilles s'ouvrent une à une."""
    if q >= b: return s
    R = random.Random(graine); d = (b-a)*.45
    def f(m): x = R.uniform(a, b-d); v = rampe(x, x+d, q); return f'{m[1]}scale({float(m[2])*v:.4f} {float(m[3])*v:.4f})'
    return re.sub(r'(<g transform="translate\([^)]*\) rotate\([^)]*\) )scale\(([\d.-]+) ([\d.-]+)\)', f, s)
def grossir(s, q, graine=2):
    """Les taches de lumière s'allument une à une."""
    if q >= 1: return s
    R = random.Random(graine)
    def f(m): x = R.uniform(0, .55); v = rampe(x, x+.45, q); return f'rx="{float(m[1])*v:.3f}" ry="{float(m[2])*v:.3f}"'
    return re.sub(r'rx="([\d.]+)" ry="([\d.]+)"', f, s)
def assembler(s, q, cx, cy, portee=900., duree=.4):
    """Les pierres se posent une à une, du centre vers les bords."""
    if q >= 1: return s
    def f(m):
        P_ = [float(z) for z in re.findall(r'-?[\d.]+', m[1])]; x, y = sum(P_[::2])/len(P_[::2]), sum(P_[1::2])/len(P_[1::2]); a = min(1, math.hypot(x-cx, y-cy)/portee)*(1-duree); v = sort(a, a+duree, q)
        return '' if v <= .01 else f'<g transform="translate({x:.1f} {y:.1f}) scale({v*1.02:.4f}) translate({-x:.1f} {-y:.1f})">{m[0]}</g>'
    return re.sub(r'<path d="([^"]+)"[^>]*/>', f, s)
def assise_h2(c): return S([(0, -114), (7, -115), (15.5, -110), (17.6, -94), (16, -64), (17, -30, 1), (-17, -30, 1), (-16, -64), (-17.6, -94), (-15.5, -110), (-7, -115)], c)+S([(-3.8, -110, 1), (-3.6, -121, 1), (3.6, -121, 1), (3.8, -110, 1)], c)+S([(0, -140), (5, -139), (8.6, -134.6), (9, -127), (7, -119.6), (3, -116.6), (-3, -116.6), (-7, -119.6), (-9, -127), (-8.8, -134), (-5, -139.4)], c)
def p23(): return bois(500, clair=1, figs=COU('fille')+ombre(548, 872, 14, 552, 950, 26, VN)+au(548, 872, 1.7, fillette_n(I, VX, vent=5))+COU('homme')+ombre(400, 1250, 52, 330, 1400, 80, DN)+au(400, 1250, 3.6, ludo_n(VP, DN)))
def vue24():
    """Dehors, par la fenêtre : le ciel, le soleil, les nuages, les collines, le cerf-volant."""
    return (fond('#4d7a18')+halo(620, 420, 420, V, 6, .2), el(640, 380, 96, 96, I), nuage(420, 300, 260, V)+nuage(700, 560, 300, '#5f8a1c'),
            colline(740, VS, 20)+''.join(D([(q, 800), (q, 736-h), (q+16, 720-h), (q+32, 736-h), (q+32, 800)], VX) for q, h in ((340, 0), (380, 12), (680, 6), (720, 0)))+colline(790, VN, 10),
            tr('M470 780Q500 600 452 440', I, 4)+au(452+onde(1.2, 0, 12), 420+onde(1.5, 1, 9), .92, oiseau_v(tt()), 12+onde(1.1, 0, 5)))
def p24():
    """Deux dos devant la grande fenêtre ; le cerf-volant est là, et sa couleur tombe à leurs pieds."""
    c = Cam(540, 660, 720, 1.5); s = boite(c, 1.9, 3.6, 5.6, fnd='#24150e', sol=lambda x, z, k: VTV[int(abs(math.floor(x*3.2)*3+math.floor(z*2.6)*7)) % 10] if abs(x) < .8+.09*(5.6-z) and z > 2.15 and abs(((x/(1+.12*(5.6-z)))+.8) % .53-.265) < .235 else ('#241610' if k % 2 else '#1a100b'))
    d = 'M318 852V420Q330 210 540 170Q750 210 762 420V852Z'; m = ''.join(vue24())
    s += COU('vue')+halo(540, 520, 470, '#5f8a1c', 6, .08, 1.1)+clip(d, m)+COU('croisee')+tr(d, AC, 16)+tr('M466 190V852M614 190V852M318 430H762M318 640H762', '#5a2c14', 11)
    s += COU('rideaux'); s += S([(240, 130, 1), (350, 130, 1), (330, 420), (286, 640), (262, 880, 1), (200, 880, 1)], '#5a2c14')+S([(840, 130, 1), (730, 130, 1), (750, 420), (794, 640), (818, 880, 1), (880, 880, 1)], '#5a2c14')+tr('M200 132H880', AC, 14)
    x, y = c(0, 0, 3.6); return s+COU('air')+rais(540, 400, ((-120, 60, 110), (-40, 380, 80), (40, 700, 80), (120, 1020, 110)), VP, .10)+COU('figs')+ombre(x-44, y, 30, 330, 1360, 90)+ombre(x+44, y, 30, 750, 1360, 90)+COU('ludo')+au(x-42, y, 2.35, ludo_n(VP, DN))+COU('lila')+au(x+42, y, 2.2, lila_n(VP, .06, corps=DN))+poussiere(80, (240, 360, 840, 1160), I)
HV = [[], [], []]
def p30(): return eglise()
def p31():
    """Du fond de l'église, les portes ouvertes : ils sortent, le village baisse la tête."""
    s = fond(DN); a = 'M250 900V430Q262 190 540 120Q818 190 830 430V900Z'; w = fond(I)+halo(540, 460, 460, VP, 5, .22)+clip('M250 900V120H830V900Z', nuage(400, 330, 340, VP)+nuage(700, 440, 300, VP))+colline(690, V, 10)+''.join(D([(q, 760), (q, 690-h), (q+w_*.5, 658-h), (q+w_, 690-h), (q+w_, 760)], cc) for q, w_, h, cc in ((250, 90, 40, V), (330, 80, 10, '#5f8a1c'), (680, 80, 14, '#5f8a1c'), (750, 90, 44, V)))+bloc(240, 750, 600, 160, VP)
    for y, k, tr_, cc in ((716, .42, 120, '#4d7a18'), (764, .62, 104, VS), (830, .92, 92, VN)):
        for z in (-1, 1):
            for i in range(6): x = 540+z*(tr_+i*88*k); ty = TYPES[(i*2+int(k*10)+(z > 0)) % 9]; w += au(x, y+(i % 2)*7, k, S([(-15, 30), (15, 30), (50, 46), (66, 78), (72, 130, 1), (74, 500, 1), (-74, 500, 1), (-72, 130, 1), (-66, 78), (-50, 46)], cc)+g(f'translate({-z*4} 15) rotate({-z*mix(0, 16, K(.2, 1.5)):.2f})', tete(ty, cc, teinte(cc, AF, .4))))
    s += D([(-20, -20), (1100, -20), (1100, 920), (-20, 920)], '#1d110b')
    for j in range(16):
        for i in range(10): R = random.Random(i*13+j*3); s += bloc(-30+i*118-(j % 2)*56, -14+j*58, 112, 52, teinte('#1d110b', '#5a2c14', R.uniform(0, .4)), a=3)
    s += halo(540, 520, 540, VP, 6, .06)+tr(a, '#5a2c14', 60)+tr(a, AC, 26)+tr(a, '#5a2c14', 9)+COU('vue')+clip(a, w)
    c = Cam(540, 640, 760, 1.5)
    s += COU('sol'); s += D([(-20, 912), (1100, 912), (1100, 1400), (-20, 1400)], '#1a100b'); z0 = 1.2
    j = 0
    while z0 < 4.15:
        z1 = min(4.2, z0*1.1)
        for i in range(-6, 6): xm = (i+.5)*.33; q = abs(xm)/(.95+.12*(4.2-z0)); s += D([c(i*.33+.01, 0, z0*1.005), c(i*.33+.32, 0, z0*1.005), c(i*.33+.32, 0, z1), c(i*.33+.01, 0, z1)], ((I, VP)[(i+j) % 2] if q < .75 else (V, '#5f8a1c')[(i+j) % 2]) if q < 1 else ('#33200f', '#24150e')[(i+j) % 2])
        z0 = z1; j += 1
    fig = ombre(492, 916, 26, 420, 1360, 88)+ombre(588, 916, 26, 660, 1360, 88)+COU('ludo')+au(492, 918, 2.05, ludo_n(VP, DN))+COU('lila')+au(588, 916, 1.95, lila_r(I, IO, DN, I, 0))
    if TEMPS.get('part') == 'figures': return fig
    if TEMPS.get('part') != 'decor': s += COU('eux')+fig
    return s+COU('air')+rais(540, 430, ((-200, -20, 120), (-60, 380, 80), (60, 700, 80), (200, 1100, 120)), I, .08)+poussiere(90, (260, 420, 820, 1180), I)
# ------------------------------------------------------------ outils souples
def ruban(P, w, c, op=1, n=16, pointe=.0):
    """Une mèche : une courbe qui s'épaissit puis finit en pointe."""
    a, b, d, e = [np.array(q, float) for q in P]; L, R_ = [], []
    for i in range(n+1):
        u = i/n; q = (1-u)**3*a+3*u*(1-u)**2*b+3*u*u*(1-u)*d+u**3*e; t = -3*(1-u)**2*a+3*(1-u)*(1-3*u)*b+3*u*(2-3*u)*d+3*u*u*e; t = t/(math.hypot(*t) or 1); k = w*(.35+.65*math.sin(math.pi*min(1, u*1.15+.12)))*(1-u**5)
        L.append((q[0]-t[1]*k/2, q[1]+t[0]*k/2)); R_.append((q[0]+t[1]*k/2, q[1]-t[0]*k/2))
    return D(L+R_[::-1], c, op)
def smoke(x, y, h, w, c=I, op=.25, g_=1):
    R = random.Random(g_); return ''.join(tr('M'+'L'.join(f'{x+w*u*math.sin(u*7+i*1.3+g_-2.2*tt())*(.4+.25*i)+R.uniform(-1, 1):.1f} {y-h*u:.1f}' for u in [q/24 for q in range(25)]), c, 5-i*.8, op) for i in range(4))

def miroir(dedans, E=1.):
    """L'ovale du salon : le même au 3 et au 29. Rien d'autre n'est éclairé."""
    s = fond(DN)+''.join(bloc(x, 0, 60, 1040, '#130d0a', a=1) for x in range(-20, 1100, 120))
    ov = lambda r: poly(lissage([(540+r*math.sin(a*math.pi/12), 520-r*1.26*math.cos(a*math.pi/12)) for a in range(24)], 5)); s += halo(540, 520, 540, '#5f8a1c', 5, .05, 1.2)+p(ov(396), AF)+p(ov(380), AC)+p(ov(352), '#5a2c14')
    vitre = clip(ov(336*E), dedans)+clip(ov(336*E), D([(250, 60), (360, 60), (250, 1000), (90, 1000)], I, .08)+D([(400, 60), (430, 60), (320, 1000), (280, 1000)], I, .07))
    s += D([(-20, 1040), (1100, 1040), (1100, 1080), (-20, 1080)], A)+bloc(-20, 1080, 1120, 330, '#1d110b')+S([(330, 1040), (750, 1040), (900, 1080), (180, 1080)], VP, .7)
    for x, w, h, cc in ((88, 74, 210, VS), (176, 54, 130, AC), (250, 62, 170, V), (842, 62, 184, VS), (922, 54, 120, BL), (1002, 78, 220, '#5f8a1c')):
        b = 1052; z = -1 if x > 540 else 1; s += S([(x-w/2, b, 1), (x-w*.54, b-h*.6), (x-w*.18, b-h*.74), (x-w*.16, b-h, 1), (x+w*.16, b-h, 1), (x+w*.18, b-h*.74), (x+w*.54, b-h*.6), (x+w/2, b, 1)], teinte(cc, DN, .6))+S([(x+z*w*.40, b-8), (x+z*w*.44, b-h*.52), (x+z*w*.14, b-h*.6), (x+z*w*.02, b-12)], cc)+S([(x+z*w*.34, b-14), (x+z*w*.38, b-h*.5), (x+z*w*.26, b-h*.5), (x+z*w*.24, b-14)], I)+bloc(x-w*.22, b-h-16, w*.44, 20, AF)
        s += D([(x-w/2, 1056), (x+w/2, 1056), (mix(540, x, 1.35)+w*.6, 1240), (mix(540, x, 1.35)-w*.6, 1240)], cc, .26)
    t = S([(-20, -8, 1), (-30, -44, 1), (30, -44, 1), (20, -8, 1)], IO)+D([(-36, -60)]+[(x, -60-(14 if i % 2 else 0)) for i, x in enumerate(range(-36, 37, 6))]+[(36, -44), (-36, -44)], I)+S([(-16, -10), (-28, 40), (-46, 120), (-34, 128), (-12, 60), (-2, 0)], IO)+S([(16, -10), (28, 40), (46, 120), (34, 128), (12, 60), (2, 0)], '#a89a78')+el(0, -18, 8, 8, AF)
    s += el(590, 1066, 130, 12, DN, op=.5)+au(560, 1050, 1.5, t, 84)
    return g(f'translate({540*(1-E):.2f} {520*(1-E):.2f}) scale({E:.4f})', s)+COU('vitre')+vitre
def p03(E=1., k=0.): return miroir(g(f'translate(0 {-110*(1-k):.2f})', place(1)), E)
def place(elle=1, kc=1.25):
    """La place, prise de loin et de haut : un grand vide de pavés, elle seule au milieu, le village tout autour."""
    s = COU('ciel')+fond(VS); cx = 540; c = Cam(cx, 330, 760, 6.4); z0 = 14.2
    s += halo(cx, 230, 640, V, 7, .15)+halo(cx, 230, 320, VP, 5, .2)+COU('soleil')+el(cx, 206, 96, 96, I)+COU('nuages')+''.join(nuage(*q) for q in ((210, 190, 520, VN), (900, 290, 460, VN), (760, 100, 420, '#1c4210')))
    s += COU('maisons')
    for i, (x, w, h) in enumerate(((-40, 170, 300), (110, 130, 215), (225, 120, 160), (335, 110, 120), (640, 110, 125), (738, 120, 165), (846, 130, 220), (962, 170, 310))):
        t = (VX, '#0a1f07', '#0d280a', '#12330b')[min(i, 7-i)]; z = 1 if x < 540 else -1; b = 560; s += S([(x, b, 1), (x-5, b-h*.62, 1), (x+w*.2, b-h*.92), (x+w*.5, b-h), (x+w*.8, b-h*.92), (x+w+5, b-h*.62, 1), (x+w, b, 1)], t)+tr(f'M{x+w/2+z*w*.04:.0f} {b-h:.0f}Q{x+w/2+z*w*.36:.0f} {b-h*.94:.0f} {x+w/2+z*(w/2+5):.0f} {b-h*.62:.0f}V{b-h*.2:.0f}', V, 4)+bloc(x+w*.3, b-h*1.14, w*.1, h*.24, t)
    s += COU('clocher'); s += clocher(cx, 560, 330, '#0e2609', '#0a1606')+tr('M503 362L538 192', V, 4)+COU('sol')+D([(-20, 545), (1100, 545), (1100, 1400), (-20, 1400)], '#0d280a')
    def col(a, z, R):
        e = math.hypot(a/6.6, (z-z0)/6.8)+R.uniform(-.05, .05); w = R.random()
        return (I if w < .6 else VP) if e < .34 else (VP if w < .6 else V) if e < .6 else (V if w < .7 else '#7aa01c') if e < .82 else ('#5f8a1c' if w < .6 else VS) if e < 1 else ('#1c4a0f' if w < .5 else '#143609')
    s += pavage(c, 4.8, 24, col, 1.042, .52, 700)+COU('rais')+D([(cx-30, 230), (cx+30, 230), (cx+330, 1000), (cx-330, 1000)], I, .10)+D([(cx-12, 230), (cx+16, 230), (cx+150, 960), (cx-150, 960)], I, .12)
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
            L.append((Z, au(x+onde(1.3, i*1.7+n, 2.2*k), y-1.55*760/Z, k, g(f'translate({z*2.6*min(1, abs(X)/3):.1f} -3)', co(lu, 96 if Z > z0 else 300)+tete(ty, lu, lu))+co(cc, 520 if Z < z0-5 else 300)+tete(ty, cc, mix_(cc, AF, .5 if Z < z0 else .15)))))
    return s+COU('foule_loin')+''.join(q for z, q in sorted(L, key=lambda e: -e[0]) if z > z0)+COU('elle')+fig+COU('foule_pres')+''.join(q for z, q in sorted(L, key=lambda e: -e[0]) if z < z0)+COU('air')+poussiere(50, (330, 330, 760, 860), I, 7)
def mix_(a, b, u): return teinte(a, b, u)
def p04(): return place()
def trait(P, c, w, n=8): return tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in lissage([(*P[0], 1), *P[1:-1], (*P[-1], 1)], n)[:-n]), c, w)
def lilas(x, y, k, r, g_=1, sombre=0):
    """Une grappe de lilas : un cône de petites fleurs à quatre pétales, claires du côté du soleil."""
    R = random.Random(g_); T = (I, '#e9e0ea', '#cdbdd6', '#a88fba', '#7f6496') if not sombre else ('#5b4870', '#46365a', '#352945', '#281f35', '#1d1728'); s = ''; L = []
    for i in range(78):
        v = R.random()**.8; w = 52*math.sin(math.pi*min(1, .10+v*.86))**.8*(1-.35*v); a = R.uniform(-1, 1); L.append((abs(a)+R.random()*.5, a*w, -v*205, a))
    s += S([(0, -205), (22, -150), (48, -80), (46, -24), (0, 6), (-46, -24), (-48, -80), (-22, -150)], T[4])
    for _, a, b, u in sorted(L, key=lambda e: -e[0]):
        t = T[min(3, max(0, int(1.5+u*1.6+R.uniform(-.8, .8))))]; z = R.uniform(0, 90); q = R.uniform(8, 11); s += g(f'translate({a:.1f} {b:.1f}) rotate({z:.0f})', p(f'M0 0C{q*.9:.1f} {-q*.3:.1f} {q*.8:.1f} {-q*1.2:.1f} 0 {-q:.1f}C{-q*.8:.1f} {-q*1.2:.1f} {-q*.9:.1f} {-q*.3:.1f} 0 0C{q*.3:.1f} {q*.9:.1f} {q*1.2:.1f} {q*.8:.1f} {q:.1f} 0C{q*1.2:.1f} {-q*.8:.1f} {q*.3:.1f} {-q*.9:.1f} 0 0C{q*.9:.1f} {q*.3:.1f} {q*.8:.1f} {q*1.2:.1f} 0 {q:.1f}C{-q*.8:.1f} {q*1.2:.1f} {-q*.9:.1f} {q*.3:.1f} 0 0C{-q*.3:.1f} {-q*.9:.1f} {-q*1.2:.1f} {-q*.8:.1f} {-q:.1f} 0C{-q*1.2:.1f} {q*.8:.1f} {-q*.3:.1f} {q*.9:.1f} 0 0Z', t)+el(0, 0, 1.8, 1.8, T[4]))
    return au(x, y, k, s, r)
def coeur(x, y, k, r, c, n=VN): return au(x, y, k, S([(0, 0, 1), (20, -14), (38, 2), (34, 32), (0, 78, 1), (-34, 32), (-38, 2), (-20, -14)], c)+tr('M0 4V66M0 24L20 14M0 24L-20 14M0 42L18 34M0 42L-18 34', n, 2.4), r)
def p05_grappes(ferme=0., ec=1.):
    """Les buissons de lilas, en voûte. ferme : ils se referment ; ec : ils s'écartent."""
    s = ''; R = random.Random(13)
    # les buissons, du plus loin au plus près : ils se referment en voûte autour d'elle
    for n, (rx, ry, nb, k, fe, so) in enumerate(((330, 350, 17, .78, ('#4d7a18', '#5f8a1c', V), 0), (470, 500, 19, 1.12, (VS, '#2f6414', '#4d7a18'), 0), (640, 690, 17, 1.65, (VN, '#1c4a0f', VX), 0), (760, 830, 13, 2.2, (DN, VX, DN), 1))):
        s += COU(f'l{n}')
        for i in range(nb):
            a = math.pi*(.90+1.20*(i+.5)/nb)+R.uniform(-.05, .05); f_ = ec*(1-ferme*(.94, .62, .30, .05)[n]); X, Y = 540+rx*f_*math.cos(a), 640+ry*f_*math.sin(a)
            s += ''.join(coeur(X+R.gauss(0, 52*k), Y+R.gauss(0, 52*k), k*R.uniform(.7, 1.15), R.uniform(0, 360), fe[R.randrange(3)], VX if n < 3 else '#0a1606') for _ in range(7))
            if not so or i % 2: s += lilas(X-math.cos(a)*30*k, Y-math.sin(a)*30*k, k*R.uniform(.72, .95), math.degrees(a)-90+R.uniform(-26, 26)+onde(1.2, i*1.1+n, 4), n*40+i, so)
    if ferme > 0:                                                            # les dernières grappes montent du bas et couvrent le chemin
        R = random.Random(77)
        for i in range(44):
            X = -40+1160*((i % 9)+.5)/9+R.uniform(-50, 50); Y = 700+165*(i//9)+R.uniform(-40, 40); q = 1-ferme; X += (X-540)*1.6*q; Y += 1050*q*(1+.4*(i % 3)); k = R.uniform(1.25, 1.7)
            s += ''.join(coeur(X+R.gauss(0, 70), Y+R.gauss(0, 70), k*R.uniform(.8, 1.2), R.uniform(0, 360), (VS, '#2f6414', '#4d7a18')[R.randrange(3)], VX) for _ in range(5))+lilas(X, Y+90, k, R.uniform(-40, 40), 300+i)
    return s
def p05(ferme=0.):
    """Son prénom : des lilas en fleurs, partout, et le soleil au travers. Au bout du jardin, elle, toute petite."""
    s = COU('ciel')+fond('#7aa01c')+halo(540, 640, 760, VP, 7, .16)+halo(540, 640, 440, I, 6, .16)+COU('soleil')+el(540, 640, 196, 196, I); R = random.Random(12)
    s += COU('sol'); s += S([(-20, 860), (260, 820), (540, 806), (820, 820), (1100, 860, 1), (1100, 1400, 1), (-20, 1400, 1)], VS)+S([(486, 812, 1), (594, 812, 1), (660, 960), (820, 1400, 1), (260, 1400, 1), (420, 960)], '#7aa01c')
    for i in range(110): v = R.random()**.7; y = 822+570*v; w = 46+250*v; x = 540+R.gauss(0, .42)*w; k = 6+36*v; s += el(x, y, k*R.uniform(.6, 1.5), k*.30, (I, VP, '#e9e0ea')[i % 3], op=R.uniform(.5, .95))
    x, y = 540, 900; s += COU('elle')+ombre(x, y, 17, x, 1330, 74, VN, .8)+COU('fille')+au(x, y, 2.45, fillette_n(I, VX, vent=6))
    s += p05_grappes(ferme)
    s += COU('air'); s += rais(540, 640, ((-90, -80, 120), (0, 540, 90), (90, 1160, 120)), I, .08, 30)
    for i in range(26): s += el(R.uniform(200, 900), R.uniform(700, 1380), 5, 3.4, ('#e9e0ea', '#cdbdd6', I)[i % 3])
    s += COU('envol')+envol(26, 5, ('#e9e0ea', '#cdbdd6', I), 210, k=(10, 20)); s += COU('bas'); s += ''.join(coeur(R.choice((R.uniform(-20, 240), R.uniform(840, 1100))), R.uniform(1240, 1400), R.uniform(1.4, 2.2), R.uniform(120, 240), (DN, VX, DN)[R.randrange(3)], '#0a1606') for _ in range(24))
    return s+poussiere(70, (250, 300, 830, 1200), I, 8)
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
        if fille: return s+S([(17, -10), (27, 0, 1), (-27, 0, 1), (-17, -10)], c)+S([(0, -90), (7, -84), (6, -72), (-6, -72), (-7, -84)], c)
        return s+S([(0, -93), (7.6, -90), (9.4, -81), (6.8, -73), (0, -70), (-6.8, -73), (-9.4, -81), (-7.6, -90)], c)+S([(-10.6, -83.6), (-12, -91), (-4, -97), (5, -97), (12.6, -91), (11, -83.6), (0, -82)], c)
    return filet(f, lum, 1.5)+(g('translate(0 3.4) scale(.82 .70)', cheveux()) if fille else '')
def p07(cy=560, r=170):
    """Le même sous-bois. Assis sur un tronc, de dos, le panier entre eux : le soleil est au milieu."""
    s = bois(cy, '', g_=3, near=0, r=r); y = 960
    s += COU('banc'); s += D([(250, y+30), (830, y+30), (1010, 1400), (70, 1400)], VN, .55)
    s += COU('fille')+au(706, 1066, 4.3, fillette_n(I, VX, vent=5))+COU('garcon')+au(380, 1072, 4.5, enfant_n(VP, DN))+COU('tronc')+tronc7(y)
    s += COU('herbes'); R = random.Random(9)
    for i in range(130): x = R.uniform(0, 1080); q = R.uniform(1050, 1400); h = 22+(q-1020)*.16; s += tr(f'M{x:.0f} {q:.0f}q{R.uniform(-4, 4):.0f} -{h*.6:.0f} {R.uniform(-12, 12)+onde(1.6, x*.012, 6):.1f} -{h:.0f}', DN if q > 1200 and R.random() < .75 else VS if R.random() < .5 else VN, 6)
    return s+COU('bas')+''.join(feuille(R.choice((R.uniform(-20, 200), R.uniform(880, 1100))), R.uniform(1280, 1400), R.uniform(40, 80), R.uniform(-50, 50), DN) for _ in range(34))+COU('pres')+''.join(feuille(540+z*R.uniform(350, 580), R.uniform(-20, 240), R.uniform(40, 80), R.uniform(0, 360), DN) for z in (-1, 1) for _ in range(20))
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
def p08(k8=4.3, dx8=0., dy8=0.):
    """On vole avec le cerf-volant ; tout en bas, un petit garçon tient le fil."""
    s, c = champs(); s = COU('ciel')+fond(VP)+halo(790, 90, 520, I, 6, .25)+COU('soleil')+el(790, 100, 84, 84, I)+COU('nuages')+nuage(300, 110, 460, I)+nuage(620, 200, 380, '#e3e9b4')+COU('champs')+s; R = random.Random(3)
    s += COU('maisons')
    for q, w, h in ((150, 40, 0), (196, 30, 12), (232, 44, 4), (320, 38, 8)): s += D([(q, 470), (q, 446-h), (q+w*.5, 430-h), (q+w, 446-h), (q+w, 470)], VX)
    s += D([(286, 470), (286, 420), (297, 372), (308, 420), (308, 470)], VX)
    x, y = 800, 1010; s += COU('garcon')+ D([(x-10, y), (x+10, y), (x-150, y+150), (x-196, y+140)], VX, .75)+au(x, y, .95, enfant_n(I, DN))
    s += COU('fil'); s += tr(f'M{x+3} {y-62}Q720 820 470 640', I, 4)
    P = [(a+onde(1.5, i*.9, 9+5*i), b+onde(1.2, i*1.1, 6)) for i, (a, b) in enumerate(((470, 790), (560, 870), (500, 960), (590, 1040), (548, 1130)))]; s += COU('queue')+tr('M450 700'+''.join(f'Q{(a[0]+b[0])/2+30} {(a[1]+b[1])/2-20} {b[0]} {b[1]}' for a, b in zip([(450, 700)]+P, P)), DN, 6)
    s += au(*P[0], 1.6, D([(0, 0), (-46, -26), (-42, 26)], V)+D([(0, 0), (46, -26), (42, 26)], VP)+el(0, 0, 9, 9, VS), -14)+au(*P[1], 1.5, D([(0, 0), (-46, -26), (-42, 26)], BL)+D([(0, 0), (46, -26), (42, 26)], I)+el(0, 0, 9, 9, A), 16)+feuille(*P[2], 48, 24, VP)+tr(M((P[2][0]-16, P[2][1]-46), (P[2][0]+16, P[2][1]+46)), VS, 4)+au(*P[3], 1.4, D([(0, 0), (-46, -26), (-42, 26)], AC)+D([(0, 0), (46, -26), (42, 26)], A), -12)+au(*P[4], 1.1, D([(0, 0), (-46, -26), (-42, 26)], V)+D([(0, 0), (46, -26), (42, 26)], VP), 20)
    return s+COU('oiseau')+au(450+dx8+onde(1.3, .5, 16), 470+dy8+onde(1.7, 1.1, 13), k8, re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{float(m[1])*.5:.2f}"', oiseau_v(tt(), (I, VP, V, BL, AC, V))), -16+onde(1.1, 0, 4))
def p11():
    """Une chaumière sous un grand arbre ; deux petites fenêtres veillent, et leur lumière descend dans l'herbe."""
    s = COU('ciel')+fond(DN)+halo(760, 300, 640, VS, 8, .13)+halo(760, 300, 300, '#5f8a1c', 5, .12)+COU('soleil')+el(760, 300, 104, 104, I)+COU('nuages')+poussiere(90, (0, 0, 1080, 620), VP, 3)+nuage(250, 250, 520, '#0d280a')+nuage(900, 470, 520, '#0d280a')
    s += COU('collines'); s += S([(-20, 700), (200, 640), (520, 690), (820, 650), (1100, 700, 1), (1100, 1400, 1), (-20, 1400, 1)], '#0d280a')+S([(-20, 900), (220, 800), (560, 770), (860, 830), (1100, 900, 1), (1100, 1400, 1), (-20, 1400, 1)], VN)
    # le toit de chaume, souple, de guingois
    s += COU('maison'); s += S([(300, 830, 1), (306, 720), (330, 690), (700, 684), (744, 716), (748, 834, 1)], '#1d140e')+''.join(tr(f'M{x} {700+(i % 2)*6}L{x+dx} 830', '#33200f', 11) for i, (x, dx) in enumerate(((372, -6), (420, 26), (500, 2), (560, -22), (628, 4), (690, 12))))
    s += S([(246, 742), (300, 620), (372, 540), (520, 520), (668, 536), (744, 612), (806, 736), (770, 748), (640, 716), (520, 722), (400, 716), (284, 756)], '#0b0705')+tr('M250 738Q304 618 374 540Q520 516 668 536Q746 612 802 732', V, 7)
    R = random.Random(5); s += ''.join(tr(f'M{x:.0f} {y:.0f}q{(x-525)*.05:.0f} 20 {(x-525)*.14:.0f} {R.uniform(34, 60):.0f}', '#2a1a10', 5) for x, y in ((R.uniform(330, 720), R.uniform(560, 680)) for _ in range(70)))+S([(620, 560, 1), (624, 480), (668, 478), (674, 562, 1)], '#0b0705')+smoke(648, 470, 250, 60, VP, .3, 2)
    for x, w, f in ((390, 84, au(420, 830, .62, facteur_n(I, DN))), (590, 80, au(630, 832, .66, ludo_n(I, DN)))):
        d = f'M{x} 812V768Q{x+4} 742 {x+w/2} 738Q{x+w-4} 742 {x+w} 768V812Z'; s += halo(x+w/2, 780, 150, AC, 5, .09)+p(d, BL, '#33200f', 9)+clip(d, f)+tr(f'M{x+w/2} 740V812M{x} 776H{x+w}', '#33200f', 5)
        xb = x+w/2+(x+w/2-540)*1.5; s += S([(x+6, 836, 1), (x+w-6, 836, 1), (xb+130, 1130), (xb+30, 1210), (xb-110, 1170)], BL, .16)+S([(x+14, 836, 1), (x+w-14, 836, 1), (xb+80, 1070), (xb, 1120), (xb-70, 1090)], BL, .22)
    # le grand arbre penché
    s += COU('arbre'); s += S([(110, 1010, 1), (150, 900), (160, 740), (120, 560), (60, 440), (100, 430), (166, 540), (190, 420), (214, 420), (210, 580), (300, 470), (320, 484), (232, 650), (226, 780), (236, 910), (290, 1010, 1)], DN)
    for i in range(130): a, q = R.uniform(0, 2*math.pi), math.sqrt(R.random()); x, y = 170+280*q*math.cos(a), 330+190*q*math.sin(a); s += feuille(x, y, R.uniform(22, 44), R.uniform(0, 360), DN if R.random() < .8 else VN if x < 300 else V)
    s += COU('herbes')
    for i in range(170): x, y = R.uniform(0, 1080), R.uniform(850, 1390); h = 14+(y-840)*.13; lit = abs(x-430+(y-840)*.25) < 80 or abs(x-630-(y-840)*.3) < 80; s += tr(f'M{x:.0f} {y:.0f}q{R.uniform(-4, 4):.0f} -{h*.6:.0f} {R.uniform(-12, 12)+onde(1.6, x*.012, 6):.1f} -{h:.0f}', BL if lit and y < 1130 and R.random() < .6 else (DN if y > 1150 else '#0d280a') if R.random() < .7 else VS, 5)
    return s
def flamme(x, y, w, h, c, g_=1):
    """Une flamme en papier découpé : ventre large, pointe qui se courbe."""
    R = random.Random(g_); z = R.choice((-1, 1)); h *= 1+onde(6.1, g_*1.3, .07)+onde(9.7, g_*2.1, .035); z += onde(4.7, g_*1.7, .30); return S([(x-w*.50, y), (x-w*.60, y-h*.22), (x-w*.34, y-h*.46), (x-w*.20+z*w*.06, y-h*.70), (x+z*w*.34, y-h, 1), (x+w*.16+z*w*.10, y-h*.72), (x+w*.36, y-h*.48), (x+w*.60, y-h*.22), (x+w*.50, y)], c)
def feuillet(x, y, k, r, g_=0, u=0.):
    """Un papier plié, en facettes, comme un morceau de cerf-volant. u : le feu le gagne."""
    F = (([(-40, -30), (6, -46), (0, 30), (-34, 44)], [(6, -46), (44, -26), (36, 40), (0, 30)], ((-30, -14, 0, -24), (-28, 2, 0, -8), (-28, 18, -1, 8))),
         ([(-46, -8), (0, -34), (10, 12), (-30, 34)], [(0, -34), (46, -22), (40, 22), (10, 12)], ((-34, 0, 0, -18), (-30, 14, 4, -4))),
         ([(-30, -44), (30, -36), (12, 4), (-38, 2)], [(-38, 2), (12, 4), (34, 44), (-24, 40)], ((-24, -30, 18, -24), (-28, -14, 12, -10))))[g_ % 3]
    a, b, L = F; c1, c2 = (teinte(I, '#e08a4a', u), teinte('#c9bb90', '#8a3d16', u)) if g_ % 2 else (teinte('#e4d9b4', '#d0692c', u), teinte(I, '#e9a55c', u))
    return au(x, y, k, g('translate(2 4)', D(a, DN, .45)+D(b, DN, .45))+D(a, c1)+D(b, c2)+''.join(tr(f'M{q[0]} {q[1]}L{q[2]} {q[3]}', teinte('#8a5a2a', '#5a2c14', u), 2.6) for q in L)+tr(M(*b, b[0]), teinte('#a08a5a', '#5a2c14', u), 1.4), r)
def geste(t):
    """Il prend, il lance : la main descend, puis part vers le feu."""
    p = (t*1.25) % 1; a = rampe(0, .45, p)-rampe(.45, 1, p); return mix(36, 26, a), mix(-119, -78, a)
def ludo_jette(x, y, k, main, papier=1): return au(x, y, k, filet(lambda q: ludo(*[q or DN]*6, bras=(-1,)).replace(AF, q or DN)+bras_plie((13.5, -106.5), main, 21, 19, 1, q or DN), BL, -1.5)+(feuillet(main[0]+7, main[1]-5, .20, 24, 1) if papier else ''))
def feu18(yb, q=1.):
    """Le feu dans l'âtre. q : 0, des braises ; 1, il ronfle."""
    s = fond('#3a160a')+halo(540, 820, 520, A, 6, .3*q)+halo(540, 860, 360, AC, 5, .3*q); f = ''
    for x, w, h, cc, gr in ((330, 200, 420, '#8a3d16', 3), (470, 230, 560, '#8a3d16', 5), (640, 230, 500, '#8a3d16', 8), (760, 190, 400, '#8a3d16', 9), (390, 190, 360, '#c9622a', 11), (560, 230, 460, '#c9622a', 2), (710, 190, 370, '#c9622a', 14), (450, 160, 290, AC, 15), (640, 170, 310, AC, 6), (540, 170, 330, BL, 12), (420, 100, 170, BL, 17), (670, 110, 190, BL, 18), (550, 100, 190, I, 21)): f += flamme(x, yb+4, w, h, cc, gr)
    return s+(g(f'translate(0 {yb+4:.1f}) scale(1 {q:.4f}) translate(0 {-yb-4:.1f})', f) if q > .01 else '')
def papiers18(x=540):
    """Peu de papiers, mais lancés : ils tournent une fois autour de lui, puis le feu les avale."""
    R = random.Random(21); dev, der = '', ''
    for i in range(58):
        u = ((i+R.random())/58+.44*tt()) % 1; ne = min(1, u/.10); u = u**1.12; th = 2.2+u*3.3*math.pi; q = (1-u)**1.15; X = 540+(560*q+18)*math.cos(th)+R.gauss(0, 34*q+8); Y = mix(1330, 660, u**.72)+(150*q)*math.sin(th)+R.gauss(0, 30*q+10); k = mix(1.7, .36, u**.75)*R.uniform(.8, 1.2)*ne; k *= 1-(1-rampe(80, 210, abs(X-x)))*rampe(660, 780, Y)*(1-rampe(1100, 1200, Y))*rampe(.4, .7, k); l = feuillet(X, Y, k, R.uniform(0, 360)+230*tt()*(-1)**i, R.randrange(6), max(0, min(1, (u-.62)/.38)))
        if math.sin(th) < 0: der += l
        else: dev += l
    for i in range(12):                                                      # ceux du sol, happés l'un après l'autre
        X, Y, k0, r0, g0 = R.choice((R.uniform(-10, 260), R.uniform(800, 1090))), R.uniform(1130, 1390), R.uniform(1.1, 1.8), R.uniform(0, 360), R.randrange(6); v = K(.25+.19*i, .95+.19*i) if TEMPS['u'] is not None else 0; v = v**1.6
        if v < 1: der += feuillet(mix(X, 540, v)+120*math.sin(3*v)*(1 if X > 540 else -1), mix(Y, 720, v)-150*math.sin(math.pi*v), mix(k0, .3, v), r0+500*v, g0, max(0, v*3-2))
    return der, dev
def p18():
    """Une cheminée immense. Il y jette ses papiers, un à un : tout ce qu'il devait savoir, il l'a déjà dans la tête."""
    c = Cam(540, 640, 780, 1.5); Zf = 4.6; fz = lambda x, z: abs(x) < .95+.40*(Zf-z)
    s = boite(c, 2.2, 4.4, Zf, mur='#150d09', mur2='#110a07', plaf='#0c0806', fnd='#24130c', poutre='#1d120c', l=.36, sol=lambda x, z, k: ((BL if k % 2 else AC) if abs(x) < .55+.30*(Zf-z) else (AC if k % 2 else A) if abs(x) < .8+.36*(Zf-z) else (A if k % 2 else '#5a2c14')) if fz(x, z) else ('#24130c' if k % 2 else '#1a0f0a'))
    yb = c(0, 0, Zf)[1]; R = random.Random(5)
    s += COU('mur')
    for j in range(15):                                                      # la hotte en pierre, qui monte
        for i in range(12): x = 40+i*92-(j % 2)*44; y = yb-58*(j+1); e = math.hypot((x-500)/440, (y-560)/560); s += bloc(x, y, 86, 52, teinte('#5a2c14', '#1a0f0a', min(1, max(0, e*1.25-.25))+R.uniform(-.08, .08) if e < 1 else 1), a=3)
    s += COU('lueur'); s += halo(540, 640, 560, AC, 7, .07); a = f'M262 {yb:.0f}V470Q270 250 540 226Q810 250 818 470V{yb:.0f}Z'
    f = feu18(yb)
    s += COU('feu'); s += clip(a, f)+tr(a, '#120a07', 44)+tr(a, '#6b3813', 26)+tr(a, AC, 6)
    s += COU('atre'); s += D([(150, yb-6), (930, yb-6), (960, yb+20), (120, yb+20)], '#3a1d10')+tr(f'M150 {yb-6:.0f}H930', BL, 4)+COU('manteau')+S([(130, 196), (950, 196), (976, 160), (940, 132), (140, 132), (104, 160)], '#1d110b')+tr('M106 160Q120 194 140 196H940Q962 192 974 160', AC, 5)
    s += COU('etincelles')
    for i in range(46): u = (R.random()+.22*tt()) % 1; x = 540+R.gauss(0, 130)*(.6+u); y = 880-820*u; q = R.uniform(3, 8)*min(1, u/.08, (1-u)/.15); s += D([(x-q, y), (x, y-q*1.5), (x+q, y), (x, y+q)], (BL, AC, I)[i % 3], .9)
    der, dev = papiers18()
    s += COU('derriere')+der+COU('lui')+D([(510, 1110), (570, 1110), (630, 1400), (450, 1400)], DN, .82)+au(540, 1110, 2.5, ludo_n(BL, DN))
    return s+COU('devant')+dev+COU('air')+rais(540, 700, ((-150, -60, 130), (150, 1140, 130)), BL, .06, 50)
def ludo_plein(c): return ludo(*[c]*6).replace(AF, c)
def lila_plein(c): return lila(0, 1, c, c, c, jambe=c).replace('#cf9f63', c).replace(A, c)+cheveux(0, c=c)
def p20():
    """Le soir couche la fenêtre sur le mur. Deux ombres ; un seul homme."""
    s = fond('#160d09')+halo(560, 500, 640, A, 7, .12); R = random.Random(6)
    q = lambda u, v: (mix(230, 930, u)+90*(v-.5)+8*math.sin(v*5), mix(120, 850, v)-90*(u-.5)-40*math.sin(math.pi*u)*(1-v))
    s += COU('vitres')
    for i in range(3):
        for j in range(4):
            e = .022; P = [q(u, v) for u, v in [((i+t)/3+(e if t == 0 else 0), j/4+e) for t in (0, .5)]+[((i+1)/3-e, j/4+e), ((i+1)/3-e, (j+1)/4-e), ((i+.5)/3, (j+1)/4-e), (i/3+e, (j+1)/4-e)]]; s += D(P, teinte(BL, AC, min(1, .16*abs(i-1)+.17*abs(j-1.2)+R.uniform(0, .22))))
    s += COU('ombres'); m = poly([q(u, 0) for u in (0, .33, .66, 1)]+[q(1, 1), q(.5, 1), q(0, 1)]); o = '#33170c'
    f = au(438, 1046, 4.6, vivre(ludo_plein(o), .2), 5*K(0, 1.6))+au(728, 1046, 4.4, vivre(lila_plein(o), 1.1), -6*K(0, 1.6)); f_ = au(730, 1016, 4.9, S([(0, -112), (12, -109), (14, -101), (10.6, -88), (15, -40), (-15, -40), (-10.6, -88), (-14, -101), (-12, -109)], o)+S([(0, -137), (7, -134.5), (9, -127), (7, -118), (0, -113), (-7, -118), (-9, -127), (-7, -134.5)], o)+cheveux(0, c=o), -8*K(0, 1.6))
    for i in range(46): x, y = 860+R.gauss(0, 90), 210+R.gauss(0, 90); f += feuille(x, y, R.uniform(20, 38), R.uniform(0, 360), o, .85)      # l'ombre d'une branche
    s += clip(m, f+tr('M960 60Q880 200 760 300M900 160L820 170', o, 9))
    s += COU('air'); s += rais(1160, -60, ((0, 160, 190), (0, 560, 150)), BL, .07)+COU('noir')+bloc(-20, 1010, 1120, 400, DN)
    # tout le premier plan en contre-jour : une table ronde, deux bols qui fument, une chaise vide, lui
    s += COU('table'); s += S([(190, 1016), (330, 984), (560, 974), (800, 984), (930, 1016), (800, 1046), (560, 1056), (320, 1046)], '#24130c')+tr('M192 1014Q300 980 560 974Q820 980 928 1014', AC, 6)+S([(520, 1050, 1), (600, 1050, 1), (584, 1200), (660, 1400, 1), (460, 1400, 1), (536, 1200)], '#170d08')
    for x in (440, 742): s += S([(x-46, 962, 1), (x+46, 962, 1), (x+34, 1000), (x+14, 1008), (x-14, 1008), (x-34, 1000)], DN)+tr(f'M{x-46} 962H{x+46}', BL, 5)+smoke(x, 952, 150, 40, BL, .35, x)
    s += COU('chaise'); s += S([(700, 1400, 1), (704, 1130), (716, 1096), (828, 1096), (840, 1130), (846, 1400, 1), (818, 1400, 1), (812, 1210), (732, 1210), (728, 1400, 1)], DN)+S([(700, 1110), (724, 1092), (820, 1092), (846, 1110), (852, 1230, 1), (870, 1262), (858, 1290, 1), (846, 1420, 1), (822, 1420, 1), (816, 1296, 1), (728, 1296, 1), (722, 1420, 1), (698, 1420, 1), (686, 1290, 1), (674, 1262), (692, 1230, 1)], '#4a2716')+S([(728, 1130, 1), (816, 1130, 1), (820, 1220, 1), (724, 1220, 1)], DN)+tr('M702 1112Q712 1092 728 1090H818Q836 1092 844 1112M676 1262Q772 1240 868 1262', AC, 6)
    return s+COU('lui')+dos19(330, 1500, 4.3, BL, .8)+COU('dossier')+S([(230, 1400, 1), (238, 1262), (330, 1240), (424, 1262), (432, 1400, 1)], '#120a07')+tr('M238 1262Q330 1236 424 1262', AC, 6)
def dy21(x): return 640-168*math.cos((x-540)/600*math.pi/2) if abs(x-540) < 600 else 640
LU21 = 404
def x21(u): return mix(880, 596, 1-(1-max(0, min(1, (u+.1)/2.3)))**1.6)
def m21(u): return rampe(-.6, 0, u)*(1-rampe(1.5, 2.2, u))
def p21():
    """Un petit pont en arc sur une rivière. Elle revient ; il l'attend. Le soleil est au ras de l'eau, et l'eau le brise."""
    yw = 800; R = random.Random(15); s = COU('ciel')+fond('#7aa01c')+halo(540, 640, 760, VP, 7, .15)+halo(540, 640, 420, I, 5, .16)
    s += COU('feuillage')
    for i in range(170):                                                     # la voûte de feuillage
        a = R.uniform(math.pi*.96, math.pi*2.04); q = R.uniform(470, 860); s += feuille(540+q*math.cos(a)*.86, 700+q*math.sin(a), R.uniform(16, 36), R.uniform(0, 360), VTV[R.randrange(9 if q > 580 else 3)], .95)
    s += COU('soleil'); s += el(540, 690, 150, 150, I)
    # l'autre rive, sombre, avec ses arbres : l'horizon
    s += COU('rive'); s += ''.join(arbre(x, yw-8, h, c_, i+3) for i, (x, h, c_) in enumerate(((40, 330, '#2f6414'), (150, 260, '#4d7a18'), (250, 190, '#4d7a18'), (330, 120, '#5f8a1c'), (760, 130, '#5f8a1c'), (840, 200, '#4d7a18'), (940, 280, '#4d7a18'), (1050, 340, '#2f6414'))))+S([(-20, yw-26), (200, yw-20), (420, yw-8), (660, yw-8), (880, yw-20), (1100, yw-28, 1), (1100, yw+6, 1), (-20, yw+6, 1)], VS)
    # l'eau : une nappe sombre et froide, le reflet du soleil en lames
    s += COU('eau'); s += D([(-20, yw), (1100, yw), (1100, 1400), (-20, 1400)], '#12382a')
    s += COU('lames')
    for i in range(30):
        u = i/29; y = yw+6+590*u**1.25; h = 5+15*u; w = (150-30*u)*(1+.35*math.sin(i*2.3+1.6*tt()))+R.uniform(-16, 16); x = 540+26*math.sin(i*1.7+1.1*tt())*(.3+u); s += S([(x-w, y+h*.4), (x-w*.4, y), (x+w*.5, y+h*.1), (x+w, y+h*.5), (x+w*.4, y+h), (x-w*.5, y+h*.9)], I if i % 3 else VP)
    s += COU('rides')
    for i in range(110):
        u = R.random()**.7; y = yw+10+580*u; x = R.uniform(-40, 1120)+onde(.7, i, 26); w = 30+120*u*R.random(); h = 2+6*u; s += S([(x-w, y+h*.5), (x, y), (x+w, y+h*.4), (x+w*.2, y+h)], ('#1f5a42', '#0c2a1f', '#2f7a58', '#0c2a1f', '#1f5a42')[i % 5], .9)
    # le pont : un arc de bois, sa rambarde
    dy = lambda x: 640-168*math.cos((x-540)/600*math.pi/2)**1.0 if abs(x-540) < 600 else 640
    X = list(range(-30, 1111, 18)); arc = lambda o_, i_: 'M'+'L'.join(f'{x} {dy(x)+o_:.1f}' for x in X)+'L'+'L'.join(f'{x} {dy(x)+i_(x):.1f}' for x in X[::-1])+'Z'
    ep = lambda x: 40+150*(abs(x-540)/560)**3.2
    q = p(arc(0, ep), DN)+tr('M'+'L'.join(f'{x} {dy(x)+ep(x):.1f}' for x in X), VP, 5)+''.join(tr(f'M{x} {dy(x)+6:.1f}V{dy(x)+ep(x)-6:.1f}', '#2a1a10', 5) for x in X[1::2])
    ramb = lambda c_, w_, o_: tr('M'+'L'.join(f'{x} {dy(x)-74+o_:.1f}' for x in X), c_, w_)
    xl = x21(tt()) if TEMPS['u'] is not None else 742; fig = COU('ludo')+au(LU21, dy(LU21)+3, 2.3, ludo_n(I, DN))+COU('lila')+au(xl, dy(xl)+3, 2.2, marche(lila_n(I, .1, corps=DN), m21(tt())))
    bar = ''.join(tr(f'M{x} {dy(x)+4:.1f}V{dy(x)-74:.1f}', DN, 13 if i % 3 == 0 else 5) for i, x in enumerate(range(-20, 1111, 47)))+ramb(DN, 15, 0)+tr('M'+'L'.join(f'{x} {dy(x)-38:.1f}' for x in X), DN, 6)+ramb(I, 4, -8)
    # son reflet : une masse coupée par les rides
    refl = ''.join(S([(x-90, y), (x, y-6), (x+90, y+1), (x+10, y+9)], '#071a12', .9) for x in range(-20, 1111, 70) for y in [2*yw-dy(x)-40+R.uniform(-22, 26)]+[2*yw-dy(x)-ep(x)*.8+R.uniform(-12, 20)])
    s += COU('pont'); s += refl+COU('tablier')+q+COU('figs')+fig+COU('rambarde')+bar
    # les berges, devant, où le pont s'appuie ; roseaux, nénuphars
    for z in (-1, 1):
        s += COU(f'berge{"gd"[z > 0]}')+S([(540+z*600, 690, 1), (540+z*470, 730), (540+z*400, 810), (540+z*440, 900), (540+z*600, 960, 1)], VX)+tr(f'M{540+z*560} 700Q{540+z*450} 740 {540+z*402} 812', V, 5)
        for i in range(17): x = 540+z*R.uniform(330, 560); y = R.uniform(1240, 1410); h = R.uniform(190, 420); b_ = -z*R.uniform(0, 50)+onde(1.1, i*.6, 9); s += tr(f'M{x:.0f} {y:.0f}Q{x:.0f} {y-h*.6:.0f} {x+b_:.0f} {y-h:.0f}', DN, 7)+(S([(x+b_-9, y-h+4), (x+b_, y-h-46), (x+b_+9, y-h+4), (x+b_, y-h+22)], AF) if i % 3 == 0 else '')
    s += COU('nenuphars')
    for x, y, k in ((330, 1060, 1.), (420, 1190, 1.5), (720, 1120, 1.2), (640, 1270, 1.8), (270, 960, .7), (800, 980, .75)): s += S([(x+62*k*math.cos(a*math.pi/8), y+17*k*math.sin(a*math.pi/8)) for a in range(1, 16)]+[(x, y, 1)], '#0a2418')+S([(x+58*k*math.cos(a*math.pi/8), y-4*k+15*k*math.sin(a*math.pi/8)) for a in range(1, 16)]+[(x, y-4*k, 1)], V if k > 1 else '#5f8a1c')
    s += COU('pres'); s += ''.join(feuille(540+z*(560-300*a*a), -10+a*240*R.random(), R.uniform(38, 74), R.uniform(0, 360), DN if R.random() < .8 else VX) for z, a in ((R.choice((-1, 1)), R.random()) for _ in range(26)))
    return s+COU('envol')+envol(8, 9, v=230, y1=900)+COU('air')+poussiere(60, (200, 260, 880, 760), I, 5)
def p22():
    """Une chambre dans le noir. Elle, toute petite, au bord du lit. L'ombre d'un officier entre avec la lumière et monte sur le mur, au-dessus d'elle."""
    c = Cam(540, 560, 860, 1.75); Zf = 4.5; lw = 1.22; R = random.Random(4)
    s = boite(c, 2.5, 4.6, Zf, mur='#0f0a07', mur2='#0b0705', plaf='#0a0705', fnd='#24130c', poutre='#120b08', l=.33, sol=lambda x, z, k: (BL if k % 2 else '#dcc48a') if abs(x) < lw-.12 else '#b98a52' if abs(x) < lw else ('#1f120b' if k % 2 else '#180e09'))
    W2 = lambda x, y: c(x, y, Zf); (x0, y1), (x1, y0) = W2(-lw, 0), W2(lw, 4.3)
    # le papier peint : à peine visible dans l'ombre, net dans la lumière
    for i in range(26): xa = -2.5+i*.2; s += D([W2(xa, 0), W2(xa+.1, 0), W2(xa+.1, 4.6), W2(xa, 4.6)], '#2c180f')
    lum = D([(x0, y1), (x1, y1), (x1, y0), (x0, y0)], BL)+''.join(D([W2(-1.1+i*.2, 0), W2(-1.0+i*.2, 0), W2(-1.0+i*.2, 4.3), W2(-1.1+i*.2, 4.3)], '#dcc48a') for i in range(12))+''.join(au(*W2(-1.05+i*.2+(j % 2)*.1, .2+j*.3), .32, S([(0, -26), (9, -8), (0, 8), (-9, -8)], '#b98a52')) for i in range(12) for j in range(15))
    # l'ombre de l'officier, immense : la tête et la casquette sur le mur
    o = '#4a2413'; X, Y = W2(0, 0); k = 3.0
    off = S([(-16, 34), (16, 34), (34, 44), (56, 56), (66, 84), (72, 300, 1), (-72, 300, 1), (-66, 84), (-56, 56), (-34, 44)], o)+S([(-10, 40, 1), (-9, 18, 1), (9, 18, 1), (10, 40, 1)], o)+S([(0, -18), (12, -14), (16, -2), (13, 14), (6, 25), (0, 27), (-6, 25), (-13, 14), (-16, -2), (-12, -14)], o)+S([(-13, -1), (-11, 11), (-18, 10), (-19, -2)], o)+S([(13, -1), (11, 11), (18, 10), (19, -2)], o)+S([(-18, 0, 1), (-17, -13, 1), (-31, -24), (-28, -34), (-10, -39), (0, -42), (10, -39), (28, -34), (31, -24), (17, -13, 1), (18, 0, 1), (0, 5)], o)
    s += COU('lumiere'); s += clip(f'M{x0:.0f} {y1:.0f}V{y0:.0f}H{x1:.0f}V{y1:.0f}Z', lum)+COU('ombre')+clip(f'M{x0:.0f} {y1:.0f}V{y0:.0f}H{x1:.0f}V{y1:.0f}Z', au(X, mix(1010, 408, K(.55, 1.75)), 3.3, off))
    s += COU('ombre_sol'); s += clip(poly([c(-2.5, 0, Zf), c(2.5, 0, Zf), c(2.5, 0, .9), c(-2.5, 0, .9)]), (lambda zf: D([c(-mix(.40, .62, (zf-.9)/(Zf-.9)), 0, zf), c(mix(.40, .62, (zf-.9)/(Zf-.9)), 0, zf), c(.40, 0, .9), c(-.40, 0, .9)], o))(mix(.95, Zf, K(-.15, .6))))
    # un petit cadre : les siens
    fx, fy = W2(-.98, 2.95); s += COU('cadre')+ bloc(fx-48, fy-40, 96, 80, '#33190e', a=1)+bloc(fx-39, fy-31, 78, 62, I, a=1)+''.join(au(fx+a, fy+30, q, S([(-9, 0, 1), (-9, -20), (-4, -26), (4, -26), (9, -20), (9, 0, 1)], DN)+el(0, -33, 5.6, 6.6, DN)) for a, q in ((-20, 1.), (1, .92), (20, .7)))+tr(M((fx-48, fy-40), (fx+48, fy-40)), AC, 3)
    # le lit, large, en travers du faisceau
    z0, z1, w, h = 3.2, 4.4, 1.62, .56; P = lambda x, y, z: c(x, y, z)
    s += COU('lit'); s += tr(M(P(-w, 1.25, z1), P(w, 1.25, z1)), '#0d0906', 14)+''.join(tr(M(P(-w+i*w/7, .5, z1), P(-w+i*w/7, 1.25, z1)), '#0d0906', 9) for i in range(15))+el(*P(-w, 1.29, z1), 12, 12, AC)+el(*P(w, 1.29, z1), 12, 12, AC)
    lit = lambda a, b, cc: D([P(a, h, z0), P(b, h, z0), P(b, h, z1), P(a, h, z1)], cc)
    s += lit(-w, w, '#3a2a1c')+lit(-lw, lw, I)+lit(-.62, .62, teinte(I, '#6b4a2e', K(.35, .8)))
    for z_ in (-1, 1): X_, Y_ = P(z_*1.02, h+.1, 4.1); s += S([(X_-94, Y_), (X_-80, Y_-34), (X_, Y_-44), (X_+80, Y_-34), (X_+94, Y_), (X_+70, Y_+22), (X_-70, Y_+22)], '#8a7a5e')
    fr = lambda a, b, cc: S([(*P(a, h+.01, z0), 1), (*P(b, h+.01, z0), 1), (*P(b, .07, z0-.03), 1), (*P((a*.4+b*.6), .10, z0-.03),), (*P((a*.7+b*.3), .05, z0-.03),), (*P(a, .08, z0-.03), 1)], cc)
    s += fr(-w, -lw, '#2a160d')+fr(-lw, -.62, '#a8602c')+fr(-.62, .62, teinte('#a8602c', '#4a2413', K(.3, .7)))+fr(.62, lw, '#a8602c')+fr(lw, w, '#2a160d')+tr(M(P(-lw, h, z0), P(-.62, h, z0))+M(P(.62, h, z0), P(lw, h, z0)), I, 5)+''.join(tr(M(P(a, h-.03, z0), P(a*1.02, .14, z0-.02)), '#5a2c14' if abs(a) > .62 else '#33190e', 5) for a in (-1.04, -.8, -.3, -.1, .14, .34, .78, 1.06))
    # elle, assise, de face dans la lumière, sans visage : la tête baissée, les mains sur les genoux
    def el_(q):
        c_ = q or DN; s = S([(-8, -34, 1), (-1.6, -34, 1), (-2, -14), (-2.4, 0, 1), (-7, 0, 1), (-7.4, -14)], c_)+S([(8, -34, 1), (1.6, -34, 1), (2, -14), (2.4, 0, 1), (7, 0, 1), (7.4, -14)], c_)+S([(-9, -4), (-2, -4), (-1.8, 2, 1), (-9.6, 2, 1)], c_)+S([(9, -4), (2, -4), (1.8, 2, 1), (9.6, 2, 1)], c_)
        s += S([(-9, -66), (9, -66), (17, -54), (18, -42), (14, -26, 1), (0, -24), (-14, -26, 1), (-18, -42), (-17, -54)], c_)+S([(0, -98), (6, -98.4), (11.6, -95), (12.4, -88), (9.6, -76), (9.6, -60, 1), (-9.6, -60, 1), (-9.6, -76), (-12.4, -88), (-11.6, -95), (-6, -98.4)], c_)
        for z in (-1, 1): s += S([(z*8, -96), (z*13, -93), (z*16, -80), (z*17, -66), (z*11, -52), (z*4, -46), (z*3, -51), (z*10, -60), (z*11.6, -72), (z*9, -86)], c_)
        return s+S([(-3, -94, 1), (-2.8, -104, 1), (2.8, -104, 1), (3, -94, 1)], c_)
    ex, ey = P(0, 0, z0-.16); s += COU('elle')+ D([(ex-30, ey), (ex+30, ey), (ex+24, ey+16), (ex-24, ey+16)], DN, .7)+au(ex, ey, 2.5, vivre(filet(el_, BL, 1.5)+g('translate(0 17) rotate(4 0 -112)', cheveux()), 1.1, 1.3, 124, 1))
    s += COU('air'); s += D([(x0, y0), (x1, y0), (1320, 1400), (-240, 1400)], BL, .05)
    return s+poussiere(80, (260, 160, 820, 1200), I, 4)
def pos25(u):
    """Elle s'éloigne dans la rue, à son pas : la perspective la rapetisse."""
    k = 1.62*math.exp(-.085*max(-.3, u)); return 462+6*(1.62-k)/.3, 640+172*k/1.5, k
def vue25(elle=1):
    """La rue, de derrière les rideaux : le ciel, la lune, les nuages, les maisons, les pavés, elle."""
    c = Cam(540, 560, 700, 2.4); x, y, k = pos25(TEMPS['u'] if TEMPS['u'] is not None else 0)
    return (fond(VS)+halo(540, 330, 520, V, 7, .17)+halo(540, 330, 260, VP, 5, .2), el(540, 330, 78, 78, I), nuage(330, 260, 300, '#1c4a0f')+nuage(760, 420, 300, '#1c4a0f'),
            clocher(690, 640, 300, VN, VX)+''.join(S([(x_, 660, 1), (x_+4, 560-h), (x_+w*.2, 530-h), (x_+w*.5, 500-h), (x_+w*.86, 534-h), (x_+w, 562-h), (x_+w, 660, 1)], cc)+tr(f'M{x_+4} {560-h}Q{x_+w*.24} {522-h} {x_+w*.5} {500-h}T{x_+w} {562-h}', V, 4) for x_, w, h, cc in ((180, 130, 60, VX), (300, 110, 10, '#0d280a'), (400, 90, 24, VX), (560, 90, 0, '#0d280a'), (740, 160, 50, VX))),
            D([(150, 640), (930, 640), (930, 1100), (150, 1100)], '#12330b')+pavage(c, 2.6, 16, lambda a, z, R: ((I if R.random() < .4 else VP) if R.random() < .8 else V) if abs(a+.05) < .75 else (VS if R.random() < .5 else '#1c4a0f') if abs(a) < 1.8 else '#143609', 1.09, .42, 420),
            (ombre(x, y, 13, 440, 980, 28, VX, .85)+au(x, y, k, marche(lila_n(I, .3, corps=DN), .9)) if elle else ''))
def p25(elle=1):
    """Derrière le rideau : ils la regardent passer."""
    s = fond(DN); d = 'M190 1010V250Q196 150 540 128Q884 150 890 250V1010Z'
    m = ''.join(vue25(elle)); s += halo(540, 560, 600, '#5f8a1c', 6, .09)+COU('vue')+clip(d, m)
    # le voilage, brodé, que la lumière traverse
    R = random.Random(4); fd = s; s = ''
    for z in (1, -1):
        X = lambda a: 540+z*(a+onde(1., z, 9)); P = [(X(356), 120, 1), (X(110), 128, 1), (X(140), 380), (X(230), 640), (X(300), 850), (X(330), 1020, 1), (X(370), 1020, 1)]; s += S(P, I, .34)+clip(poly(lissage(P, 8)), ''.join(tr(f'M{X(120+i*30):.0f} 120Q{X(170+i*24):.0f} 560 {X(322+i*8):.0f} 1020', I, 9-(i % 3)*3, .30) for i in range(9))+''.join(g(f'translate({X(R.uniform(140, 340)):.0f} {R.uniform(160, 960):.0f})', ''.join(feuille(0, 0, 13, a, I, .55) for a in range(0, 360, 72))) for _ in range(34)))+tr(f'M{X(110)} 128Q{X(140)} 380 {X(230)} 640T{X(330)} 1020', I, 5)
    s = fd+COU('voilage')+clip(d, s)+COU('cadre')+tr(d, '#33190e', 34)+tr(d, A, 8)+tr('M540 128V1010', '#24130c', 15)+S([(130, 1010, 1), (950, 1010, 1), (980, 1050), (960, 1066), (120, 1066), (100, 1050)], '#24130c')+tr('M130 1010H950', V, 5)
    # eux, tout près de nous, noirs, tournés vers elle
    co = lambda q: S([(-15, 30), (15, 30), (50, 46), (66, 78), (72, 130, 1), (80, 420, 1), (-80, 420, 1), (-72, 130, 1), (-66, 78), (-50, 46)], q)
    for x, y, k, ty, r in ((250, 900, 3.7, 'beret', 7), (560, 1080, 2.9, 'chignon', -3), (862, 880, 3.9, 'foulard', -7)): r += -5*K(.2, 1.8)+onde(1.05, x*.01, 1.7); s += COU('gens')+ au(x+onde(.8, x*.02, 9), y+onde(1.5, x*.013, 5), k, g('translate(0 -2.4)', co(VP)+g(f'rotate({r})', tete(ty, VP, VP)))+co(DN)+g(f'rotate({r})', tete(ty, DN, '#1d110b')))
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
    m += ''.join(tr(f'M{x_} 160V{y_}', '#4a2716', 4)+S([(x_-40, y_+34, 1), (x_-28, y_+10), (x_, y_), (x_+28, y_+10), (x_+40, y_+34, 1)], A)+el(x_, y_+35, 38, 6, I) for x_, y_ in ((286, 430), (794, 430)))+au(262, 640, 1.3, of('#1d110b'))+au(806, 630, 1.36, of('#1d110b'))+(lambda q: bras_plie((312, 702), (404, 712-q), 62, 58, 1, '#1d110b', 2.9)+bras_plie((756, 700), (664, 716-q), 64, 60, -1, '#1d110b', 2.9)+v(414, 712-q, 1.05)+v(654, 716-q, 1.05))(34*K(.35, 1.3))
    m += au(546, 1064, 3.0, filet(lambda k: lila(0, 1, *[k or DN]*3, jambe=k or DN).replace('#cf9f63', k or DN).replace(A, k or DN), I, 1.)+cheveux(.05))+bloc(150, 838, 780, 60, '#4a2716')+tr('M150 838H930', AC, 6)+v(376, 838, .9)+S([(736, 838, 1), (736, 770), (746, 752), (746, 720, 1), (762, 720, 1), (762, 752), (772, 770), (772, 838, 1)], VN)
    # l'imposte en vitrail, courbe
    for i in range(12):
        a0, a1 = math.pi*(1+i/12), math.pi*(1+(i+1)/12); P_ = lambda r_, a: (540+r_*400*math.cos(a), 470+r_*300*math.sin(a))
        for r0, r1, z in ((1.12, .86, 0), (.86, .62, 1)): am = (a0+a1)/2; m += D([P_(r0, a0), P_(r0, a1), P_(r1, am)], VTV[(i*3+z*4) % 10])+D([P_(r0, a0), P_(r1, a0), P_(r1, am)], VTV[(i*7+z+2) % 10])+D([P_(r0, a1), P_(r1, a1), P_(r1, am)], VTV[(i*5+z+5) % 10])+tr(M(P_(r0, a0), P_(r1, am), P_(r0, a1))+M(P_(r0, a0), P_(r1, a0), P_(r1, a1)), DN, 5)
    s += COU('salle')+clip(d, m)+COU('croisee')+tr(f'M352 440V{yb}M728 440V{yb}', DN, 9)+tr(d, DN, 34)+tr(d, AC, 8)+S([(110, yb, 1), (970, yb, 1), (1000, yb+44), (80, yb+44)], '#24130c')+tr(f'M110 {yb}H970', BL, 5)
    # la lumière sur les pavés mouillés
    c = Cam(540, 700, 760, 1.7)
    def col(a, z, R):
        e = abs(a)/(1.75+.28*(5.6-z))+R.uniform(-.06, .06); w = R.random()
        return ((I if w < .4 else BL) if w < .74 else VTV[R.randrange(10)]) if e < .62 else (AC if w < .3 else V if w < .6 else '#5f8a1c') if e < .95 else ('#1c2a0c' if w < .5 else '#14200a')
    s += COU('sol'); s += D([(-20, yb+44), (1100, yb+44), (1100, 1400), (-20, 1400)], DN)+pavage(c, 1.7, 5.6, col, 1.075, .30, 700)
    s += COU('air'); s += rais(540, 560, ((-250, -120, 140), (0, 540, 150), (250, 1200, 140)), BL, .06, 60)
    # celui qui passe
    x, y = 830, 1262; s += COU('passant')+ D([(x-34, y), (x+34, y), (x+230, 1420), (x+60, 1420)], DN, .85)
    return s+au(x, y, 3.0, ludo_n(BL, DN)+au(0, -131, .32, g('translate(-3 -3)', chapeau('beret', BL))+chapeau('beret', DN)))+COU('air')+poussiere(60, (150, 500, 950, 1250), BL)
def p27():
    """Vue d'en haut : elle est seule dans la lumière. Du village, on ne voit que les ombres qui entrent dans le cercle."""
    c = Cam(540, -220, 900, 7.2); R = random.Random(3); s = fond(VX)
    def col(a, z, R):
        e = math.hypot(a/2.75, (z-7.5)/2.75)+R.uniform(-.05, .05); w = R.random()
        if abs(a) < .75 and z > 7.35 and e < .84: return V if w < .5 else '#7aa01c'      # derrière elle, plus sombre : la robe se détache
        return (I if w < .55 else VP) if e < .62 else (VP if w < .5 else V) if e < .84 else ('#7aa01c' if w < .5 else V) if e < 1. else (VS if w < .5 else '#1c4a0f') if e < 1.13 else ('#12330b' if w < .4 else '#0d280a')
    s += pavage(c, 3.9, 40, col, 1.045, .36)
    s += COU('faisceau'); s += D([(690, -20), (920, -20), (1010, 800), (120, 900)], I, .07)+D([(760, -20), (860, -20), (800, 790), (280, 830)], I, .09)
    # les ombres de la foule, couchées, tournées vers elle
    s += COU('foule'); cx, cy = 540, 730; T_ = ['beret', 'feutre', 'foulard', 'chignon', 'casquette', 'nu', 'feutre', 'beret', 'foulard', 'chignon', 'feutre', 'beret', 'casquette', 'foulard', 'feutre', 'chignon', 'beret']
    for i, (ty, a, q, k) in enumerate((ty, a, q-20*K(0, 3.6)+20, k) for ty, a, q, k in (('nu', 8, 335, 1.75), ('nu', 36, 300, 1.9), ('nu', 62, 330, 2.0), ('casquette', 88, 300, 2.05), ('feutre', 115, 330, 2.0), ('casquette', 141, 305, 1.9), ('beret', 168, 345, 1.75), ('nu', 192, 415, 1.5), ('nu', -14, 395, 1.5))):
        a = math.radians(a); X, Y = cx+q*1.12*math.cos(a), cy+40+q*math.sin(a); r = math.degrees(math.atan2(cy-Y, cx-X))+90
        s += COU(f'o{i}')+au(X, Y, k, S([(-13, 26), (13, 26), (44, 46), (58, 84), (74, 160), (96, 640, 1), (-96, 640, 1), (-74, 160), (-58, 84), (-44, 46)], '#071404')+tete(ty, '#071404', '#071404'), r)
    s += COU('elle'); s += D([(cx-46, cy-8), (cx+48, cy+8), (cx-70, cy+190), (cx-170, cy+176)], VS, .8)+meches(16, cx, cy-10, cy+100, 120, 6, (.16, .34))
    return s+au(cx, cy+10, 2.25, elle_chaise(1))+poussiere(50, (250, 200, 900, 800), I)
def drap(x0, x1, y0, y1, c, g_, plis=6, lum=I, corps=''):
    """Un drap sur la corde, contre le soleil : plis souples, bas qui ondule."""
    R = random.Random(g_); w = x1-x0; h = [(mix(x0, x1, i/8), y0+16*math.sin(math.pi*i/8)) for i in range(9)]; b = [(mix(x1+22, x0-16, i/10), y1+22*math.sin(i*1.5+g_+1.8*tt())+0) for i in range(11)]; P = [(*h[0], 1), *h[1:-1], (*h[-1], 1), (x1+10, (y0+y1)/2), (*b[0], 1), *b[1:-1], (*b[-1], 1), (x0-6, (y0+y1)/2)]
    s = corps
    for i in range(plis): u = (i+R.uniform(.25, .75))/plis; x = x0+w*u; s += D(lissage([(x, y0, 1), (x+12+R.uniform(-8, 8), mix(y0, y1, .5)), (x+R.uniform(-20, 20), y1+40, 1), (x+34, y1+40, 1), (x+30, mix(y0, y1, .5))], 8), lum if i % 2 else teinte(c if c != 'none' else '#d5dca0', DN, .22), .35)
    return S(P, c)+clip(poly(lissage(P, 8)), s)
def p28(e=1.):
    """Le linge sèche au soleil. Derrière un drap, sa silhouette : les cheveux reviennent. Elle pourrait rester cachée."""
    s = ciel(640, 430, 0, t='#5f8a1c', n=4, op=.18, g_=5)+halo(610, 480, 420, I, 5, .10)
    s += COU('pre'); s += S([(-20, 900), (300, 850), (700, 860), (1100, 900, 1), (1100, 1400, 1), (-20, 1400, 1)], VS)+S([(-20, 990), (400, 940), (1100, 990, 1), (1100, 1400, 1), (-20, 1400, 1)], VN)
    c1 = '#d5dca0'; o = '#4d5f2c'
    def f(k): return S([(0, -112), (7, -113), (14, -109), (15.6, -101), (11, -86), (10, -76), (17, -40), (24, 6, 1), (-24, 6, 1), (-17, -40), (-10, -76), (-11, -86), (-15.6, -101), (-14, -109), (-7, -113)], k)+S([(-3.8, -108, 1), (-3.4, -121, 1), (3.4, -121, 1), (3.8, -108, 1)], k)+S([(0, -139), (6.4, -136.6), (8.8, -129), (7.6, -120), (0, -114.6), (-7.6, -120), (-8.8, -129), (-6.4, -136.6)], k)+S([(-8.4, -128), (-10.6, -127), (-9.8, -121.4), (-7.8, -121)], k)+S([(8.4, -128), (10.6, -127), (9.8, -121.4), (7.8, -121)], k)
    R = random.Random(5); du = ''.join(f'M{8.4*math.sin(a):.2f} {-129.4-8.6*math.cos(a):.2f}l{R.uniform(.7, 1.5)*math.sin(a+R.uniform(-.3, .3)):.2f} {-R.uniform(.7, 1.5)*math.cos(a+R.uniform(-.3, .3)):.2f}' for a in [mix(-1.75, 1.75, i/52) for i in range(53)])
    s += COU('draps'); s += drap(-60, 330, 330, 900, '#a9c43c', 2, 5, VP)+drap(770, 1140, 326, 880, '#b9cc6a', 7, 5, I)
    a_, b_, h_, l_ = mix(-160, 300, e), mix(1240, 800, e), mix(-120, 300, e), mix(1540, 1010, e); vu = rampe(.55, 1, e)
    central = drap(a_, b_, h_, l_, c1, 4, 0, I, halo(560, 560, 330, I, 5, .22)+g('', au(552, 1096, 4.6, vivre(f(o)+tr(du, o, 1.1), 1.1, 1.3), onde(.8, 0, 1.1)), vu))+drap(a_, b_, h_, l_, 'none', 4, 7, I); s += COU('drap')+central if e >= 1 else ''
    s += COU('corde'); s += tr('M-20 300Q540 352 1100 296', DN, 6)+''.join(S([(x-7, y-16, 1), (x+7, y-16, 1), (x+5, y+22, 1), (x-5, y+22, 1)], AC) for x, y in ((20, 312), (200, 324), (322, 328), (550, 330), (776, 326), (872, 318), (1040, 306)))
    s += COU('ombre'); s += D([(300, 1040), (800, 1040), (900, 1400), (120, 1400)], '#5f8a1c', .45)+D([(500, 1040), (610, 1040), (640, 1400), (430, 1400)], VX, .55); R = random.Random(2)
    return s+COU('herbes')+''.join(tr(f'M{x:.0f} {y:.0f}q{R.uniform(-5, 5):.0f} -{h*.6:.0f} {R.uniform(-14, 14)+onde(1.6, x*.012, 7):.1f} -{h:.0f}', DN if y > 1230 else VX if R.random() < .6 else V, 6) for x, y, h in ((R.uniform(0, 1080), y, 20+(y-990)*.17) for y in (R.uniform(1000, 1400) for _ in range(200))))+COU('air')+poussiere(60, (150, 300, 950, 1000), I)+(central if e < 1 else '')
def p29(E=1.): return miroir(g(f'translate({540-791*(2*E-1):.2f} {520-915*(2*E-1):.2f}) scale({1.465*(2*E-1):.4f})', salon(K(.1, 1.7), 5.6)), E)
def p32():
    """Le cerf-volant devant le soleil ; ses couleurs tombent sur eux, et toutes les têtes se baissent."""
    s = ciel(540, 380, 230, t=VS, n=6, op=.15, g_=6)
    s += COU('rais')
    for i, (a, xb, wb, cc) in enumerate(((-330, -40, 90, I), (-210, 170, 80, BL), (-90, 390, 70, VP), (70, 640, 70, AC), (200, 880, 80, I), (330, 1130, 90, V))): s += D([(540+a-26, 380), (540+a+26, 380), (xb+wb, 1200), (xb-wb, 1200)], cc, .16)
    s += COU('collines'); s += S([(-20, 980), (220, 930), (540, 850), (860, 930), (1100, 980, 1), (1100, 1400, 1), (-20, 1400, 1)], VN)+S([(-20, 1040), (300, 1000), (780, 1000), (1100, 1040, 1), (1100, 1400, 1), (-20, 1400, 1)], VX)+tr('M200 936Q400 890 540 852Q680 890 880 936', V, 5)
    s += COU('fil'); s += tr('M530 762Q600 600 548 480', I, 5)+COU('eux')+ombre(520, 862, 12, 480, 980, 30, DN, .7)+ombre(560, 862, 12, 590, 980, 30, DN, .7)+COU('ludo')+au(520, 864, 1.0, ludo_n(VP, DN))+COU('lila')+au(562, 864, .95, lila_r(I, IO, DN, I, 0))
    s += COU('oiseau')+au(540+onde(1.2, 0, 13), 350+onde(1.5, 1, 11), 3.7, re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{float(m[1])*.55:.2f}"', oiseau_v(tt(), (I, VP, V, BL, AC, V))), 5+onde(1., 0, 4)); R = random.Random(8); T_ = (I, BL, VP, AC, I, V)
    for n, (yb, k, m, t) in enumerate(((1060, 1.0, 13, '#0d280a'), (1150, 1.5, 9, '#081805'), (1275, 2.3, 6, DN))):
        s += COU(f'foule{n}')
        for i in range(m):
            x = -40+1160*(i+.5)/m+R.uniform(-12, 12); ty = TYPES[(i*2+n*3) % 9]; lu = T_[max(0, min(5, int(x/180)))]; r = R.uniform(-9, 9); co = lambda q, h=500: S([(-15, 30), (15, 30), (50, 46), (66, 78), (72, 130, 1), (74, h, 1), (-74, h, 1), (-72, 130, 1), (-66, 78), (-50, 46)], q)
            s += au(x, yb+R.uniform(-14, 14), k, g('translate(0 -4)', co(lu, 133)+g(f'translate(0 {26*K(.5, 1.9):.2f}) rotate({r:.1f}) scale(1 {mix(1, .86, K(.5, 1.9)):.3f})', tete(ty, lu, lu)))+co(t)+g(f'translate(0 {26*K(.5, 1.9):.2f}) rotate({r:.1f}) scale(1 {mix(1, .86, K(.5, 1.9)):.3f})', tete(ty, t, teinte(t, AF, .5))))
    return s+COU('air')+poussiere(70, (100, 300, 980, 1000), I)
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
