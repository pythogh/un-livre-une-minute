"""Livre 2 · esquisses fixes, vues de loin : petites silhouettes, grandes ombres, grand décor. python3 …/pistes_large.py"""
from pilotes import *
from affiche import image
DEB = dict(t=0, mar=(16, -346))


def pose_(x, y, k, corps_, omb, sx, lo, coul, sens=1):
    return g(f'translate({x} {y}) scale({k})', ombre(g(f'scale({sens} 1)', omb), sx, lo, coul))+g(f'translate({x} {y}) scale({sens*k} {k})', corps_)


def f2():
    """La place entière est un cadran ; il en est l'aiguille."""
    s = fond(BL)+el(842, 176, 112, 112, JA)
    s += g('translate(-60 -58)', alger())+g('translate(-470 -40)', alger())+g('translate(-40 0)', p('M-200 430H1300V640H-200Z', PAP)+p('M-200 420H1300V444H-200Z', '#fffaf0')+p('M-200 444H1300V454H-200Z', SAB)+p('M-200 612H1300V640H-200Z', SAB))
    for x in (150, 905): s += p(f'M{x-8} 496H{x+72}V640H{x-8}Z', '#fffaf0')+p(f'M{x} 504H{x+64}V640H{x}Z', BL)+tr(f'M{x+32} 504V640', BF, 4)
    s += p('M-200 638H1300V1700H-200Z', JA)+p('M-200 638H1300V646H-200Z', JO)
    cx, cy, rx, ry = 560, 972, 600, 296
    s += el(cx, cy, rx, ry, 'none', JF, 9)+el(cx, cy, rx*.80, ry*.80, 'none', JF, 5)
    for i, b in enumerate(range(0, 360, 15)):
        u, v = S(math.radians(b)), -C(math.radians(b)); q0 = .83 if i % 3 else .74
        s += tr(f'M{cx+rx*q0*u:.0f} {cy+ry*q0*v:.0f}L{cx+rx*.965*u:.0f} {cy+ry*.965*v:.0f}', JF, 9 if i % 3 else 17)
    kw = dict(mav=MAIN, tete=-9, main_av=False, **DEB); pa = g('translate(-148 -504) rotate(-9)', telegramme())
    om = homme(vide=INK, **kw)+g('translate(-148 -504) rotate(-9)', p('M-54 -68H54V68H-54Z', INK))
    return s+pose_(cx, cy, .36, homme(**kw)+pa+PINCE, om, -1.05, .82, INK)


def f17():
    """La plage vue d'en haut : deux points, deux ombres qui s'écartent du soleil."""
    s = fond(BL)+el(470, 330, 226, 226, JA)+p('M-10 420H1100V900H-10Z', BF)
    s += g('translate(0 0)', vagues(3, 430, 640))
    s += p('M-10 760C160 700 330 604 620 596S1000 560 1100 540V1400H-10Z', JA)+tr('M-10 760C160 700 330 604 620 596S1000 560 1100 540', '#fffaf0', 17)+tr('M-10 792C170 728 340 630 630 622', JO, 6)
    s += g('translate(330 -34) scale(.72 .84)', rocher())+p('M752 822L1100 836V1020C960 1010 810 950 752 822Z', JF)
    s += grains(-40, 1120, 830, 1380, 54, 3, JO)
    for i in range(9): s += el(118-22*i+4*(i % 2), 950+20*i, 9, 4.5, JF)     # ses pas
    s += pose_(268, 900, .30, homme(pas=0, t=0), homme(pas=0, t=0, vide=INK), -.52, 1.12, INK, -1)
    return s+pose_(806, 868, .30, homme(pas=0, t=0, vide=PAP), homme(pas=0, t=0, vide=PAP), .62, 1.12, PAP)


def f21():
    """Le soleil percé écrase tout ; en bas, un homme debout et un corps."""
    s = fond(NUIT)+g('translate(540 440) scale(.40)', el(0, 0, 1000, 1000, JA)+''.join(trou(i, 60) for i in range(5)))
    s += p('M-10 868H1100V1100H-10Z', '#1b5aa6')+vagues(3, 878, 960, '#6f9fd8')
    s += p('M-10 984C200 960 420 940 640 944S1000 930 1100 920V1400H-10Z', JF)+tr('M-10 984C200 960 420 940 640 944S1000 930 1100 920', PAP, 9)+g('translate(560 330) scale(.50 .60)', rocher())
    s += grains(-40, 1120, 1030, 1390, 30, 5, '#9c6400')
    kw = dict(mav=(-150, -436), mar=(16, -334), tete=-7)
    s += pose_(250, 1060, .28, homme(**kw)+g('translate(-158 -440) rotate(-14) scale(.9)', revolver()), homme(vide='#4a2f00', **kw), -.5, 1.05, '#4a2f00', -1)
    return s+g('translate(690 1092) scale(.44)', g('translate(-4 18)', gisant('#4a2f00'))+gisant(PAP))


if __name__ == '__main__':
    sys.path.insert(0, 'livres/04-dostoievski-crime-et-chatiment/recomposition')
    from matiere import imprimee
    out = Image.new('RGB', (3*720+40, 906), '#ffffff')
    for k, f in enumerate((f2, f17, f21)): out.paste(Image.fromarray(imprimee(image(f()), 0).astype('uint8')).resize((720, 906), Image.LANCZOS), (k*740, 0))
    out.save('out/camus-vues-larges.jpg', quality=93)
