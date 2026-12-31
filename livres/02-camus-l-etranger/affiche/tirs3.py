"""Livre 2 · 20 et 21, les oiseaux : trois nouvelles compositions, toujours avec les deux hommes (images fixes, à choisir).
A1 : à contre-jour, devant un soleil énorme. A2 : vu du ciel, au-dessus des oiseaux. A3 : on ne voit que cinq ombres d'oiseaux qui passent sur le sable.
PYTHONPATH=outils python3 …/tirs3.py"""
from tirs import *
import paysages4 as P4
OUT = 'out/camus-tirs3'; N1, N2, N3 = '#0b1c36', '#10294d', '#143a6b'
def debout(x, y, k, dx, dy, om=JF): return g(f'translate({x} {y}) scale({k})', g(f'matrix(-1 0 {-dx} {-dy} 0 0)', homme(vide=om))+g('scale(-1 1)', homme()))
def couche_(x, y, k, om=JF, sens=1): return g(f'translate({x} {y}) scale({k*sens} {k})', g('translate(-16 26)', homme20(46.2, 1, om))+homme20(46.2, 1))
def dessus_(x, y, k, a, f=0., c=INK):
    """Un oiseau vu d'en haut : ailes coudées, queue en éventail."""
    w = 1-.35*abs(f); aile = f'M0 -20C{30*w:.0f} -44 {64*w:.0f} -48 {92*w:.0f} -26C{124*w:.0f} -14 {150*w:.0f} 2 {172*w:.0f} 30C{136*w:.0f} 14 {110*w:.0f} 10 {88*w:.0f} 12C{58*w:.0f} 10 {30*w:.0f} 14 0 24Z'
    return g(f'translate({x} {y}) rotate({a}) scale({k})', p(aile, c)+g('scale(-1 1)', p(aile, c))+p('M0 -64C13 -56 15 -34 13 -6C12 18 8 34 5 44L20 78H-20L-5 44C-8 34 -12 18 -13 -6C-15 -34 -13 -56 0 -64Z', c))


def A1(j):
    HZ, X, Y, R = 792, 520, 470, 418; s = fond(BL)+el(X, Y, R, R, JA)+carre(-10, HZ, 1100, 700, BF)
    for i, (y, c) in enumerate(((800, '#17508f'), (812, BL), (826, '#2f7fd2'))): s += p(poly([(x, y+(2+i)*S(x/90+i*1.7)) for x in np.linspace(-10, 1090, 120)]+[(1090, 900), (-10, 900)]), c)
    for y, l, w in ((797, 300, 4), (808, 210, 5), (820, 250, 6)): s += tr(f'M{X-l} {y}H{X+l}', OR, w)
    f = lambda d, a: [(x, 842+d+a*S(x/150+.6)) for x in np.linspace(-10, 1090, 120)]
    s += p(poly(f(-4, 5)+[(1090, 1400), (-10, 1400)]), CR)+p(poly(f(6, 5)+[(1090, 1400), (-10, 1400)]), JO)+p(poly(f(24, 4)+[(1090, 1400), (-10, 1400)]), JA)
    # le rocher, à contre-jour, coupé par le bord
    s += p('M812 884L846 742L872 600L918 470L968 404L1022 428L1100 350V910Z', INK)+p('M968 404L950 560L966 700L940 890L1000 896L1040 700L1022 428Z', BN)+p('M846 742L880 700L900 780L876 886H812Z', BN)+p('M812 884L1100 910V1010C1000 1000 880 960 812 884Z', JF)
    s += couche_(716, 906, .19)+debout(262, 900, .20, -.36, -.0+1.15)
    r = random.Random(4); n, P, X0, Y0 = (5, [], 960, 390) if not j else (70, [], 960, 390)
    for _ in range(9000):
        if len(P) == n: break
        a = math.radians(r.uniform(158, 250)); d = 60+(230 if not j else 1080)*r.random()**.75; x, y = X0+d*C(a), Y0+d*S(a)*.74; k = .24+.60*(d/1080)*r.uniform(.6, 1.3)
        if not (-40 < x < 1000 and 26 < y < 660) or any(math.hypot(x-u, y-v) < 58*(k+w) for u, v, w in P): continue
        P.append((x, y, k))
    return s+''.join(oiseau(x, y, k, r.uniform(-24, 16), r.uniform(-.6, 1)) for x, y, k in P)


