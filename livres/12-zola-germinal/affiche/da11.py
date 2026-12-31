"""Plans 1 à 10 dans la direction des images 11 à 41 (demande du 31 décembre) : nuit bleu ardoise, neige grise, un seul jaune, celui des lampes. Le doré des 26 au 31 décembre est abandonné.
   python3 livres/12-zola-germinal/affiche/da11.py out/germinal-da11 [numéros]        images fixes, à valider"""
import colorsys
import nouvelles as NV
from nouvelles import *
import debut as DE, jaune as JA, fosse as FO, monde as M, fusillade as FU
from debut import briques as mur_, J, N
from pathlib import Path
from PIL import Image
def ardoise(s):
    """Tout ton doré d'un dessin récent devient un ton des images 11 à 41 : les ombres en ardoise, la lumière en jaune de lampe."""
    R = ['#0c1012', '#0f1519', '#131b20', '#1a242a', '#222d34', '#2b373d', '#3b453c', '#575a3a', '#757538', '#a4a038', '#cfc53b', '#e5dd55', '#ebe37c', '#f0e9a4']; L = [16, 21, 27, 34, 45, 58, 84, 110, 130, 154, 182, 200, 218, 236]
    def f(m):
        h = m[0]; a, b, c = (int(h[i:i+2], 16) for i in (1, 3, 5)); hu, sa, _ = colorsys.rgb_to_hsv(a/255, b/255, c/255)
        if not (.06 < hu < .17) or sa < .04: return h
        l = .299*a+.587*b+.114*c; i = 0
        while i < len(L)-2 and l > L[i+1]: i += 1
        return teinte(R[i], R[i+1], max(0, min(1, (l-L[i])/(L[i+1]-L[i]))))
    return re.sub(r'#[0-9a-fA-F]{6}\b', f, s)
def neige_da(n=90, g_=1): return M.flocons(n, g_, c='#d5dcd8')
def lanterne_da(x, y0, e, mur=None, sol=True):
    """La lanterne des images 11 à 41 ; y0 : son pied."""
    return ''.join(p(onde(x, y0-34*e, r*e, r*e, i+int(x)), c, op=o) for i, (r, c, o) in enumerate(((104, J[4], .20), (74, J[3], .26), (48, J[2], .34))))+DE.lampe(x, y0-62*e, e, False)
NV.pendue = lambda x, y0, e, h_, t, a: (tr(f'M{x} {h_}V{y0-60*e}', NO, 3.6) if h_ > -5 else '')+lanterne_da(x, y0, e)
NV.lampe2 = lambda: DE.lampe(0, -62, 1., False)
# ------------------------------------------------------------ 1 à 5 : la mine au bout du chemin, sans disque ; la lumière vient de sa porte
def mine_nuit(feux=1.):
    M.ton('jaune'); d = M.disque; M.disque = lambda *a, **k: ''; s = M.ciel(); M.disque = d
    s += halo(540, 742, (640, 470, 330, 214), ('#1d2829', '#28312a', '#3a402c', '#565733'), 6, .62)      # la lueur des fours, basse, derrière les toits
    return s+DE.pays2(vide=(120, 1000))+FO.mine()
def porte(o=1.):
    """Sa lumière sort sur la neige et suit le chemin jusqu'à nous."""
    return p(poly([(499, 768), (581, 768), (900, 1400), (180, 1400)]), J[3], op=.13*o)+p(poly([(508, 768), (572, 768), (760, 1400), (320, 1400)]), J[2], op=.17*o)+p(poly([(520, 768), (560, 768), (650, 1400), (430, 1400)]), J[2], op=.15*o)+clip(poly(lissage(FO.ARCHE, 6)), halo(540, 742, (74, 52, 32), (J[2], J[1], J[0]), 3, 1.3))
