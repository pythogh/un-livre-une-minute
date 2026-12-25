"""Livre 2 · planches 1 et 2 : deux nouvelles pistes en images fixes (25 décembre), après le refus de A, B et C. Rien n'est en ligne.
D : la galerie de l'asile. E : la terrasse, à Alger.
PYTHONPATH=livres/02-camus-l-etranger/affiche:livres/02-camus-l-etranger/pistes:outils python3 livres/02-camus-l-etranger/pistes/ouverture2.py"""
from ouverture import *
NO, NB = '#0d0f16', '#0a1526'


def halo(x, y, r, c0, c1, n=6, pas=70): return ''.join(el(x, y, r+pas*(n-i), r+pas*(n-i), teinte(c0, c1, (i+1)/n)) for i in range(n))
def dos(x, y, k, c=NO, lum=None):
    """Meursault de dos, le télégramme dans la main droite. lum : filet de lumière."""
    q = p(poly(lissage([(-24, -606, 1), (-62, -584), (-72, -520), (-60, -430), (-54, -340, 1), (54, -340, 1), (60, -430), (72, -520), (62, -584), (24, -606, 1)], 8)), c)
    q += p('M-54 -350H54L46 0H8L0 -270L-8 0H-46Z', c)+p('M-50 -8H-6V6H-54ZM6 -8H50L54 6H6Z', c)+el(0, -660, 43, 54, c)+p('M-18 -620H18V-590H-18Z', c)+el(-44, -654, 8, 13, c)+el(44, -654, 8, 13, c)
    b = lambda s, m: p(lisse([os2((s*58, -560), 23, (s*84, -450), 19), os2((s*84, -450), 19, m, 13), Point(m).buffer(15)], 4), c)
    q += b(-1, (-78, -330))+b(1, (96, -352))
    t = g('translate(112 -330) rotate(12) scale(.62)', p('M-54 -68H54V68H-54Z', CR_)+p('M-54 -68H54V-52H-54Z', BL)+''.join(carre(-38, yy, w, 6, INK) for yy, w in ((-30, 50), (-10, 72), (18, 60))))
    return g(f'translate({x} {y}) scale({k})', q+t)


# ---------------------------------------------------------------- D : la galerie
CX, CY = 540, 600
def arc(s, dw=0, dh=0):
    """Une arche outrepassée, à l'échelle s."""
    w, h = (400+dw)*s, 0; ys = CY-150*s; yb = CY+640*s; r = w*1.06; P = [(CX-w, yb), (CX-w, ys)]
    P += [(CX-r*C(a), ys-r*.10-(r+dh*s)*S(a)*1.02) for a in np.linspace(-.12, math.pi+.12, 40)]; return P+[(CX+w, ys), (CX+w, yb)]
def voussoirs(s, c1, c2):
    q = ''; w = 400*s; r0, r1 = w*1.06, w*1.06+74*s; ys = CY-150*s-w*.106; n = 21
    for i in range(n):
        a, b = [-.12+(math.pi+.24)*u/n for u in (i, i+1)]; q += p(poly([(CX-r0*C(a), ys-r0*1.02*S(a)), (CX-r1*C(a), ys-r1*1.02*S(a)), (CX-r1*C(b), ys-r1*1.02*S(b)), (CX-r0*C(b), ys-r0*1.02*S(b))]), c1 if i % 2 else c2)
    return q
ECH = [1.30*.74**i for i in range(7)]
def sol(cote, faisceau):
    """Le carrelage, en perspective, clair dans l'axe. cote(rang) : couleurs (clair, foncé) hors de l'axe."""
    q = ''; Z = np.geomspace(1.32, ECH[-1], 25); n = 7
    for j, (a, b) in enumerate(zip(Z, Z[1:])):
        for i in range(-n, n):
            x0, x1 = i*74, (i+1)*74; ax = abs(i+.5) < 2; c1, c2 = faisceau(j) if ax else cote(j); q += p(poly([(CX+x0*a, CY+640*a), (CX+x1*a, CY+640*a), (CX+x1*b, CY+640*b), (CX+x0*b, CY+640*b)]), c1 if (i+j) % 2 else c2)
    return q
