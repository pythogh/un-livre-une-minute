"""Livre 06, l'épisode entier : les plans, puis les raccords (RACC). Aucun fondu : à chaque passage, un élément se transforme ou le décor bouge.
PYTHONPATH=outils python3 livres/06-celine-voyage-au-bout-de-la-nuit/affiche/episode.py [début fin | instants…]"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from lot2 import *
from lot2 import _f
from contextlib import contextmanager
DEB = {n: a for (n, *_), (a, *_) in zip(DUREES, PLANS2)}


@contextmanager
def opt(**k):
    k = {a[1:]: b for a, b in k.items()}; OPT.update(k)
    try: yield
    finally: [OPT.pop(a, None) for a in k]


def L2(n, t): return dict((m, f) for m, _, f in DUREES)[n](max(0, t-DEB[n]))
def dep(x, y, s): return g(f'translate({x:.1f} {y:.1f})', s)
def acc(a, b, t): return _f(a, b, t)**2.2


def r3(t):                                                            # la lune descend et devient la soucoupe, vue d'en haut
    with opt(_3=douce(5.36, 5.8, t)): return plan3(t)


def r4(t): q = douce(9.02, 9.52, t); return dep(0, 1360*(q-1), plan5(t))+dep(0, 1360*q, plan4(t))   # la caméra lève les yeux de la table au mur


def r5(t):                                                            # le mur de l'amphithéâtre tombe ; le rouleau de la planche va se poser au-dessus du café
    q = douce(11.24, 11.60, t); y = 1460*acc(11.24, 11.58, t); bas = mix(120, 1140, 1-rampe(10.98, 11.26, t))
    with opt(_5=1): mur = plan5(t)
    s = plan6(max(11.4, t))+dep(0, y, p('M-10 -60H1100V1400H-10Z', BL)+mur)
    if t < 11.27: return s+pla5(t)
    x0, x1, y0, y1 = mix(206, 130, q), mix(874, 950, q), mix(58, 782, q), mix(136, 812, q); return s+p(f'M{x0:.0f} {y0:.0f}H{x1:.0f}V{y1:.0f}H{x0:.0f}Z', NO)


def pla5(t):
    with opt(_5='seul'): return plan5(t)


def r7(t):                                                            # la caméra suit la grosse caisse : la place sort, la caserne entre, la caisse reste
    q = douce(15.12, 15.62, t); u = t-15.4; z = 1+.10*u; e = _f(15.4, 16.6, t); yc = 640+z*(mix(640, 560, e)-640)
    with opt(_7=1): a = plan7(t)
    with opt(_8=1): b = plan8(t)
    return dep(-1100*q, 0, a)+dep(1100*(1-q), 0, clip('M-10 -10H1100V1400H-10Z', b))+caisse(mix(xc7(t), 540, q), mix(686, yc, q), mix(372, z*mix(128, 66, e), q), t, C7+(15.5,), mix(.5*(t-14), .4*u, q))


def tronc(x, l, c=NO, c2=GC):
    """Un grand tronc au premier plan ; il porte la couture entre deux décors qui défilent."""
    b = lambda y, d: x+d*(l/2+9*S(y/90+d)+5*S(y/37)); Y = range(-20, 1400, 20)
    return p(poly([(b(y, -1), y) for y in Y]+[(b(y, 1), y) for y in reversed(Y)]), c)+''.join(fil([(x+k*l+6*S(y/70+k*9), y) for y in range(-20, 1400, 24)], c2, 7) for k in (-.3, -.08, .16, .34))


def r9(t):                                                            # travelling dans la plaine : un tronc passe tout près, derrière lui c'est l'arbre maigre
    q = douce(18.58, 19.12, t); x = mix(1300, -220, q); s = dep(-260*q, 0, plan9(t))+p('M810 -10H1100V1400H810Z', NO, op=0)
    return s+clip(f'M{x:.0f} -10H1200V1400H{x:.0f}Z', dep(300*(1-q), 0, plan10(max(18.9, t))+p('M1080 -10H1500V1400H1080Z', '#0c0b0e')))+tronc(x, 260)


def r10(t):                                                           # l'arbre s'ouvre en deux et son tronc devient la route
    q = douce(20.98, 21.5, t); ga = 700*q**1.3
    with opt(_11=q): s = plan11(max(21.2, t))
    with opt(_10=1): a = plan10(t)
    with opt(_10='lui'): lui = plan10(t)
    return s+dep(-ga, 0, clip('M-400 -400H526V1500H-400Z', a)+lui)+dep(ga, 0, clip('M556 -400H1500V1500H556Z', a))+(p('M0 0Z', NO) if q else '')


def r12(t):                                                           # le trou s'ouvre au milieu du rouge
    q = _f(24.55, 24.92, t); k = kepi(0, 0, 1); s12 = plan12(min(t, 24.6)); s12 = s12[:s12.rindex('<g transform="translate(')]; a = plan13(max(24.6, t))
    return s12+clip(eclat(540, 720, 60+1900*q**1.5, 30+1250*q**1.5, 13, 3, .1), a)


def r13(t):                                                           # on s'enfonce dans le noir du trou, puis la nuit s'éclaire sur la fenêtre de l'hôpital
    if t < 26.5: q = _f(26.06, 26.5, t)**2; z = zoom(1, 15, q); return g(f'translate(540 {mix(720, 700, q):.0f}) scale({z:.3f}) translate(-540 {-mix(720, 828, q):.0f})', plan13(t))
    q = sort(26.5, 27.2, t); z = zoom(9, 1, q); X, Y = mix(436, 540, q), mix(320, 680, q)          # du noir du trou au noir de la vitre, puis on recule dans la chambre
    return g(f'translate(540 680) scale({z:.3f}) translate({-X:.1f} {-Y:.1f})', L2(14, t))+p('M-10 -10H1100V1400H-10Z', '#0c0a0d', op=1-rampe(26.5, 26.72, t))


def r14(t):                                                           # le même drap : il se soulève devant eux, les cache et devient les collines ; la colonne surgit derrière la crête
    q = douce(28.30, 29.24, t); u15 = (t-29.1)*1.03
    with opt(_15='mur'): mur = dessin_drap(u15)
    with opt(_15='lit', _drap=q): lit = dessin_drap(u15)
    x = 948+330*q**1.5; from_ = mix(plat14(min(x, 1090)), drap(min(x, 1090), u15), q)
    plis = g('', dep(0, -260*q, drap14().split('/>', 1)[1]), op=1-rampe(.0, .34, q)) if q < .34 else ''
    return mur+(eux14(t-26.5)+drap14() if q <= 0 else lit.replace('<!--eux-->', eux14(t-26.5))+plis)+(kepi14(x, from_+42*(1-q), 26*q) if x < 1200 else '')


def r16(t):                                                           # la baraque de foire se monte : le stand s'élève, le toit descend
    q = sort(32.12, 32.62, t)
    with opt(_17=q): st = L2(17, t)
    return L2(16, t)+st


def r20(t):                                                           # la poupe passe, et derrière elle il n'y a plus la mer mais la forêt
    q = _f(42.55, 43.08, t); q = q*q*(3-2*q); x = mix(-200, 1290, q)
    return dep(160*q, 0, L2(20, t))+clip(f'M-10 -10H{x:.0f}V1400H-10Z', dep(-200*(1-q), 0, p('M-300 -10H0V1400H-300Z', NO)+L2(21, t)))+tronc(x, 250, NO, '#3a333c')


def r21(t):                                                           # les troncs s'écartent, des façades noires prennent leur place, puis leurs fenêtres s'allument ; le soleil devient la lune
    q = douce(43.66, 44.30, t); u = max(0, t-44.1); lum = rampe(44.02, 44.62, t); so = rampe(43.7, 44.35, t); c = teinte(RO, CR, so); av = .34*u; ta = 1+.018*S(21*(t-42.9))*(1-so)
    s = fond(teinte(RF, BN, so))+el(540, mix(560, 330, so), mix(395, 150, so)*ta, mix(395, 150, so)*ta, c)+(el(540, 560, 300*(1-so), 300*(1-so), '#d9574f', op=.8*(1-so)) if so < .6 else '')
    s += dep(0, 0, nuages22(u)) if lum > .98 else dep(0, -500*(1-lum), nuages22(u))
    with opt(_21=q, _21l='sans'): f = L2(21, t)
    with opt(_21=q, _21l='lit'): lit = L2(21, t)
    s += (g('translate(540 760) scale(1.108) translate(-540 -760)', lit) if q < 1 else '')+dep(0, 980*(1-q), tour22(u, lum))
    if q < 1: s += dep(0, 420*q**2, f) if q < .02 else dep(-620*q**1.6, 420*q**2, clip('M-900 -900H540V1500H-900Z', f))+dep(620*q**1.6, 420*q**2, clip('M540 -900H1900V1500H540Z', f))
    s += dep(-620*(1-q), 0, avenue(av, lum, -1))+dep(620*(1-q), 0, avenue(av, lum, 1))+dep(0, 380*(1-q), chaussee(u, lum))
    return s


def r22(t):                                                           # l'avenue s'ouvre comme deux portes sur l'usine ; la lune devient une roue dentée
    q = douce(45.16, 45.72, t); u = t-44.1; av = .34*u; k = _f(45.16, 45.72, t); m = rampe(45.2, 45.68, t)
    s = L2(23, t); x, y, r = mix(540, 800, m), mix(330, 250, m), mix(150, 110, m); co = teinte(CR, '#3a7cb8', m)
    s += engrenage(x, y, r, 10, 118*max(0, t-45.5), co, teinte(CR, '#16365a', m))+el(x, y, r*mix(1.17, .74, min(1, m/.7))*(1-rampe(.7, 1, m)), r*mix(1.17, .74, min(1, m/.7))*(1-rampe(.7, 1, m)), teinte(co, '#16365a', rampe(.45, .7, m)))
    s += dep(0, 1150*q**1.6, tour22(u))+dep(-760*q, 0, avenue(av, 1, -1))+dep(760*q, 0, avenue(av, 1, 1))+dep(0, 420*q, chaussee(u))
    fd = fond(BN) if q < .02 else ''
    return (fond(BN)+el(540, 330, 150, 150, CR)+nuages22(u)+tour22(u)+avenue(av)+chaussee(u)) if q < .004 else s


def r23(t):                                                           # l'usine glisse vers la gauche, son mur de brique passe : Bardamu en sort, il marche déjà dans la rue
    q = douce(46.95, 47.95, t); x = -1290*q; W = 1080
    mur = p(f'M{W} -10H{W+190}V1400H{W}Z', '#0f2338')+''.join(tr(f'M{W} {y}H{W+190}M{W+(40 if k % 2 else 110)} {y}V{y+58}', '#1b426b', 4) for k, y in enumerate(range(-20, 1400, 58)))+p(f'M{W+176} -10H{W+200}V1400H{W+176}Z', NO)
    return plan25(t-DEB[25])+g(f'translate({x:.1f} 0)', clip('M-10 -10H1081V1400H-10Z', L2(23, t))+mur)


def rampe_(a, b, t): return max(0, min(1, (t-a)/(b-a)))
def r25(t):                                                           # sans fondu : la lampe du réverbère reste et devient l'enseigne ; la rue descend, les murs de la ruelle entrent par les côtés, le sol et la file montent
    u = t-DEB[26]; q = rampe_(50.22, 51.66, t); X = 330+2*ECART-V25*(t-DEB[25]); a, b = q26(-2.62, 4.55, 6.6-cam26(u)); c, d = q26(-.05, 3.55, 6.6-cam26(u)); cx, cy = (a+c)/2, (b+d)/2
    m = douce(50.3, 51.56, t); x, y = mix(X, cx, m), mix(398, cy, m); w1, w2, h = mix(24, (c-a)/2, m), mix(34, (c-a)/2, m), mix(32, (d-b)/2, m)
    with opt(_25=2, _25c=1-rampe(50.22, 50.6, t)): r_ = L2(25, t)
    with opt(_26=('enseigne',), _26p=q): ru = plan26(u)
    s = fond(teinte('#0c1c2e', '#143457', q)); i = ru.index('</g>')+4                              # la lune passe derrière les toits
    s += ru[:i]+dep(0, 1250*douce(50.24, 51.5, t), r_)+ru[i:]
    ca = 1-rampe(50.22, 50.75, t); k = w2/34; s += p(f'M{x-32*k:.1f} {y-h:.1f}L{x:.1f} {y-h-30:.1f}L{x+32*k:.1f} {y-h:.1f}ZM{x-30*k:.1f} {y+h:.1f}h{60*k:.1f}v12h{-60*k:.1f}Z', NO, op=ca) if ca > 0 else ''
    s += enseigne(u, rampe(51.56, 51.9, t)) if m >= 1 else p(f'M{x-w2:.1f} {y+h:.1f}L{x-w1:.1f} {y-h:.1f}H{x+w1:.1f}L{x+w2:.1f} {y+h:.1f}Z', teinte(CR, '#fff6e0', m))
    return s+g('', neige(u), op=rampe(50.22, 51.0, t))


def r26(t):                                                           # on tourne la tête : la lune descend et devient le réverbère, il se retourne et reste à l'image
    u = t-DEB[26]; q = douce(53.14, 53.98, t); al = rampe(53.40, 53.76, t); lx, ly, lr = LUNE26
    with opt(_26=('lune', 'lui')): s = dep(-355*q, 0, plan26(u))
    with opt(_27=1): s += g(f'translate({355*(1-q):.1f} 0)', L2(27, t), op=al) if al > 0 else ''
    x, y, k = lui26(u); K = mix(k, 4.6, q); X, Y = mix(x, 236, q), mix(y, 1212, q); v = mix(-1, 1, _f(53.36, 53.54, t)); sx = math.copysign(max(.42, abs(v)), v); f = homme(0, fige=1.1)+sac26(); om = 1-rampe(53.45, 53.95, t)
    s += el(X, Y+2, 21.7*K, 2.6*K, '#0a0f16', op=al)+g(f'translate({X:.1f} {Y:.1f}) scale({K*sx:.3f} {K:.3f})', vers(f, '#14253b', om)+g('', bras26(), op=1-rampe(53.14, 53.36, t)))
    w = mix(lr, 31, q); s += el(mix(lx, 430, q), mix(ly, 221, q), w, w, teinte(CR, '#fff8e8', q), op=1-rampe(53.86, 53.98, t))
    return s+g('', neige(u), op=1-rampe(53.5, 53.95, t))


def r28(t):                                                           # la lune et l'eau s'allument dans le noir laissé par le coup de feu
    return L2(29, t)+p('M-10 -10H1100V1400H-10Z', '#0a0a0d', op=1-rampe(57.4, 57.78, t))


def r30(t):                                                           # la rive et le pont s'enfoncent, le soleil passe derrière la tasse qui monte, le store descend
    q = _f(61.44, 61.98, t)**2; m = sort(61.66, 62.34, t); so = douce(61.5, 62.34, t); u = max(0, t-61.9); T = (t-58.8)*3.4/3.1
    s = fond(CR)
    for x, y, w, h in ((260, 150, 330, 15), (800, 235, 380, 17), (420, 330, 300, 13), (900, 400, 260, 11)): X = x+13*T+1500*so**2; s += p(f'M{X-w:.0f} {y}Q{X:.0f} {y-h*2.4} {X+w:.0f} {y}Q{X:.0f} {y+h} {X-w:.0f} {y}Z', '#eba79b')
    y1 = mix(470, 380, _f(0, 4, u)); s += el(mix(540, 300, so), mix(806, y1, so), mix(118, 130, so), mix(118, 130, so), RO)
    with opt(_30=1): a = dessin_aube(T)
    with opt(_31=1): b = plan31(u)
    return s+(dep(0, 1420*q, a) if q < 1 else '')+dep(0, 1300*(1-m), b)+dep(0, -30-320*(1-sort(61.75, 62.3, t)), store(u*.8))


RACC = [(5.36, 5.8, r3), (9.02, 9.52, r4), (11.0, 11.62, r5), (13.3, 15.12, plan7), (15.12, 15.62, r7), (18.58, 19.12, r9), (20.98, 21.5, r10), (24.55, 24.92, r12), (26.06, 27.22, r13), (28.30, 29.24, r14), (32.12, 32.7, r16), (42.55, 43.08, r20), (43.66, 44.64, r21),
        (45.16, 45.72, r22), (46.95, 47.95, r23), (50.22, 51.92, r25), (53.14, 54.0, r26), (57.4, 57.8, r28), (61.44, 62.36, r30)]
def image(t):
    for a, b, f in RACC:
        if a <= t < b: return f(t)
    return dessin_tasse(t) if t < 3.5 else dessin(t) if t < 26.5 else dessin2(t)


# ------------------------------------------------------------ calage sur la voix
# Les plans restent dessinés dans leur temps de script ; seul ce passage voix -> script porte le calage. Refaire la voix = refaire timings.json, rien d'autre.
import json
from pathlib import Path
RAC = Path(__file__).resolve().parents[3]
SCRIPT = [0, 1.9]+[a for a, _ in PLANS]+[a for a, *_ in PLANS2 if a != DEB[24]]+[FIN2]
FIN_VOIX = 80.85


def coupes():
    """Début de chaque plan dans la voix : le premier mot du plan ; un bruit (BRAOUM, PAN) commence à la fin du mot d'avant."""
    m = json.loads((RAC/'voix/06-celine-voyage-au-bout-de-la-nuit.timings.json').read_text())['words']
    return [0]+[m[i][0][0] if m[i] else m[i-1][-1][1] for i in range(1, len(m))]+[FIN_VOIX]