_champ = DE.champ
def base(): return mine_nuit()+_champ()+porte()
def e1(): return base()+DE.lui1()+nuit(540, 700)+neige_da(70)
def e2():
    a, b = DE.lointain, DE.champ; DE.lointain = base; DE.champ = lambda *k: ''; s = DE.p2(); DE.lointain, DE.champ = a, b; return s+neige_da(50)
def e3(): return DE.p3(base()+DE.lui1())+neige_da(70)
def e4():
    m = 1.62; s = g(f'translate(540 640) scale({m}) translate(-540 -640)', base()); return s+DE.lui1(540, 1092, 236)+nuit(540, 740)+neige_da(80, 5)
def e5():
    """On arrive à la porte : la file des mineurs y entre, chacun sa lampe ; lui, le dernier, n'en a pas."""
    m = 3.1; s = g(f'translate(540 {830-766*m:.0f}) scale({m}) translate(-540 0)'.replace('translate(-540 0)', 'translate(-540 0)'), base()); r = random.Random(6)
    for u, dx in ((.0, -26), (.05, 30), (.12, -34), (.20, 40), (.30, -52), (.42, 58), (.56, -70), (.72, 82)):
        t = 118+190*u; y = 838+330*u; x = 540+dx; e = t/185; T_, C_ = DE.ouvrier(r.choice(GENRES[:9]), r); yy = y-164*e; C_, T_ = place(C_, x, yy, e), place(T_, x, yy, e); sg = 1 if dx > 0 else -1; lx, ly = x+sg*31*e, yy+70*e
        s += el(round(lx), round(y+3), round(74*e), round(14*e), J[3], op=.30)+G_(C_, NUIT)+lisere(C_, -sg*3*e, -2*e, J[3])+G_(T_, NUIT)+lisere(T_, -sg*2*e, -2*e, J[3])+g('', halo(round(lx), round(ly+20*e), (62*e, 40*e, 25*e), (J[5], J[4], J[2]), int(x)), .40)+DE.lampe(lx, ly, round(.5*e, 3), False)
    return s+DE.lui1(540, 1300, 330)+nuit(540, 740)+neige_da(50, 7)
# ------------------------------------------------------------ 6 : la galerie, la Catherine choisie
def bout(m=1.72):
    """Le bout de la galerie : une ouverture carrée, pas un disque. Vue de près (7), elle est à la place exacte de la fenêtre du 8."""
    f = lambda L: [(540+(x-540)/m, 610+(y-610)/m-DY, *c) for x, y, *c in L]; X0, X1, Y0, Y1 = NV.OX0, NV.OX1, NV.OY0, NV.OY1
    return g('', S(f([(X0-70, Y0-60), (540, Y0-90), (X1+70, Y0-60), (X1+90, 700), (X1+70, Y1+20), (X0-70, Y1+20), (X0-90, 700)]), J[3]), .30)+p(poly(f([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)])), J[2])+S(f([(X0+26, Y1, 1), (X0+34, Y0+60), (470, Y0+22), (620, Y0+26), (X1-30, Y0+70), (X1-24, Y1, 1)]), J[1])
def e6():
    a0, a1, b0, w, c0, c1_ = F3._g7(); jaune(); lum_ = bout()
    return ardoise(fond(NO)+g(f'translate(0 {DY})', a0+a1+lum_+lanterne_da(FX+6, round(FY-.92*500+142), 1.25)+b0+c0+lanterne_da(548, 268, 1.8)+O6.equipage6(11.)+c1_))
