"""Livre 10 · quatre planches fixes pour juger la direction, d'après affiches-kafka.jpg seul : 9, 21, 24, 27.
PYTHONPATH=outils python3 livres/10-suskind-le-parfum/affiche/pilotes.py"""
from commun import *
OMB = '#8f4f45'                                                              # le rose dans l'ombre
MECHE = (CF, CA, CV, CA, CF, CA, RS, CA, CV)


def flacon(k=1, plein=.6, verre=NO, meche=True):
    """Petit flacon à épaules rondes. Base en (0, 0), 100 de haut."""
    v = 'M-30 0Q-36 0 -36 -8V-46C-36 -62 -11 -62 -11 -74V-82H11V-74C11 -62 36 -62 36 -46V-8Q36 0 30 0Z'
    return g(f'scale({k})', p(v, verre)+clip(v, p('M-40 4V%d H40V4Z' % (-56*plein), RS)+(tr('M-22 -8C-6 -14 -18 -26 0 -28C16 -30 6 -44 20 -40', CA, 7) if meche else ''))+tr(v, PA, 4)+p('M-15 -82H15V-90H-15Z', PA)+el(0, -97, 9, 9, PA)+tr('M-27 -12V-42', PA, 4))


# ------------------------------------------------------------ 9 · une seule odeur dessine Paris, et entre dans son nez
def p09(t=0):
    s = fond(NO)
    s += el(330, 940, 372, 372, PA)+clip(rond(330, 940, 372), p('M-100 1400L760 780V1400Z', '#ead6c4'))
    # Paris, tracé d'un seul fil, de droite à gauche
    V = 'M1010 560V470L952 412L894 470V520H846V360H862V330H820V520H772V214L745 196L718 214V300H650V214L623 196L596 214V520H548V440L496 392L444 440V520H392V420C392 330 300 330 300 420V520H262V400H214V520H168V452L112 400L56 452V520H-40'
    s += tr(V, CA, 26)+g('translate(-6 -6)', tr(V, CV, 6))+g('translate(6 6)', tr(V, RS, 6))
    s += el(684, 356, 30, 30, 'none', CA, 9)+tr('M684 330V382M658 356H710', RS, 5)+tr('M346 356V300', CA, 12)+tr('M346 312V276M334 290H358', RS, 5)
    for x, y in ((952, 486), (496, 462), (112, 470), (740, 440), (628, 440), (238, 450)): s += rect(x-9, y-16, 18, 32, PA)
    s += tr('M835 322C820 290 858 270 842 236C828 206 862 190 852 150', CA, 11)+tr('M839 322C826 290 864 270 848 236C834 206 868 190 858 150', RS, 4)
    s += ruban('M1010 548C1012 690 900 640 850 720C800 800 740 760 700 810C660 860 620 850 566 838', 92, t, 9, 1.9, MECHE, 6, debut=.3, fin=.12)
    # lui : le profil levé, les yeux fermés
    T = 'M-196 470C-150 380 -166 330 -196 268C-214 262 -236 268 -252 284C-250 250 -240 236 -226 214C-238 208 -250 208 -262 214C-250 180 -240 160 -234 130C-250 40 -230 -70 -160 -130C-90 -190 10 -196 80 -160C122 -138 142 -110 148 -70C152 -52 150 -40 156 -30C178 -4 226 22 262 40C278 52 262 72 226 74C206 76 196 82 200 96C206 108 206 116 188 122C202 130 204 144 188 152C178 160 182 176 188 192C194 226 158 246 108 240C74 240 60 280 70 340L120 470Z'
    s += mets(330, 830, 1.0, p(T, NO)+tr('M72 -20Q100 6 130 -10', PA, 8)+p('M206 60C214 46 230 46 238 60Z', CA)+tr('M-40 30C-76 4 -84 60 -52 82C-40 92 -42 106 -52 112', '#4a2325', 7)+tr('M-60 -150C-130 -90 -170 0 -176 120M10 -164C-70 -120 -120 -40 -134 60M70 -140C20 -110 -20 -70 -40 -20', '#4a2325', 6), -14)
    s += p(forme([(-60, 1420, 1), (-60, 1190), (40, 1090), (150, 1066), (300, 1110), (440, 1116), (590, 1170), (690, 1270), (740, 1420, 1)]), NO)+p('M186 1096C270 1136 360 1146 452 1118L476 1160C370 1200 250 1184 166 1134Z', PA)+tr('M330 1200Q350 1300 340 1400M80 1180Q120 1290 110 1400M560 1210Q570 1310 560 1400', '#4a2325', 7)
    return s


