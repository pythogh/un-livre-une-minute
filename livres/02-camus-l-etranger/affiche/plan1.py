"""Livre 2 · plans 1 et 2, trois idées nouvelles, sol uni, ni cercle ni quadrillage (images fixes, à choisir).
A : l'ombre de la ville sur la place, celle du minaret pour aiguille. B : la place vue du ciel, entre les terrasses. C : les arcades du bord de mer.
PYTHONPATH=outils python3 …/plan1.py"""
from lot27 import *
import lot20 as L20, lot3 as L3
from lot20 import ar, fen, palmier, pot, pigeon, chat, lierre, linge, derriere, facades, mur, balcon, OMB_
OUT = 'out/camus-plan1'
T0 = 2.6
def lui(x, y, k, sx, lo, om=INK):
    """Meursault et son télégramme, comme en ligne. sx, lo : l'ombre, vers la droite et vers nous."""
    kw = dict(t=T0, mar=(16, -346), mav=(MAIN[0], MAIN[1]), tete=-9, main_av=False); T_ = 'translate(-148 -504) rotate(-9)'
    o = homme(vide=INK, **kw)+g(T_, p('M-54 -95H54V55H-54Z', INK)); return g(f'translate({x} {y}) scale({k})', ombre(o, sx, lo, om)+homme(**kw)+g(T_, L3.TELEGRAMME())+PINCE)


# ------------------------------------------------------------ A
def ville_seule():
    s = L20.ville(1); i = s.index(carre(-200, 638, 1500, 1100, JA)); return s[:i], ''.join(pot(x-20, 646, k_, h) for x, k_, h in ((122, .62, 1.), (246, .52, .8), (874, .52, .8), (998, .62, 1.), (454, .5, 1.), (666, .5, 1.)))
def ombre_ville(sx):
    """La silhouette des toits, couchée sur la place ; le minaret va jusqu'à lui."""
    P = [(-400, 0), (-400, 190), (-60, 190), (-60, 232), (60, 232), (60, 200), (168, 200), (168, 262)]+[(218-46*C(a), 262+50*S(a)) for a in np.linspace(0, math.pi, 14)]+[(268, 262), (268, 226), (372, 226), (372, 252), (500, 252), (500, 296), (522, 296), (522, 430), (514, 430), (514, 442), (529, 442), (529, 486), (526, 490), (538, 522), (541, 548), (544, 522), (556, 490), (553, 486), (553, 442), (570, 442), (570, 430), (562, 430), (562, 296), (584, 296), (584, 262), (690, 262), (690, 218), (800, 218), (800, 244), (906, 244), (906, 214), (1010, 214), (1010, 250), (1120, 250), (1120, 190), (1500, 190), (1500, 0)]
    return p(poly([(x+sx*y, 646+y) for x, y in P]), JF)
def A(j):
    h, pots = ville_seule(); sx, sol = ((-.44, 748), (.40, 330))[j]
    return fond(BL)+el(sol, 206, 112, 112, JA)+h+carre(-200, 638, 1500, 1100, JA)+ombre_ville(sx)+carre(-200, 638, 1500, 8, JO)+pots+lui(((300, 1212), (770, 1212))[j][0] if 0 else 540, 1236, .40, sx*1.0, .30 if 0 else .34)


# ------------------------------------------------------------ B
def terrasse(x, y, w, h, m, c=CR, q=''):
    """Une maison vue de haut : la terrasse et son rebord, puis le mur qu'on voit de face (m : sa hauteur)."""
    s = carre(x, y+h, w, m, SAB)+carre(x, y+h, w, 7, OMB_)+carre(x+w-18, y+h, 18, m, OMB_)+carre(x, y, w, h, CR)+carre(x+13, y+13, w-26, h-26, OMB_)+carre(x+26, y+30, w-39, h-43, {CR: PAP}.get(c, c))+tr(f'M{x+w} {y}V{y+h+m}M{x} {y+h}H{x+w}', OMB_, 3)
    return s+q
