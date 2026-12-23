"""09 : en bas de chez elle. On recule depuis la fenêtre du 08 : c'est la seule allumée, et il était dans la rue depuis le début, à la regarder."""
import math, random
from functools import lru_cache
from affiches import p, tr, el, g, clip, poly, INK, OCRE, SABLE, CREAM, NOIX, BRUN
MURF, VITRE, BORDEAUX = '#463330', '#372b2b', '#6b1c26'
mix = lambda a, b, k: a+(b-a)*k
def doux(a, b, t): f = max(0., min(1., (t-a)/(b-a))); return f*f*(3-2*f)
def smooth5(a, b, t): f = max(0., min(1., (t-a)/(b-a))); return f**3*(f*(6*f-15)+10)

M8 = .29; O8 = (752-532*M8, 352-636*M8)                     # la taille et la place du cadre du 08 dans la façade
BASE = 2440; YRUE = O8[1]+BASE*M8                           # pied de l'immeuble


def fenetre(x, y):
    s = p(f'M{x+284} {y+361}H{x+780}V{y+875}H{x+284}Z', BRUN)+p(f'M{x+309} {y+383}H{x+755}V{y+875}H{x+309}Z', INK)+p(f'M{x+324} {y+400}H{x+740}V{y+872}H{x+324}Z', VITRE)
    s += p(f'M{x+602} {y+400}H{x+618}V{y+872}H{x+602}ZM{x+324} {y+495}H{x+740}V{y+509}H{x+324}Z', INK)
    s += p(f'M{x+260} {y+314}H{x+805}V{y+361}H{x+260}Z', INK, BRUN, 5)+p(f'M{x+265} {y+875}H{x+800}V{y+908}H{x+265}Z', INK, BRUN, 5)
    return s+p(f'M{x+314} {y+911}H{x+753}V{y+924}H{x+314}Z', INK)


@lru_cache(None)
def facade():
    """L'immeuble du 08, prolongé dans tous les sens : mêmes fenêtres, même pas, même rai de lune."""
    s = p(f'M-2900 -1500H2200V{BASE}H-2900Z', MURF)
    for y in range(-1500, BASE-130, 60): s += tr(f'M-2900 {y}H2200', INK, 3)+tr(f'M-2900 {y+5}H2200', BRUN, 2)
    for j in range(-3, 3):
        for i in range(-5, 3):
            if (i, j) != (1, 2): s += fenetre(640*i, 711*j)
    s += tr(f'M192 -1500V-20Q192 180 226 262V{BASE}', INK, 33)+tr(f'M187 -1500V-20Q187 182 220 264V{BASE}', BRUN, 4)
    s += ''.join(p(f'M{x-26} {y}h52v16h-52Z', INK, BRUN, 3) for x, y in ((226, 1150), (226, 1860)))
    # le soubassement et la porte de l'immeuble
    s += p(f'M-2900 {BASE-130}H2200V{BASE}H-2900Z', NOIX)+p(f'M-2900 {BASE-146}H2200V{BASE-128}H-2900Z', INK, BRUN, 4)
    X = 640; s += p(f'M{X+250} {BASE}V1700Q{X+250} 1440 {X+532} 1440Q{X+814} 1440 {X+814} 1700V{BASE}Z', INK, BRUN, 8)+p(f'M{X+296} {BASE}V1712Q{X+296} 1488 {X+532} 1488Q{X+768} 1488 {X+768} 1712V{BASE}Z', BORDEAUX)
    s += p(f'M{X+522} 1488h20V{BASE}h-20Z', INK)+p(f'M{X+296} 1716H{X+768}v18H{X+296}Z', INK)+''.join(p(f'M{X+a} {y}h150v{h}h-150Z', 'none', INK, 8) for a in (340, 574) for y, h in ((1790, 230), (2070, 290)))+el(X+502, 2050, 12, 12, OCRE)+el(X+562, 2050, 12, 12, OCRE)
    f = lambda x: 830-.727*x; h = lambda x: 1325-.527*x      # les deux ombres du 08, prolongées
    omb = p(f'M-2900 -1500H2200V{f(2200):.0f}L-2900 {f(-2900):.0f}Z', INK, op=.70)+p(f'M-2900 {h(-2900):.0f}L2200 {h(2200):.0f}V{BASE}H-2900Z', INK, op=.70)
    return s+omb


