"""Livre 2 · 20 et 21, quatre idées pour les cinq coups de feu (images fixes, à choisir). On ne voit jamais Meursault tirer.
A : les oiseaux s'envolent du rocher. B : le reflet du soleil se brise dans l'eau. C : cinq coups frappés à une porte, dressée sur la plage. D : cinq douilles dans le sable.
PYTHONPATH=outils python3 …/tirs.py"""
from lot30 import *
import lot30 as L30
OUT = 'out/camus-tirs'
LUM, CI1, CI2, CI3, OR = '#fffaec', '#2f7fd2', '#4a93dd', '#6faae6', '#ffd873'


# ------------------------------------------------------------ A
def plage_vide(t=41.1):
    h, a = G_.homme, G_.autre; G_.homme = lambda *q, **k: ''; G_.autre = lambda *q: ''
    try: s = G_.plage(t)
    finally: G_.homme, G_.autre = h, a
    for u, v in L23.APRES: s = s.replace(u, u+v)
    return re.sub(r'<ellipse cx="[-\d.]+" cy="(89[0-9]|90[0-9])" rx="11" ry="4.5"[^>]*/>', '', s)
def oiseau(x, y, k, a, f, c=INK):
    """Une aile en V plus ou moins ouvert ; f : battement, de -1 à 1."""
    h = -34*f; return g(f'translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({k:.2f})', p(f'M0 6C-14 {-6+h*.3:.0f} -38 {-16+h:.0f} -74 {4+h:.0f}C-46 {2+h*.8:.0f} -22 {8+h*.2:.0f} -9 14Q0 20 9 14C22 {8+h*.2:.0f} 46 {2+h*.8:.0f} 74 {4+h:.0f}C38 {-16+h:.0f} 14 {-6+h*.3:.0f} 0 6Z', c)+p('M-6 6Q0 -12 6 6L4 22H-4Z', c))
def A(j):
    s = plage_vide(); r = random.Random(21); q = ''
    if not j:
        for x, y, k, a, f in ((806, 300, .62, -14, .9), (872, 262, .55, 8, -.2), (760, 236, .5, -20, .5)): q += oiseau(x, y, k, a, f)
        return s+q
    for i in range(64):
        a = math.radians(r.uniform(150, 268)); d = 90+1040*r.random()**.8; x, y = 880+d*C(a)*.98, 420+d*S(a)*.62
        if y < 30 or y > 640 or x < -20: continue
        q += oiseau(x, y, .34+.75*(d/1100)*r.uniform(.6, 1.2), math.degrees(a)-215+r.uniform(-18, 18), r.uniform(-.5, 1))
    return s+q