def e7():
    """La même galerie, plus près : le chariot est arrêté, ils sont assis sous la lanterne, le pain est rompu entre eux."""
    a0, a1, b0, w, c0, c1_ = F3._g7(); m = 1.72; X, Y = 545, 560; lum_ = bout(); D = a0+a1+lum_+b0+c0+c1_
    s = fond(NO)+g(f'translate(540 610) scale({m}) translate(-540 -610)', g(f'translate(0 {DY})', D))+g('', halo(540, 560, (330, 250), (J[2], J[1]), 9, 1.1), .08)
    s += lanterne_da(540, 330, 2.0)+tr('M540 -10V206', NUIT, 5)
    s += NV.rondin(300, 1040, 92, 25)+NV.rondin(780, 1040, 92, 25)
    a, (x0, y0) = NV.assis(316, 1078, 384, 1); b, (x1, y1) = NV.assis(764, 1078, 350, -1, elle=True)
    for x, sg in ((316, 1), (764, -1)): s += p(poly([(x-70, 1072), (x+80, 1072), (x+80-sg*150, 1330), (x-130-sg*180, 1330)]), NO, op=.5)
    return ardoise(s+a+b+NV.demi_pain(x0-6, y0+2, 2.7, 1)+NV.demi_pain(x1+6, y1+2, 2.7, -1)+nuit(540, 700))
_n2 = NV.neige2; NV.neige2 = lambda n=90, g_=5, vent=0: neige_da(n, g_)
_c8 = inspect.getsource(NV.c8).replace('def c8(', 'def c8_(').replace('ton(9.4))+S([(-30, -30, 1), (1120, -30, 1), (1120, 40)', 'N[3])+S([(-30, -30, 1), (1120, -30, 1), (1120, 40)').replace('(-30, 30)], ton(6))', '(-30, 30)], N[4])').replace('ton(8 if 200 < x < 880 else 5)', 'N[2]').replace("(OX1+50, OY1+14, 1)], '#f8e08a')", "(OX1+50, OY1+14, 1)], N[1])")
_c8 = _c8.replace('(-30, 1400, 1)], ton(3.4))', '(-30, 1400, 1)], N[5])+S([(-30, 1230, 1), (300, 1206), (700, 1240), (1120, 1210, 1), (1120, 1400, 1), (-30, 1400, 1)], N[6])').replace('(180, 1400)]), ton(8.4))', '(180, 1400)]), J[5], op=.5)').replace('(180, 1400)]), ton(11))', '(180, 1400)]), J[3], op=.42)').replace('(560, 1400)]), ton(11))', '(560, 1400)]), J[3], op=.42)').replace('ton(r.uniform(2.6, 5)), 3)', 'N[4], 3, .7)').replace('neige_toit(-30, 1110, 118, 44, 4)', "NV.neige_toit(-30, 1110, 118, 44, 4).replace(ton(9.4), N[2])")
exec(_c8, {**NV.__dict__, 'N': N, 'J': J, 'NV': NV}, _d := {}); c8_ = _d['c8_']
def e8(): return ardoise(c8_())+nuit(540, 690)
def e9(): return ardoise(NV.c9())+nuit(540, 690)
_i = inspect.getsource(NV.c10).replace('def c10(', 'def c10_('); _a = _i.index("    s += p('M-20 1018H1110V1400H-20Z'"); _b = _i.index("r = random.Random(14); D = []")
_i = _i[:_a]+"    s += pave(906, 1400, lambda x, y: min(9.4, 3.0+max(0, abs(x-540)/(150+(y-904)*.62)-.75)*5.2+(y-904)/330), 5, vx=540, vy=640, h0=13); "+_i[_b:]
exec(_i, {**NV.__dict__, 'pave': JA.pave}, _d); c10_ = _d['c10_']
def e10(): return ardoise(c10_())+nuit(540, 720)
# ------------------------------------------------------------ la démarche, à l'essai
@functools.lru_cache(None)
def _f4(): m = 1.62; return g(f'translate(540 640) scale({m}) translate(-540 -640)', base())
@functools.lru_cache(None)
def _fp():
    M.ton('jaune'); d = M.disque; M.disque = lambda *a, **k: ''; s = M.ciel(); M.disque = d; return s+halo(820, 742, (520, 380, 250), ('#1d2829', '#28312a', '#3a402c'), 6, .5)+DE.pays2(768)+g('translate(560 306) scale(.6)', '')+FO.sol(0, False)
