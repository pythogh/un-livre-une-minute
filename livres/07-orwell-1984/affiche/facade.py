"""Livre 7 · la façade (plans 2 et 33), en vraie perspective : une tour d'angle vue d'en bas, balayée par un projecteur.
facade(cinq, ouvert, balai) : couleur de la cinquième fenêtre, ouverture du rideau (0 à 1), position du projecteur."""
import sys
import numpy as np
from commun import *
from PIL import Image

# ------------------------------------------------------------ caméra
CAM, F, PIT, YAW = np.array([-3.4, 2.2, -21.5]), 1180, math.radians(27), math.radians(-6)
TH = math.radians(24); DA, DB = np.array([-math.cos(TH), 0, math.sin(TH)]), np.array([math.sin(TH), 0, math.cos(TH)])
NA, NB = -DB, -DA                                              # normales vers l'extérieur
def P3(q):
    x, y, z = np.asarray(q, float)-CAM; x, z = x*math.cos(YAW)-z*math.sin(YAW), x*math.sin(YAW)+z*math.cos(YAW)
    y, z = y*math.cos(PIT)-z*math.sin(PIT), y*math.sin(PIT)+z*math.cos(PIT); return 545+F*x/z, 752-F*y/z
class Face:
    def __init__(s, d, n): s.d, s.n = d, n
    def pt(s, u, v, e=0): return P3(s.d*u+np.array([0, v, 0])+s.n*e)            # u le long du mur, v hauteur, e saillie
    def q(s, u0, v0, u1, v1, e=0): return poly([s.pt(u0, v0, e), s.pt(u1, v0, e), s.pt(u1, v1, e), s.pt(u0, v1, e)])
    def bande(s, pts): return poly([s.pt(*a) for a in pts])
    def dalle(s, u0, v0, u1, v1, e, dessus, devant, dessous, bout=None):
        """Saillie : on la voit d'en bas, donc dessous et devant ; de nos deux murs, on ne voit que le bout u0 (vérifié par la projection)."""
        r = p(s.bande([(u0, v0, 0), (u1, v0, 0), (u1, v0, e), (u0, v0, e)]), dessous)+p(s.q(u0, v0, u1, v1, e), devant)
        return r+(p(s.bande([(u0, v0, 0), (u0, v0, e), (u0, v1, e), (u0, v1, 0)]), bout) if bout else '')
A, B = Face(DA, NA), Face(DB, NB)
ET, LA, HF, NE = 3.7, 3.55, 2.15, 9                            # étage, travée, hauteur de fenêtre, nombre d'étages
SOMBRE = dict(mur='#1a1f2a', mur2='#161a24', joint='#262d3b', vitre='#0c1016', reflet='#1f3a43', cadre='#2d3544', fond='#07090d', dalle='#2a3140', dessous='#0a0c11', cote='#10141c')
CLAIR = dict(mur=TU, mur2='#2ea6a8', joint=TF, vitre=TN, reflet=TC, cadre=PA, fond='#0c363b', dalle=TC, dessous=TN, cote=TF)
ALLUME = {('A', 0, 6), ('A', 1, 6), ('A', 0, 4), ('A', 1, 4)}
CINQ = ('A', 1, 2)
_u, _v = .82+1*LA, 1.0+2*ET; _c = A.pt(_u+.86, _v+HF/2, -.42); KE = .049
EMB = f'translate({_c[0]-540*KE:.2f} {_c[1]-680*KE:.2f}) scale({KE})'      # la chambre du plan 3, posée dans la fenêtre