@lru_cache(None)
def pave():
    """La rue : une bordure, des pavés en perspective, et le carré de lumière tombé de la fenêtre."""
    Y = YRUE; s = p(f'M-900 {Y:.0f}H2000V2600H-900Z', '#56403c')+p(f'M-900 {Y:.0f}H2000V{Y+26:.0f}H-900Z', '#75584b')+p(f'M-900 {Y+26:.0f}H2000V{Y+36:.0f}H-900Z', INK)
    q = random.Random(7); ys = [Y+36]; h = 17
    while ys[-1] < 2000: ys.append(ys[-1]+h); h *= 1.21
    lum = [(690, Y+62), (846, Y+62), (716, 1560), (300, 1560)]
    def rang(i, c, w):
        a, b = ys[i], ys[i+1]; k = (a-Y+150)/190; n = int(1700/(74*k)); d = (i % 2)*.5; o = tr(f'M-900 {b:.1f}H2000', c, w*k)
        return o+''.join(tr(f'M{600+(j+d+q.uniform(-.06, .06))*74*k:.1f} {a:.1f}L{600+(j+d)*74*k*(b-Y+150)/(a-Y+150):.1f} {b:.1f}', c, w*k) for j in range(-n, n))
    s += ''.join(rang(i, '#33262a', 1.9) for i in range(len(ys)-1))
    s += clip(poly(lum), p(poly(lum), OCRE)+p(poly([lum[0], lum[1], (mix(846, 716, .45), mix(Y+62, 1560, .45)), (mix(690, 300, .2), mix(Y+62, 1560, .2))]), SABLE)+''.join(rang(i, '#8a6724', 1.7) for i in range(len(ys)-1)))
    m = lambda u, v: (mix(mix(690, 846, u), mix(300, 716, u), v), mix(Y+62, 1560, v))      # la croisée se dessine dans la lumière
    s += p(poly([m(.665, 0), m(.705, 0), m(.705, 1), m(.665, 1)]), '#56403c')+p(poly([m(0, .20), m(1, .20), m(1, .235), m(0, .235)]), '#56403c')
    return s


THOMME = 300/138; XH, YH = 636, 1258
def lui(t):
    """Il était là depuis le début, immobile dans la lumière, tourné vers la fenêtre. Il respire, son manteau bouge à peine."""
    from anim_11_20 import marcheur, revers
    o = doux(26.9, 27.5, t); s = marcheur(.29, 1, .022+.016*math.sin(2.3*t), 1)
    calme = 1-smooth5(25.25, 27.3, t)                       # vu de près, le moindre balancement ferait dévier le fil : il s'immobilise
    if o > 0: s += g(f'translate(0 -80) scale({1/(ZL*THOMME):.7f}) translate(-560 -700)', revers(), o) + tr('M0 -112V-33.5', OCRE, .55, o)   # le bord du manteau : c'est lui qui va s'ouvrir
    omb = p(poly([(XH-15, YH), (XH+19, YH+1), (XH-130, 1720), (XH-330, 1720)]), INK)
    return XH, omb+g(f'translate({XH} {YH}) rotate({.35*calme*math.sin(1.15*t):.3f}) scale({THOMME:.4f} {THOMME*(1+.004*calme*math.sin(2.3*t)):.4f})', s)


def vers_lui(t):
    """Travelling avant, un seul mouvement : il part presque sans qu'on le sente, dès que le recul s'arrête."""
    a, b, d, e = 25.25, 28.32, 2.0, .7; v = max(0, min(b-a, t-a)); T = b-a
    s = v*v/(2*d) if v < d else v-d/2 if v < T-e else T-d/2-e/2-(T-v)**2/(2*e)
    return s/(T-d/2-e/2)


ZL = 22
def zoom_lui(t): return math.exp(vers_lui(t)*math.log(ZL))


def rue(t):
    from anim_4_10 import plan8
    k = smooth5(23.45, 25.35, t); Z = (1/M8)**(1-k); fx, fy = O8[0]/(1-M8), O8[1]/(1-M8)
    s = g(f'translate({O8[0]:.2f} {O8[1]:.2f}) scale({M8})', facade()+clip('M0 0H1080V1360H0Z', plan8(t)))+pave(); x, h = lui(t)
    s = g(f'translate({fx:.2f} {fy:.2f}) scale({Z:.4f}) translate({-fx:.2f} {-fy:.2f})', s+h)
    q = vers_lui(t)
    if q <= 0: return s
    z = zoom_lui(t); c = min(1, q*1.6); c = c*c*(3-2*c); px, py = x, YH-80*THOMME
    return g(f'translate({mix(px, 560, c):.2f} {mix(py, 700, c):.2f}) scale({z:.4f}) translate({-px:.2f} {-py:.2f})', s)
