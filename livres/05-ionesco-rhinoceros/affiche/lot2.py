"""Livre 05, plans 10 à 19 : les affiches, le logicien, le journal, l'escalier, Madame Bœuf."""
import sys
from commun import *
from affiche import _f
from corps import pli
from scene import chute
import pilotes as L0, lot1 as L1, bureau as BU, papier as PA

# ------------------------------------------------------------ 10 : une corne contre deux
ANN, TIRE = (789, 700), 21.50                                         # l'anneau au bout de la corde ; le parapluie tire sur « deux »
def tire(t): return sort(TIRE+.04, TIRE+.40, t)


def corde(t):
    """L'affiche « deux » attend, roulée en haut du mur ; une corde pend, avec un anneau."""
    k = mix(.03, 1, tire(t)); y0 = 116+610*k; y1 = ANN[1]+640*tire(t); x = ANN[0]+(5*S(2.2*t) if t < TIRE-.1 else 0); return tr(f'M789 {y0:.1f}Q{789+x*.0:.1f} {(y0+y1)/2:.1f} {x:.1f} {y1-13:.1f}', OM, 5)+el(x, y1, 13, 13, 'none', JA, 6)


SC = (10, -900, 1560)                                                 # ce que l'affiche « une » montre de la scène du 9 : x, y, largeur
def photo(t):
    """La scène du 9 est l'image imprimée sur l'affiche : même dessin, même instant."""
    k = 398/SC[2]; return clip('M16 16H414V594H16Z', g(f'translate(16 16) scale({k:.5f}) translate({-SC[0]} {-SC[1]})', L1.dessin_89(t, True)))


def affiche_rhino(n, t, t0, bandeau=0):
    """Affiche de 430 × 610, collée de haut en bas à partir de t0."""
    k = sort(t0, t0+.26, t) if n == 1 else mix(.03, 1, tire(t))
    if k <= 0: return ''
    f, e = (RO, RM) if n == 2 else (CR, OM)
    s = p(carre(0, 0, 430, 610), f)+p('M0 610V420L430 220V610Z', e)+(photo(t) if n == 1 else '')+p(carre(16, 16, 398, 578), 'none', NO, 7)
    if n == 2: s += g('translate(214 440) scale(1.62)', tete())+p('M20 440H410V594H20Z', f)
    b = rampe(bandeau, bandeau+.28, t); s += g(f'translate(0 {175*(1-b):.1f})', p('M20 440H410V590H20Z', NO)+f'<text x="215" y="556" text-anchor="middle" font-family="Liberation Sans Narrow, Arial Narrow, sans-serif" font-weight="bold" font-size="112" fill="{CR}">{"UNE !" if n == 1 else "DEUX !"}</text>')
    c = carre(-6, -6, 442, 6+616*k); s = clip(c, s)
    if k < 1: s += p(carre(-4, 610*k-20, 438, 34), OM)+p(carre(-4, 610*k+4, 438, 10), JF)
    return s


