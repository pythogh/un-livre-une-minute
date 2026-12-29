"""Livre 2 · plans 1 et 2, trois idées calmes et centrées (images fixes, à choisir).
G : du linge blanc et une robe noire ; le vent emporte la robe. H : une rue droite vers la mer, le soleil redescend. I : une barque vide s'éloigne.
PYTHONPATH=outils python3 …/plan1c.py"""
from plan1b import *
OUT = 'out/camus-plan1c'
def drap(x, y, w, h, v, c=CR):
    """Un drap qui pend au fil et se gonfle un peu."""
    n = 14; bas = [(x+w*i/n+v*18, y+h+9*S(i*1.5)) for i in range(n+1)]; s = p(poly([(x, y), (x+w, y)]+[(x+w+v*26*S(math.pi*u*.6), y+h*u) for u in np.linspace(.1, .95, 9)]+bas[::-1]+[(x+v*26*S(math.pi*u*.6), y+h*u) for u in np.linspace(.95, .1, 9)]), c)
    for u, l in ((.22, .82), (.47, .6), (.74, .88)): a = x+w*u; s += p(f'M{a} {y}Q{a+16+v*20:.0f} {y+h*l*.5:.0f} {a+6+v*16:.0f} {y+h*l:.0f}Q{a-8+v*12:.0f} {y+h*l*.5:.0f} {a} {y}Z', PAP if c == CR else '#4a4448')
    return s
def pince(x, y): return carre(x-5, y-14, 10, 30, JA)+carre(x-5, y-1, 10, 4, JF)
def robe(x, y, k, a=0, vole=0):
    """La robe noire d'une vieille femme : manches longues, petit col blanc."""
    v = 26*vole; q = p(poly(lissage([(-46, 0, 1), (-20, 6), (20, 6), (46, 0, 1), (112+v, 96-v), (150+2*v, 190-3*v, 1), (112+2*v, 206-2*v, 1), (58, 118), (50, 176), (74, 260), (112-v, 372, 1), (30-v, 388), (-60-v, 384), (-116-2*v, 366, 1), (-74, 260), (-50, 176), (-58, 118), (-108-v, 206+v, 1), (-148-v, 192+v, 1), (-108, 96)], 8)), INK)
    q += tr(f'M-30 190Q-44 280 {-66-v} 366M4 186Q6 280 {-4-v} 376M32 190Q44 270 {66-v} 368', '#4a4448', 5)+p('M-46 -2L-20 4L0 34L20 4L46 -2L28 -14H-28Z', CR)+tr('M-50 178H50', '#4a4448', 7)+''.join(el(0, b, 5, 5, CR) for b in (62, 92, 122))
    return g(f'translate({x} {y}) rotate({a}) scale({k})', q)
def G_1(j):
    s = fond(BL)+el(540, (400, 560)[j], 150, 150, JA)
    # la ville, basse, et le parapet de la terrasse
    r = random.Random(3); x = -30
    while x < 1100:
        w, h = r.choice((70, 90, 120)), r.uniform(40, 120); s += carre(round(x), round(760-h), w+2, 200, PAP if r.random() < .5 else SAB)+carre(round(x)+w-14, round(760-h), 16, 200, OMB_)+carre(round(x)-3, round(752-h), w+8, 9, CR)+''.join(carre(round(x)+a, round(782-h), 12, 20, BF) for a in range(14, w-26, 28)); x += w
    s += carre(-10, 760, 1100, 170, SAB)+carre(-10, 748, 1100, 24, CR)+carre(-10, 772, 1100, 8, OMB_)+carre(-10, 906, 1100, 26, OMB_)+carre(-10, 930, 1100, 480, JA)+carre(-10, 930, 1100, 8, JO)
    Y = 372; f = lambda a: Y+34*(1-((a-540)/470)**2)
    lo = (.50, .95)[j]                                        # les ombres viennent vers nous, le soleil est derrière
    om = lambda a, w, h: p(poly([(a, 1020), (a+w, 1020), (a+w+(a+w/2-540)*.28, 1020+h*lo), (a+(a+w/2-540)*.28, 1020+h*lo)]), JF)
    s += om(98, 190, 330)+om(792, 190, 330)+(om(478, 124, 300) if not j else '')+p(poly([(62, 1020), (78, 1020), (26, 1020+640*lo), (4, 1020+640*lo)]), JF)+p(poly([(1002, 1020), (1018, 1020), (1076, 1020+640*lo), (1054, 1020+640*lo)]), JF)
    s += carre(62, 330, 16, 690, INK)+carre(1002, 330, 16, 690, INK)+tr(f'M70 {f(70):.0f}Q540 {2*Y+68-f(70):.0f} 1010 {f(1010):.0f}', INK, 6)
    v = (.4, 1.)[j]; s += drap(98, f(193), 190, 386, v)+drap(792, f(887), 190, 386, v)+''.join(pince(a, f(a)-2) for a in (110, 276, 804, 970))
    s += robe(540, f(540)+4, .90) if not j else robe(620, 150, .66, 32, 1)
    s += pince(508, f(508))+pince(572, f(572))
    return s+lui(732, 1020, .52, -.10 if 0 else .12, lo*.62)


