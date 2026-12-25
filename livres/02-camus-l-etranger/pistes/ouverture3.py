"""Livre 2 · planches 1 à 5, nouvelle proposition en images fixes (25 décembre au soir), après le refus de l'animation 3A + 5A. Rien n'est animé.
1 la ruelle, on lui remet le télégramme. 2 le télégramme, la date illisible. 3 le même papier, à contre-jour : le chemin est déjà là. 4 le chemin. 5 la morgue, au bout du chemin.
PYTHONPATH=livres/02-camus-l-etranger/affiche:livres/02-camus-l-etranger/pistes:outils python3 livres/02-camus-l-etranger/pistes/ouverture3.py"""
from plans3et5 import *
import re
SORTIE = 'out/pistes-1-a-5'
TY = 'Liberation Mono'


# ---------------------------------------------------------------- 1 : la ruelle en escalier, le porteur repart
FO, HO, LG_ = 900, 520, 3.1
def pj(x, h, z): return 540+x*FO/z, HO-h*FO/z
def sol1(z): return -1.75-.20*max(0, z-3.2)
def quad(P, c): return p(poly([pj(*q) for q in P]), c)
def mur(sg, maisons):
    s = ''; X = sg*LG_
    for z0, z1, H, c, lum in sorted(maisons, key=lambda m: -m[0]):
        s += quad([(X, H, z0), (X, H, z1), (X, sol1(z1), z1), (X, sol1((z0+z1)/2), (z0+z1)/2), (X, sol1(z0), z0)], c)+quad([(X, H, z0), (X, H, z1), (X, H-.10, z1), (X, H-.10, z0)], teinte(c, JA, .55))
        s += quad([(X, H, z0), (X+sg*6, H, z0), (X+sg*6, sol1(z0), z0), (X, sol1(z0), z0)], teinte(c, '#000000', .35))
        n = max(1, round((z1-z0)/1.5)); g0 = sol1(z1)
        for i in range(n):
            a = z0+(z1-z0)*(i+.28)/n; b = z0+(z1-z0)*(i+.72)/n; k = 0; h = g0+3.0
            while h+1.1 < H-.3:
                s += quad([(X, h, a), (X, h+1.05, a), (X, h+1.05, b), (X, h, b)], teinte(c, '#000000', .45) if (i+k+lum) % 3 else JA)
                s += quad([(X, h, b), (X, h+1.05, b), (X-sg*.10, h+1.05, b+.34*(b-a)), (X-sg*.10, h, b+.34*(b-a))], BL)+quad([(X, h, a), (X, h+1.05, a), (X-sg*.10, h+1.05, a-.34*(b-a)), (X-sg*.10, h, a-.34*(b-a))], BF)
                if (i+k) % 2 == 0: s += quad([(X, h-.12, a-.2), (X-sg*.42, h-.12, a-.2), (X-sg*.42, h-.12, b+.2), (X, h-.12, b+.2)], '#0a1526')+''.join(tr('M%.1f %.1fL%.1f %.1f' % (*pj(X-sg*.42, h-.12, q), *pj(X-sg*.42, h+.42, q)), '#0a1526', 26/q) for q in np.linspace(a-.2, b+.2, 7))+tr('M%.1f %.1fL%.1f %.1f' % (*pj(X-sg*.42, h+.42, a-.2), *pj(X-sg*.42, h+.42, b+.2)), '#0a1526', 40/a)
                h += 2.0; k += 1
    for z, l in ((2.55, .8), (4.5, .9), (8.4, .9)):                  # les portes, au ras des marches
        z += .35*(sg > 0); g0 = sol1(z+l); s += quad([(X, g0, z), (X, g0+2.2, z), (X, g0+2.2, z+l), (X, g0, z+l)], '#060f1d')+quad([(X, g0, z+.09), (X, g0+2.05, z+.09), (X, g0+2.05, z+l-.07), (X, g0, z+l-.07)], BF if sg < 0 else BL)+''.join(quad([(X, g0+a, z+.2), (X, g0+a+.75, z+.2), (X, g0+a+.75, z+l-.2), (X, g0+a, z+l-.2)], '#0d2a50') for a in (.2, 1.1))
    return s