def brique(x0, x1, y0=-60, y1=1500, g0=3):
    s = p(carre(x0, y0, x1-x0, y1-y0), RM); r = random.Random(g0)
    for y in range(y0, y1, 44):
        for x in range(x0-60, x1, 104):
            if r.random() < .16: s += p(carre(max(x0, x+(y//44 % 2)*50), y, 84, 28), r.choice((RF, '#a32a1a')))
    return s


def vieux_papiers():
    s = ''
    for x, y, w, h, a, c in ((40, 60, 300, 380, -2, OM), (300, 120, 330, 420, 1.5, '#c9b792'), (640, 40, 360, 400, -1, OM), (900, 180, 240, 360, 2.5, '#c9b792')):
        s += g(f'translate({x} {y}) rotate({a})', p(f'M0 8L{w*.3} 0L{w*.62} 12L{w} 4L{w-10} {h*.5}L{w} {h-20}L{w*.7} {h}L{w*.4} {h-26}L6 {h-6}L-8 {h*.4}Z', c)+''.join(p(carre(30, 40+i*52, (w-60)*(1 if i % 3 else .6), 24 if i % 3 == 0 else 10), '#a08c68') for i in range(int((h-90)//52))))
    return s


def parapluie(c=NO): return p('M-6 0L-3 -190L0 -232L3 -190L6 0Z', c)+p('M-26 -40Q-20 -150 0 -196Q20 -150 26 -40Q0 -56 -26 -40Z', c)+tr('M0 0V26Q0 44 -16 44Q-28 42 -26 28', c, 8)


VOL0, VOL1 = 21.98, 23.06                                              # le canotier s'envole de la foule et se pose sur le logicien
def canotier(): return p('M-72 6Q0 -6 72 6Q50 16 0 14Q-50 16 -72 6Z', OM)+p('M-42 -40H42L44 6H-44Z', CR)+p('M14 -40H42L44 6H18Z', OM)+p('M-43 -14H43L44 0H-44Z', RO)


def vol_canotier(t):
    """10 → 11 : l'homme bondit d'indignation, son canotier s'envole ; la caméra le suit jusqu'à la tête du logicien."""
    if not VOL0 <= t < VOL1: return ''
    v = _f(VOL0, VOL1, t); q = v*v*(3-2*v); x0, y0 = 640, 1030; x1, y1 = TAB[0]+262, 760-1.72*160; x, y = mix(x0, x1, q), mix(y0, y1, v)-430*4*v*(1-v)*.62; return g(f'translate({x:.1f} {y:.1f}) rotate({360*q+16*S(PI*2*v)-3*q:.1f}) scale({mix(1.21, 1.72, q):.3f} {mix(1.21, 1.72, q)*(1-.35*abs(S(PI*2*v))):.3f})', canotier())


def dispute(t):
    """La foule de dos ; deux camps qui se penchent l'un vers l'autre."""
    s = ''; A = sort(20.76, 21.0, t)*(1-rampe(21.4, 21.7, t)); B = sort(21.6, 21.85, t)
    for q, (x, k, gn, ph, arm) in enumerate(((60, 1.12, 'plume', .3, 1), (238, 1.0, 'melon', 2.2, 0), (408, 1.1, 'femme', 4.0, 2), (650, 1.08, 'canotier', 1.1, 2), (835, 1.0, 'femme', 3.0, 0), (1010, 1.14, 'melon', 5.1, 1))):
        cp = q < 3; e = (A if cp else B); X = x+(1 if cp else -1)*(14+16*S(5.5*t+ph)); Y = 1262-46*e*abs(S(9*t+ph))-10*abs(S(6*t+ph)); a = (1 if cp else -1)*(5+4*S(5.5*t+ph))
        b = p('M-108 30H108V260H-108Z', NO)+L0.dos(t, '' if q == 3 else gn, ph, NO, 0)+L0.col(q)+(g('translate(0 -190)', canotier()) if q == 3 and t < VOL0 else '')
        if arm == 1:
            w = 20*S(8*t+ph)+12*e; m = ((86 if cp else -86)+w, -268-34*e-20*abs(S(7*t+ph))); ep = (78 if cp else -78, -62); c = pli(ep, m, 112, 116, -1 if cp else 1)
            ang = (58 if cp else -58)+1.5*w
            if q == 5:                                                 # la pointe attrape l'anneau, puis tire vers le bas
                h = rampe(TIRE-.42, TIRE-.06, t)*(1-rampe(TIRE+.34, TIRE+.62, t))
                if h > 0:
                    e_ = k*1.12; ux, uy = (ANN[0]-X)/e_, (ANN[1]+230*rampe(TIRE, TIRE+.3, t)-Y)/e_; a_ = math.radians(-a); ux, uy = ux*C(a_)-uy*S(a_), ux*S(a_)+uy*C(a_); g2 = -36; m2 = (ux-243*S(math.radians(g2)), uy+243*C(math.radians(g2)))
                    m = (mix(m[0], m2[0], h), mix(m[1], m2[1], h)); ang = mix(ang, g2, h); d_ = math.hypot(m[0]-ep[0], m[1]-ep[1])
                    if d_ > 224: m = (ep[0]+(m[0]-ep[0])*224/d_, ep[1]+(m[1]-ep[1])*224/d_)
                    c = pli(ep, m, 112, 116, -1 if cp else 1)
            b = souple([([ep, c, m], (30, 23, 17))], NO, 14)+(g(f'translate({m[0]:.0f} {m[1]:.0f}) rotate({ang:.0f}) scale(1.05)', parapluie()))+b
        s += g(f'translate({X:.1f} {Y:.1f}) rotate({a:.1f}) scale({k*1.12:.3f})', b)
    return s


# ------------------------------------------------------------ 11 à 13 : la démonstration
TAB = (1790, 860)                                                     # la table du logicien, dans le même monde que le mur aux affiches
SOC = [(-82, 0, 1), (-80, -26), (-60, -48), (-36, -58), (-36, -76), (-52, -96), (-60, -122), (-59, -152), (-46, -184), (-22, -204), (8, -209), (34, -200), (48, -182), (50, -167), (56, -160), (51, -152), (60, -139), (69, -129), (62, -121), (54, -119), (62, -110), (68, -92), (62, -70), (46, -50), (38, -40), (54, -24), (72, -12), (76, 0, 1)]


MB2, MB3, MB4 = '#c3ae83', '#a08a60', '#7d6843'                     # les ombres du marbre
def boucle(x, y, r, a=0, c=MB3, w=3.6):
    """Une mèche de marbre : une petite volute."""
    return g(f'translate({x} {y}) rotate({a})', tr(f'M{-r} {r*.5:.1f}C{-r*1.1:.1f} {-r:.1f} {r:.1f} {-r*1.2:.1f} {r} {r*.1:.1f}C{r} {r*.9:.1f} {-r*.3:.1f} {r*.9:.1f} {-r*.25:.1f} {r*.1:.1f}', c, w))


@lru_cache(None)
def socrate(c=CR, o=OM, plat=False):
    """Buste de philosophe en marbre, de profil vers la droite, 209 de haut : front dégarni et ridé, nez camus, barbe et couronne de boucles, drapé, son nom sur le socle."""
    d = lisse(SOC); s = p(d, c)
    if plat: return s
    barbe = lisse([(-14, -128), (2, -120), (20, -122), (36, -129), (54, -121), (64, -108), (70, -90), (63, -68), (46, -48), (30, -44), (12, -56), (-4, -76), (-14, -100)])
    cheveux = lisse([(-64, -160), (-48, -168), (-34, -160), (-26, -146), (-18, -136), (-20, -118), (-30, -108), (-30, -90), (-42, -78), (-60, -100), (-68, -130)])
    # les masses d'ombre : l'arrière du crâne, le cou, la joue
    s += clip(d, p('M-100 10V-215H-30C-62 -170 -50 -120 -20 -96C-34 -70 -30 -30 -16 10Z', o)+p('M-20 -96C-6 -70 14 -50 40 -40L30 -20C4 -34 -20 -60 -34 -76Z', MB2)+p('M-4 -134C8 -130 16 -132 24 -140C20 -128 10 -120 -2 -122Z', o)+p('M-40 -190C-20 -202 0 -204 14 -203C-6 -196 -24 -184 -36 -168Z', '#fffaf0'))
    # la couronne de cheveux, puis la barbe : des boucles rangées, comme sur les bustes antiques
    s += clip(d, p(cheveux, MB2)+''.join(boucle(x, y, r, a) for x, y, r, a in ((-52, -154, 8, -20), (-34, -148, 8, 10), (-58, -136, 8, -10), (-41, -131, 8, 20), (-26, -128, 7, 0), (-56, -117, 8, 0), (-39, -113, 8, 15), (-25, -112, 6, 30), (-48, -99, 7, 0), (-34, -96, 6, 20), (-41, -84, 5, 0))))
    s += clip(d, p(barbe, MB2)+p('M44 -126C60 -116 70 -98 66 -76C60 -60 50 -50 40 -46C52 -70 54 -100 44 -126Z', '#d3c096')+''.join(tr(f'M{x} {y}C{x+a} {y+14} {x-3} {y+26} {x+e} {y+l}', MB3, 3.6) for x, y, a, e, l in ((-6, -114, 8, 7, 30), (6, -114, 8, 7, 40), (18, -110, 8, 7, 46), (30, -106, 8, 5, 48), (42, -106, 8, 3, 46), (54, -106, 7, 1, 38)))
              + ''.join(boucle(x, y, r, a, MB4, 3.2) for x, y, r, a in ((6, -78, 6, 0), (20, -64, 6.5, 10), (34, -56, 6.5, 0), (48, -58, 6, -20), (59, -70, 5.5, -40))))
    s += p('M22 -127C32 -139 50 -135 64 -121C52 -113 32 -114 22 -127Z', c)+tr('M30 -126Q44 -131 58 -121M36 -121Q46 -124 54 -119', MB3, 2.4)+tr('M44 -110Q54 -106 62 -110', MB4, 4)                          # moustache, lèvres
    # l'arcade, l'œil sans pupille, la poche, les rides
    s += p('M18 -163Q36 -176 54 -165L53 -157Q36 -166 20 -156Z', MB2)+p('M27 -153Q38 -161 49 -152Q38 -145 27 -153Z', '#fffaf0')+tr('M25 -152Q38 -162 50 -152', MB4, 3.4)+tr('M28 -150Q38 -144 47 -149', MB3, 2.4)+tr('M26 -144Q36 -138 46 -142', o, 3)+tr('M22 -156L13 -161M21 -151L11 -152M22 -147L13 -143', MB2, 2.2)
    s += clip(d, tr('M8 -191Q26 -199 44 -189M4 -183Q26 -192 47 -182M6 -175Q26 -184 48 -175', MB2, 3))
    s += p('M50 -160C54 -152 60 -146 66 -136L56 -138C52 -144 50 -152 50 -160Z', o)+tr('M54 -131Q59 -128 64 -128', MB4, 3.4)+tr('M50 -140Q46 -133 51 -129', MB2, 3)                                      # le nez camus
    s += el(-12, -146, 10, 15, c)+tr('M-17 -152C-14 -162 -3 -158 -4 -148C-5 -140 -10 -138 -11 -133M-13 -150Q-8 -150 -9 -143', MB3, 3.2)                               # l'oreille
    # le drapé, en plis pleins
    s += clip(d, p('M-90 10V-20C-60 -50 -34 -50 -10 -30C14 -12 50 -10 84 4V10Z', c)+''.join(p(q, MB2) for q in ('M-72 -30C-44 -34 -18 -16 16 8L4 9C-26 -10 -48 -24 -76 -22Z', 'M-82 -12C-58 -14 -40 -6 -24 8L-38 9C-52 0 -66 -4 -84 -3Z', 'M-44 -46C-16 -42 12 -18 54 2L44 5C8 -10 -18 -32 -48 -39Z'))+tr('M-60 -39C-34 -38 -8 -20 28 2M-20 -40C4 -34 30 -18 66 -4', MB3, 2.6)+el(-34, -37, 7, 7, MB2)+el(-35, -38, 4, 4, c))
    s += tr('M-30 -200L-24 -188L-29 -178L-22 -168', MB2, 2.2)                                                  # une fêlure
    return s+p('M-66 -3H60L52 9H-58Z', o)+p('M-66 -3H60L58 0H-64Z', c)+p('M-60 9H54V34H-60Z', NO)+p('M-70 30H64V38H-70Z', NO)+tr('M-58 11H52', '#5a4636', 3)+f'<text transform="translate(-3 27) scale(-1 1)" text-anchor="middle" font-family="Liberation Serif, serif" font-weight="bold" font-size="15.5" letter-spacing="2" fill="{OM}">ΣΩΚΡΑΤΗΣ</text>'


CHAT_C = 'M-58 0C-66 -20 -66 -40 -60 -58C-54 -80 -44 -96 -40 -112L-28 -140H28L40 -112C44 -96 54 -80 60 -58C66 -40 66 -20 58 0Z'
CHAT_T = 'M-54 -176L-58 -238L-24 -210Q0 -218 24 -210L58 -238L54 -176C54 -166 60 -160 62 -156L50 -154L52 -146L38 -146C28 -132 12 -126 0 -126C-12 -126 -28 -132 -38 -146L-52 -146L-50 -154L-62 -156C-60 -160 -54 -166 -54 -176Z'
def chat_face(c, yeux=False, q=0, moust=True):
    """Chat noir assis, de face, 230 de haut ; origine entre les pattes. La lampe, à sa gauche, borde son poil ; il nous regarde."""
    B, V, O_ = '#e88463', '#8a4028', '#3d2a20'; queue = f'M50 -14C100 -4 {120+q:.1f} -50 {96+q:.1f} -100'
    s = tr(queue, c, 19)+tr(f'M58 -7C96 -2 {111+q:.1f} -46 {90+q:.1f} -92', V, 2.6)
    s += p(CHAT_C, c)+clip(CHAT_C, g('translate(5 0)', p('M-90 10V-150H-20V10Z', B)+p(CHAT_C, c))+tr('M58 -52C40 -62 26 -44 28 -14M-56 -46C-40 -58 -26 -44 -28 -14', O_, 4)+tr('M0 -58V-10M-14 -4V-14M14 -4V-14M-26 -4V-12M26 -4V-12', O_, 3.4))
    s += tr('M-20 -118Q-14 -104 -8 -98M20 -118Q14 -104 8 -98M-10 -112Q-6 -98 0 -86Q6 -98 10 -112M-14 -92Q-8 -80 -3 -74M14 -92Q8 -80 3 -74', O_, 3.2)      # le poil du poitrail
    s += p('M-46 0Q-46 -15 -28 -15Q-8 -15 -6 0ZM6 0Q8 -15 28 -15Q46 -15 46 0Z', c)+tr('M-34 -1V-8M-20 -1V-8M20 -1V-8M34 -1V-8M-45 -3Q-43 -14 -28 -15', O_, 3)
    s += p(CHAT_T, c)+clip(CHAT_T, g('translate(5 1)', p('M-90 -100V-250H-10L-40 -100Z', B)+p(CHAT_T, c)))
    s += p('M-49 -186L-52 -224L-31 -206C-40 -202 -46 -196 -49 -186ZM49 -186L52 -224L31 -206C40 -202 46 -196 49 -186Z', '#6e2f1f')+tr('M-46 -196L-40 -209M46 -196L40 -209M-41 -194L-34 -205M41 -194L34 -205', c, 2.4)
    s += tr('M-8 -207L-5 -194M0 -209V-193M8 -207L5 -194', O_, 3.4)                                              # les rayures du front
    s += p('M-17 -152C-17 -161 -7 -162 0 -156C7 -162 17 -161 17 -152C16 -143 5 -140 0 -145C-5 -140 -16 -143 -17 -152Z', O_)
    if moust: s += ''.join(tr(f'M{sg*20} {y0}Q{sg*58} {y1-5} {sg*w} {y1}', k, l) for k, l in ((c, 4.6), (OM, 1.8)) for sg in (-1, 1) for y0, w, y1 in ((-155, 96, -170), (-151, 100, -153), (-147, 90, -137)))
    if yeux:
        for sg in (-1, 1):
            h = 13*yeux+1; oe = f'M{sg*9} -176Q{sg*20} {-180-h:.1f} {sg*37} -187Q{sg*36} {-178+h*.75:.1f} {sg*22} {-179+h*.8:.1f}Q{sg*13} {-176+h*.5:.1f} {sg*9} -176Z'
            s += p(oe, CR)+clip(oe, p(f'M{sg*9} -200H{sg*40}V-186Q{sg*22} -190 {sg*9} -181Z', OM)+el(sg*23, -181, 4, 9.5, NO)+el(sg*23+2.5, -185, 1.8, 1.8, '#fffaf0'))
    return s+p('M-6.5 -160Q0 -163 6.5 -160Q5 -153 0 -151Q-5 -153 -6.5 -160Z', RO)+tr('M0 -151V-147Q-5 -142 -10 -146M0 -147Q5 -142 10 -146', NO, 2.8)


def boiserie(lu=0):
    """Le bas du mur. lu : 0 dans l'ombre, 1 et 2 dans les deux ronds de lumière de la lampe."""
    n = lambda c_: teinte(c_, (RO, '#cf4a2c', '#dc5f3c')[lu], (0, .72, .84)[lu]); s = p(carre(1262, 560, 1740, 236), n('#8f2415'))+p(carre(1262, 548, 1740, 16), ('#cf4a2c', '#dc6a48', '#e98a66')[lu])+p(carre(1262, 564, 1740, 7), n(RF))
    return s+''.join(p(carre(x, 600, 150, 166), n('#7a1d11'))+p(carre(x+9, 609, 141, 157), n('#b8402a'))+p(carre(x+9, 609, 132, 148), n('#8a2214')) for x in range(1290, 2960, 186))


def cafe():
    """Ce qu'il y a au mur : une étagère de bouteilles, un chapeau et une écharpe au portemanteau."""
    s = ''
    r = random.Random(5)
    for y in (66,):                                                   # l'étagère, tout en haut : la lumière de la lampe n'y monte pas
        s += p(carre(1330, y, 1100, 15), RN)+p(carre(1330, y+15, 1100, 6), '#7a1d11')+''.join(p(f'M{x} {y+21}h14v34q-14 -8 -14 -34Z', RN) for x in (1390, 1760, 2130, 2380)); x = 1352
        while x < 2400:
            w = r.choice((30, 36, 44)); h = r.uniform(84, 132); co, cl = r.choice(((RN, RF), ('#5c2a12', '#8a4a22'), (RF, RM), (OL, JF), ('#d8c8a6', CR)))
            s += p(f'M{x} {y}V{y-h*.62:.0f}Q{x} {y-h*.74:.0f} {x+w*.34:.0f} {y-h*.80:.0f}V{y-h:.0f}H{x+w*.66:.0f}V{y-h*.80:.0f}Q{x+w} {y-h*.74:.0f} {x+w} {y-h*.62:.0f}V{y}Z', co)+p(carre(x+w*.16, y-h*.58, w*.14, h*.5), cl)+p(carre(x+w*.30, y-h-5, w*.40, 9), NO)
            if r.random() < .6: s += p(carre(x, y-h*.46, w, h*.24), OM if co != '#d8c8a6' else RF)
            x += w+r.choice((8, 10, 30))
    # le portemanteau, derrière le logicien
    s += p(carre(2236, 236, 12, 560), NO)+p('M2196 796Q2242 760 2288 796Z', NO)+tr('M2242 262Q2204 262 2200 226M2242 262Q2280 262 2284 226M2242 330Q2272 330 2276 304', NO, 9)+el(2242, 230, 11, 11, NO)+p('M2166 226Q2202 212 2238 226Q2202 240 2166 226ZM2180 222C2178 184 2224 184 2224 222Z', '#2b0d08')+p('M2276 300C2300 380 2310 500 2296 560H2262C2262 470 2262 380 2268 306Z', '#2b0d08')
    return s


def dessus_table(X, PL):
    """Sur la table du logicien : ses livres, sa tasse, la feuille de son raisonnement et sa plume."""
    s = el(X+222, PL+34, 88, 13, RF)
    for dx, y, w, h, co, cd in ((150, 8, 150, 26, '#5c2a12', OM), (160, -16, 134, 24, NO, JF), (146, -38, 144, 22, OL, OM)):       # trois livres empilés
        s += p(carre(X+dx, PL+y, w, h), co)+p(carre(X+dx+16, PL+y, 6, h), cd)+p(carre(X+dx+w-34, PL+y, 6, h), cd)+p(carre(X+dx, PL+y+h-4, w, 4), '#120b08', op=.35)
    s += el(X-176, PL+46, 48, 9, RF)+el(X-178, PL+41, 44, 9, OM)+el(X-178, PL+39, 36, 6, MB3)+tr(f'M{X-152} {PL+18}q20 -2 18 10q-3 10 -22 7', CR, 5)+p(f'M{X-204} {PL+8}H{X-150}Q{X-152} {PL+38} {X-166} {PL+40}H{X-188}Q{X-202} {PL+38} {X-204} {PL+8}Z', CR)+p(f'M{X-164} {PL+8}H{X-150}Q{X-152} {PL+38} {X-166} {PL+40}H{X-176}Q{X-164} {PL+30} {X-164} {PL+8}Z', OM)+el(X-177, PL+8, 27, 5, OM)+el(X-177, PL+9, 22, 3.4, '#3a1a0e')
    s += p(f'M{X-40} {PL+36}L{X+42} {PL+33}L{X+62} {PL+55}L{X-46} {PL+58}Z', RF)+p(f'M{X-42} {PL+32}L{X+40} {PL+29}L{X+60} {PL+51}L{X-48} {PL+54}Z', CR)+''.join(tr(f'M{X-34-i*1.6:.1f} {PL+37+i*5}L{X+(28, 38, 18)[i]} {PL+35+i*5}', MB4, 2) for i in range(3))
    return s+p(f'M{X+30} {PL+48}C{X+62} {PL+30} {X+92} {PL+22} {X+112} {PL+24}C{X+100} {PL+38} {X+68} {PL+46} {X+30} {PL+48}Z', OM)+tr(f'M{X+24} {PL+50}Q{X+66} {PL+40} {X+108} {PL+25}', MB4, 2)


def logicien(t):
    """Derrière la table, de profil vers la gauche, sans bras : canotier, lorgnon, barbiche. Origine : milieu de la base du buste."""
    dem = rampe(24.0, 24.2, t); r = 1.5*S(2*t); s = buste(0, HOMME, NO, None, r)+p('M22 -88L52 -84L40 -60L26 -78Z', NO)+tr('M20 -66C34 -52 40 -30 40 0M20 -66L34 -44L24 -34L34 0', '#4a3a2c', 4)+p('M14 -72L30 -78L38 -60L24 -58Z', CR)+p('M22 -66L38 -76V-54ZM22 -66L10 -58L12 -76Z', RO)+p('M-6 -22L4 -40L10 -26L18 -36L20 -20Z', CR)+tr('M38 -10Q14 6 -4 -8', JF, 3)
    s += el(38, -136-r, 11, 11, 'none', CR, 4)+tr(f'M30 {-128-r:.0f}Q14 -100 24 -52', OM, 3)+(g(f'translate(0 {-160-r-7*abs(amorti(t-VOL1, 1, 7, 18)):.1f}) rotate(3)', canotier()) if t >= VOL1 else '')
    return g(f'scale(-1 1) rotate({5*S(5.2*t)*dem+2*S(1.6*t):.2f} -10 0)', s)


def lampe(t, on):
    """Une lampe à huile ; c'est elle qui fait les ombres."""
    f = 4*S(17*t)*on; s = p('M-34 0Q-30 -16 0 -16Q30 -16 34 0Z', JF)+p('M-9 -14H9V-34H-9Z', JF)+p('M-30 -34C-40 -62 40 -62 30 -34Z', JO)+p('M6 -56C40 -58 34 -40 30 -34H6Z', JF)
    return s+p('M-20 -56C-30 -92 -14 -106 -13 -132H13C14 -106 30 -92 20 -56Z', CR, op=.5)+(p(f'M-9 -60C-14 -78 {-3+f:.0f} -86 {f:.0f} -104C{5+f:.0f} -86 14 -78 9 -60Z', CR) if on > .1 else '')


PB0, PB1 = L1.RECUL, 20.55                                              # le recul du 9 vers le 10
def cam13(t):
    pan = douce(22.05, 23.05, t); zo = douce(24.3, 25.3, t); return zoom(mix(1.04, 1.05, pan), 1.60, zo)*(1+.013*(t-19.5)), mix(mix(540, 1800, pan), TAB[0]-8, zo), mix(mix(680, 560, pan), 545, zo)


def lampe_x(t):
    """La flamme se balance pendant que la lumière tourne : c'est elle qui entraîne les ombres."""
    return S(PI*_f(26.3, 28.5, t))


def ombres_13(t):
    """Les deux ombres au mur, en points du monde de la table. Celle du chat monte, s'étire et retombe en rond sur celle de Socrate ;
    elles se rejoignent comme deux gouttes. Rend (formes, moustaches)."""
    X, PL = TAB[0], 700; e = _f(26.3, 28.45, t); e = e*e*(3-2*e); e = mix(e, e*e*(3-2*e), .4); arc = S(PI*e); k = mix(1.15, 1.72, rampe(24.0, 25.2, t)); saut = chat_y(t)
    # Socrate se penche vers elle, puis se redresse
    sx, sk, pen = mix(X+104, X+22, e)+16*arc, mix(math.tan(math.radians(8)), 0, e), math.radians(5*arc-1.2*S(1.5*t)*(1-arc)); So = []
    for a, b in ((q[0], q[1]) for q in lissage(SOC, 8)): u, v = -k*a*(1+.05*arc), k*b*(1-.04*arc); u += sk*v; So.append((sx+u*C(pen)-v*S(pen), PL+4+u*S(pen)+v*C(pen)))
    F, M = [So], []
    if t > 24.9:
        x = mix(X-196, X+17, e)-26*arc; y = mix(PL+4, PL-82, e)-118*arc*(1-.25*e)+saut*1.6; c = mix(1.42, 1.30, e); ex, ey = c*(1+.16*arc-.10*S(2*PI*e)), c*(1+.20*arc+.12*S(2*PI*e)); ro = math.radians(-11*S(2*PI*e)*1.0+6*arc+1.5*S(2*t)*(1-arc)); q_ = 14*S(3*t)+26*arc
        T = lambda P: [(x+ex*a*C(ro)-ey*b*S(ro), y+ex*a*S(ro)+ey*b*C(ro)) for a, b in P]
        from shapely.geometry import LineString
        F += [T([z_[:2] for z_ in lissage([(-74, 230, 1), (-60, 20), (-62, -50), (-40, -110), (-28, -140), (28, -140), (40, -110), (62, -50), (60, 20), (74, 230, 1)], 6)]),
              T(points('M-54 -176L-58 -238L-24 -210Q0 -218 24 -210L58 -238L54 -176C52 -140 26 -126 0 -126C-26 -126 -52 -140 -54 -176Z', 8)),
              LineString(T(points(f'M50 -14C100 -4 {120+q_:.1f} -50 {96+q_:.1f} -100', 10))).buffer(8.5*c)]
        M = [T([(sg*34, y0), (sg*w, y1)]) for sg in (-1, 1) for y0, w, y1 in ((-156, 96, -170), (-150, 98, -148))]
    return F, M


def ovale(x, y, a, b): return f'M{x-a:.1f} {y:.1f}a{a:.1f} {b:.1f} 0 1 1 {2*a:.1f} 0a{a:.1f} {b:.1f} 0 1 1 {-2*a:.1f} 0Z'


def dessin_10_13(t, devant=False):
    """Un seul monde : le mur aux affiches, puis « la table d'à côté ». Une seule caméra."""
    pan = douce(22.05, 23.05, t); zo = douce(24.3, 25.3, t); X, Y = TAB
    z, cx, cy = cam13(t)
    dz = mix(_f(PB0, PB1, t), douce(PB0, PB1, t), .8); rot = 0
    if dz < 1:                                                        # la caméra recule de la scène du 9 : elle était imprimée sur l'affiche
        k = 398/SC[2]; zf = z; zj = L1.Z9(PB0)/k; ca, sa = C(math.radians(-1.6)), S(math.radians(-1.6)); z = zoom(zj, zf, dz); w = (1/z-1/zj)/(1/zf-1/zj); rot = 1.6*(1-w)
        X0, Y0 = 16+k*(540-SC[0]), 16+k*(640+40/L1.Z9(PB0)-SC[1]); cx, cy = mix(74+X0*ca-Y0*sa, cx, w), mix(128+X0*sa+Y0*ca, cy, w)
    s = '' if devant else brique(-80, 1290)+vieux_papiers()+g(f'translate(74 {128+3*S(3*t)*0}) rotate(-1.6)', affiche_rhino(1, t, 0, 20.72))+g('translate(574 116) rotate(1.8)', affiche_rhino(2, t, 21.56))+corde(t)
    # la façade du café, claire, à côté
    BO = [(1230, -400), (1262, -210), (1206, -120), (1240, 10), (1180, 90), (1216, 200), (1150, 270), (1190, 390), (1262, 470), (1226, 560), (1290, 640), (1240, 730), (1276, 860)]
    en = lissage([(a_, b_) for a_, b_ in BO], 5)[:-9]; bord = 'M'+'L'.join(f'{q_[0]:.0f} {q_[1]:.0f}' for q_ in en)
    if not devant: s += clip('M-90 -400H2990V860H-90Z', p(bord+'V900H2990V-400Z', RO)+clip(bord+'V900H2990V-400Z', p('M1100 -400H2990V-60L1100 585Z', '#a92d1b'))+boiserie()+cafe()+tr(bord, RF, 9))+p(carre(-80, 796, 3070, 64), RF)+p(carre(-80, 796, 3070, 7), '#8f2415')
    PL = 700; LA = sort(23.94, 24.12, t)                               # hauteur du plateau ; la lampe s'allume sur « démontre »
    if LA > 0:
        R = 560*LA+8*S(9*t)*LA; mur = lambda q: clip(carre(1100, -400, 1934, 1196), q); bas_ = lambda q: clip(carre(1334, -400, 1700, 400+PL+18), q); saut = chat_y(t); o = '#4a150c'; lx = 46*lampe_x(t)
        s += mur(el(X+20+lx, PL-230, R, R*.92, '#cf4a2c')+el(X+20+lx, PL-230, R*.7, R*.64, '#dc5f3c')); F, M = ombres_13(t)
        s += mur(clip(ovale(X+20+lx, PL-230, R, R*.92), boiserie(1))+clip(ovale(X+20+lx, PL-230, R*.7, R*.64), boiserie(2))+cafe())
        s += bas_(p(fondues(F, 26), o)+''.join(tr(f'M{a_[0]:.1f} {a_[1]:.1f}L{b_[0]:.1f} {b_[1]:.1f}', o, 5.5) for a_, b_ in M))
    if devant: s = ''                                                  # le premier plan seul, pour le passage au bureau
    s += p(carre(-80, 860, 3070, 700), '#8c2414')+p('M1330 860H2990V1560H860Z', RN)+''.join(tr(f'M-80 {860+8*i**1.9:.0f}H{1330-(8*i**1.9)*.67:.0f}', '#74190d', 5)+tr(f'M{1330-(8*i**1.9)*.67:.0f} {860+8*i**1.9:.0f}H2990', '#5a2113', 5) for i in range(1, 11))
    d = mix(0, 210, zo); s += g(f'translate({X+262+d:.0f} {PL+60}) scale(1.72)', p('M-78 -10C-92 40 -88 96 -78 128L-60 206H-34L-30 128L-4 126L4 206H34L36 120C52 80 70 40 66 -10Z', NO)+p('M-66 200H-26L-22 214H-88Q-86 202 -66 200ZM2 200H38L42 214H-22Q-20 202 2 200Z', NO)+tr('M96 -60V210M96 118H-20M-24 118V210M96 -30H70', RF, 9)+logicien(t))
    if t > 24.85: s += clip(carre(1334, -400, 1700, 400+PL+20), g(f'translate({X-92} {PL+14+saut:.0f}) scale(.86)', chat_face(NO, 1-.9*((t*.8) % 1 < .06), 10*S(3.4*t))))
    # la table, basse, en volume : tout est posé sur son plateau
    s += el(X+20, 1075, 330, 30, '#2b0e09')+p(f'M{X-18} {PL+20}h52V1040l86 34h-224l86 -34Z', NO)+el(X+8, PL+44, 372, 46, NO)+el(X+8, PL+26, 372, 46, RF)+el(X+8, PL+20, 372, 46, '#8a2a18')+el(X+8, PL+20, 340, 38, 'none', RF, 5)
    if t > 24.85: s += clip(carre(1334, -400, 1700, 400+PL+34), el(X-90, PL+16, 74, 11, RF) if saut < 6 else '')+clip(carre(1334, -400, 1700, 400+PL+20), g(f'translate({X-92} {PL+14+saut:.0f}) scale(.86)', chat_face(NO, 1-.9*((t*.8) % 1 < .06), 10*S(3.4*t))))
    s += dessus_table(X, PL)+el(X+76, PL+20, 72, 12, RF)+g(f'translate({X+70} {PL}) scale(-.86 .86)', socrate())+el(X-262, PL+24, 44, 9, RF)+g(f'translate({X-268} {PL+22}) scale(.95) rotate({9*lampe_x(t):.2f})', lampe(t, LA))
    s += dispute(t) if pan < 1 else ''
    s += vol_canotier(t)
    return ('' if devant else fond(RN))+g(f'translate(540 680) rotate({rot:.3f}) scale({z:.4f}) translate({-cx:.2f} {-cy:.2f})', s)


def chat_y(t):
    """Il surgit de derrière la table et retombe assis."""
    u = t-24.9
    if u < 0: return 300
    return mix(260, 0, _f(0, .22, u))-70*S(PI*_f(.06, .42, u)) if u < .42 else abs(amorti(u-.42, 7, 9, 20))


# ------------------------------------------------------------ 14 et 15 : le journal
PEAU, PEAUO = '#dcb891', '#bd9169'
BOTARD = [(-92, 0, 1), (-92, -40), (-66, -70), (-38, -84), (-40, -106), (-44, -130), (-38, -152), (-22, -168), (0, -174), (20, -168), (32, -152), (35, -138), (32, -130), (52, -116), (40, -106), (43, -99), (36, -93), (50, -72), (22, -74), (20, -62), (58, -50), (82, -24), (84, 0, 1)]


def beret(c=RF, o=RN): return p('M-50 6C-70 -22 -30 -46 12 -44C48 -40 64 -18 50 8C24 -2 -20 -2 -50 6Z', c)+p('M12 -44C48 -40 64 -18 50 8C44 5 38 3 32 2C44 -16 36 -34 12 -44Z', o)+tr('M-48 5C-20 -3 24 -3 48 7', o, 5)+el(-2, -46, 6, 6, o)


def botard(t, rire=0, ombre=None):
    """De profil vers la droite, sans bras : béret, lunettes, barbiche. Quand il rit, la mâchoire s'ouvre et les épaules sautent."""
    m = rire*(.5+.5*S(19*t)); B = [list(q) for q in BOTARD]; c = ombre or NO
    for i, dx, dy in ((15, -5, 8), (16, -6, 13), (17, -7, 15), (18, -3, 6)): B[i][0] += dx*m; B[i][1] += dy*m
    te = buste(0, [tuple(q) for q in B], c, None, 1.5*S(2*t))+('' if ombre else el(30, -138, 12, 12, 'none', CR, 4)+tr('M18 -139L-34 -144', CR, 4))+g('translate(-2 -152) rotate(-5)', beret(c, c) if ombre else beret())
    return g(f'translate(0 {-7*abs(S(9.5*t))*rire:.1f}) rotate({-7*rire+1.5*S(1.7*t):.2f} -20 -60)', te)


PEAU, PEAUO = '#dcb891', '#bd9169'


@lru_cache(None)
def contours():
    """Les deux ombres, Socrate et Botard, en 120 points chacune, dans le même sens."""
    def pts(P, n=120):
        q = lissage(P, 8); q = [a[:2] for a in q]; k = len(P)-1; q = q[:k*8+1] if len(q) >= k*8+1 else q; d = [0]
        for a, b in zip(q, q[1:]): d.append(d[-1]+math.hypot(b[0]-a[0], b[1]-a[1]))
        x, y = [a[0] for a in q], [a[1] for a in q]; t = np.linspace(0, d[-1], n); return list(zip(np.interp(t, d, x), np.interp(t, d, y)))
    R_ = [list(a) for a in BOTARD]
    for i, dx, dy in ((15, -4, 10), (16, -6, 17), (17, -8, 20), (18, -4, 9)): R_[i][0] += dx; R_[i][1] += dy      # la bouche ouverte
    return pts(SOC), pts(BOTARD), pts([tuple(q) for q in R_])


A14, B14 = 28.80, 30.10                                               # l'ombre ne bouge pas : la table s'enfonce, le bureau monte, le rond de lumière rentre dans la lampe
POUSSE0, POUSSE1 = 31.86, 32.52                                       # il pousse le journal vers nous
@lru_cache(None)
def homme_au_journal():
    """Botard de face : épaules, béret, et des lunettes où se reflète la une."""
    # lui : épaules, tête, béret ; seules ses lunettes dépassent du journal
    s = p(lisse([(170, 1300, 1), (170, 905), (178, 760), (236, 640), (360, 580), (470, 556), (610, 556), (720, 580), (844, 640), (902, 760), (910, 905), (910, 1300, 1)]), NO)+p('M430 610L540 700L650 610L620 584H460Z', CR)+p('M520 640H560L580 760H500Z', RO)
    s += g('translate(540 560)', p(lisse([(-106, 0), (-122, -120), (-116, -230), (-60, -300), (0, -312), (60, -300), (116, -230), (122, -120), (106, 0)]), NO)+el(-124, -140, 17, 32, NO)+el(124, -140, 17, 32, NO))
    s += g('translate(540 560)', p('M-138 -214C-196 -300 -110 -392 26 -384C150 -376 204 -292 144 -206C70 -240 -70 -242 -138 -214Z', RO)+p('M26 -384C150 -376 204 -292 144 -206C122 -216 100 -222 78 -226C120 -276 100 -346 26 -384Z', RM)+tr('M-134 -210C-70 -238 70 -236 142 -202', RF, 13)+el(20, -390, 14, 14, RM))
    L = ''
    for sg in (-1, 1):                                                 # le verre renvoie la une : il n'a d'yeux que pour elle
        L += el(540+sg*58, 500, 47, 47, '#120b08')+clip(rond(540+sg*58, 500, 41), p(carre(440, 440, 200, 120), CR)+g(f'translate({540+sg*58-6} 520) scale(.075)', rhino(JF))+p(f'M{540+sg*58-50} 545L{540+sg*58+10} 455h20L{540+sg*58-30} 545Z', '#fffaf0', op=.8))+el(540+sg*58, 500, 44, 44, 'none', OM, 7)
        L += tr(f'M{540+sg*102} 492L{540+sg*122} 482', OM, 7)+tr(f'M{540+sg*26} 440Q{540+sg*62} {418} {540+sg*100} 436', OM, 9)
    L += tr('M529 496Q540 486 551 496', OM, 7)
    s += g('translate(0 -84)', L)
    return s


def ombre_14(t, rire, part):
    """L'ombre du chat-Socrate devient celle de Botard, à la même place ; quand il ricane, sa mâchoire s'ouvre."""
    w = rampe(A14, A14+1.0, t); zc, xc, yc = cam13(t); E_ = lambda P: [(540+zc*(a-xc), 680+zc*(b-yc)) for a, b in P]; m = rire*(.35+.65*abs(S(9.5*t))); k = 4.5; ro = math.radians(-9-3*rire*abs(S(9.5*t))+1.3*S(1.5*t)); O = []
    for (a, b), (u0, v0), (u1, v1) in zip(*contours()):
        u, v = mix(u0, u1, m), mix(v0, v1, m); X, Y = -k*u*(1.35 if v > -60 else 1), k*v; (sx, sy), = E_([(TAB[0]+22-1.72*a, 704+1.72*b)]); O.append((mix(sx, 350+X*C(ro)-Y*S(ro), w), mix(sy, 850+X*S(ro)+Y*C(ro)-12*rire*abs(S(9.5*t)), w)))
    bas = 1700; O = O+[(O[-1][0]-300*w, bas), (O[0][0]+300*w, bas)]; col = teinte('#4a150c', '#250a06', w); s = ''; cat = 1-rampe(A14, A14+.55, t)
    if cat > 0:                                                       # le chat rentre dans l'ombre de Socrate : ses oreilles et ses moustaches fondent dans le crâne
        F, M = ombres_13(t); hx, hy = O[60]; hy += 120; V = lambda P: [(mix(hx, a, cat), mix(hy, b, cat)) for a, b in E_(P)]
        s = p(fondues([O]+[V(q if not hasattr(q, 'buffer') else list(q.exterior.coords)) for q in F[1:]], 26*zc*cat+.1), col)+''.join(tr(f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}', col, 5.5*zc*cat) for a, b in map(V, M))
    else: s = p(poly(O), col)
    wb = rampe(A14+.35, A14+1.05, t); T_ = f'translate(350 {850-12*rire*abs(S(9.5*t)):.1f}) rotate({math.degrees(ro):.2f}) scale({-k} {k})'
    if wb > 0: s += g(T_, g(f'translate(-2 {-152-120*(1-wb):.1f}) rotate(-5) scale({wb:.3f})', beret(col, col)))
    return g(f'translate(0 {1100*part:.0f})', s)


def dessin_14(t):
    """Aucune coupe avec le 13 : l'ombre au mur reste en place et change de tête ; le rond de lumière se referme dans la lampe du bureau, et l'archive était derrière. Botard est caché derrière son journal ;
    il le baisse, ricane, puis le pousse vers nous : c'est la page qui se déchirera au 15."""
    e = rampe(A14+.12, B14, t); rire = rampe(31.0, 31.3, t)*(1-rampe(32.0, 32.3, t)); part = rampe(32.02, 32.52, t)**1.3; dy = 1230*(1-e); s = bureau_fond(t)
    if e < 1:
        zc, xc, yc = cam13(t); q = rampe(A14, B14-.05, t); x0, y0 = 540+zc*(TAB[0]+20-xc), 680+zc*(470-yc); lx, ly = mix(x0, 960, q), mix(y0, 630+dy, q**1.5); r1, r2 = mix(1750, 40, q**.85), mix(392*zc, 24, q)
        s += el(f'{lx:.1f}', f'{ly:.1f}', f'{r1:.1f}', f'{r1:.1f}', '#cf4a2c')+el(f'{lx:.1f}', f'{ly:.1f}', f'{r2:.1f}', f'{r2*mix(358/392, 1, q):.1f}', '#dc5f3c'); bas_ = 1500*rampe(A14, A14+.95, t); Ty = 680+zc*(720-yc)
        bo = lambda lu: g(f'translate(0 {bas_:.1f}) translate(540 680) scale({zc:.4f}) translate({-xc:.1f} {-yc:.1f})', boiserie(lu))
        if bas_ < 1100: s += clip(rond(lx, ly, r1), bo(1))+clip(ovale(lx, ly, r2, r2*mix(358/392, 1, q)), bo(2))
        s += clip(carre(-300, -900, 1700, 900+Ty+bas_), ombre_14(t, rire, part))
    else: s += ombre_14(t, rire, part)
    lit = 1-rampe(30.36, 30.86, t); h = 9*abs(S(9.5*t))*rire; tete_ = 26*lit
    if part < 1: s += g(f'translate(0 {dy+900*part:.1f})', g(f'translate({4*S(1.3*t):.1f} {tete_-h:.1f}) rotate({1.6*S(9.5*t)*rire+.8*S(1.1*t):.2f} 540 900)', homme_au_journal()))
    s += g(f'translate(0 {dy:.1f})', bureau_devant(t)); avant = ''
    if e < 1: avant = g(f'translate(0 {bas_:.1f})', g(f'translate(540 680) scale({zc:.4f}) translate({-xc:.1f} {-yc:.1f})', p(carre(-80, 796, 3070, 70), RF))+dessin_10_13(t, True)) if bas_ < 1400 else ''
    # le journal : le même dessin que dans le 15, qui le reprend exactement là
    v = _f(POUSSE0, POUSSE1, t); v = v*v*(3-2*v); x, y, k = 540, mix(818-150*lit, PA.YP, v), zoom(.66, PA.KP, v); an = (1.1*S(1.7*t)+1.3*S(19*t)*rire)*(1-v)
    T_ = f'translate({x} {y+dy-h*.4*(1-v):.1f}) rotate({an:.2f}) scale({k:.4f})'; MAT.append(g(T_, p('M-388 -506H388V508H-388Z', '#ffffff')))
    return s+g(f'translate(16 20) {T_}', p('M-380 -500H380V500H-380Z', NO, op=.30))+g(T_, PA.page())+avant


def bureau_fond(t): return BU.fond_b(t)
def bureau_devant(t, sec=0): return BU.devant_b(t, sec)


def trou_16(t):
    """L'ombre du vrai grandit : c'est le trou de l'escalier. On voit déjà les marches dedans ; l'image n'est jamais vide. Rend son contour."""
    a = 3+11*S(2.3*max(0, t-34.4))*rampe(34.4, 34.8, t); k = mix(.42, 1.42, rampe(33.55, 34.3, t)); x, y = mix(430, 330, rampe(33.55, 34.3, t)), 880; av = rampe(PA.CH1+.04, 34.90, t)
    k, x, y = zoom(k, 8.4, av), mix(x, 440, av), mix(y, 2560, av); r = math.radians(-1.2*S(2*t)); return [(x+k*(u*C(r)-v*S(r)), y+k*(u*S(r)+v*C(r))) for u, v in PA.contour_()], av


def dessin_15(t):
    """Le rhinocéros de la photo se déchire tout seul, sort de la page et se met debout ; son ombre est celle d'un vrai. Puis le plancher tremble."""
    coups = sum(abs(amorti(t-c, a, 9, 26)) for c, a in ((PA.CH1, 14), (PA.CH2, 26))); u = t-32.5; Z = zoom(1, 1.045, rampe(.2, 2.3, u)); mur = bureau_fond(t); s = mur; O, av = trou_16(t)
    if t > 33.5: s += p(poly(O), '#140b08')
    s += bureau_devant(t, coups)
    if t > PA.S2-.2: q = rampe(PA.S2-.2, PA.S2, t)*(1-rampe(PA.CH2, PA.CH2+.2, t)); s += el(480, 886, 330*q, 11*q, '#0e0906')
    c = f'translate(0 {coups*.5:.1f}) translate(540 740) scale({Z:.4f}) translate(-540 -740)'
    if av <= 0:
        n = len(MAT); s = g(c, s+PA.scene(t, mur+bureau_devant(t))); MAT[n:] = [g(c, q) for q in MAT[n:]]; return s
    import lot3 as L3
    P_ = [(540+(x-540)*Z, 740+(y-740)*Z+coups*.5) for x, y in O]; return g(c, s)+clip(poly(P_), L3.dessin_16(t, 'trou'))+PA.papier(t)


def dessin(t):
    if t < A14: return dessin_10_13(t)
    return dessin_14(t) if t < 32.56 else dessin_15(t)


if __name__ == '__main__':
    T = [float(a) for a in sys.argv[1:]]; rendre(dessin, 'out/rhino-ep', 19.35, 34.86, instants=T or None)