VOIX = coupes()
def _pentes():                                                        # cubique monotone : la vitesse change en douceur, jamais d'un coup à une coupe
    h = [b-a for a, b in zip(VOIX, VOIX[1:])]; d = [(b-a)/k for a, b, k in zip(SCRIPT, SCRIPT[1:], h)]
    return h, [d[0]]+[(3*(h[i-1]+h[i]))/((2*h[i]+h[i-1])/d[i-1]+(h[i]+2*h[i-1])/d[i]) for i in range(1, len(h))]+[d[-1]]
_H, _M = _pentes()
def script(v):
    """Temps de voix -> temps de script."""
    i = max(0, min(len(_H)-1, sum(a <= v for a in VOIX)-1)); h = _H[i]; x = max(0, min(1, (v-VOIX[i])/h)); a, b = SCRIPT[i], SCRIPT[i+1]
    return a*(1+2*x)*(1-x)**2+b*x*x*(3-2*x)+h*(_M[i]*x*(1-x)**2-_M[i+1]*x*x*(1-x))


def image_voix(v): return image(min(script(v), FIN2-.001))


if __name__ == '__main__':                                            # instants en secondes de voix
    A = [float(a) for a in sys.argv[1:]]
    if len(A) == 2: rendre(image_voix, 'out/celine-voix', A[0], A[1])
    else: rendre(image_voix, 'out/celine-voix', 0, FIN_VOIX, instants=A or None)