def linge(z, h, f, L, graine):
    """Une corde d'un mur à l'autre, des draps qui pendent."""
    r = random.Random(graine); U = lambda u: (mix(-LG_, LG_, u), h-f*4*u*(1-u)); s = tr('M'+'L'.join('%.1f %.1f' % pj(*U(u), z) for u in np.linspace(0, 1, 30)), '#0a1526', 26/z); u = .10
    for w, l, c in L:
        P = [U(q) for q in np.linspace(u, u+w, 8)]; B = [(x+.05*S(9*i/7+graine), y-l+.05*S(7*i/7+graine)) for i, (x, y) in enumerate(P)]; s += quad([(x, y, z) for x, y in P+B[::-1]], c); u += w+r.uniform(.03, .07)
    return s
def porteur(k):
    """Le petit télégraphiste : casquette, sacoche ; il redescend, de dos."""
    c = '#0a1526'; q = p('M-50 -360H52L62 -170L52 0H14L2 -260L-14 0H-54L-60 -170Z', c)+p(poly(lissage([(-24, -606, 1), (-60, -584), (-70, -500), (-56, -340, 1), (56, -340, 1), (70, -500), (60, -584), (24, -606, 1)], 8)), c)+el(0, -656, 41, 50, c)+p('M-50 -676Q0 -650 50 -676L56 -706Q0 -752 -56 -706Z', BL)
    return g(f'scale({k})', q+tr('M-46 -590L70 -330', JF, 13)+p('M44 -350H122V-262H44Z', JF)+tr('M-62 -540Q-92 -440 -78 -330M62 -540Q96 -440 86 -360', c, 32))
def p1():
    s = fond(JA)+halo(540, 330, 150, JA, '#ffe08a', 5, 46)+el(540, 330, 150, 150, CR_)
    s += carre(-60, HO, 1220, 500, BL)+''.join(tr(f'M{540-w} {HO+14+13*i}H{540+w}', '#ffe08a', 5) for i, w in enumerate((120, 84, 104, 60, 80, 44, 60, 30)))
    r = random.Random(8)                                       # la ville, plus bas
    for i in range(26): x = 300+20*i; h = r.uniform(16, 60); s += carre(x, 690-h, 26, 200, teinte(PAP, SAB, r.random()))+carre(x+18, 690-h, 8, 200, '#b39a62')
    Z = np.geomspace(1.9, 21, 30)                                 # les marches
    for i, (a, b) in reversed(list(enumerate(zip(Z, Z[1:])))):
        y = sol1(a); s += quad([(-LG_, y, a), (LG_, y, a), (LG_, y, b), (-LG_, y, b)], teinte(JO, JF, i % 2*.25))+quad([(-.62, y, a), (.62, y, a), (.62, y, b), (-.62, y, b)], teinte(JA, '#ffe08a', .35 if i % 2 else .1))+quad([(-LG_, y, a), (LG_, y, a), (LG_, y-.05*a/3, a), (-LG_, y-.05*a/3, a)], '#8a5a10')
    s += mur(1, [(1.2, 3.4, 5.6, '#0c1f3a', 0), (3.4, 6.2, 4.1, '#123058', 1), (6.2, 10, 3.6, '#17407a', 2), (10, 15, 2.2, '#1c4f92', 0), (15, 21, 1.0, '#2560ab', 1)])
    s += mur(-1, [(1.2, 3.0, 5.0, '#0a1a31', 1), (3.0, 7.0, 4.6, '#10294b', 0), (7.0, 11, 2.9, '#153a6d', 1), (11, 16, 2.4, '#1a4a88', 2), (16, 21, .8, '#2560ab', 0)])
    # sa porte, ouverte, dans le mur de gauche
    X = -LG_; g0 = sol1(6.0); s += quad([(X, g0, 5.3), (X, g0+2.5, 5.3), (X, g0+2.5, 6.7), (X, g0, 6.7)], JA)+quad([(X, g0, 6.7), (X, g0+2.5, 6.7), (X+.9, g0+2.5, 7.0), (X+.9, g0, 7.0)], BL)
    s += linge(9.0, 5.0, .45, ((.10, 1.0, CR_), (.07, .7, BL), (.13, 1.15, CR_), (.08, .8, SAB), (.12, .95, CR_), (.06, .7, BF)), 3)
    def pose(x, z, f, om=.5):
        X_, Y = pj(x, sol1(z), z); k = 1.76*FO/z/716; a, b = z, z*om; return g(f'translate({X_:.1f} {Y:.1f}) scale({k:.4f})', ombre(ombre_, -x*.12, om, '#5a3600')+f)
    ombre_ = homme(vide='#5a3600'); s += pose(1.0, 11.0, porteur(1))
    kw = dict(mar=(16, -346), mav=MAIN, tete=-10, main_av=False); ombre_ = homme(vide='#5a3600', **kw)+g('translate(-148 -504) rotate(-9)', p('M-66 -84H66V84H-66Z', '#5a3600')); s += pose(-.75, 5.0, homme(**kw)+g('translate(-148 -504) rotate(-9)', p('M-66 -84H66V84H-66Z', CR_)+p('M-66 -84H66V-62H-66Z', BL)+''.join(carre(-46, y, w, 7, INK) for y, w in ((-34, 70), (-8, 90)))) + PINCE, .62)
    return s