def fenetre(f, nom, i, j, C, r):
    u, v = .82+i*LA, 1.0+j*ET; w, h, e = 1.72, HF, -.42; cle = (nom, i, j); O = f.q(u, v, u+w, v+h); lit, cinq = cle in ALLUME, cle == CINQ
    s = p(O, C['fond']); q = ''
    verre = TU if lit else C['vitre']; q += p(f.q(u, v, u+w, v+h, e), verre)
    if lit:                                                    # la lumière vient de l'écran, dans la pièce
        q += p(f.q(u, v, u+w, v+h*.42, e), TC)+p(f.q(u, v+h*.3, u+w, v+h*.62, e), 'url(#l2)')+p(f.q(u, v, u+w*.2, v+h, e), TF)+p(f.q(u+w*.84, v, u+w, v+h, e), TF)
        a_ = lambda x, y: f.pt(u+.86+.34*x, v+h*.65+.30*y, e); r_ = abs(a_(1, 0)[0]-a_(-1, 0)[0])/2      # le même poste que chez lui, le même œil
        q += p(poly([a_(x, y) for x, y in ((-1.12, -1.35), (1.12, -1.35), (1.18, 0), (1.12, 1.1), (-1.12, 1.1), (-1.18, 0))]), NO)+p(poly([a_(x, y) for x, y in ((-.95, -.9), (.95, -.9), (1, 0), (.95, .9), (-.95, .9), (-1, 0))]), TN)
        q += p(poly([a_(x, .62*(1-x*x)) for x in np.linspace(-.92, .92, 9)]+[a_(x, -.62*(1-x*x)) for x in np.linspace(.92, -.92, 9)]), PA)+el(*(round(z, 1) for z in a_(0, 0)), round(.40*r_, 1), round(.40*r_, 1), TU)+el(*(round(z, 1) for z in a_(0, 0)), round(.20*r_, 1), round(.20*r_, 1), NO)
    else:
        a = r.random()
        q += p(f.bande([(u, v+h*.2, e), (u+w*.75, v+h, e), (u+w, v+h, e), (u+w, v+h*.86, e), (u, v-.2, e)]), C['reflet'], op=.75)
        if a < .25: q += p(f.q(u+w*.5, v, u+w, v+h*.5, e), '#7fb5b2' if C is CLAIR else '#30323a')+tr('M%.0f %.0fL%.0f %.0f' % (*f.pt(u+w*.5, v, e), *f.pt(u+w, v+h*.5, e)), C['fond'], 3)      # carreau remplacé par du carton
        elif a < .55: q += p(f.q(u, v+h*r.uniform(.35, .7), u+w, v+h, e), C['dalle'], op=.55)
    if not cinq:
        q += p(f.q(u+w*.5-.05, v, u+w*.5+.05, v+h, e), NO if lit else C['cadre'])+p(f.q(u, v+h*.64, u+w, v+h*.64+.09, e), NO if lit else C['cadre'])
    # tableau : le dessous du linteau et le côté, visibles d'en bas
    q += p(f.bande([(u, v+h, 0), (u+w, v+h, 0), (u+w, v+h, e), (u, v+h, e)]), TF if lit else C['dessous'])
    k = u+w                                                     # le seul côté du tableau que l'on voit, sur les deux murs
    q += p(f.bande([(k, v, 0), (k, v+h, 0), (k, v+h, e), (k, v, e)]), '#8fd0d0' if lit else C['cote'])
    if lit and C is SOMBRE:
        s = p(f.q(u-1.5, v-1.5, u+w+1.5, v+h+1.5), 'url(#gT)', op=.8)+s
    s += clip(O, q)
    s += p(f.bande([(u-.1, v-.18, 0), (u+w+.1, v-.18, 0), (u+w-.12, v-1.02, 0), (u-.3, v-1.02, 0)]), 'url(#hn)', op=.85)                          # ombre de l'appui
    return s+appui(f, u, v, w, h, PA if lit else C['dalle'], C['dessous'], C['cote'], C['mur2'], C['cadre'])