def coupole(x, y, r, c=CR): return el(x+r*.25, y+r*.3, r*1.12, r*1.0, OMB_)+el(x, y, r, r, c)+p(f'M{x+r*.35:.1f} {y-r*.94:.1f}A{r} {r} 0 0 1 {x-r*.5:.1f} {y+r*.87:.1f}A{r*1.25:.1f} {r*1.25:.1f} 0 0 0 {x+r*.35:.1f} {y-r*.94:.1f}Z', SAB if c == CR else BF)+el(x-r*.1, y-r*.1, 6, 6, BL if c == CR else CR)
def palme(x, y, r, t=0): return ''.join(p(f'M{x} {y}Q{x+r*.5*C(a)-r*.17*S(a):.1f} {y+r*.5*S(a)+r*.17*C(a):.1f} {x+r*C(a):.1f} {y+r*S(a):.1f}Q{x+r*.5*C(a)+r*.17*S(a):.1f} {y+r*.5*S(a)-r*.17*C(a):.1f} {x} {y}Z', BL if i % 2 else BF) for i, a in enumerate(np.linspace(0, 2*math.pi, 12)[:-1]))+el(x, y, 6, 6, OMB_)
def seche(x, y, w): return tr(f'M{x} {y}H{x+w}', BF, 3)+''.join(carre(x+a, y, b, c, d) for a, b, c, d in ((10, 24, 26, BL), (42, 18, 34, CR), (68, 28, 24, BL)) if a+b < w)
def B(j):
    """La place vue du ciel. L'ombre des maisons coupe la place en deux ; elle passe d'un côté à l'autre."""
    s = fond(JA); d = (1, -1)[j]
    bord = [(196, 250), (196, 1130), (884, 1130), (884, 250)]
    s += p(poly([(196, 230), (470, 330), (470, 470), (392, 500), (392, 660), (478, 700), (478, 860), (430, 900), (430, 1200), (196, 1200)]) if d > 0 else poly([(884, 230), (640, 330), (640, 440), (700, 470), (700, 640), (634, 690), (634, 850), (680, 890), (680, 1200), (884, 1200)]), JF)
    s += lui(552, 800, .25, (1.25, -1.25)[j], .42)
    m = 74
    # en haut, les façades nous regardent
    s += terrasse(-60, -80, 256, 230, m)+terrasse(196, -60, 210, 214, m+22, SAB if 0 else CR, coupole(300, 46, 62, BL))+terrasse(406, -90, 236, 210, m+44, SAB)+terrasse(642, -60, 226, 226, m+10, CR, seche(690, 60, 120))+terrasse(868, -90, 280, 260, m)
    for x, y, w in ((262, 188, 30), (330, 188, 30), (690, 188, 26), (800, 188, 26)): s += ar(x-4, y-6, w+8, 50, CR)+ar(x, y, w, 40, BL)
    s += carre(490, 176, 68, 108-20, CR)+carre(498, 184, 52, 80, BL)+tr('M524 184V264', BF, 4)+carre(484, 264, 80, 8, CR)+''.join(p(f'M{x} 134l8 8l-8 8l-8 -8Z', BL) for x in range(424, 640, 22))
    # à gauche, à droite et en bas, on ne voit que les terrasses
    s += terrasse(-60, 224, 236, 250, 40, CR, palme(60, 340, 66))+terrasse(-60, 520, 256, 214, 40, SAB, seche(20, 610, 120))+terrasse(-60, 780, 214, 236, 40, CR, coupole(56, 900, 56, BL))+terrasse(-60, 1062, 256, 340, 0)
    s += terrasse(884, 244, 260, 200, 40, SAB, seche(926, 330, 110))+terrasse(904, 490, 240, 252, 40, CR, coupole(1010, 610, 64))+terrasse(884, 790, 260, 220, 40)+terrasse(904, 1056, 240, 340, 0, CR, palme(1010, 1190, 74))
    s += terrasse(196, 1176, 230, 260, 0, CR, seche(236, 1260, 120))+terrasse(426, 1200, 250, 260, 0, SAB, pigeon(520, 1206, 1, .9)+pigeon(556, 1206, -1, .8))+terrasse(676, 1170, 228, 260, 0)
    for x, y in ((930, 860), (30, 1160)): s += carre(x+10, y+12, 74, 74, OMB_)+carre(x, y, 74, 74, CR)+carre(x, y+50, 74, 34, PAP)+carre(x+24, y+50, 26, 34, BL)
    s += palme(238, 1040, 60)+palme(842, 400, 54)+g('translate(690 1172) scale(.7)', chat(0, 0, 1))
    return s


