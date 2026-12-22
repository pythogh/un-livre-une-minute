"""Livre 2 · nouvelles pistes pour 12, 13 et 29. python3 …/reprises3.py"""
from lot3 import *
from affiche import _f, image


def a12():
    """Deux barques sur la même mer ; la sienne s'éloigne."""
    s = fond(BN); r = random.Random(5)
    for _ in range(50): a = r.choice((2.5, 3, 4)); s += el(r.uniform(0, 1080), r.uniform(0, 560), a, a, MER)
    s += el(540, 400, 190, 190, JA)+carre(-20, 640, 1120, 800, BF)
    for i in range(17): y = 662+i*i*2.3+i*8; w = 190-5*i+70*abs(S(2.1*i)); s += tr(f'M{540-w+30*S(3*i):.0f} {y:.0f}H{540+w*.8+30*S(2*i):.0f}', JA, 7+.5*i)
    for i in range(26): x, y = r.uniform(0, 1080), r.uniform(700, 1340); s += tr(f'M{x:.0f} {y:.0f}q26 -12 52 0', '#2b63a8', 6) if abs(x-540) > 230 else ''
    coque = lambda: p(poly(lissage([(-205, -62, 1), (-150, 6), (-60, 34), (70, 34), (150, 6), (200, -66, 1), (90, -40), (-90, -40)], 8)), INK)+tr('M-196 -54Q0 -14 192 -58', JA, 7)
    def barque(x, y, k, qui, sens): return g(f'translate({x} {y}) scale({k*sens} {k})', g('translate(20 -64) scale(.42)', qui)+coque()+el(0, 40, 200, 12, 'none', '#4a8ad6', 7))
    f = clip('M-300 -900H300V-150H-300Z', femme(0)); s += barque(745, 940, .92, g('translate(0 260)', f), 1)
    s += barque(235, 1140, 1.12, assis_((-96, -560), (-40, -380))+g('translate(-126 -254) rotate(180)', cigarette(0, 90)), 1)+fumee(178, 900, 0, 210, MER, .8)
    return s


def coeur(t0=0, t1=1, n=90):
    P = []
    for u in np.linspace(t0, t1, n): a = 2*math.pi*u; P.append((16*S(a)**3, -(13*C(a)-5*C(2*a)-2*C(3*a)-C(4*a))))
    return P


def b12():
    """Elle a tracé un cœur immense dans le sable. Il l'a traversé sans le voir."""
    s = fond(JA)+grains(-60, 1140, 20, 1400, 90, 21, JO)
    s += p('M-20 -20H1100V190C900 260 760 150 560 214S180 170 -20 250Z', BL)+vagues(1, 10, 150, MER)+tr('M-20 250C180 170 360 278 560 214S900 260 1100 190', CR, 22)+tr('M-20 290C180 214 360 318 560 254S900 300 1100 232', JO, 8)
    Q = [(500+23*x, 760+22*y+.10*23*x) for x, y in coeur(.035, .985)]; s += ruban([(x+9, y+10) for x, y in Q], 40, 40, JF)+ruban(Q, 34, 34, JO)+ruban([(x-2, y-4) for x, y in Q], 12, 12, JF)
    for i in range(17): x, y = 40+i*52, 1090-i*27; s += el(x+(9 if i % 2 else -9)*.4, y+(11 if i % 2 else -9), 13, 7, '#a86a00')
    c = M1.corps(39.0); s += pose_(948, 640, .235, homme(t=0, allure=c), homme(t=0, allure=c, vide=INK), .75, .62, INK, -1)
    return s+pose_(500, 1168, .235, teinter(femme(0), [(JA, CR), (JO, SAB)]), femme(0, INK), .75, .62, INK, -1)+tr('M520 1100L556 1172', INK, 7)