def rue(j):
    """Une rue droite : un point de fuite, les maisons de chaque côté, la mer au bout."""
    VX, VY, W, HC = 540, 610, 430, 560; Q = lambda sd, z, h: (VX+sd*W/z, VY+(HC-h)/z)
    sy = (250, 520)[j]; s = fond(BL)+el(VX, sy, 118, 118, JA)+carre(-10, VY-14, 1100, 60, BF)+''.join(tr(f'M{a} {b}h{l}', c, 4) for a, b, l, c in ((500, 606, 80, JA), (516, 618, 50, JA), (474, 612, 20, MER), (590, 620, 22, MER)))
    s += p(poly([Q(-1, 9, 0), Q(1, 9, 0), Q(1, .5, 0), Q(-1, .5, 0)]), JA)+p('M-10 700H1090V1400H-10Z', JA)
    r = random.Random(6); Zs = [.50, .86, 1.25, 1.75, 2.5, 3.6, 5.4, 9.0]
    for i in range(len(Zs)-2, -1, -1):
        for sd in (-1, 1):
            a, b = Zs[i], Zs[i+1]; H = (1180, 960, 1120, 900, 1080, 860, 1000)[i]*(1 if (i+(sd > 0)) % 2 else .94); c = (CR, PAP)[(i+(sd > 0)) % 2]; q = lambda z, h: Q(sd, z, h); fz = lambda u: 1/mix(1/a, 1/b, u) if 0 else mix(a, b, u)
            quad = lambda z0, z1, h0, h1, col: p(poly([q(z0, h0), q(z1, h0), q(z1, h1), q(z0, h1)]), col)
            s += quad(a, b, 0, H, c)+quad(a, b, H-34, H, CR if c == PAP else SAB)+quad(a, b, H-46, H-34, OMB_)+quad(a, b, 0, 70, SAB)
            e = Q(sd, b, 0)[0]; s += p(poly([q(b, 0), q(b, H), (q(b, H)[0]-sd*2, q(b, H)[1]), (q(b, 0)[0]-sd*2, q(b, 0)[1])]), OMB_)
            s += quad(fz(.30), fz(.62), 0, 330, CR if c == PAP else SAB)+quad(fz(.34), fz(.58), 0, 310, BL)+quad(fz(.455), fz(.465), 0, 310, BF)
            for h in (430, 700) if H > 880 else (430,):
                for u in (.14, .60):
                    s += quad(fz(u-.02), fz(u+.24), h-14, h, OMB_)+quad(fz(u+.05), fz(u+.17), h, h+150, BF)+quad(fz(u-.01), fz(u+.045), h, h+150, BL)+quad(fz(u+.175), fz(u+.23), h, h+150, BL)
    # des deux côtés le soleil de face laisse les murs en clair-obscur ; deux plantes débordent, un chat attend
    s += L20.lierre(-30, 96, 150, 5)+L20.lierre(960, 96, 150, 9)+pot(176, 1050, 1.5)+pot(904, 1050, 1.5)+g('translate(822 1000) scale(.95)', chat(0, 0, 1))
    return s+lui(540, 1010, .44, 0.02, (.34, .74)[j])


