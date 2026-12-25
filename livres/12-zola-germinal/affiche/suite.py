"""Germinal en jaune, plans 12 et 14 : la forêt, l'hiver. python3 livres/12-zola-germinal/affiche/suite.py [numéros] → out/germinal-jaune
   Échelle : sur un même sol, un homme mesure ECH*(y-horizon). Tout le monde passe par homme()."""
from debut import *


def homme(x, y, t, r, g_=None, noir=NUIT, lx=0, tl=3., lampe_=0, larg=1.):
    """Un mineur de taille t, les pieds en (x, y). lx : d'où vient la lumière (-1, 0, 1) ; lampe_ : 0 sans, 1 allumée, -1 éteinte."""
    g_ = g_ or r.choice(GENRES[:10]); T_, C_ = ouvrier(g_, r); e = t/185; C_, T_ = place(C_, x, y-164*e, e), place(T_, x, y-164*e, e); w = max(.6, 2.6*e)*larg
    s = G_(C_, noir)+lisere(C_, lx*w, -w*.7, lum(tl+.4))+G_(T_, J[9])+lisere(T_, lx*w, -w*.8, lum(tl))
    if lampe_ == 2: X, Y = x+(lx or 1)*20*e, y-226*e; B = place(bras_((0, 0), 158*(lx or 1), 176*(lx or 1), 44, 42, (8, 7, 5.4)), x+(lx or 1)*18*e, y-138*e, e); s += G_(B, noir)
    elif lampe_: X, Y = x+(lx or 1)*30*e, y-88*e
    if lampe_: s += (g('', el(X, Y+18*e, 42*e, 42*e, J[4])+el(X, Y+18*e, 26*e, 26*e, J[2]), .42)+lampe(X, Y, .46*e, False)) if lampe_ > 0 and e > .24 else (el(round(X, 1), round(Y, 1), max(1.6, 9*e), max(2, 12*e), J[1]) if lampe_ > 0 else '')
    return s
def neige(y0, tons, graine=3, x0=-20):
    """Un champ de neige, la nuit : de longues lames basses, de plus en plus sombres."""
    r = random.Random(graine); o = ''; n = len(tons)
    for i, c in enumerate(tons):
        y = y0+(1380-y0)*(i/n)**1.5; o += p(poly(lissage([(-20, y+6, 1)]+[(x, y+(4+i*5)*math.sin(x/(110+i*26)+i*2.2+graine)) for x in range(60, 1080, 90)]+[(1100, y+4, 1), (1100, 1400, 1), (-20, 1400, 1)], 5)), c)
    for _ in range(90): y = y0+10+r.random()**.8*(1370-y0); k = (y-y0)/700+.15; x = r.uniform(-20, 1060); l = r.uniform(26, 120)*k; j = min(n-1, int(n*((y-y0)/(1380-y0))**.67)); o += S([(x, y, 1), (x+l*.4, y-4*k), (x+l, y+1, 1), (x+l*.5, y+4*k)], teinte(tons[j], N[1] if r.random() < .5 else NUIT, .16))
    return o


