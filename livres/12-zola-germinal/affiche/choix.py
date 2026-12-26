"""Images fixes à choisir : Catherine corrigée, trois lanternes, trois pioches, trois façons d'amener les quatorze pioches.
   python3 livres/12-zola-germinal/affiche/choix.py out/germinal-choix"""
import foule3000 as F3
from foule3000 import *
from foule3000 import _caisse, _charbon, _sym, _masse, _terreau, _ciel_v
BR, BM, OR, JA_, CRE = '#2a1f0b', '#5e4712', '#cb9a20', '#f2c933', '#fbeec2'
P4 = lambda *q: p(poly(q), q and NO)
def quad(c, *q): return p(poly(q), c)
# ============================================================ Catherine, les mains sur le bord arrière
def catherine_ar(t, yb=612):
    c = 1.9*math.pi*t; bal = math.sin(c); X = 540+4*bal; Y = 3*math.cos(2*c); V_, S_ = '#6d5314', '#17110a'
    T = forme([(X-19, 508+Y), (X-45, 523+Y), (X-55, 548+Y), (X-50, 600+Y), (X-50, 690), (X+50, 690), (X+50, 600+Y), (X+55, 548+Y), (X+45, 523+Y), (X+19, 508+Y)])
    s = G_(T, V_)+lisere(T, 0, -4.5, CRE)+trait([(X, 524+Y), (X, 690)], 3.4, 3.4, '#35280d')+''.join(el(round(X+7, 1), round(544+Y+i*22, 1), 3.2, 3.2, '#e3b32b') for i in range(4))
    for sg in (-1, 1):                                                         # le bras descend le long du corps, le coude plié vers l'extérieur ; la main est posée derrière, sur son bord à elle
        b = membre([(X+sg*48, 542+Y, 14.5), (X+sg*(74+2*bal*sg), 574+Y*.5, 12), (540+sg*78, yb-3, 9)]); s += G_(b, '#7d6018')+lisere(b, sg*1.5, -3.4, JA_)
    s += trait([(X, 520+Y), (X, 490+Y)], 24, 22, S_)+S([(X-25, 470+Y), (X-23, 490+Y), (X-11, 506+Y), (X, 510+Y), (X+11, 506+Y), (X+23, 490+Y), (X+25, 470+Y), (X, 446+Y)], S_)
    s += S([(X-33, 474+Y), (X-35, 452+Y), (X-21, 427+Y), (X, 420+Y), (X+21, 427+Y), (X+35, 452+Y), (X+33, 474+Y), (X+16, 467+Y), (X, 465+Y), (X-16, 467+Y)], '#7a5c17')+S([(X-35, 474+Y), (X-34, 463+Y), (X, 455+Y), (X+34, 463+Y), (X+35, 474+Y), (X, 467+Y)], '#4b380f')
    s += trait(courbe([(X-34, 452+Y), (X-21, 427+Y), (X, 420+Y), (X+21, 427+Y), (X+34, 452+Y)], 6), 4, 4, '#fffaf0')
    s += S([(X-18, 506+Y), (X-26, 520+Y), (X-3, 528+Y, 1), (X, 518+Y), (X+3, 528+Y, 1), (X+26, 520+Y), (X+18, 506+Y), (X, 514+Y)], '#c4951f', n=4)
    # le bord arrière de la caisse, plus loin que le charbon ; ses doigts passent par-dessus
    s += trait([(366, yb+3), (714, yb+3)], 15, 15, NO)+trait([(372, yb-4), (708, yb-4)], 3.4, 3.4, OR)
    for sg in (-1, 1): x = 540+sg*78; s += p(f'M{x-13} {yb-9}q0 -7 7 -7h12q7 0 7 7v11q0 5 -5 5h-16q-5 0 -5 -5Z', '#a87f1c')+''.join(tr(f'M{x-6+i*6.5} {yb-6}v10', '#5e4712', 1.8) for i in range(3))
    return s
def charbon_ar():
    r = random.Random(6); s = quad(NO, (366, 622), (714, 622), (750, 656), (330, 656))
    for i in range(46): u = r.random(); v = r.random()**.8; X = mix(mix(378, 344, v), mix(702, 736, v), u); Y = mix(628, 652, v)-math.sin(math.pi*u)*4; a = mix(11, 21, v)*r.uniform(.8, 1.2); q = galet(X, Y, a, a*.66, r, .2, 7); s += p(poly(lissage([(*z, 1) if r.random() < .5 else z for z in q], 4)), NO if i % 3 else '#1a1409')+trait(courbe([q[4], q[5], q[6]], 4), 3, 1.2, OR if abs(X-540) < 120 else '#8a6817')
    return s