# ---------------------------------------------------------------- 2 et 3 : le même papier, à la même place
FEUILLE = 'rotate(-3 540 700)'
def bandes(c, fd, cb):
    """Le texte, sur des bandes collées comme sur un vrai télégramme."""
    s = ''
    for i, (T, y, d) in enumerate((('MÈRE DÉCÉDÉE.', 372, -.8), ('ENTERREMENT DEMAIN.', 506, .6))):
        w = len(T)*39+40; s += g(f'rotate({d} 160 {y})', p(f'M{160+5} {y-58}h{w}v84h{-w}Z', cb)+p(f'M160 {y-64}h{w}v84h{-w}Z', fd)+texte(180, y, T, 64, c, TY, True))
    return s
def entete(cb, ct): return carre(100, 90, 880, 120, cb)+texte(148, 168, 'TÉLÉGRAMME', 54, ct, TY, True, 12)
def cachet(c, op=1):
    """Le tampon a bavé : on ne lit pas la date."""
    s = el(800, 770, 112, 112, 'none', c, 9)+el(800, 770, 80, 80, 'none', c, 5)+''.join(tr(f'M{690+8*i} {742+26*i}q50 {-14+6*i} 110 0t{104-14*i} {4-6*i}', c, 15-3*i) for i in range(3))
    return g('translate(0 0)', s+g('translate(16 9)', el(800, 770, 112, 112, 'none', c, 6), .4)+p(poly(lissage([(740, 742), (800, 724), (872, 746), (880, 790), (820, 812), (752, 800)], 8)), c, op=.55), op)
def papier(col, dedans=''):
    s = p('M118 108H998V1700H118Z', col['om']); s += p('M100 90H980V1700H100Z', col['fd'])
    s += clip('M100 90H980V1700H100Z', dedans)+entete(col['en'], col['tx'])+tr('M540 210V1700', col['pli'], 4)+tr('M100 640H980', col['pli'], 4)
    return s+bandes(INK, col['bd'], col['bo'])
def p2():
    s = fond('#0c1f3a')+''.join(p(f'M-60 {y}H1140V{y+46}H-60Z', '#10294b') for y in range(-20, 1400, 92))+p('M1140 -60V1420H700L980 -60Z', '#17407a')
    f = papier(dict(om='#060f1d', fd=PAP, en=BL, tx=CR_, pli='#dcc99a', bd=CR_, bo='#cdb988'))+g('translate(-440 150)', cachet('#5b87bf'))
    # son ombre, penchée sur le papier
    o = g('translate(800 2560) scale(2.3)', homme(vide='#b39a62', tete=-14, penche=-6, mav=(-60, -380), mar=(40, -380)))
    return s+g(FEUILLE, f+clip('M100 90H980V1700H100Z', o))
def p3(u=1):
    s = fond(JA)+''.join(p(poly([(540, 560), (540+1500*C(a), 560+1500*S(a)), (540+1500*C(a+.10), 560+1500*S(a+.10))]), '#ffc94f') for a in np.arange(0, 6.28, .26))
    clair = lambda c: teinte(c, '#fff3cf', mix(.88, .58, u)) if c not in (CR, CR_, '#fffdf4') else '#fffdf4'
    vu = re.sub(r'#[0-9a-fA-F]{6}', lambda m: clair(m.group(0)), chemin4(False))
    f = papier(dict(om='#e08f00', fd='#fff3cf', en=BL, tx=CR_, pli='#f0d590', bd='#fffdf4', bo='#ecd08c'), g('rotate(3 540 700)', vu))
    return s+g(FEUILLE, f)