# ------------------------------------------------------------ 12 · la forêt
def p12():
    """La forêt, immense. Tout en bas, au milieu, minuscule : lui, debout sur un tronc, et la foule autour. Pour animer : la caméra avance entre les troncs."""
    r = random.Random(41); s = fond('#0e1519'); s += halo(540, 1010, (760, 610, 470, 350, 250, 165), ('#141c1f', '#1b2424', '#262f28', J[7], J[6], J[4]), 5, 1.02)+halo(540, 1022, (112, 70), (J[3], J[2]), 6, .82)
    for n, w, c, cl, b in ((34, 13, '#2a332c', J[6], 1052), (24, 22, '#1d2624', J[6], 1066), (15, 38, J[9], J[5], 1092)):
        for i in range(n):
            x = (i+.5+r.uniform(-.4, .4))*1180/n-50
            if abs(x-540) < (60 if w < 20 else 118 if w < 30 else 210): continue
            s += arbre(x, b+r.uniform(-6, 6), w*r.uniform(.75, 1.25), -80, c, cl, i*3+n, 1 if x < 540 else -1, 5)
        s += S([(-20, b-4, 1), (180, b-10), (420, b), (640, b-8), (880, b), (1100, b-6, 1), (1100, 1400, 1), (-20, 1400, 1)], {13: J[7], 22: J[7], 38: J[8]}[w])
    # la foule, en demi-cercle ; un homme : 64 de haut ici
    s += el(540, 1106, 330, 26, J[5])+el(540, 1106, 210, 17, J[4])+el(540, 1106, 110, 9, J[3])
    s += S([(486, 1096), (500, 1090), (590, 1092), (600, 1098), (596, 1106), (490, 1106)], NUIT)+G_(place(orateur((62, 100)), 540, 1093, .60), NUIT)
    L = []
    for y in range(1092, 1236, 9):
        k = (y-1040)/62; x = 0
        while x < 640:
            v = 84+max(0, 1-(y-1092)/70)*70 if y < 1172 else 0
            for sg in (-1, 1):
                if x > v: L.append((y+r.uniform(-3, 3), 540+sg*(x+r.uniform(-4, 4)), 58+ (y-1092)*.36))
            x += 17+(y-1092)*.10
    for y, x, t in sorted(L): s += homme(x, y, t, r, lx=max(-1, min(1, (540-x)/120)), tl=2.6+abs(x-540)/95+max(0, y-1130)/40, noir=NUIT, larg=.8)
    # tout devant : les géants de la forêt, le sol noir, les racines
    for x, w, gr in ((40, 136, 3), (236, 74, 12), (872, 88, 21), (1060, 150, 8)): s += arbre(x, 1300, w, -80, NUIT, J[7], gr, 1 if x < 540 else -1, 6)
    s += S([(-20, 1262, 1), (160, 1236), (380, 1262), (600, 1246), (820, 1264), (1100, 1232, 1), (1100, 1400, 1), (-20, 1400, 1)], NUIT)
    for _ in range(90): x = r.uniform(-10, 1090); y = r.uniform(1256, 1366); l = r.uniform(12, 34); s += trait(courbe([(x, y), (x+r.uniform(-6, 6), y-l*.6), (x+r.uniform(-16, 16), y-l)], 4), 3, .8, J[9] if r.random() < .7 else J[7])
    return s+poussiere(46, 240, 420, 840, 1060, 5)


# ------------------------------------------------------------ 14 · l'hiver
def masure(x, b, l, c, r, allume=False, fume=False):
    """Une petite maison du coron, de guingois, le toit chargé de neige."""
    h = l*.60; q = lambda a: r.uniform(-a, a)*l; o = p(poly([(x+q(.01), b+4), (x+q(.02), b-h), (x+l*.5+q(.02), b-h-l*.40), (x+l+q(.02), b-h), (x+l, b+4)]), c)+p(poly([(x+l*.70, b-h-l*.10), (x+l*.70, b-h-l*.52), (x+l*.83, b-h-l*.52), (x+l*.83, b-h)]), c)
    o += S([(x-l*.09, b-h+l*.05, 1), (x+l*.18, b-h-l*.24), (x+l*.48, b-h-l*.50), (x+l*.80, b-h-l*.24), (x+l*1.09, b-h+l*.05, 1), (x+l*.96, b-h+l*.04), (x+l*.74, b-h-l*.13), (x+l*.50, b-h-l*.33), (x+l*.24, b-h-l*.11), (x+l*.03, b-h+l*.05)], N[2] if l > 52 else N[3], n=4)+S([(x+l*.68, b-h-l*.52, 1), (x+l*.76, b-h-l*.60), (x+l*.85, b-h-l*.52, 1)], N[2], n=3)
    v = J[2] if allume else teinte(c, N[4], .35)
    for a in (.16, .60): o += S([(x+l*a, b-h*.36, 1), (x+l*a, b-h*.74, 1), (x+l*(a+.19), b-h*.76, 1), (x+l*(a+.19), b-h*.36, 1)], v if a < .5 or not allume else J[3], n=2)+tr(f'M{x+l*(a+.095):.1f} {b-h*.36:.1f}V{b-h*.75:.1f}', c, max(1, l*.028))
    o += p(poly([(x+l*.40, b+3), (x+l*.40, b-h*.60), (x+l*.55, b-h*.60), (x+l*.55, b+3)]), teinte(c, '#000000', .4))+S([(x-l*.14, b+l*.05, 1), (x+l*.1, b-l*.06), (x+l*.36, b), (x+l*.62, b-l*.07), (x+l*1.12, b+l*.05, 1)], N[3], n=4)
    if fume: X, Y = x+l*.765, b-h-l*.56; o += S([(X-l*.03, Y, 1), (X-l*.05, Y-l*.5), (X+l*.12, Y-l*1.1), (X+l*.02, Y-l*1.7), (X+l*.22, Y-l*2.5, 1), (X+l*.16, Y-l*1.7), (X+l*.24, Y-l*1.1), (X+l*.07, Y-l*.5), (X+l*.05, Y, 1)], N[3], .8)
    return o