def equipage_ar(t):
    cs, w = _caisse(); k = 1/dist_(t); om = p(poly([(372, 926), (708, 926), (900, 1500), (180, 1500)]), NO, op=.42)
    return g(f'translate({FX*(1-k):.2f} {FY*(1-k):.2f}) scale({k:.4f})', om+w+catherine_ar(t)+charbon_ar()+cs), k
# ============================================================ les lanternes : pied en (0, 0), 100 de haut
def flamme_(y, h, l, c=(OR, JA_, CRE)):
    return ''.join(p(f'M0 {y-h*k:.1f}C{l*k*.5:.1f} {y-h*k*.62:.1f} {l*k:.1f} {y-h*k*.42:.1f} {l*k:.1f} {y-h*k*.22:.1f}A{l*k:.1f} {h*k*.24:.1f} 0 0 1 {-l*k:.1f} {y-h*k*.22:.1f}C{-l*k:.1f} {y-h*k*.42:.1f} {-l*k*.5:.1f} {y-h*k*.62:.1f} 0 {y-h*k:.1f}Z', q) for k, q in zip((1.3, 1, .62), c))
def lampe1():
    """La lampe de sûreté des mineurs : un pied de laiton, un verre court, un long chapeau de fer, un crochet."""
    s = quad(CRE, (-13, -16), (13, -16), (12, -45), (-12, -45))+quad(JA_, (-13, -16), (-7, -16), (-7, -45), (-12, -45))+flamme_(-17, 23, 5.4, (JA_, '#ffe9a0', '#fffaf0'))
    s += quad(NO, (-20, 0), (20, 0), (18, -9), (15, -10), (15, -16), (-15, -16), (-15, -10), (-18, -9))+quad(OR, (-18, -5), (8, -5), (8, -7.4), (-17.4, -7.4))
    s += ''.join(quad(NO, (x-1.1, -15), (x+1.1, -15), (x*.94+1.1, -46), (x*.94-1.1, -46)) for x in (-13, 0, 13))+quad(NO, (-17, -45), (17, -45), (15, -51), (-15, -51))+quad(BR, (-12, -51), (12, -51), (9, -82), (-9, -82))+quad(OR, (-11, -52), (-7.4, -52), (-5.6, -81), (-8.4, -81))+''.join(tr(f'M{-11.4+i*.75:.1f} {-56-i*6.4:.1f}H{11.4-i*.75:.1f}', NO, 1.6) for i in range(4))
    return s+quad(NO, (-12, -80), (12, -80), (8, -87), (-8, -87))+tr('M0 -87V-91M0 -91a5.4 5.4 0 1 1 5 -7', NO, 2.8)
def lampe2():
    """La lanterne tempête : un verre rond comme un petit soleil, deux montants, une anse."""
    s = el(0, -37, 19, 21, OR)+el(0, -37, 16, 18, JA_)+el(0, -36, 11, 13, CRE)+flamme_(-23, 24, 5.2, (JA_, '#ffe9a0', '#fffaf0'))
    s += tr('M-15 -8C-29 -22 -29 -54 -13 -64M15 -8C29 -22 29 -54 13 -64', NO, 4)+quad(NO, (-19, 0), (19, 0), (17, -13), (9, -18), (-9, -18), (-17, -13))+quad(OR, (-16, -5), (6, -5), (6, -7.4), (-15.4, -7.4))+quad(NO, (-14, -56), (14, -56), (17, -62), (10, -68), (7, -77), (-7, -77), (-10, -68), (-17, -62))
    return s+tr('M-21 -52C-24 -84 -12 -97 0 -97C12 -97 24 -84 21 -52', NO, 2.6)
def lampe3():
    """La plus simple : une cage noire, une ouverture en ogive, la lumière dedans. Lisible même toute petite."""
    s = p('M-19 0L-15 -58Q0 -76 15 -58L19 0Z', NO)+p('M-10.500 -10L-9.500 -48Q0 -62 9.500 -48L10.500 -10Z', JA_)+p('M-6.600 -12L-6.200 -44Q0 -54 6.200 -44L6.600 -12Z', CRE)+flamme_(-12, 25, 4.8, (JA_, '#ffe9a0', '#fffaf0'))
    return s+quad(NO, (-22, 0), (22, 0), (22, -6), (-22, -6))+tr('M0 -68V-76', NO, 5)+el(0, -84, 8.5, 8.5, 'none', NO, 3)+tr('M-15.500 -6L-12.500 -54', OR, 1.8)