def vieux(i, c):
    """Les pensionnaires, assis le long des murs."""
    v = vieille(); f = fauteuil_plat(); q = p(chemin(silh([v, f])), c)
    if i % 3 == 1: q += tr('M-190 0L-150 -330', c, 13)
    if i % 3 == 2: q += p('M-60 -566L66 -590L58 -622Q10 -646 -40 -612Z', c)
    return q
def elle_dos(x, y, k, c):
    """Elle, de dos, voûtée, une canne."""
    q = p(poly(lissage([(-22, -520, 1), (-74, -490), (-92, -400), (-78, -300), (-104, -40, 1), (100, -40, 1), (76, -300), (90, -400), (70, -490), (22, -520, 1)], 8)), c)+el(6, -556, 42, 48, c)+el(4, -604, 26, 22, c)+p('M-46 -44H-8V0H-54ZM10 -44H48L56 0H10Z', c)
    return g(f'translate({x} {y}) scale({k})', q+tr('M84 -400Q128 -340 132 -290M132 -300V0M112 -300Q132 -326 146 -296', c, 13))
def fond_galerie(jour):
    s = ECH[-1]; y = CY+640*s
    if jour: q = fond(JA)+halo(CX, CY-10, 74, '#f0a000', '#ffe08a', 5, 30)+el(CX, CY-10, 74, 74, CR_)+p(f'M0 {y-26}C300 {y-52} 700 {y-44} 1080 {y-24}V1360H0Z', JF)
    else: q = fond(BN)
    return q