# ------------------------------------------------------------ 21 · la façade est l'armoire du parfumeur
ETEINT = {1, 3, 5, 9, 11, 12, 16, 18, 22}
def fenetre(x, y, off, i):
    w, h = 96, 126; s = rect(x-w/2-34, y-4, 30, h+8, NO)+rect(x+w/2+4, y-4, 30, h+8, NO)+''.join(tr(f'M{x+sg*(w/2+19)-9} {y+12+k*18}h18', OMB, 5) for sg in (-1, 1) for k in range(6))
    s += rect(x-w/2, y, w, h, NO if off else PA)
    if off: s += dep(x, y+h-8, flacon(1.0, .6))
    else:                                                                    # une nuque, une chevelure
        q = 5*S(i*2.1); m = -1 if i % 3 == 0 else 1
        s += clip(f'M{x-w/2} {y}h{w}v{h}h{-w}Z', mets(x+q, y+h, 1, p('M-44 8C-44 -26 -26 -36 -10 -38L-9 -52H9L10 -38C26 -36 44 -26 44 8Z', NO)+p('M-27 -62C-31 -92 -18 -108 0 -108C18 -108 31 -92 27 -62C22 -46 12 -44 6 -42L-6 -42C-12 -44 -22 -46 -27 -62Z', CA)
             +p('M-9 -48C-16 -38 -12 -30 -8 -26C-14 -16 -10 -8 -6 -4C-10 2 -8 8 -4 14H6C10 8 12 2 7 -4C13 -10 14 -18 9 -26C14 -32 15 -40 9 -48Z', CA)+tr('M0 -104V-52M-15 -98C-22 -82 -18 -64 -8 -54M15 -98C22 -82 18 -64 8 -54M-9 -26L7 -34M-7 -4L9 -14', CF, 4)+p('M-7 -50H7V-44H-7Z', RS), kx=m))
    return s+tr(f'M{x-w/2} {y}h{w}v{h}h{-w}Z', NO, 8)+rect(x-w/2-10, y+h, w+20, 12, PA)