def appui(f, u, v, w, h, devant, dessous, bout, pierre, arete):
    """L'appui de fenêtre tient au mur : un encadrement de pierre descend sur ses deux bouts, deux consoles le portent, son ombre touche le mur."""
    m = .17; s = p(f.q(u-m, v, u, v+h+m), pierre)+p(f.q(u+w, v, u+w+m, v+h+m), pierre)+p(f.q(u, v+h, u+w, v+h+m), pierre)
    s += tr('M%.1f %.1fL%.1f %.1fL%.1f %.1fL%.1f %.1f' % (*f.pt(u-m, v), *f.pt(u-m, v+h+m), *f.pt(u+w+m, v+h+m), *f.pt(u+w+m, v)), arete, 1.6)
    s += p(f.bande([(u-m, v-.18, 0), (u+w+m, v-.18, 0), (u+w+m-.10, v-.46, 0), (u-m-.10, v-.46, 0)]), '#07090d', op=.55)
    for a in (u+.02, u+w-.20):                                 # consoles taillées en biais : larges contre l'appui, elles rentrent dans le mur
        s += p(f.bande([(a, v-.18, .15), (a, v-.18, 0), (a, v-.46, 0)]), teinte(pierre, '#0a0c11', .35))+p(f.bande([(a, v-.18, .15), (a+.18, v-.18, .15), (a+.18, v-.46, 0), (a, v-.46, 0)]), teinte(pierre, '#0a0c11', .55))
    return s+f.dalle(u-m, v-.18, u+w+m, v, .2, None, devant, dessous, bout)


def mur(f, nom, C, travees):
    r = random.Random(17 if nom == 'A' else 5); L = travees*LA+.5; H = NE*ET+.6
    s = p(f.q(0, -3, L, H), C['mur'])
    for j in range(NE+1): s += p(f.q(0, j*ET-2.0, L, j*ET-.75), C['mur2'])
    for j in range(-1, NE):                                    # joints des panneaux de béton
        for i in range(travees+1): s += tr('M%.0f %.0fL%.0f %.0f' % (*f.pt(.35+i*LA, j*ET+.05), *f.pt(.35+i*LA, (j+1)*ET-.12)), C['joint'], 3)
    for _ in range(16):                                        # coulures et enduit tombé
        u, v = r.uniform(.4, L-1), r.uniform(1, H-2); l = r.uniform(.8, 2.6); b = r.uniform(.1, .3)
        s += p(f.bande([(u, v, 0), (u+b, v, 0), (u+b*.7, v-l*.8, 0), (u+b*.4, v-l, 0), (u+b*.1, v-l*.6, 0)]), 'url(#hn)', op=.7)
    for _ in range(4):
        u, v = .35+LA*r.randrange(travees)+r.uniform(.1, .4), r.randrange(1, NE-1)*ET+.4; K = [(u+math.cos(a)*r.uniform(.25, .5), v+math.sin(a)*r.uniform(.3, .62), 0) for a in np.linspace(0, 6.28, 9)[:-1]]
        s += p(f.bande(K), C['cote'])+clip(f.bande(K), ''.join(tr('M%.0f %.0fL%.0f %.0f' % (*f.pt(u-.8, v+d*.2), *f.pt(u+.8, v+d*.2)), C['joint'], 3) for d in range(-4, 5)))
    for j in range(NE):
        for i in range(travees): s += fenetre(f, nom, i, j, C, r)
        s += p(f.q(0, j*ET+.02, L, j*ET+.12), 'url(#hn)')+f.dalle(0, j*ET+.12-ET*0, L, j*ET+.34, .16, None, C['dalle'], C['dessous'])
    # descente d'eau
    u = LA*2+.30 if nom == 'A' else LA+.28
    s += p(f.q(u+.12, -3, u+.36, H), 'url(#hn)')+p(f.q(u-.09, -3, u+.12, H, .1), C['dalle'])+p(f.q(u+.05, -3, u+.12, H, .1), C['cote'])
    for j in range(NE): s += p(f.q(u-.17, j*ET+1.7, u+.2, j*ET+1.86, .12), C['cadre'])
    return s+f.dalle(-.1, H, L, H+.75, .8, None, C['dalle'], C['dessous'])