def pisteD(n):
    j = n == 1; q = fond_galerie(True) if j else fond(BN)+clip('M540 0H1080V1360H540Z', fond(JA)+halo(CX, CY-10, 74, '#f0a000', '#ffe08a', 5, 30))+el(CX, CY-10, 74, 74, CR_)+clip('M0 0H540V1360H0Z', halo(CX, CY-10, 74, BN, '#2b5288', 5, 30)+el(CX, CY-10, 74, 74, '#8fb0dc'))
    nuit = lambda i: (not j) and i % 2 == 1; N = len(ECH)
    def ton(i):                                                  # la lumière décroît vers nous
        u = 1-i/(N-1); return teinte(JF, NO, min(1, .30+u*.95)) if not nuit(i) else teinte('#1f5496', NB, min(1, .15+u*.8))
    bande = lambda jj: int(min(N-1, max(0, math.log(np.geomspace(1.32, ECH[-1], 25)[jj]/1.30)/math.log(.74))))
    def cote(jj): i = bande(jj); return (teinte(ton(i), '#ffffff', .05), teinte(ton(i), '#000000', .25))
    def axe(jj):
        i = bande(jj); u = jj/24
        return (teinte(JO, '#ffe08a', u), teinte(JF, JA, u)) if not nuit(i) else ('#5b87bf', '#2b63a8')
    murs = ''
    for i in reversed(range(N)):
        s = ECH[i]; c = ton(i); li = JA if not nuit(i) else '#5b97de'; ep = arc(s, -26); A = arc(s)
        murs += f'<path d="M-900 -900H2000V2300H-900Z{poly(A)}" fill="{c}" fill-rule="evenodd"/>'
        murs += f'<path d="{poly(A)}{poly(arc(s, -24, -4))}" fill="{teinte(c, li, .75-.09*(N-1-i) if i else .30)}" fill-rule="evenodd"/>'
        murs += voussoirs(s, teinte(c, li, .34 if i else .16), teinte(c, '#000000', .28))
        if i == N-1: murs = q+murs
    # les couches : du fond vers nous, le sol par-dessus chaque travée
    S_ = sol(cote, axe); out = q
    for i in reversed(range(N)):
        s = ECH[i]; c = ton(i); li = JA if not nuit(i) else '#5b97de'
        out += f'<path d="M-900 -900H2000V2300H-900Z{poly(arc(s))}" fill="{c}" fill-rule="evenodd"/>'
        out += f'<path d="{poly(arc(s))}{poly(arc(s, -30, -6))}" fill="{teinte(c, li, max(.12, .85-.12*(N-1-i)))}" fill-rule="evenodd"/>'+voussoirs(s, teinte(c, li, max(.10, .5-.07*(N-1-i))), teinte(c, '#000000', .30))
        if 1 <= i <= 5:                                          # une lanterne par travée
            x, y = CX, CY-150*s-400*s*1.19; l = 120*s; out += tr(f'M{x} {y}V{y+l}', NO, 6*s)+p(f'M{x-30*s} {y+l+22*s}L{x} {y+l}L{x+30*s} {y+l+22*s}L{x+24*s} {y+l+82*s}L{x} {y+l+104*s}L{x-24*s} {y+l+82*s}Z', NO)+p(f'M{x-15*s} {y+l+32*s}H{x+15*s}L{x+11*s} {y+l+76*s}H{x-11*s}Z', li)
    # le sol se dessine sous les arches : on le pose puis on redessine les piliers proches
    sol_ = clip(f'M-60 {CY+640*ECH[-1]:.1f}H1140V1420H-60Z', S_); out += sol_
    for i in reversed(range(N)):
        s = ECH[i]; c = ton(i); li = JA if not nuit(i) else '#5b97de'; yb = CY+640*s; y0 = CY-150*s
        for sg in (-1, 1):
            X = lambda d: CX+sg*d*s; out += p(f'M{X(400):.1f} {y0:.1f}L{X(400):.1f} {yb:.1f}L{X(2200):.1f} {yb:.1f}V{y0:.1f}Z', c)+p(f'M{X(370):.1f} {y0:.1f}L{X(370):.1f} {yb-6*s:.1f}L{X(400):.1f} {yb:.1f}V{y0:.1f}Z', teinte(c, li, max(.12, .85-.12*(N-1-i))))+p(f'M{X(388):.1f} {yb-46*s:.1f}H{X(2200):.1f}V{yb:.1f}H{X(388):.1f}Z', teinte(c, '#000000', .35))
        if j and i <= 4:                                         # les vieux, assis au pied des piliers, tournés vers l'allée
            for sg in (-1, 1):
                k = .50*s; x = CX+sg*322*s; y = yb+16*s; cc = teinte(NO, c, .10)
                sil = vieux(i*2+(sg > 0), cc); out += g(f'translate({x:.1f} {y:.1f}) scale({sg*k:.4f} {k:.4f}) translate(-60 0)', g('translate(-7 -5)', vieux(i*2+(sg > 0), teinte(JA, c, .25)))+sil)
    if j:
        s = .29; y = CY+640*s; out += p(f'M{CX-24} {y}H{CX+28}L{CX+104} 1420H{CX-92}Z', teinte(JF, NO, .88), op=.94)+el(CX, y-300*.34, 0, 0, NO)+elle_dos(CX, y+4, .29, NO)
    else:
        y = 1090; out += p(f'M{CX-20} {y}H{CX+22}L{CX+62} 1420H{CX-60}Z', NO, op=.9)+dos(CX, y, .44)
    return out