# ------------------------------------------------------------ B
def B(j):
    """Le soleil se reflète dans l'eau calme. Chaque balle y fait des ronds, et le reflet part en morceaux."""
    HZ = 250; X, Y, R = 540, 590, 262; I = [(540, 560)] if not j else [(540, 560), (372, 452), (716, 486), (668, 742), (400, 716)]; r = random.Random(3)
    s = fond(BL)+el(540, HZ, 470, 200, '#2576cb')+el(540, HZ, 320, 136, CI1)+carre(-10, HZ, 1100, 1200, '#123f78')
    for i in range(9): u = i/9; y = HZ+20+(1130)*u**1.5; s += carre(-10, round(y), 1100, 1400, ('#154a86', '#17508f')[i % 2])
    n = 21
    for i in range(n):                                         # le reflet : des lames horizontales, serrées en haut, larges en bas
        v = -1+2*(i+.5)/n; y = Y+R*v; l = R*math.sqrt(max(0, 1-v*v)); h = mix(17, 25, i/n); pr = max(math.exp(-((y-b)/(70 if not j else 62))**2) for a, b in I)
        if not j: P = [(X-l*(1+.10*pr*S(i*2.3)), X+l*(1+.10*pr*S(i*1.7+1)))]
        else:
            P = []; c = X-l*1.25
            while c < X+l*1.25: w = r.uniform(26, 120)*(1.25-.75*pr); P.append((c, c+w)); c += w+r.uniform(10, 56)*(.35+pr)
        for a, b in P:
            o = 0 if not j else r.uniform(-34, 34)*pr; hh = h*(1 if not j else r.uniform(.45, .95)); s += p(f'M{a+o:.0f} {y:.0f}Q{(a+b)/2+o:.0f} {y-hh:.0f} {b+o:.0f} {y:.0f}Q{(a+b)/2+o:.0f} {y+hh:.0f} {a+o:.0f} {y:.0f}Z' if j else f'M{a+10:.0f} {y-h/2+1:.0f}H{b-10:.0f}Q{b+8:.0f} {y:.0f} {b-10:.0f} {y+h/2-1:.0f}H{a+10:.0f}Q{a-8:.0f} {y:.0f} {a+10:.0f} {y-h/2+1:.0f}Z', JA if (i+int(a)) % 5 or not j else OR)
    for m, (a, b) in enumerate(I):
        k = .72+.5*(b-300)/500
        for q, w, c in ((26, 8, CR), (66, 6, CR), (118, 4, CI3), (182, 3, CI3))[:4 if m < 2 else 3]: s += el(a, b, q*k, q*k*.36, 'none', c, w)
        s += p(f'M{a-9*k:.0f} {b}Q{a-3*k:.0f} {b-40*k:.0f} {a} {b-92*k:.0f}Q{a+3*k:.0f} {b-40*k:.0f} {a+9*k:.0f} {b}Z', CR)+el(a-10*k, b-70*k, 4*k, 5*k, CR)+el(a+12*k, b-54*k, 3.4*k, 4.4*k, CR)
    return s


# ------------------------------------------------------------ C
def tribunal_(): return carre(330, 300, 420, 640, '#123f7a')+el(540, 452, 118, 118, JA)+''.join(p(f'M{540-w} {y}H{540+w}V{y+30}H{540-w}Z', c) for w, y, c in ((92, 560, '#2f7fd2'), (108, 590, BL), (124, 620, '#2f7fd2'), (140, 650, BL), (156, 680, '#2f7fd2'), (172, 710, BL), (188, 740, '#2f7fd2'), (206, 770, BL), (224, 800, '#2f7fd2'), (240, 830, BL), (260, 860, '#2f7fd2')))+''.join(g(f'translate({x} {y}) scale({k})', p('M-34 60Q-36 8 -12 2H12Q36 8 34 60Z', INK)+el(0, -16, 15, 18, INK)+carre(-18, -38, 36, 11, INK)+p('M-6 4H6L9 34H-9Z', CR)) for x, y, k in ((486, 512, .82), (594, 512, .82), (540, 494, 1.)))
def choc(x, y, k): return g(f'translate({x} {y}) scale({k})', p('M0 -52L11 -17L46 -30L22 -3L54 14L18 18L22 54L0 26L-24 52L-20 18L-54 12L-22 -4L-44 -32L-11 -17Z', JA)+p('M0 -26L6 -8L24 -14L11 0L26 8L9 9L10 27L0 13L-12 26L-10 9L-27 6L-11 -2L-22 -16L-6 -8Z', CR))
def Cc(j):
    HZ = 640; s = fond(BL)+el(540, 300, 640, 640, '#2576cb')+el(540, 300, 440, 440, CI1)+el(540, 300, 300, 300, CI2)+carre(-10, HZ, 1100, 70, BF)+''.join(tr(f'M{x} {y}h{w}', '#2f7fd2', 4) for x, y, w in ((40, 662, 90), (190, 684, 60), (820, 660, 80), (930, 686, 110), (720, 690, 50)))
    s += carre(-10, 706, 1100, 700, JA)+carre(-10, 700, 1100, 12, CR)+carre(-10, 712, 1100, 22, JO)
    s += p('M318 944H762L900 1420H180Z', JF)
    s += carre(306, 270, 468, 680, CR)+carre(306, 270, 468, 16, PAP)+carre(330, 296, 420, 650, BN)+carre(290, 250, 500, 26, CR)+carre(296, 276, 488, 7, OMB_)
    pan = ''.join(carre(x, y, 150, h_, BF)+carre(x+12, y+12, 126, h_-24, '#2a6cb8') for x in (366, 564) for y, h_ in ((336, 250), (628, 270)))
    if not j: s += carre(334, 298, 412, 648, BL)+pan+el(716, 610, 13, 13, JA)+carre(296, 940, 488, 16, CR)+choc(540, 600, 1.5)
    else:
        s += clip('M332 298H748V944H332Z', tribunal_())+p('M332 298L210 246V1010L332 944Z', BL)+p('M210 246L196 250V1014L210 1010Z', '#0f3568')+p('M312 330L232 298V584L312 588ZM312 628L232 632V950L312 912Z', BF)+p('M304 344L240 320V572L304 576ZM304 642L240 646V930L304 900Z', '#2a6cb8')+el(228, 612, 8, 12, JA)+carre(326, 940, 458, 16, CR)
        s += p('M332 956H750L812 1420H270Z', '#17508f')+g('translate(540 1180) scale(.18)', g('matrix(1 0 0 -.7 0 0)', homme(vide=BN))+homme())
    return s