def p14():
    """Le coron sous la neige, vu de loin. Presque tout est éteint ; une cheminée fume encore, une fenêtre veille. Pour animer : la neige tombe, les fenêtres s'éteignent une à une, la dernière fumée s'arrête."""
    M.ton('jaune'); r = random.Random(52); s = M.ciel(r=0, bas=420)+pays2(424, 11)+p('M-20 418H1100V1400H-20Z', N[5]); L = []; hz = 300
    rue = lambda y: 540+150*math.sin((y-420)/250)+(y-420)*.10
    for i, y in enumerate((446, 474, 508, 550, 602, 666, 746, 846)):
        l = (y-hz)*.20; x = -30-r.random()*l; s += S([(-20, y-l*.18, 1), (200, y-l*.32), (500, y-l*.20), (800, y-l*.34), (1100, y-l*.2, 1), (1100, 1400, 1), (-20, 1400, 1)], teinte(N[4], N[5], i/7))
        while x < 1100:
            if abs(x+l*.5-rue(y)) > l*.95: L.append((y+r.uniform(-.05, .05)*l, x, l, i))
            x += l*1.10
    al = {(5, 3), (3, 9), (7, 1), (6, 5), (1, 20), (4, 2)}; nb = {}
    for y, x, l, i in sorted(L, key=lambda q: q[0]): nb[i] = nb.get(i, 0)+1; s += masure(x, y, l, teinte('#1c272d', NUIT, i/7), r, (i, nb[i]) in al, (i, nb[i]) == (5, 3))
    s += neige(905, [N[4], N[5], '#1f2c34', '#172229'], 7)
    # une femme et deux enfants rentrent les mains vides ; leurs pas derrière eux. Un adulte ici : .20*1.7/... ≈ 96
    s += M.traces([(300+i*17-i*i*.22, 1290-i*8.6) for i in range(22)], N[6], .62, .36)[0:] if hasattr(M, 'traces') else ''.join(el(round(286+i*17+(i % 2)*5), round(1300-i*10.6-(i % 2)*6), 7.4-i*.16, 3.6-i*.08, N[6]) for i in range(24))
    for x, y, t, g_ in ((706, 1046, 104, 'fichu'), (668, 1054, 66, 'casquette'), (744, 1050, 56, 'fichu')): s += el(x+t*.08, y+2, t*.24, t*.045, NUIT, op=.5)+homme(x, y, t, r, g_, tl=3.4, noir=NUIT, larg=.9)
    return s+nuit(540, 640)+M.flocons(210, 9, c=N[1])


if __name__ == '__main__':
    out = Path('out/germinal-jaune'); out.mkdir(parents=True, exist_ok=True)
    for n in ([int(a) for a in sys.argv[1:]] or (12, 14)): Image.fromarray(image(globals()[f'p{n}']())).save(out/f'p{n:02}.jpg', quality=95)