# ---------------------------------------------------------------- E : la terrasse
def maisons(c0, c1, fen, graine, y0, h0, creux):
    """La Casbah : des cubes serrés, qui descendent vers le milieu."""
    r = random.Random(graine); s = ''; B = []
    for rang in range(5):
        x = -60
        while x < 1140:
            w = r.uniform(70, 130); m = abs(x+w/2-540)/540; top = y0+rang*58+creux*(1-m**1.3)-h0*m*(1-rang*.13)+r.uniform(-24, 24); B.append((rang, x, top, w)); x += w*r.uniform(.86, 1.0)
    for rang, x, t, w in B:
        c = teinte(c0, c1, rang/4); sg = x+w/2 < 540; s += carre(x, t, w, 900, c)+carre(x-3, t-7, w+6, 11, teinte(c, '#ffffff', .10))+carre(x+w*.78 if sg else x, t+4, w*.22, 900, teinte(c, fen[1], .30))
        for a in range(r.choice((1, 2, 2))):
            for b in range(3):
                if r.random() < .62: X, Y = x+w*(.16+.30*a), t+24+44*b; s += p(f'M{X:.0f} {Y+22:.0f}V{Y+7:.0f}A6.5 6.5 0 0 1 {X+13:.0f} {Y+7:.0f}V{Y+22:.0f}Z', fen[0] if r.random() < fen[2] else teinte(c, '#000000', .45))
        if r.random() < .22: s += p(f'M{x+w*.3:.0f} {t}A{w*.2:.0f} {w*.2:.0f} 0 0 1 {x+w*.7:.0f} {t}Z', c)
    return s
def minaret(x, y, k, c, l): return g(f'translate({x} {y}) scale({k})', carre(-34, -330, 68, 700, c)+carre(-42, -338, 84, 14, c)+carre(-20, -400, 40, 66, c)+p('M-24 -400A24 30 0 0 1 24 -400Z', c)+tr('M0 -430V-462', c, 5)+carre(20, -324, 14, 700, l)+''.join(p(f'M-12 {yy}V{yy-20}A12 12 0 0 1 12 {yy-20}V{yy}Z', '#000000', op=.4) for yy in (-270, -200, -130)))
def corde(x0, y0, x1, y1, f): return lambda u: (mix(x0, x1, u), mix(y0, y1, u)+4*f*u*(1-u))
def drap(cd, a, b, h, ph, c, c2, vent):
    """Un drap pendu entre a et b sur la corde ; il ondule et se soulève."""
    U = np.linspace(a, b, 26); H = [cd(u) for u in U]; B = [(x+vent*h*(.35+.12*S(9*i/26+ph)), y+h*(1-.10*abs(vent))+16*S(11*i/26+ph)) for i, (x, y) in enumerate(H)]; s = p(poly([*H, *B[::-1]]), c)
    for i in range(2, 25, 4): m = min(25, i+2); s += p(poly([H[i], H[m], B[m], ((B[i][0]+B[m][0])/2-4, (B[i][1]+B[m][1])/2), B[i]]), c2)
    return s+''.join(carre(cd(u)[0]-4, cd(u)[1]-12, 8, 22, INK) for u in (a+.01, (a+b)/2, b-.01))
def robe(x, y, k, vie, c, lum):
    """La robe noire de la mère, pendue par les épaules. vie : 0 vide, 1 gonflée comme si elle était dedans."""
    w = mix(0, 34, vie); P = lissage([(-52, 0, 1), (-24, 22), (24, 22), (52, 0, 1), (82, 16), (74+w*.3, 130), (60+w*.4, 200, 1), (92+w, 380), (118+w*1.6, 560, 1), (60, 576+w*.2), (0, 562), (-60, 580), (-118-w*.4, 560, 1), (-92, 380), (-60, 200, 1), (-74, 130), (-82, 16)], 8)
    M = lambda s, a: p(poly(lissage([(s*66, 6, 1), (s*(100+30*a), 80), (s*(112+66*a), 236-60*a, 1), (s*(76+66*a), 250-60*a, 1), (s*62, 120, 1)], 6)), c)
    q = M(-1, vie*.7)+M(1, vie)+p(poly(P), c)+tr('M-58 204Q0 218 58 204', lum, 7)+tr(f'M-30 226Q-46 400 -66 560M6 228Q2 400 0 548M36 226Q56 400 {70+w} 556', lum, 5)+p('M-26 20Q0 60 26 20L38 34Q0 92 -38 34Z', PAP)
    return g(f'translate({x} {y}) scale({k})', q+carre(-58, -14, 10, 26, JO)+carre(48, -14, 10, 26, JO))