# ============================================================ les pioches : pied en (0, 0), 140 de haut
def manche(l0=5.2, l1=4.0, h=132): return [(-l0, 4), (-l1, -h*.55), (-l1*1.15, -h), (l1*1.15, -h), (l1, -h*.55), (l0, 4)]
def pio1():
    """Le pic du mineur : un fer droit et lourd, une pointe longue, un talon carré."""
    return Polygon(manche()), Polygon([(-68, -108), (-40, -121), (-10, -129), (-10, -134), (11, -134), (11, -129), (36, -127), (40, -130), (46, -130), (46, -110), (40, -110), (36, -113), (11, -112), (11, -107), (-10, -107), (-10, -112), (-38, -110.5)])
def pio2():
    """Deux pointes, épaisses, tendues : une ancre à l'envers, presque un signe."""
    f = forme([(-58, -92, 1), (-44, -112), (-22, -127), (0, -132), (22, -127), (44, -112), (58, -92, 1), (38, -103), (18, -110), (0, -112), (-18, -110), (-38, -103)], 6); return Polygon(manche(6, 5)), unary_union([f, Polygon([(-9, -138), (9, -138), (11, -122), (8, -106), (-8, -106), (-11, -122)])])
def pio3():
    """La rivelaine : une seule longue lame, fine, un peu courbe, comme un bec."""
    f = forme([(-78, -98, 1), (-50, -114), (-20, -124), (8, -127, 1), (18, -127, 1), (18, -111, 1), (8, -111, 1), (-18, -112), (-48, -106)], 6); return Polygon(manche(4.8, 3.8, 136)), unary_union([f, Polygon([(-7, -138), (8, -138), (8, -104), (-7, -104)])])
PIOS, LAMPS = [pio1, pio2, pio3], [lampe1, lampe2, lampe3]
def pic(n, x, y, e, a=0., cle=CRE, corps=NO, omb=0., flip=1):
    """La pioche dans la direction de l'affiche : une silhouette noire, et la lumière qui la découpe d'un seul trait."""
    M_, F = (translate(rotate(scale(q, e*flip, e, origin=(0, 0)), a, origin=(0, 0)), x, y) for q in PIOS[n]()); T = unary_union([M_, F]); s = ''
    if omb: s += G_(translate(affine_transform(translate(T, -x, -y), [1, -(x-LX)/150*.6, 0, -omb, 0, 0]), x, y), '#1a1408')
    return s+G_(T, corps)+lisere(F, (LX-x)/420, -max(1.6, 2.0*e), cle)+lisere(M_, (1.4 if x < LX else -1.4)*e, 0, OR)
def f_lamp(n):
    r = ''.join(el(540, 700, q, q, c) for q, c in ((620, '#1e170a'), (500, '#2b200b'), (390, '#43320e'), (290, '#624a12'), (200, '#8a6716'))); return fond('#120e07')+r+g('translate(540 1080) scale(8.200)', LAMPS[n]())+bords()
def f_pio(n): return ciel()+terrils()+neige()+pic(n, 540, 1010, 5.0, 4)+bords()
def f_cat(): return g('translate(540 600) scale(1.9) translate(-540 -600)', fond(NO)+g(f'translate(0 {DY})', gal(11.5)))+bords()
def gal(t):
    a0, a1, b0, w, c0, c1 = F3._g7(); lum = ''.join(el(FX, FY+20, q, round(q*1.05), c, op=o) for q, c, o in ((262, '#f2c933', .22), (202, '#f2c933', .42)))+el(FX, FY+20, 118, 124, BLANC)
    return a0+a1+lum+b0+c0+equipage_ar(t)[0]+c1
# ============================================================ trois façons d'amener les quatorze pioches
def _vue(s, z=.60, y=440): return fond('#120e07')+g(f'translate(540 {y}) scale({z}) translate(-540 -905)', s)
def _haut(x=560): ye = crete_(x)+4; return _ciel_v(4)+VO.loin_(0)+plaine(0)+VO.ombre_homme(x, ye, H0, .06, 'casquette', 1.0)+marcheur(x, ye, H0, .06, 'casquette', NO, CR)
def masse_(k=0., outils=0, vif=None, lampes=False):
    D_, s = {}, _terreau(); r = random.Random(3)
    for n, q in enumerate(_masse()):
        x, y, h, i, a = q[:5]; Y = 905+y; e = h/138; ph = int(a*16) % 16; l = max(0, 1-abs(x-540)/1150)*max(.35, 1-(y-365)/2600); c = teinte(teinte('#6d5314', '#fbe08a', l), NO, k)
        if outils and (len(q) > 5 or r.random() < outils): v = len(q) > 5 and vif; s += pic(1, x-h*.16, Y-h*.36, h*.0062*(1.12 if v else 1), r.uniform(-14, 14), CRE if v else teinte(c, NO, .1), NO)
        D_[(i, ph)] = 1; s += f'<use href="#h{i}_{ph}" color="{c}" transform="translate({x:.1f} {Y:.1f}) scale({e:.4f})"/>'
        if lampes:
            v = len(q) > 5
            if (not v): s += el(round(x+h*.13, 1), round(Y-h*.42, 1), round(h*.034, 1), round(h*.042, 1), JA_)+(lueur_(x+h*.13, Y-h*.42, h*.26, JA_, .5) if k == 0 else '')
    return '<defs>'+''.join(_sym(*q) for q in D_)+'</defs>'+s