def p21(t=0):
    s = fond(NO)+el(860, 92, 56, 56, PA)
    s += p('M196 210V96H292V210Z', OMB)+p('M182 100L244 20L306 100Z', RS)+p('M226 180V146Q244 122 262 146V180Z', NO)
    s += rect(110, 226, 860, 1200, RS)
    s += p('M110 226H970V430L110 960Z', OMB, op=.0)
    for k in range(16): s += p(f'M{82+k*58} 196h50v26a25 16 0 0 1 -50 0Z', OMB if k % 2 else RD)
    s += rect(82, 176, 922, 24, RD)
    for i in range(25): s += fenetre(196+(i % 5)*172, 274+(i//5)*190, i in ETEINT, i)
    # son ombre monte sur la façade
    omb = mets(690, 1560, 3.5, p(forme(MANTEAU), NO)+p(forme(TETE), NO), 6)
    s += clip('M110 226H970V1400H110Z', g('translate(0 0)', omb, .42))
    return s


# ------------------------------------------------------------ 24 · une goutte, et ses épaules portent la foule
def petit(x, y, k, i, bras=True):
    """Un spectateur de dos, bras levés, chapeau à la main."""
    s = p('M-13 0L-18 -52Q-18 -66 0 -68Q18 -66 18 -52L13 0Z', NO)+el(0, -80, 11, 13, NO); a = 24*S(i*1.7)
    tri = 'M-27 0C-14 -6 -14 -20 0 -20C14 -20 14 -6 27 0C14 6 -14 6 -27 0Z'
    if i % 3 == 0: s += tr(f'M-14 -58L{-28+a*.2:.0f} -98M14 -58L24 -84', NO, 8)+mets(-30+a*.2, -108, 1, p(tri, NO), -14)
    elif i % 3 == 1: s += p('M-15 -80C-18 -102 18 -102 15 -80Q0 -72 -15 -80Z', PA)+tr('M14 -58L28 -92M-14 -58L-28 -90', NO, 8)
    else: s += dep(0, -86, p(tri, NO))+tr('M14 -58L30 -96', NO, 8)
    return mets(x, y, k, s)


def p24(t=0):
    s = fond(RS)+p('M-10 -10H1100V210L-10 700Z', RL)
    s += el(540, 540, 400, 400, PA)
    s += ''
    E = [(-60, 1420, 1), (-60, 1010), (60, 880), (240, 800), (420, 762), (640, 776), (820, 830), (1010, 940), (1140, 1080), (1140, 1420, 1)]; sil = np.array(lissage(E, 24)); r = random.Random(3)
    for i in range(27):
        x = 16+i*41
        if 372 < x < 706: continue
        y = min(yy for xx, yy in sil if abs(xx-x) < 14); s += petit(x, y+12, r.uniform(1.0, 1.22), i)
    s += p(poly(sil), NO)
    tt = forme([(410, 800), (384, 742), (330, 752, 1), (352, 700), (368, 640), (362, 560), (392, 470), (466, 416), (560, 408), (642, 440), (694, 512), (706, 600), (694, 690), (706, 740), (752, 754, 1), (684, 758), (668, 800)])
    s += p('M372 740C440 790 620 796 704 746L730 842C620 912 440 904 342 836Z', PA)+tr('M392 806C470 858 610 862 696 812', RS, 6)+p(tt, NO)+tr('M500 436C430 510 420 630 440 750M536 428C516 520 514 640 530 766M580 430C640 510 644 630 624 750', '#4a2325', 7)
    s += tr('M540 900V1400M150 1010C190 1100 200 1240 190 1400M930 1040C894 1130 884 1250 890 1400', '#4a2325', 8)
    s += ruban('M640 842C740 820 800 960 890 850C970 750 920 560 1010 430C1050 360 1080 250 1130 210', 130, t, 9, 2.0, MECHE, 6, debut=.12, fin=.9, prof=(.5, 1.3))
    s += mets(636, 852, .62, p('M0 -66C22 -26 42 -2 42 24A42 42 0 0 1 -42 24C-42 -2 -22 -26 0 -66Z', RS)+p('M10 58A36 36 0 0 0 36 20C34 40 26 50 10 58Z', RD)+tr('M-24 22A24 24 0 0 0 -10 44', PA, 8))
    return s


# ------------------------------------------------------------ 27 · ils adorent un homme de parfum ; lui s'en va
def p27(t=0):
    s = fond(RS)+p('M-10 -10H1100V120L-10 760Z', RL)+p('M-10 880H1100V1400H-10Z', PA)
    for k in range(-8, 14): s += tr(f'M{540+(k-3)*60} 884L{540+(k-3)*240} 1400', '#ead6c4', 4)
    # le double de parfum
    X, Y, K = 700, 1130, 2.55
    corps_ = poly([(X+K*a, Y+K*b) for a, b in lissage(MANTEAU, 8)]); tete_ = poly([(X+K*a, Y+K*b) for a, b in lissage(TETE, 8)])
    def brins():                                                             # de longues mèches parallèles, peignées de la tête aux pieds
        q = ''; r = random.Random(5)
        for i in range(24):
            x0 = -330+i*28; e = r.uniform(13, 24); y = np.linspace(-1080, 60, 70); u = (y+1080)/1140
            x = X+x0*(.42+.62*np.clip(u*1.7, 0, 1))+34*np.sin(5.2*u+.10*i-1.5*t)+12*np.sin(11*u+.2*i); w = e*(.72+.28*np.sin(6*u+i))
            q += p(poly(np.r_[np.c_[x-w, Y+y], np.c_[x+w, Y+y][::-1]]), (CV, CF, CA, RS, CA, CV, CA, CF, RL, CA, CV, CA)[i % 12])
        return q
    s += ruban(f'M{X+10} {Y-820}C{X-60} {Y-1010} {X+150} {Y-960} {X+190} {Y-1090}C{X+220} {Y-1180} {X+330} {Y-1130} {X+420} {Y-1240}', 120, t, 9, 1.7, MECHE, 9, debut=.7, fin=.9)
    s += p(corps_, CA)+p(tete_, CA)+clip(corps_, brins())+clip(tete_, brins())+tr(poly([(X+K*a, Y+K*b) for a, b in lissage(TETE, 8)]), CF, 5)
    # la foule à ses pieds, tournée vers lui
    r = random.Random(12)
    for y, k, x0, n, c in ((1090, .62, 372, 6, '#4a1c1e'), (1190, .86, 340, 5, NO), (1330, 1.16, 372, 4, NO)):
        for i in range(n): x = x0+(i+.5)*(1120-x0)/n; s += mets(x+r.uniform(-10, 10), y+r.uniform(-14, 14), k, tete((0, 2, 1, 4, 3, 2, 0)[(i+int(y/90)) % 7], c, RS, .25))
    # lui
    s += p(forme([(150, 1180), (216, 1180), (300, 1290), (330, 1420, 1), (110, 1420, 1), (120, 1290)]), RS)+mets(180, 1186, .92, grenouille())
    return s


PLANS = {9: p09, 21: p21, 24: p24, 27: p27}
def papier(a, relief=.38, grain=.4):
    """Aperçu hors du lecteur : les mêmes textures que lui (img/matiere)."""
    R = np.asarray(Image.open('img/matiere/relief.webp').convert('L').resize((W, H)), float)-128; G_ = np.asarray(Image.open('img/matiere/grain.webp').convert('L'), float)-128
    G_ = np.tile(G_, (H//G_.shape[0]+1, W//G_.shape[1]+1))[:H, :W]; return (a+(relief*R+grain*G_*.6)[..., None]).clip(0, 255).astype('uint8')


if __name__ == '__main__':
    import sys
    o = Path('out/parfum-pilotes'); o.mkdir(parents=True, exist_ok=True); L = [int(a) for a in sys.argv[1:]] or list(PLANS); pl = Image.new('RGB', (2220, 1380*-(-len(L)//2)+20), PA)
    for i, n in enumerate(L):
        a = image(PLANS[n](), MOTIFS); Image.fromarray(a).save(o/f'p{n:02}.png'); pl.paste(Image.fromarray(papier(a)), (20+i % 2*1100, 20+i//2*1380))
    pl.save(o/'planche.jpg', quality=90)