def dallage(c1, c2, joint, y=930):
    s = carre(-60, y, 1220, 600, c1); Y = [y+(1420-y)*((i/9)**1.6) for i in range(10)]
    for j in range(9):
        for i in range(-9, 9):
            f = lambda yy: .30+.70*(yy-y)/(1420-y); 
            if (i+j) % 2: s += p(poly([(540+i*150*f(Y[j]), Y[j]), (540+(i+1)*150*f(Y[j]), Y[j]), (540+(i+1)*150*f(Y[j+1]), Y[j+1]), (540+i*150*f(Y[j+1]), Y[j+1])]), c2)
    return s
def pisteE(n):
    j = n == 1; X, Y = 540, 520
    if j: s = fond('#e08f00')+halo(X, Y, 250, '#e08f00', '#ffcf5e', 7, 62)+el(X, Y, 250, 250, CR_)
    else:
        r = random.Random(5); s = fond(NB)+halo(X, Y, 250, NB, '#2b5288', 7, 62)+''.join(el(r.uniform(0, 1080), r.uniform(0, 520), a, a, '#8fb0dc') for a in [r.choice((2, 2.5, 3.5)) for _ in range(70)])+el(X, Y, 250, 250, '#c9dcf2')+''.join(el(X+a, Y+b, c, c, '#a9c3e4') for a, b, c in ((-90, -70, 44), (70, -120, 26), (100, 40, 56), (-30, 90, 32), (-150, 60, 20)))
    pal = ('#b36f00', '#5a3600', (JA, JA, .10)) if j else ('#1b3d6b', '#0b1c36', (JA, '#5b87bf', .30))
    s += carre(-60, 716, 1220, 300, JF if j else '#123a70')+minaret(196, 700, .92, pal[0], teinte(pal[0], JA if j else '#5b87bf', .4))+maisons(*pal, 11, 640, 210, 90)
    s += p('M-60 884H1140V946H-60Z', '#2a1b08' if j else '#07101e')+p('M-60 884H1140V894H-60Z', JO if j else '#2b5288')
    s += dallage(*(('#c47e00', '#a86a00', 0) if j else ('#12305a', '#0d2547', 0)), 940)
    cd = corde(-40, 330, 1120, 330, 74); cd2 = corde(-40, 470, 1120, 440, 60); ve = .16 if j else -.34
    L = (PAP, SA) if j else ('#a9c3e4', '#7f9fca')
    ombre_ = '#6b4300' if j else '#071425'
    for a, b, h in ((.02, .27, 610), (.73, .98, 610)):          # l'ombre des draps vers nous
        xa, xb = cd(a)[0], cd(b)[0]; f = 1.35; s += p(f'M{xa:.0f} 1010L{xb:.0f} 1010L{540+(xb-540)*f:.0f} 1420H{540+(xa-540)*f:.0f}Z', ombre_, op=.85)
    s += p(poly([(500, 1010), (580, 1010), (650 if j else 690, 1300), (560, 1322), (430, 1300)]), ombre_, op=.92)
    s += tr('M'+'L'.join(f'{cd(u)[0]:.0f} {cd(u)[1]:.0f}' for u in np.linspace(0, 1, 40)), INK, 6)+drap(cd, .02, .27, 610, .4, *L, ve)+drap(cd, .73, .98, 610, 2.0, *L, ve)
    s += g(f'rotate({-3 if j else 7} 540 400)', robe(540, 404, .98, 0 if j else 1, NO, '#3a3436' if j else '#1f3c66'))
    mx = 322; kw = dict(mar=(16, -346), mav=MAIN, tete=-6 if not j else 4, main_av=False); s += moi(mx, 1180, .42, -1, (.34 if j else .3, .5), ombre_)
    return s


if __name__ == '__main__':
    for q, f in (('D', pisteD), ('E', pisteE)):
        for n in (1, 2): cv2.imwrite(f'{OUT_}/{q}{n}.jpg', cv2.cvtColor(image(f(n)), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92])