# ---------------------------------------------------------------- 4 : le chemin ; au bout, l'asile et sa verrière
def asile(x, y, k):
    """Une bâtisse blanche vue de haut : murs, toit plat, verrière, croix ; la porte bleue au bout du chemin."""
    s = p('M-10 0L-120 66H300L410 0Z', JF)+p('M0 -110H400V0H0Z', PAP)+p('M0 -110H400L440 -190H40Z', CR_)+p('M400 0V-110L440 -190V-80Z', SAB)
    s += p('M150 -126H290L312 -172H172Z', INK)+''.join(p(poly([(156+44*i, -130), (194+44*i, -130), (206+44*i+(i-1)*0, -147), (165+44*i, -147)]), MER)+p(poly([(166+44*i, -150), (206+44*i, -150), (216+44*i, -167), (175+44*i, -167)]), BL) for i in range(3))
    s += p('M56 0V-60A24 24 0 0 1 104 -60V0Z', BL)+''.join(p(f'M{a} -34V-62A11 11 0 0 1 {a+22} -62V-34Z', BF) for a in (150, 210, 270, 330))+tr('M80 -190V-262M60 -240H100', INK, 9)+p('M66 -190H94V-204H66Z', INK)
    return g(f'translate({x} {y}) scale({k})', s)
def cypres(x, y, k): return g(f'translate({x} {y}) scale({k})', p('M0 0L-70 34L-58 42L8 8Z', JF)+p(poly(lissage([(0, -120, 1), (15, -70), (17, -24), (0, 2, 1), (-17, -24), (-15, -70)], 8)), BF))
def croix(x, y, k=1): return g(f'translate({x} {y}) scale({k})', p('M0 0L-30 15L-26 19L6 3Z', JF)+tr('M0 2V-30M-10 -20H10', CR_, 7))
def chemin4(gens=True):
    t = 9.3; s = L3.pays(t, 1); s += ''.join(croix(x, y, .9) for x, y in ((560, 215), (600, 235), (640, 212), (610, 190), (676, 232), (650, 180)))
    s += ''.join(cypres(x, y, k) for x, y, k in ((528, 205, .62), (720, 196, .66), (505, 236, .7)))+asile(742, 262, .86)+p('M560 292Q700 300 779 262H843Q830 316 700 326Q610 330 540 318Z', CR)
    return s+cortege(t)
def p4(): return chemin4()


# ---------------------------------------------------------------- 5 : sous la verrière ; et les passages
def p5(): return piste5B(1)
def r34(): return chemin4()+g('translate(-60 640) rotate(-5 540 700)', papier(dict(om=JF, fd='#fff3cf', en=BL, tx=CR_, pli='#f0d590', bd='#fffdf4', bo='#ecd08c')))
def r45():
    """La caméra descend vers la verrière : on voit déjà la pièce, d'en haut."""
    s = g('translate(540 640) scale(4.2) translate(-941 -165)', chemin4()); P = [(150, -126), (290, -126), (312, -172), (172, -172)]
    Q = [(540+4.2*(742+.86*a-941), 640+4.2*(262+.86*b-165)) for a, b in P]; (x0, y0), (x1, y1), (x2, y2), (x3, y3) = Q
    d = fond('#12284a')+el((x0+x2)/2, (y0+y2)/2, 170, 60, '#4a7fc0')+cercueil5((x0+x2)/2, (y0+y2)/2+22, .14)+''.join(g(f'translate({(x0+x2)/2+a} {(y0+y2)/2+b}) scale({sg*.115} .115)', homme(vide=NO, penche=-12, tete=-14)) for a, b, sg in ((-128, 36, -1), (-100, 58, -1), (116, 40, 1)))
    L = lambda u, v: (mix(mix(x0, x1, u), mix(x3, x2, u), v), mix(mix(y0, y1, u), mix(y3, y2, u), v)); b = tr(''.join('M%.1f %.1fL%.1f %.1f' % (*L(u, 0), *L(u, 1)) for u in (0, .33, .67, 1))+''.join('M%.1f %.1fL%.1f %.1f' % (*L(0, v), *L(1, v)) for v in (0, .5, 1)), INK, 9)
    return s+clip(poly(Q), d)+b


def r12(): x, y = 540+(-.75)*FO/5.0, HO-(sol1(5.0)+1.76*.70)*FO/5.0; return g(f'translate(540 660) scale(3.4) translate({-(x-52):.1f} {-y:.1f})', p1())
if __name__ == '__main__':
    import sys, os; os.makedirs(SORTIE, exist_ok=True); D = dict(r12=r12, r23=lambda: p3(.0), p1=p1, p2=p2, p3=p3, p4=p4, p5=p5, r34=r34, r45=r45)
    for q in sys.argv[1:] or D: cv2.imwrite(f'{SORTIE}/{q}.jpg', cv2.cvtColor(image(D[q]()), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92])
