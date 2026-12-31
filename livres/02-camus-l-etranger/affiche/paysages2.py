"""Livre 2 · essai, suite de paysages.py : la mer redessinée, les plans 1, 2, 12 et 16 (images fixes, à juger).
PYTHONPATH=outils python3 …/paysages2.py"""
from paysages import *
import paysages as PA
OUT = 'out/camus-paysages2'
OR = '#ffd873'


def mer(y0, y1, X, W=150, n=9, seed=3):
    """Des lames superposées, serrées à l'horizon, larges devant ; seules les crêtes sous le soleil s'allument."""
    r = random.Random(seed); T = ['#123f78', '#17508f', '#1b5ca4', BL]; s = carre(-10, y0, 1100, y1-y0+40, T[0])
    for i in range(n):
        u = i/(n-1); y = y0+8+(y1-y0)*u**1.55; a = mix(1.5, 15, u); L = mix(70, 250, u); f = r.uniform(0, 6)
        w = lambda x: y-a*(abs(S(math.pi*(x+f*40)/L))**.75)*1.6+a*.5*S(x/L*1.3+f)                              # des creux ronds, des crêtes pointues à l'envers : une vraie lame
        xs = np.linspace(-10, 1090, 260); P = [(x, w(x)) for x in xs]
        s += p(poly(P+[(1090, y1+40), (-10, y1+40)]), T[1+(i % 3)])
        l = W*mix(1., .55, u)*(.8+.3*S(i*2.1)); e = mix(3, 9, u)
        for x0, x1, c in ((X-l, X+l, JA),)+(((X-l*2.5, X-l*1.35, CI3), (X+l*1.35, X+l*2.3, CI3)) if i > 1 else ()):
            q = [(x, w(x)) for x in np.linspace(x0, x1, 60)]; g_ = lambda v: e*(1-abs(2*v-1)**2.2); s += p(poly(q+[(x, z+g_(k/59)) for k, (x, z) in list(enumerate(q))[::-1]]), c)
    return s
def rivage(P, pas=92):
    """Le bord de l'eau : une dentelle d'écume, le sable mouillé, le sable."""
    c = trait(P); A = np.array(c); d = np.r_[0, np.cumsum(np.hypot(*np.diff(A, axis=0).T))]; X_ = np.linspace(0, d[-1], 420); x = np.interp(X_, d, A[:, 0]); y = np.interp(X_, d, A[:, 1])
    f = lambda h, a, ph: p(poly([(m, n+h-a*abs(math.sin(math.pi*q/pas+ph))) for m, n, q in zip(x, y, X_)]+[(1100, 1420), (-20, 1420)]), '{c}')
    return f(-16, 13, .4).format(c='#a9cdf2')+f(0, 12, 0).format(c=CR)+f(17, 9, .9).format(c=JO)+courbe([(a, b+48) for a, b in P], JA)


# ------------------------------------------------------------ 12
def coeur(x, y, k):
    q = [(16*math.sin(a)**3, -(13*C(a)-5*C(2*a)-2*C(3*a)-C(4*a))) for a in np.linspace(0, 2*math.pi, 90)]
    f = lambda dy: poly([(x+a*k, y+b*k*.50+dy) for a, b in q]); return p(f(4), 'none', '#ffd873', 13)+p(f(0), 'none', JF, 11)
def pin(x, y, k):
    """Un pin parasol à contre-jour, un filet de soleil sous les branches."""
    b = lambda dx, dy, w, h: p(poly(lissage([(dx-w, dy, 1), (dx-w*.86, dy-h*.62), (dx-w*.45, dy-h*.95), (dx, dy-h), (dx+w*.5, dy-h*.9), (dx+w*.9, dy-h*.5), (dx+w, dy, 1), (dx+w*.4, dy+h*.16), (dx-w*.5, dy+h*.14)], 8)), N1)+tr(f'M{dx-w*.2:.0f} {dy+h*.13:.0f}Q{dx+w*.5:.0f} {dy+h*.18:.0f} {dx+w-3:.0f} {dy:.0f}', JA, 6)
    return g(f'translate({x} {y}) scale({k})', tr('M-6 60Q4 -90 26 -178M10 -70Q-20 -120 -64 -146M14 -96Q50 -130 92 -140', N1, 17)+b(-66, -140, 96, 62)+b(96, -138, 84, 54)+b(20, -182, 124, 84))