def cinquieme(ouvert, c, interieur=None):
    """La fenêtre de Winston : la pièce, le rideau qui s'écarte, la lumière qui déborde sur la façade."""
    f, (_, i, j) = A, CINQ; u, v = .82+i*LA, 1.0+j*ET; w, h, e = 1.72, HF, -.42; O = f.q(u, v, u+w, v+h); s = ''
    tire, ouvert = ouvert, min(1, ouvert)                      # au-delà de 1, les rideaux sortent du cadre
    if ouvert > .001:                                           # halo tramé, puis lumière sur l'appui
        s += p(f.q(u-2.3, v-2.5, u+w+2.3, v+h+2.1), 'url(#gR)', op=ouvert)
    if interieur: q = p(O, NO)+g(EMB, interieur)
    else: q = p(O, VF)+p(f.q(u, v, u+w, v+h*.8, e), c)+p(f.q(u, v+h*.78, u+w, v+h, e), VF)+p(f.bande([(u+w*.95, v+h, e), (u+w*.95, v, e), (u+w*.15, v, e)]), 'url(#hr)')
    if not interieur:
        a, b = f.pt(u+w*.47, v+h*.99, e), f.pt(u+w*.47, v+h*.9, e); q += tr(f'M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}', NO, 4)+p(f'M{b[0]-20:.0f} {b[1]+13:.0f}L{b[0]-6:.0f} {b[1]-3:.0f}H{b[0]+7:.0f}L{b[0]+21:.0f} {b[1]+13:.0f}Z', NO)+el(b[0], b[1]+14, 9, 6, PA)
        x, y = f.pt(u+w*.5, v, e); k = abs(f.pt(u, v, e)[1]-f.pt(u, v+h, e)[1])/HF*1.72/400
        q += g(f'translate({x+6:.0f} {y+k*92:.0f}) scale({k*1.06:.3f})', winston()+tr('M50 -316C74 -300 84 -250 82 -170', c, 7)+tr('M30 -384C36 -362 32 -346 26 -334', TC if 0 else PO, 5))
    m_ = min(1, ouvert*2.2); q += p(f.bande([(u, v+h, 0), (u+w, v+h, 0), (u+w, v+h, e), (u, v+h, e)]), teinte('#0a0c11', VF, m_))+p(f.bande([(u+w, v, 0), (u+w, v+h, 0), (u+w, v+h, e), (u+w, v, e)]), teinte(VF, VE, m_))
    for m in (0, 1):                                           # rideaux, avec leurs plis
        l = w*mix(.52, .16, ouvert); dehors = .8*w*max(0, tire-1)
        for n in range(4):
            a = u+l*n/4-dehors if m == 0 else u+w-l*(n+1)/4+dehors; q += p(f.bande([(a, v-.1, e+.08), (a+l/4, v-.1, e+.08), (a+l/4, v+h, e+.08), (a, v+h, e+.08)]), teinte(('#262c38', '#1a1f29')[n % 2], (VF, VN)[n % 2], min(1, ouvert*2.2)))
    s += p(O, NO)+clip(O, q)
    return s+appui(f, u, v, w, h, teinte('#2a3140', PA, ouvert), teinte('#0a0c11', '#5c170c', ouvert), teinte('#10141c', '#aeb3a9', ouvert), teinte('#161a24', '#6b3a34', ouvert), teinte('#2d3544', '#a8604f', ouvert))


def ciel(balai):
    s = fond(TN)
    for k, y in enumerate((560, 700, 830, 950, 1070)): s += p(f'M-10 {y}C200 {y-70} 420 {y+20} 640 {y-34}C820 {y-76} 960 {y-10} 1100 {y-50}V{y+150}H-10Z', f'url(#c{k})')
    for x, y, l in ((90, 170, 250), (760, 96, 330), (30, 330, 170), (880, 270, 240)):
        s += p(f'M{x} {y}C{x+l*.2:.0f} {y-34} {x+l*.45:.0f} {y-30} {x+l*.55:.0f} {y-12}C{x+l*.75:.0f} {y-26} {x+l:.0f} {y-8} {x+l*1.15:.0f} {y+6}C{x+l*.8:.0f} {y+14} {x+l*.3:.0f} {y+12} {x} {y}Z', '#0c363b')
    # le ministère : pyramide en terrasses, minuscules fenêtres
    for k in range(9):
        w, y = 46+k*31, 392+k*66; s += p(f'M{985-w} {y}H{985+w}L{985+w+16} {y+68}H{985-w-16}Z', '#0c363b')+p(f'M{985-w} {y}H{985-w*.35:.0f}L{985-w*.35-7:.0f} {y+68}H{985-w-16}Z', TF)+p(f'M{985-w} {y}H{985+w}V{y+7}H{985-w}Z', TU)
        s += ''.join(p(f'M{985-w*.3+n*22:.0f} {y+24}h9v17h-9Z', TU if (n*7+k*3) % 5 == 0 else '#082a2e') for n in range(int(w*1.25/22)))
    return s


