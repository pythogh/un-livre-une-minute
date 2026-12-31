"""Livre 2 · essai : trois nouveaux dessins de Meursault, une masse noire à la forme forte et un seul accent bleu (images fixes, à choisir).
Debout, de profil vers la gauche, pieds en (0, 0), environ 700 de haut.   PYTHONPATH=outils python3 …/meursault.py"""
from plan1d import *
import plan1d as PD, lot3 as L3
from shapely.geometry import Polygon as Pg
from shapely.affinity import translate as TL
from shapely.ops import unary_union as UU
OUT = 'out/camus-meursault'; NO_ = '#1c1719'; GR = '#4a4146'
def F(*P): return Pg(lissage(list(P), 12)).buffer(0)
def dd(G_):
    G_ = [G_] if G_.geom_type == 'Polygon' else list(getattr(G_, 'geoms', []))
    return ''.join('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in r.coords)+'Z' for a in G_ if a.geom_type == 'Polygon' for r in (a.exterior, *a.interiors))
def filet(G_, c, e=9, dy=5):
    """Le filet de lumière : la forme, moins la même décalée vers la gauche."""
    R = G_.buffer(-2).difference(TL(G_, -e, dy)); R = UU([a for a in (R.geoms if hasattr(R, 'geoms') else [R]) if a.area > 160]); return p(dd(R), c)
def tete(cheveux=0):
    """Un profil net : front, nez droit, menton ; cheveux plaqués en arrière."""
    return F((-26, -718), (10, -724), (46, -704), (60, -660), (54, -616), (38, -590, 1), (36, -556, 1), (-22, -556, 1), (-18, -584), (-40, -582), (-50, -594), (-48, -610), (-51, -622), (-52, -633, 1), (-71, -643, 1), (-52, -678), (-66, -694), (-58, -712), (-40, -708))
MECHES = tr('M-40 -699Q4 -712 40 -688M-22 -686Q10 -696 38 -676', BL, 5)
def jambes(l=1.):
    """Un pantalon large, droit, qui casse sur la chaussure."""
    a = F((-62, -350, 1), (66, -350, 1), (72, -200), (64, -16, 1), (-8, -16, 1), (-2, -190), (-6, -250), (-22, -190), (-34, -16, 1), (-100, -16, 1), (-84, -200))
    s = lambda x: F((x-6, -22, 1), (x+58, -22, 1), (x+62, 0, 1), (x-56, 0, 1), (x-52, -12), (x-26, -20))
    return UU([a, s(-88), s(0)])
def manche(c=NO_, ep=30, poignet=CR, accent=None):
    """Le bras avant, plié, large ; une manchette claire, la main simple."""
    m = UU([Pg(lissage([(-14, -536), (30, -520), (34, -430), (14, -388), (-20, -386), (-128, -432, 1), (-114, -478, 1), (-30, -446), (-28, -500)], 10)).buffer(0)])
    main = F((-122, -478, 1), (-136, -434, 1), (-160, -440), (-180, -450), (-188, -462), (-166, -470), (-156, -486), (-140, -486))
    return p(dd(main), NO_)+p(dd(m), c)+p('M-114 -481L-129 -433L-144 -439L-129 -486Z', poignet), m
def papier(): return g('translate(-168 -512) rotate(-9) scale(1.18)', L3.TELEGRAMME())
def pouce(): return p(dd(F((-150, -484), (-178, -492), (-192, -484), (-182, -474), (-154, -466))), NO_)


def A(om=False):
    """Le costume noir du deuil, trop large ; cravate noire sur chemise claire, brassard bleu."""
    v = F((-30, -570, 1), (34, -572, 1), (78, -548), (96, -480), (92, -380), (104, -286, 1), (-84, -286, 1), (-74, -400), (-78, -490), (-58, -548)); j = jambes(); t = tete(); T_ = UU([v, j, t])
    if om: return T_
    m, mg = manche(); s = p(dd(j), NO_)+tr('M42 -300Q50 -160 40 -36', GR, 4)+p(dd(t), NO_)+p(dd(v), NO_)
    s += p('M-26 -574L36 -576L30 -556L-6 -548L-34 -556Z', CR)+p('M-34 -558L-6 -550L-48 -430L-66 -500Z', CR)+p('M-30 -552L-14 -550L-40 -466L-54 -480Z', NO_)
    s += tr('M-50 -424Q-60 -360 -58 -290', GR, 4)+el(-42, -390, 6, 6, BL)+el(-46, -346, 6, 6, BL)+filet(UU([v, j]), BL)+filet(t, BL, 7, 3)+MECHES
    return s+papier()+m+p('M-29 -500L31 -496L33 -452L-29 -460Z', BL)+tr('M30 -430Q14 -392 -20 -390L-108 -428M-20 -540Q-31 -500 -31 -448', GR, 4)+pouce()


def B(om=False):
    """L'employé d'Alger : grande chemise claire qui bouffe, bretelles bleues, pantalon noir très haut."""
    v = F((-26, -568, 1), (34, -570, 1), (74, -544), (94, -470), (88, -396), (62, -352, 1), (-58, -352, 1), (-80, -400), (-80, -486), (-56, -546)); j = UU([jambes(), F((-60, -392, 1), (66, -392, 1), (68, -340, 1), (-64, -340, 1))]); t = tete(); T_ = UU([v, j, t])
    if om: return T_
    m, _ = manche(CR); s = p(dd(t), NO_)+p(dd(v), CR)+p(dd(v.difference(TL(v, -26, 0))), SAB)+p(dd(j), NO_)
    s += p('M-26 -572L36 -574L32 -554L-4 -546L-32 -552Z', PAP)+p('M-30 -556L-12 -550L-34 -420L-54 -408L-58 -440Z', NO_)
    s += tr('M10 -566Q-14 -500 -22 -392', BL, 13)+tr('M46 -560Q70 -480 54 -392', BL, 13)+carre(-28, -396, 14, 16, JA)+carre(47, -396, 14, 16, JA)
    s += tr('M42 -330Q50 -160 40 -36', GR, 4)+filet(j, BL)+filet(t, BL, 7, 3)+MECHES
    return s+papier()+m+tr('M34 -470Q30 -400 0 -388Q-20 -386 -122 -430', SAB, 7)+tr('M-28 -500Q-30 -470 -30 -446', SAB, 5)+pouce()


def C_(om=False):
    """Une seule masse : veste longue et feutre, comme une affiche ; ruban et doublure bleus."""
    v = F((-30, -572, 1), (36, -574, 1), (92, -546), (114, -470), (112, -360), (134, -216, 1), (-104, -216, 1), (-88, -370), (-92, -490), (-66, -548)); j = jambes(); t = tete()
    h = UU([F((-52, -684, 1), (-46, -752), (-22, -776), (2, -764), (34, -774), (54, -748), (60, -684, 1)), F((-108, -676), (-60, -692), (6, -696), (70, -692), (108, -684), (100, -668), (40, -672), (-40, -668), (-96, -662))]); T_ = UU([v, j, t, h])
    if om: return T_
    m, _ = manche(); s = p(dd(j), NO_)+p(dd(t), NO_)+p(dd(v), NO_)+p('M-26 -574L38 -576L32 -556L-4 -546L-34 -554Z', CR)+p('M-34 -556L-6 -548L-46 -450L-68 -500Z', CR)+p('M-30 -550L-14 -548L-38 -482L-54 -490Z', BL)
    s += tr('M-48 -430Q-66 -340 -68 -220', GR, 4)+el(-38, -386, 7, 7, BL)+el(-46, -330, 7, 7, BL)+el(-52, -274, 7, 7, BL)+filet(UU([v, j]), BL, 12)+filet(t, BL, 7, 3)
    s += p(dd(h), NO_)+p('M-52 -712Q4 -720 59 -714L60 -690Q4 -697 -53 -688Z', BL)+filet(h, BL, 7, 4)
    return s+papier()+m+tr('M32 -440Q14 -392 -20 -390L-108 -428', GR, 4)+pouce()


def scene(i):
    if i == 0: return J(2)
    PD.lui, vieux = (lambda *a: ''), PD.lui; s = J(2); PD.lui = vieux; f = (A, B, C_)[i-1]; K = .80; X, Y = 566, 1150
    om = UU([f(True), Pg([(-226, -590), (-110, -608), (-94, -440), (-210, -420)]), Pg([(-130, -470), (0, -430), (0, -390), (-140, -434)])])
    return s+g(f'translate({X} {Y}) scale({K})', g('matrix(1 0 0 -.42 0 0)', p(dd(om), JF))+f())
ID = ["aujourd'hui", '1 · le costume du deuil', "2 · l'employé en bretelles", '3 · la veste et le feutre']
def dessine(k): return scene(int(round(k)))
if __name__ == '__main__':
    rendre(dessine, OUT, 0, 0, instants=range(4))
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 32); w, h, m = 760, 957, 26; im = Image.new('RGB', (4*w+5*m, h+64+m), '#f4efe6'); d = ImageDraw.Draw(im)
    for i, nom in enumerate(ID): x = m+i*(w+m); im.paste(Image.open(f'{OUT}/{15*i:04}.jpg').resize((w, h), Image.LANCZOS), (x, 60)); d.text((x, 14), nom, font=f, fill='#241e21')
    im.save('out/envoi/meursault-3-dessins.jpg', quality=91)