def i1a(): return _vue(_haut()+masse_(0, .42))+neige_(3)+bords()
def i1b():
    s = _haut(640)+_terreau(); r = random.Random(3)
    for x, y in sorted(QUAT, key=lambda q: q[1]): s += lueur_(x, 905+y-150, 210, '#8a6817', .42)+pic(1, x, 905+y, 2.3*(.86+y/3600), r.uniform(-9, 9), CRE, '#1e170a')
    return _vue(s)+neige_(3)+bords()
def i2a(): return _vue(_haut()+masse_(0))+neige_(3)+bords()
def rang14(e0=1.35):
    r = random.Random(5); s = ''
    for i in range(14): x = -190+i*113+r.uniform(-14, 14); s += pic(1, x, crete_(x)+6+r.uniform(-2, 5), e0*r.uniform(.94, 1.1), r.uniform(-8, 8), CRE, NO, 1.0)
    return s
def i2b(): return _vue(_ciel_v(4)+VO.loin_(0)+plaine(0)+rang14(1.6)+_terreau())+neige_(3)+bords()
def i3a(): return _vue(_haut()+masse_(0, 0, None, True))+neige_(3)+bords()
def i3b():
    s = _haut(640)+_terreau(); r = random.Random(3)
    for x, y in sorted(QUAT, key=lambda q: q[1]): s += lueur_(x, 905+y-90, 200, OR, .55)+g(f'translate({x} {905+y}) rotate({r.uniform(-7, 7):.1f}) scale({1.35*(.86+y/3600):.3f})', LAMPS[0]())
    return _vue(s)+neige_(3)+bords()
IM = [f_cat]+[functools.partial(f_lamp, n) for n in range(3)]+[functools.partial(f_pio, n) for n in range(3)]+[i1a, i1b, i2a, i2b, i3a, i3b]
if __name__ == '__main__':
    from PIL import ImageDraw, ImageFont
    o = sys.argv[1]; rendre(lambda t: (jaune(), IM[round(t)]())[1], o, 0, 13, instants=[int(x) for x in sys.argv[2:]] or range(13)); F = lambda n, b='': ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf', n)
    I = lambda i, w, h: Image.open(f'{o}/{i*15:04}.jpg').resize((w, h), Image.LANCZOS); W_1, H_1 = 460, 580
    im = Image.new('RGB', (4*W_1+5*22, 2*(H_1+62)+24), '#f4efe4'); d = ImageDraw.Draw(im)
    for i, (c, r_, n, t) in {1: (0, 0, 'L1', 'lampe de sûreté du mineur'), 2: (1, 0, 'L2', 'lanterne au verre rond'), 3: (2, 0, 'L3', 'très simple'), 0: (3, 0, '', 'Catherine, mains derrière'), 4: (0, 1, 'P1', 'pic lourd, talon carré'), 5: (1, 1, 'P2', 'deux pointes épaisses'), 6: (2, 1, 'P3', 'une seule longue lame')}.items(): x, y = 22+c*(W_1+22), 18+r_*(H_1+62); im.paste(I(i, W_1, H_1), (x, y)); d.text((x, y+H_1+10), n, '#111', F(24, '-Bold')); d.text((x+(48 if n else 0), y+H_1+13), t, '#333', F(19))
    im.save(f'{o}/germinal-choix-objets.jpg', quality=93); W_1, H_1 = 520, 655
    im = Image.new('RGB', (3*(W_1+26)+26, 2*(H_1+30)+100), '#f4efe4'); d = ImageDraw.Draw(im)
    for c, (n, t) in enumerate((('Idée 1', 'ils les portaient déjà'), ('Idée 2', 'quatorze à sa place, sur la crête'), ('Idée 3', 'quatorze lampes, sans pioches'))):
        x = 26+c*(W_1+26); d.text((x, 16), n, '#111', F(26, '-Bold')); d.text((x+100, 20), t, '#333', F(20))
        for r_ in (0, 1): im.paste(I(7+2*c+r_, W_1, H_1), (x, 60+r_*(H_1+26)))
    im.save(f'{o}/germinal-choix-idees.jpg', quality=92)
