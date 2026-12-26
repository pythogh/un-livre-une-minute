"""Ses choix : lanterne ronde (L2), pioche P3, soleil plus petit. Images fixes. python3 .../essai_soleil.py out/germinal-soleil"""
import choix as CX
from choix import *
from foule3000 import _terreau
import inspect
SR_ = {'grand': (262, 610), 'moyen': (182, 712), 'petit': (128, 770)}
def ciel_r(r, y):
    """Un soleil plus petit, plus près de l'horizon ; le ciel garde sa grande lumière, qui s'éteint vers les bords."""
    B = ((943, '#1a1409'), (773, '#2b200b'), (634, '#43320e'), (mix(r*1.6, 519, .62), '#624a12'), (mix(r*1.5, 424, .5), '#876617'), (r*1.36, '#b0851c'), (r*1.15, '#dcaa25')); s = fond('#120e07')
    for k, c in B: s += el(LX, round(mix(y, 640, min(1, (k-r)/600))), round(k), round(k), c)
    s += el(LX, y, r, r, BLANC)
    for a, b, l, e, c in ((-60, 150, 420, 26, '#1e170a'), (700, 236, 460, 30, '#2b200b'), (-90, 400, 330, 20, '#4b380f'), (800, 470, 330, 18, '#4b380f')): s += M.nuage(a, b, l, e, c)
    return s
_src = inspect.getsource(F3.plaine).replace('def plaine(t)', 'def plaine_l(t, PL)').replace('190*k', 'PL*k').replace('380*k', '2*PL*k').replace('190+u*190', 'PL+u*PL'); exec(_src, globals()); from foule3000 import _b2
def haut(q, x=560, lui=True):
    r, y = SR_[q]; ye = crete_(x)+4; s = ciel_r(r, y)+VO.loin_(0)+plaine_l(0, 190*(r/262)**.8)
    return s+(VO.ombre_homme(x, ye, H0, .06, 'casquette', 1.0)+marcheur(x, ye, H0, .06, 'casquette', NO, CR) if lui else '')
def rang():
    """Sept sur la crête, sept plus près, dans les intervalles : chacune est seule sur le ciel, on peut les compter."""
    r = random.Random(12); s = ''
    for av in (0, 1):
        for i in range(7): x = (-150 if not av else -42)+i*(228 if not av else 214)+r.uniform(-16, 16); s += pic(2, x, crete_(x)+(6 if not av else 104)+r.uniform(-3, 6), (1.22 if not av else 1.62)*r.uniform(.95, 1.08), r.uniform(-10, 10), CRE, '#1c150a' if not av else NO, .95, r.choice((1, -1)))
    return s
def s1(q): return _v(haut(q, 520), 1.25, 1040)+neige_(1)+bords()
def _v(s, z=.60, y=440): return fond('#120e07')+g(f'translate(540 {y}) scale({z}) translate(-540 -905)', s)
def s2(): return _v(haut('moyen')+masse_(0))+neige_(3)+bords()
def s3(): return _v(haut('moyen', lui=False)+rang()+_terreau(), .66, 500)+neige_(3)+bords()
def s4():
    m = .16; return _v(haut('moyen', lui=False)+rang()+_terreau(), .66, 500)+g(f'translate(540 1010) scale({m}) translate(-540 {-LY})', clip('M-10 -10H1090V1400H-10Z', s6(False)+ouate(1.)))+lueur_(540, 1010, 150, OR, .28)+neige_(3)+bords()
def lampe_r(x, y0, e, haut_):
    """La lanterne ronde, pendue ; sa lumière, en ronds, comme le soleil."""
    c = y0-37*e; return ''.join(el(x, c, r*e, r*e, q, op=o) for r, q, o in ((112, OR, .15), (76, JA_, .18), (46, CRE, .26)))+tr(f'M{x} {haut_}V{y0-96*e}', NO, 3.6)+g(f'translate({x} {y0}) scale({e})', LAMPS[1]())
def s6(b=True):
    a0, a1, b0, w, c0, c1 = F3._g7(); R = 94
    lum = ''.join(el(FX, FY+20, q, round(q*1.05), c, op=o) for q, c, o in ((240, JA_, .20), (170, JA_, .36)))+el(FX, FY+20, R, R*1.05, BLANC)+el(FX, FY+20, R, R*1.05, 'none', '#f8e08a', 9, .6)
    s = fond(NO)+g(f'translate(0 {DY})', a0+a1+lum+lampe_r(FX+6, round(FY-.92*500+142), 1.15, FY-.92*500)+b0+c0+lampe_r(548, 268, 1.75, 58)+equipage_ar(11.5)[0]+c1); return s+(bords() if b else '')
IM = [functools.partial(s1, 'grand'), functools.partial(s1, 'moyen'), functools.partial(s1, 'petit'), s2, s3, s4, s6]
if __name__ == '__main__':
    from PIL import ImageDraw, ImageFont
    o = sys.argv[1]; rendre(lambda t: (jaune(), IM[round(t)]())[1], o, 0, 7, instants=[int(x) for x in sys.argv[2:]] or range(7)); F = lambda n, b='': ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf', n); I = lambda i, w, h: Image.open(f'{o}/{i*15:04}.jpg').resize((w, h), Image.LANCZOS)
    for nom, L in (('tailles-du-soleil', ((0, 'S1', 'taille actuelle'), (1, 'S2', 'un tiers plus petit'), (2, 'S3', 'deux fois plus petit'))), ('suite', ((3, '2', '« Il va mener une grève »'), (4, '3', '« quatorze personnes vont en mourir »'), (5, '5', '« une mine l\'embauche »'), (6, '6', '« Au fond, … Catherine »')))):
        w, h = (600, 756) if len(L) == 3 else (490, 617); im = Image.new('RGB', (len(L)*(w+22)+22, h+72), '#f4efe4'); d = ImageDraw.Draw(im)
        for c, (i, n, t) in enumerate(L): x = 22+c*(w+22); im.paste(I(i, w, h), (x, 18)); d.text((x, h+30), n, '#111', F(24, '-Bold')); d.text((x+(46 if len(n) > 1 else 30), h+33), t, '#333', F(19))
        im.save(f'{o}/germinal-{nom}.jpg', quality=93)