def rocher_haut():
    """Le rocher vu d'en haut, bleu nuit comme sur la plage."""
    q = [(1100, 330), (980, 316), (884, 372), (826, 470), (852, 560), (930, 624), (1020, 650), (1100, 640)]
    s = p(dd_(UU([TL(Pg(q), -150*u, 96*u) for u in np.linspace(0, 1, 40)]).buffer(10).buffer(-10)), JF)
    return s+p(poly(q), INK)+p('M980 316L884 372L826 470L852 560L900 500L960 420Z', N3)+p('M980 316L960 420L1040 470L1100 420V330Z', '#1a4b8c')+p('M960 420L900 500L960 590L1040 470Z', N2)+tr('M1040 470L1060 560L1040 640M960 590L934 622', '#3a3438', 6)
def sol_():
    s = fond(JA); b = lambda d: [(x, 250+d-x*.20+20*S(x/118+.4)+9*S(x/52+1.2)) for x in np.linspace(-20, 1100, 160)]; e = P4.eau
    return s+e(b(52), JO)+e(b(12), '#a9cdf2')+e(b(0), CR)+e(b(-26), CI3)+e(b(-66), CI2)+e(b(-104), CR)+e(b(-118), CI1)+e(b(-176), BL)
def A2(j):
    s = sol_()+rocher_haut()+couche_(742, 712, .150)+debout(300, 716, .155, .55, .95)
    L = [(650, 400, .62, -52, .1), (560, 520, .72, -70, .5)] if not j else [(650, 372, .66, -40, .1), (470, 250, .82, -28, .4), (196, 170, 1.0, -62, 0), (820, 170, .74, 8, .2), (500, 520, .92, -74, .5), (120, 470, 1.15, -80, .1), (330, 380, .70, -58, .7), (640, 130, .60, -12, .6), (930, 860, 1.15, 150, .2), (520, 930, 1.35, -118, .0), (130, 1010, 1.75, -100, .3), (760, 1130, 1.95, 172, .1), (330, 1240, 2.0, -140, .5), (1010, 1290, 1.6, 140, .4), (60, 720, .95, -86, .6), (960, 60, .7, 24, .4)]
    s += ''.join(dessus_(x-70-60*k, y+110+70*k, k*.62, a, f, JF) for x, y, k, a, f in L if y > 300)
    return s+''.join(dessus_(*q) for q in L)


def A3(j):
    """Cinq coups, cinq ombres. Le ciel reste hors du cadre."""
    s = fond(JA)+rocher_haut()
    L = [(560, 420, 1.65, -58, .1)] if not j else [(560, 420, 1.65, -58, .1), (250, 240, 2.05, -36, .35), (820, 180, 1.45, 14, .2), (150, 860, 2.3, -96, .15), (600, 1130, 2.7, -150, .25)]
    s += ''.join(dessus_(*q, JF) for q in L)
    return s+couche_(742, 712, .160, '#a86600')+debout(320, 716, .165, .55, .95)


ID = [('A1 · le contre-jour', A1), ('A2 · au-dessus des oiseaux', A2), ('A3 · les cinq ombres', A3)]
def dessine(k): k = int(round(k)); return ID[k//2][1](k % 2)
if __name__ == '__main__':
    rendre(dessine, OUT, 0, 0, instants=range(6))
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 32); w, h, m = 800, 1007, 26; im = Image.new('RGB', (3*w+4*m, 2*(h+64)+m), '#f4efe6'); d = ImageDraw.Draw(im)
    for i, (n, _) in enumerate(ID):
        for j in (0, 1): x, y = m+i*(w+m), j*(h+64); im.paste(Image.open(f'{OUT}/{15*(2*i+j):04}.jpg').resize((w, h), Image.LANCZOS), (x, y+60)); d.text((x, y+14), '« encore quatre fois »' if j else n+' · « il tire »', font=f, fill='#241e21')
    im.save('out/envoi/coups-de-feu-oiseaux-3-compos.jpg', quality=91)