# ------------------------------------------------------------ C
def C_(j):
    """Les arcades : dedans l'ombre, dehors la mer. Le soleil passe d'une arche à l'autre, la lumière tourne au sol."""
    NOIRB = '#0f2747'; xs = (-150, 210, 570+0, 930); w, h = 300, 560; X = [-120, 390-0, 900]; X = [-130, 370, 870]; w = 340
    s = fond(BL)+el((742, 338)[j] if 0 else (650, 430)[j], (300, 250)[j], 104, 104, JA)
    s += carre(-10, 560, 1100, 150, BF)+''.join(tr(f'M{x} {y}h{l}', MER, 5) for x, y, l in ((410, 590, 60), (520, 612, 90), (440, 640, 50), (610, 650, 70), (60, 600, 80), (20, 640, 60), (120, 660, 50), (930, 596, 70), (900, 636, 90), (1010, 660, 60), (560, 676, 40)))
    s += g('translate(150 560) scale(1.1)', p('M-34 0H34L24 14H-24Z', CR)+p('M-2 -6V-74L-32 -6ZM4 -6V-60L28 -6Z', CR))+oiseaux(1.2, [(930, 300, .5), (985, 270, .4)], 1, 30, CR)
    # le parapet blanc, puis le sol à l'ombre
    s += carre(-10, 700, 1100, 150, SAB)+carre(-10, 690, 1100, 24, CR)+carre(-10, 714, 1100, 8, OMB_)+''.join(p(f'M{x} 800l9 9l-9 9l-9 -9Z', BL) for x in range(6, 1090, 24))+carre(-10, 836, 1100, 14, OMB_)
    s += carre(-10, 850, 1100, 560, JF)
    d = (-.62, .62)[j]; Q = ''
    for x in X:                                                 # la lumière des arches, couchée par terre
        P = [(x, 0), (x, 300)]+[(x+w/2-w/2*C(a), 300+150*S(a)) for a in np.linspace(0, math.pi, 24)]+[(x+w, 300), (x+w, 0)]; Q += p(poly([(u+d*v, 850+v) for u, v in P]), JA)
    s += Q
    # le mur percé
    M = 'M-10 -10H1090V850H-10Z'+''.join(f'M{x} 850V{330}A{w/2} {w/2} 0 0 1 {x+w} 330V850Z' for x in X)
    e = 26*(1 if d < 0 else -1)
    s += clip('M-10 -10H1090V850H-10Z', f'<path d="{M}" fill="{CR}" fill-rule="evenodd" transform="translate({e} 0)"/>'.replace('M-10 -10H1090V850H-10Z', 'M-60 -10H1140V850H-60Z'))+f'<path d="{M}" fill="{NOIRB}" fill-rule="evenodd"/>'
    s += ''.join(f'<path d="M{x-22} 850V330A{w/2+22} {w/2+22} 0 0 1 {x+w+22} 330V850" fill="none" stroke="#1c4073" stroke-width="10"/>' for x in X)+''.join(carre(x, 640, 160, 14, '#1c4073')+carre(x, 836, 160, 14, '#1c4073')+''.join(p(f'M{x+a} 742l13 13l-13 13l-13 -13Z', '#2c568a') for a in (44, 80, 116)) for x in (210, 710))
    s += carre(-10, 60, 1100, 10, '#1c4073')+''.join(p(f'M{x} 92l11 11l-11 11l-11 -11Z', '#1c4073') for x in range(12, 1090, 32))+''.join(tr(f'M{x} -10V34', INK, 5)+p(f'M{x-20} 34h40l10 44h-60Z', JA if 0 else '#2c568a') for x in ())
    return s+lui(540, 1000, .46, d*1.0, .62)


ID = [('A', A), ('B', B), ('C', C_)]
def dessine(k): k = int(round(k)); return ID[k//2][1](k % 2)
if __name__ == '__main__':
    rendre(dessine, OUT, 0, 0, instants=range(6))
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 32); w, h, m = 760, 957, 26; im = Image.new('RGB', (3*w+4*m, 2*(h+64)+m), '#f4efe6'); d = ImageDraw.Draw(im)
    for i, nom in enumerate(('A · l’ombre du minaret', 'B · la place vue du ciel', 'C · les arcades sur la mer')):
        for j in (0, 1): x, y = m+i*(w+m), j*(h+64); im.paste(Image.open(f'{OUT}/{15*(2*i+j):04}.jpg').resize((w, h), Image.LANCZOS), (x, y+60)); d.text((x, y+14), '« Ou peut-être hier »' if j else nom, font=f, fill='#241e21')
    im.save('out/envoi/plan-1-trois-idees.jpg', quality=91)