def plan12_():
    X, Y, R = 540, 400, 158; s = ciel(X, Y, R)+nuage(70, 180, 360)+nuage(660, 230, 380)+nuage(720, 330, 220, '#a9cdf2')
    s += p(poly(lissage([(-20, 470, 1), (110, 440), (230, 478), (350, 536, 1), (-20, 536, 1)], 12)), '#2a64a8')
    r = random.Random(6)
    for i in range(26): x = r.uniform(0, 230); y = r.uniform(476+x*.06, 528); s += carre(round(x), round(y), 12, 10, CR)+carre(round(x)+7, round(y), 5, 10, '#a9cdf2')
    s += mer(530, 720, X, 140, 8)
    for x, y, k in ((772, 566, .8), (838, 556, .55)): s += g(f'translate({x} {y}) scale({k})', p('M4 -86C40 -50 46 -20 44 -8H4Z', CR)+p('M-3 -72C-22 -44 -28 -22 -28 -8H-3Z', '#a9cdf2')+p('M-34 -4H48L36 10H-24Z', N1))
    s += rivage([(-20, 690), (240, 742), (540, 758), (840, 742), (1100, 690)])
    # la crique : deux bras de falaise, un pin de chaque côté
    F_ = p('M-20 470L60 500L120 560L176 640L150 700L226 772L150 800L-20 830Z', N2)+p('M60 500L120 560L176 640L150 700L226 772L196 780L112 700L128 640L84 566Z', JA)+p('M-20 560L50 620L40 700L96 790L-20 830Z', N1)
    s += pin(66, 512, 1.05)+g('translate(1080 0) scale(-1 1)', pin(50, 512, .86))+deux(F_)
    s += coeur(540, 868, 15.5)
    s += bonhomme(500, 884, .135, 2.2, None, 1.2, .16)
    M = p('M-20 -118Q0 -132 20 -118L30 -60L44 0H-44L-30 -60Z', CR)
    s += g('translate(742 806) scale(.92)', g('matrix(1 0 -.4 -.9 0 0)', p('M-26 0L-14 -96L14 -96L26 0Z', JF))+p('M-9 -26L-7 2H0L1 -26ZM5 -26L8 2H15L13 -26Z', INK)+p('M-13 -74Q0 -80 13 -74L11 -52L24 -20H-24L-11 -52Z', CR)+tr('M12 -70L22 -44', INK, 6)+el(0, -90, 10, 12, INK)+p('M-8 -98Q12 -112 14 -84L20 -66L6 -78Z', INK))
    s += courbe([(-20, 1250), (300, 1180), (620, 1225), (1100, 1330)], JO)+courbe([(-20, 1340), (320, 1270), (700, 1325), (1100, 1410)], JF)
    return s