def a13():
    """Tout en haut d'une pièce montée. Elle attend ; il fume."""
    s = fond(BL)+el(540, 400, 330, 330, JA); y = 1330
    for w, h, c in ((470, 230, CR), (360, 200, CR), (260, 180, CR), (165, 150, CR)):
        s += p(f'M{540-w} {y-h}V{y}Q540 {y+w*.13:.0f} {540+w} {y}V{y-h}Z', c)+p(f'M{540+w*.45:.0f} {y-h}V{y+w*.10:.0f}Q{540+w*.8:.0f} {y+w*.05:.0f} {540+w} {y}V{y-h}Z', SAB)
        n = int(w/38); P = [(540-w+2*w*i/(2*n), y-h) for i in range(2*n+1)]; fe = f'M{540-w} {y-h}'+''.join(f'Q{(a[0]+b[0])/2:.0f} {a[1]+74+w*.10*math.sqrt(max(0, 1-((a[0]-540)/w)**2)):.0f} {b[0]:.0f} {b[1]+w*.10*math.sqrt(max(0, 1-((b[0]-540)/w)**2)):.0f}' for a, b in zip(P, P[1:]))+'Z'
        s += p(fe, '#ffffff')+tr(fe[:-1], SAB, 5)+el(540, y-h, w, w*.13, '#ffffff', SAB, 5)
        for i in range(n+1): a = math.pi*(i+.5)/(n+1); s += el(540-w*.96*C(a), y+w*.125*S(a)-16, 13, 13, JA if i % 2 else BL)
        y -= h
    m = homme(t=0, mav=(-92, -556), tete=-3)+g('translate(-122 -566) rotate(180) scale(.9)', cigarette(0, 100)); f = teinter(femme(0), [(JA, '#ffffff'), (JO, SAB)])+p(poly(lissage([(10, -704, 1), (60, -660), (96, -520), (120, -330), (150, -60, 1), (60, -90), (50, -400), (36, -600)], 8)), '#ffffff', op=.92)
    return s+g(f'translate(476 {y+6}) scale(.34)', m)+g(f'translate(612 {y+6}) scale(.32)', f)+fumee(431, y-196, 0, 170, CR, .8)


def b13():
    """Une alliance grande comme une porte. Elle l'attend dedans ; il passe à côté."""
    s = fond(PAP)+p('M-20 -20H700L-20 760Z', CR)+carre(-20, 1010, 1120, 400, BL)+carre(-20, 1010, 1120, 12, BF)
    s += p(poly([(700+(x*1.0)+.95*(y+0), 1030+.36*y) for x, y in [(330*C(a), 330+330*S(a)-330) for a in np.linspace(0, 6.283, 80)]]), BF) if 0 else ''
    o = lambda r: f'M{690-r} 660a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z'
    s += f'<path d="{o(372)}{o(300)}" transform="translate(34 6)" fill="{JF}" fill-rule="evenodd"/><path d="{o(372)}{o(300)}" fill="{JA}" fill-rule="evenodd"/>'+tr('M398 470A348 348 0 0 1 560 338', '#ffe08a', 17)
    s += p('M690 176L640 232L664 290H716L740 232Z', '#ffffff')+p('M690 176L664 232L690 290L716 232Z', MER)+tr('M690 176L640 232L664 290H716L740 232ZM640 232H740', BL, 5)
    s += pose_(690, 1040, .34, teinter(femme(0), [(JA, '#ffffff'), (JO, SAB)]), femme(0, BF), -.6, .42, BF)
    c = M1.corps(39.0); return s+pose_(206, 1090, .36, homme(t=0, allure=c), homme(t=0, allure=c, vide=BF), -.6, .42, BF, 1)


def a29n():
    """La place du début. Son ombre est encore là, lui n'y est plus. Le télégramme est par terre."""
    s = place(); kw = dict(t=0, mav=MAIN, mar=(16, -346), tete=-9, main_av=False)
    s += g(f'translate({PX} {PY-60}) scale(.52)', ombre(homme(vide=INK, **kw)+g('translate(-148 -504) rotate(-9)', p('M-54 -68H54V68H-54Z', INK)), -.85, .92, INK))
    return s+g('translate(742 938)', g('matrix(1 0 -.35 .5 0 0) rotate(-14) scale(1.35)', g('translate(7 9)', p('M-54 -68H54V68H-54Z', JF))+telegramme()))