def m_dos(t):
    f = 1000; z = f*1.2/470+t*ET.CAD*W_.PAS/138; y = 640+f*1.2/z; h = (y-640)/1.62*.86; c = t*ET.CAD/2+.1; return _f4()+NV.ombre_dos(540, y-4, h, c, c=NUIT, op=.45)+NV.dos(540, round(y, 2), h, c, c=NUIT, bord=J[3])+nuit(540, 740)
def m_profil(t):
    V = ET.CAD*W_.PAS*ET.PASE*260/138; x = 250+V*t; c = V*t/(P2(260)*ET.PASE); e = 260/138; return _fp()+g(f'matrix({e} 0 {-.35*e:.3f} {-e*.32:.3f} {x:.2f} 1010)', ET.figure(c, 'casquette', NUIT), .4)+ET.marcheur(round(x, 2), 1010, 260, c, 'casquette', NUIT, J[4])+nuit(540, 740)
def feuille(o):
    from PIL import ImageDraw, ImageFont
    F = lambda n, b='': ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf', n); w, h = 430, 541
    L = [('Il cherchait juste du travail.', 'la caméra avance, sans s’arrêter, de 1 à 5'), ('Il va mener une grève.', 'même chemin, même mine'), ('Et quatorze personnes vont en mourir.', 'les pioches aux places des mineurs'), ('Il s’appelle Étienne.', 'on continue d’avancer vers la porte'), ('Dans le Nord, une mine l’embauche.', 'la porte devient la galerie'), ('Au fond, une jeune ouvrière, Catherine,', 'même galerie, plus près'), ('lui donne la moitié de sa tartine.', 'le bout de la galerie devient la fenêtre'), ('Pourtant, chez elle aussi, on a faim.', 'la fenêtre devient le guichet de la paie'), ('Alors, quand la Compagnie baisse les salaires,', 'le guichet devient le portail'), ('les mineurs se mettent en grève.', 'une lampe reste : celle du 11'), ('Étienne devient leur chef.', ''), ('Une nuit, dans la forêt…', '')]
    im = Image.new('RGB', (4*(w+18)+18, 3*(h+82)+76), '#f4efe4'); d = ImageDraw.Draw(im); d.text((18, 18), 'GERMINAL · plans 1 à 10 dans la direction des images 11 à 41', '#111', F(30, '-Bold'))
    for i, (a, b) in enumerate(L):
        x, y = 18+(i % 4)*(w+18), 70+(i//4)*(h+82); q = o/f'{i+1:02}.jpg' if i < 10 else Path(f'img/12-zola-germinal/12-zola-germinal-p{i+1}_{12 if i == 10 else 0}.webp'); im.paste(Image.open(q).convert('RGB').resize((w, h), Image.LANCZOS), (x, y)); n = str(i+1)
        d.text((x, y+h+6), n, '#111', F(22, '-Bold')); d.text((x+20+16*len(n), y+h+10), a if i < 10 else a+'  (déjà là)', '#222', F(14)); d.text((x, y+h+36), '→ '+b if b else '', '#5d6a2c', F(14, '-Bold'))
    im.save(o/'germinal-plans-1-a-10.jpg', quality=93)
if __name__ == '__main__':
    import cv2; from pathlib import Path; from affiche import image
    o = Path(sys.argv[1]); o.mkdir(parents=True, exist_ok=True)
    if sys.argv[2:] == ['marche']: [rendre(lambda t, f=f: (jaune(), f(t))[1], str(o/n), 0, 4) for n, f in (('profil', m_profil), ('dos', m_dos))]; sys.exit()
    for n in map(int, sys.argv[2:] or range(1, 11)): jaune(); cv2.imwrite(str(o/f'{n:02}.jpg'), cv2.cvtColor(image(globals()[f'e{n}']()), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 95])
    if not sys.argv[2:]: feuille(o)