# ------------------------------------------------------------ 1 et 2
NU = {CR: '#3a6299', PAP: '#2c5185', SAB: '#1f3d68', OMB_: '#18325a', BL: '#0c1d38', BF: '#0f2444', JA: '#132f57', JO: '#10284b', JF: '#0d2140', '#2a64a8': '#12294c', OR: '#3f6ea8', N1: '#050d1b', N2: '#081427', INK: '#040a15', '#2576cb': '#0e213f', CI1: '#112747', CI2: '#142e53'}
def plan1_(jour):
    X, Y, R = 540, 392, 168; KA, YA = .56, 604; s = ciel(X, Y, R) if jour else fond(BL)+''.join(el(540, 520, a, a, c) for a, c in ((640, '#2576cb'), (440, CI1), (270, CI2)))
    if jour: s += nuage(40, 200, 330)+nuage(710, 160, 380)
    s += crete([(-20, 500), (170, 452), (360, 500), (540, 476), (720, 500), (910, 452), (1100, 500)], '#2a64a8', 4)+crete([(-20, 560), (260, 530), (540, 552), (820, 530), (1100, 560)], BF, 4)
    s += crete([(-20, 700), (260, 632), (540, 598), (820, 632), (1100, 700)], JO, 5)+asile(KA, YA)+courbe([(-20, 760), (260, 690), (540, 660), (820, 690), (1100, 760)], JA)
    s += p('M524 604H556C566 700 640 900 800 1420H280C440 900 514 700 524 604Z', OR if jour else JO)
    c, ci = INK, CR; q = ''; P = [(540-400/z, 640+560/z, .86/z) for z in (1., 1.5, 2.25)]; T = []
    for x, y, h in P:
        a, b = poteau(x, y, h, c, ci, 940); q = a+q; T.append(b)
        if jour: q = p(f'M{x-12*h:.1f} {y}L{x-120*h:.1f} {y+330*h:.1f}h{18*h:.1f}L{x+12*h:.1f} {y}Z', JF)+q
    T = [[(a-330, b-300) for a, b in T[0]]]+T+[[(540-64*KA, YA+(462+7*i-664)*KA) for i in range(4)]]
    for A_, B_ in zip(T, T[1:]): q += ''.join(fl(a, b, c if jour else OR, max(1.8, 4.6*(abs(b[0]-a[0])/300)**.5)) for a, b in zip(A_, B_))
    s += deux(q)
    s += deux(courbe([(-20, 1040), (90, 1080), (190, 1190), (290, 1430)], N1)+agave(70, 1086, 1.05, N1, seed=2)+agave(196, 1212, .8, N1, seed=9))
    if not jour:
        for a, b in sorted(NU.items(), key=lambda v: v[0]): s = s.replace(f'"{a}"', f'"@{b[1:]}"')
        s = s.replace('"@', '"#'); st = ''.join(el(round(x), round(y*.78), a*.9, a*.9, k) for x, y, a, k in ETO); i = s.index('<path', s.index('<ellipse')); s = s[:i]+deux(st)+s[i:]
        # la seule lumière : la fenêtre, et ce qu'elle pose sur la route
        yl = YA+(550-664)*KA; s += p('M530 608H550L604 872Q606 906 540 906T476 872Z', '#6f5a33')+p('M534 608H546L578 868Q578 890 540 890T502 868Z', '#a37a26')+el(540, yl, 44, 44, JA, op=.14)+el(540, yl, 27, 27, JA, op=.22)+g(f'translate(540 {YA}) scale({KA}) translate(-540 -664)', carre(521, 521, 38, 55, OR)+carre(527, 527, 26, 43, JA)+tr('M540 527V570M527 547H553', JF, 2.6))
        return s+g('translate(540 880) scale(.17)', homme().replace('#1b2f52', '#3f6ea8'))
    return s+lui(540, 880, .18, .0, .9)


ID = [('1', lambda: plan1_(0), 1.0), ('2', lambda: plan1_(1), 3.2), ('12', plan12_, 24.6), ('16', plage, 37.3333)]
def plage16():
    """Le 16 de paysages.py, avec la nouvelle mer."""
    s = plage(); a = s.index(carre(-10, 560, 1100, 400, BF)); b = s.index(courbe([(x, y-14*(1.3-x/1100)) for x, y in [(-20, 900), (180, 850), (420, 800), (640, 770), (860, 742), (1100, 730)]], CR)); c = s.index('<path d="M700.0 800.0'); return s[:a]+mer(560, 860, 540, 160, 10)+rivage([(-20, 900), (180, 850), (420, 800), (640, 770), (860, 742), (1100, 730)])+s[c:]
ID[3] = ('16', plage16, 37.3333)
def dessine(k): return ID[int(round(k))][1]()
if __name__ == '__main__':
    rendre(dessine, OUT, 0, 0, instants=range(len(ID)))
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 32); w, h, m = 700, 881, 26; im = Image.new('RGB', (4*w+5*m, 2*(h+64)+m), '#f4efe6'); d = ImageDraw.Draw(im)
    for i, (n, _, t) in enumerate(ID):
        for j in (0, 1): x, y = m+i*(w+m), j*(h+64); im.paste(Image.open(f'{OUT}/{15*i:04}.jpg' if j else f'out/camus-episode/{round(t*15):04}.jpg').resize((w, h), Image.LANCZOS), (x, y+60)); d.text((x, y+14), f'plan {n} · '+('essai' if j else "aujourd'hui"), font=f, fill='#241e21')
    im.save('out/envoi/paysages-essai-2.jpg', quality=91)