def helico(x, y, a, k=1, t=0):
    c = math.cos(t*19)
    return g(f'translate({x} {y}) rotate({a}) scale({k})', p('M-66 -6C-60 -40 -10 -48 26 -34L128 -26L150 -58L162 -56L156 -14L40 6C16 32 -46 30 -66 -6Z', NO)+p('M-58 -8C-52 -32 -26 -38 -10 -36V-6Z', TC)+tr('M-46 34H44M-26 22L-30 34M20 20L26 34', NO, 6)+tr('M0 -44V-62', NO, 7)+g(f'scale({mix(.35, 1, abs(c)):.3f} 1)', p('M-150 -66L0 -72L150 -62L0 -58Z', NO))+p('M-150 -65Q0 -84 150 -63Q0 -50 -150 -65Z', NO, op=.28)+el(-34, 30, 13, 9, PA))


def facade(cinq=VE, ouvert=1., balai=.5, t=0, interieur=None):
    s = ciel(balai); hx, hy = 210+14*math.sin(1.1*t), 150+9*math.sin(1.7*t); bx = mix(150, 640, balai)
    s += p(f'M{hx} {hy+26}L{bx-250:.0f} 1400H{bx+130:.0f}Z', TF)+p(f'M{hx} {hy+26}L{bx-170:.0f} 1400H{bx+60:.0f}Z', 'url(#l1)', op=.6)
    s += mur(B, 'B', SOMBRE, 4)+p(B.q(0, -3, 15, 36), 'url(#hf)', op=.8)
    s += mur(A, 'A', SOMBRE, 4)
    faisceau = f'M{hx+60} {hy-20}L{bx-250:.0f} 1400H{bx+130:.0f}L{hx+255} {hy-60}Z'
    s += clip(faisceau, clip(A.q(0, -3, 4*LA+.5, NE*ET+1.35, .1), mur(A, 'A', CLAIR, 4)))
    s += tr('M%.0f %.0fL%.0f %.0f' % (*A.pt(0, -3), *A.pt(0, NE*ET+.6)), '#3b4456', 6)
    s += cinquieme(ouvert, cinq, interieur)
    # le toit : antennes, réservoir
    x, y = A.pt(3, NE*ET+1.3); s += tr(f'M{x:.0f} {y:.0f}V{y-96:.0f}M{x-44:.0f} {y-76:.0f}H{x+44:.0f}M{x-30:.0f} {y-52:.0f}H{x+30:.0f}', NO, 7)
    s += helico(hx+18, hy-6, -7+2*math.sin(1.3*t), .92, t)
    # premier plan : la rue en ruine, à contre-jour ; laisse la place au sous-titre
    s += p('M-10 1400V1206L58 1198L64 1160H96L100 1194L188 1184L206 1222L262 1216L270 1252L372 1240L420 1272L560 1262L640 1284L760 1258L776 1212H812L816 1246L912 1230L930 1180L1010 1166L1100 1176V1400Z', '#0a0c11')
    s += tr('M-10 1206L58 1198L64 1160H96L100 1194L188 1184L206 1222L262 1216L270 1252L372 1240L420 1272L560 1262L640 1284L760 1258L776 1212H812L816 1246L912 1230L930 1180L1010 1166L1100 1176', TF, 5)
    s += tr('M-10 1120C260 1196 700 1190 1100 1090', NO, 4)
    return s


if __name__ == '__main__':
    O = Path('out/orwell-pilotes'); O.mkdir(parents=True, exist_ok=True); Image.fromarray(image(facade(), MOTIFS)).save(O/'facade.jpg', quality=95)