def I_1(j):
    """La barque vide : elle quitte le bord ; au jour, elle n'est plus qu'un point dans le soleil."""
    s = carre(-10, 430, 1100, 500, BF if j else BL)
    s = carre(-10, 430, 1100, 500, BF)
    r = random.Random(5)
    for i in range(46):
        y = 446+430*(i/46)**1.5; w = 16+90*((y-430)/430); x = r.uniform(-20, 1080); s += tr(f'M{x:.0f} {y:.0f}h{w:.0f}', BL, round(2.5+4*(y-430)/430, 1))
    s += p('M-10 800Q200 760 420 806T860 796T1100 780V1400H-10Z', CR)+p('M-10 824Q200 786 420 830T860 820T1100 806V1400H-10Z', JA)
    for x, y, k in ((90, 1040, 1.), (930, 1010, .9), (200, 1240, 1.2), (860, 1250, 1.3), (1010, 1160, 1.)): s += L20.touffe(x, y, k)
    def barque(x, y, k): return g(f'translate({x} {y}) scale({k})', p('M-150 -44Q-120 34 -70 40H78Q126 34 160 -58Q90 -26 0 -26T-150 -44Z', INK)+p('M-150 -44Q-90 -26 0 -26T160 -58L150 -36Q90 -8 0 -8T-140 -26Z', CR)+tr('M-60 -22V-4M40 -22V-4', JA, 11)+tr('M-30 -34L-120 26', JA, 8))
    sil = lambda x0, y0, n, w0, w1, c: ''.join(tr(f'M{540-(mix(w0, w1, u)*(.7+.3*S(i*2.3))):.0f} {mix(y0, 780, u**1.4):.0f}h{2*mix(w0, w1, u)*(.7+.3*S(i*2.3)):.0f}', c, round(mix(4, 12, u), 1)) for i, u in enumerate(np.linspace(0, 1, n)))
    if not j:
        s = nuit(s).replace('"#0b1c36"', '"#123158"').replace('"#0f2747"', '"#1f4473"'); s = fond(BN)+etoiles(70, 420)+el(540, 236, 104, 104, CR)+el(508, 206, 18, 18, PAP)+el(574, 262, 26, 26, PAP)+el(560, 190, 11, 11, PAP)+s+sil(0, 446, 13, 40, 120, '#8fb8ea')+barque(560, 716, 1.0)
        return s+lui(360, 1010, .44, -.32, .42, '#0a1830')
    s = fond(BL)+el(540, 330, 130, 130, JA)+s+sil(0, 446, 13, 60, 130, JA)+barque(546, 470, .20)
    return s+lui(360, 1010, .44, -.36, .60)


ID = [('G · la robe noire', G_1), ('H · la rue vers la mer', rue), ('I · la barque vide', I_1)]
def dessine(k): k = int(round(k)); return ID[k//2][1](k % 2)
if __name__ == '__main__':
    rendre(dessine, OUT, 0, 0, instants=range(6))
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 32); w, h, m = 760, 957, 26; im = Image.new('RGB', (3*w+4*m, 2*(h+64)+m), '#f4efe6'); d = ImageDraw.Draw(im)
    for i, (nom, _) in enumerate(ID):
        for j in (0, 1): x, y = m+i*(w+m), j*(h+64); im.paste(Image.open(f'{OUT}/{15*(2*i+j):04}.jpg').resize((w, h), Image.LANCZOS), (x, y+60)); d.text((x, y+14), '« Ou peut-être hier »' if j else nom, font=f, fill='#241e21')
    im.save('out/envoi/plan-1-idees-calmes.jpg', quality=91)