def b29n():
    """Le couperet, au-dessus de lui. Au bord de la lame, la larme qu'on lui réclame."""
    s = fond(JA)+p('M-20 1130Q540 1096 1100 1130V1400H-20Z', JO)+p('M-20 1130Q540 1096 1100 1130V1142Q540 1108 -20 1142Z', JF)
    s += p('M-20 -20H1100V640L-20 250Z', BN)+p('M-20 170L1100 560V690L-20 300Z', '#c9d6e8')+p('M-20 262L1100 652V690L-20 300Z', '#ffffff')+tr('M-20 160L1100 550', BL, 12)
    for x, y in ((200, 70), (880, 300)): s += el(x, y, 24, 24, '#c9d6e8')+tr(f'M{x-13} {y-8}L{x+13} {y+8}', BN, 7)
    yb = 300+390*(620+20)/1120; s += goutte(620, yb+122, 52, BL)+p(f'M{606} {yb+84:.0f}Q596 {yb+116:.0f} 604 {yb+134:.0f}', 'none', MER, 9)
    m = homme(t=0, tete=10); return s+pose_(600, 1190, .34, m, homme(t=0, vide=INK), .0, .42, INK, -1)


def c29n():
    """Vu du ciel : une foule de parapluies sous la pluie, et lui, seul au soleil, sec."""
    s = fond(BF); r = random.Random(14); P = []
    for _ in range(5000):
        x, y, R = r.uniform(-40, 1120), r.uniform(-40, 1400), r.uniform(74, 104)
        if math.hypot(x-560, y-690) > 250+R*.5 and all(math.hypot(x-a, y-b) > (R+c)*.86 for a, b, c in P): P.append((x, y, R))
    s += p(poly(lissage([(560+235*(1+.07*S(3*a+1)+.05*S(5*a))*C(a), 690+235*(1+.07*S(3*a+1)+.05*S(5*a))*S(a)) for a in np.linspace(0, 6.283, 15)[:-1]], 6)), JA)
    for i, (x, y, R) in enumerate(P):
        a0 = r.uniform(0, 1); A = [a0+math.pi*2*j/8 for j in range(8)]; d = ''
        for j in range(8): a, b = A[j], A[j]+math.pi/4; m = (a+b)/2; d += ('M' if j == 0 else 'L')+f'{x+R*C(a):.0f} {y+R*S(a):.0f}Q{x+R*.80*C(m):.0f} {y+R*.80*S(m):.0f} {x+R*C(b):.0f} {y+R*S(b):.0f}'
        s += g('translate(14 18)', p(d+'Z', BN))+p(d+'Z', INK if i % 5 else '#33405c')+''.join(tr(f'M{x:.0f} {y:.0f}L{x+R*C(a):.0f} {y+R*S(a):.0f}', '#5a5560', 4) for a in A)+el(x, y, 6, 6, JA if i % 3 == 0 else CR)
        for _ in range(2): a, q = r.uniform(0, 6.28), r.uniform(.3, .85); s += goutte(x+R*q*C(a), y+R*q*S(a), 7, MER)
    return s+pose_(540, 780, .28, homme(t=0, tete=-10), homme(t=0, vide=INK), .75, .62, INK, -1)


if __name__ == '__main__':
    sys.path.insert(0, 'livres/04-dostoievski-crime-et-chatiment/recomposition')
    from matiere import imprimee
    from PIL import ImageDraw, ImageFont
    E_ = [('12 A', a12), ('12 B', b12), ('13 A', a13), ('13 B', b13), ('29 A', a29n), ('29 B', b29n), ('29 C', c29n)]
    w, h = 540, 680; im = Image.new('RGB', (4*(w+14)+14, 2*(h+46)+14), '#f6f0e4'); d = ImageDraw.Draw(im); F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
    for k, (n, f) in enumerate(E_):
        a = Image.fromarray(imprimee(image(f()), 0).astype('uint8')).resize((w, h), Image.LANCZOS); x, y = 14+k%4*(w+14), 8+k//4*(h+46); im.paste(a, (x, y+34)); d.text((x+2, y), n, fill=INK, font=F)
    im.save('out/camus-pistes-12-13-29.jpg', quality=91)