# ------------------------------------------------------------ D
def douille(x, y, a, k=1.): return g(f'translate({x} {y}) rotate({a}) scale({k})', p('M-26 -96H26V84H-26Z', JO)+p('M-26 -96H-8V84H-26Z', OR)+p('M10 -96H26V84H10Z', JF)+el(0, -96, 26, 10, '#7a4e00')+el(0, -96, 17, 6, INK)+p('M-32 80H32V98Q0 112 -32 98Z', JF)+p('M-32 80H-10V103Q-24 101 -32 98Z', JA)+p('M-26 66H26V74H-26Z', JF))
def ombre_d(x, y, a, k=1., dx=150, dy=66, c='#1a4b8c'):
    P = [(-26, -96), (26, -96), (32, 98), (-32, 98)]; r = math.radians(a); Q = [(x+k*(u*C(r)-v*S(r)), y+k*(u*S(r)+v*C(r))) for u, v in P]; return p(dd_(UU([TL(Pg(Q), dx*q, dy*q) for q in np.linspace(0, 1, 30)])), c)
dd_ = L30._dd
def D(j):
    """Le sable, aveuglant ; les douilles tombent une à une, leurs ombres bleues s'allongent. En haut, l'ombre de l'homme couché."""
    s = fond(LUM)+courbe_([(-20, 980), (300, 930), (700, 1010), (1100, 950)], PAP)+courbe_([(-20, 1180), (420, 1130), (1100, 1210)], SAB)
    L = [(400, 640, 74, 1.25)] if not j else [(400, 640, 74, 1.25), (690, 420, 18, 1.05), (240, 380, -40, 1.05), (760, 760, 112, 1.2), (520, 860, -14, 1.1)]
    s += ''.join(ombre_d(x, y, a, k, 62, 30) for x, y, a, k in L)
    s += ''.join(el(x-70*C(math.radians(a))+30, y+34, 8, 5, SAB) for x, y, a, k in L)
    return s+''.join(douille(x, y, a, k) for x, y, a, k in L)
def courbe_(P, c): return p(poly(lissage(P+[(1100, 1420, 1), (-20, 1420, 1)], 12)), c)


ID = [('A · les oiseaux', A), ('B · le reflet', B), ('C · la porte', Cc), ('D · les douilles', D)]
def dessine(k): k = int(round(k)); return ID[k//2][1](k % 2)
if __name__ == '__main__':
    rendre(dessine, OUT, 0, 0, instants=range(8))
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 32); w, h, m = 700, 881, 26; im = Image.new('RGB', (4*w+5*m, 2*(h+64)+m), '#f4efe6'); d = ImageDraw.Draw(im)
    for i, (n, _) in enumerate(ID):
        for j in (0, 1): x, y = m+i*(w+m), j*(h+64); im.paste(Image.open(f'{OUT}/{15*(2*i+j):04}.jpg').resize((w, h), Image.LANCZOS), (x, y+60)); d.text((x, y+14), '« encore quatre fois »' if j else n+' · « il tire »', font=f, fill='#241e21')
    im.save('out/envoi/coups-de-feu-4-idees.jpg', quality=91)
