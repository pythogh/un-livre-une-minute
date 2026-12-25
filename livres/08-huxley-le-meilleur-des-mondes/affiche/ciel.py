"""Livre 8 · plans 9 à 11, vus du ciel, et leurs raccords avec 8 et 12. Tout est en temps de voix.
19,3 : la nef s'éteint, la porte reste et grandit ; son arche s'arrondit, les ogives deviennent les cercles du sol, la lumière gagne de dalle en dalle.
20,5 : un livre s'ouvre, les roses éclosent, les bébés arrivent à quatre pattes. 23,06 : la sirène ; demi-tour. 24 : la nuit, les pétales tombent.
25 : on recule ; la salle ronde était la rosace du dortoir, et un pétale va se poser sur l'oreiller."""
from commun import *
from affiche import _f
from scenes import cam8, porte8, lancette, fige, FP
from enfance import petale, oreiller, dortoir, cam12
CX, CY = 540, 640
DEBUT, FIN = 19.25, 27.1
def bebe_haut(ph, c, o, lu, ob=0.):
    """Un tout-petit vu du dessus, la tête vers le haut ; environ 230 de long. Une main et le genou opposé avancent ensemble. lu : la lumière, devant lui."""
    s = ''; q = 4*abs((ph+.25) % 1-.5)-1                            # la main et le genou posés reculent à vitesse égale : ils ne glissent pas sur les dalles
    for sg in (-1, 1):
        u = q*sg; gx, gy = sg*60, 46+22*u; px, py = sg*40, 98+24*u; ex, ey = sg*(74-6*u), -74-20*u; mx, my = sg*(58-8*u), -128-34*u      # genou, pied, coude, main
        s += tr(f'M{sg*24} 34Q{sg*50} {gy-16:.0f} {gx} {gy:.0f}L{px} {py:.0f}', o, 31)+el(px, py+12, 13, 17, PF)
        s += tr(f'M{sg*30} -34Q{sg*56} {ey+4:.0f} {ex} {ey:.0f}L{mx} {my:.0f}', o, 25)+el(mx, my-12, 12.5, 14, PEAUF)+el(mx, my-16, 10, 9, PEAU)
    d = forme([(-22, -58), (-42, -36), (-43, 0), (-50, 34), (-46, 66), (-22, 84), (22, 84), (46, 66), (50, 34), (43, 0), (42, -36), (22, -58)])
    s += p(d, o)+clip(d, dep(0, -9, p(d, c))+p('M-70 34Q0 16 70 34V120H-70Z', PF)+dep(0, -7, p('M-70 42Q0 26 70 42V84Q0 96 -70 84Z', PA)))+tr('M0 -46V18', o, 4)
    t = forme([(-24, -36), (-46, -58), (-50, -92), (-32, -124), (0, -136), (32, -124), (50, -92), (46, -58), (24, -36)])
    s += el(-49, -82, 9, 13, PEAUF)+el(49, -82, 9, 13, PEAUF)+p(t, NN)+clip(t, dep(0, 7, p(t, NO)))+tr('M-30 -122Q0 -142 30 -122', lu, 7)      # la tête, l'épi en tourbillon
    s += tr('M0 -78C-14 -80 -14 -100 2 -100C20 -100 20 -72 -2 -68C-24 -66 -30 -98 -12 -110', BL, 5)
    return noir(s, ob, NN)
def rose_haut(a=0., c=(PC, PA, PF, PN)):
    """Une rose ouverte, vue du dessus ; rayon 60."""
    s = ''.join(g(f'rotate({a+i*72+36})', p('M0 4C22 -20 24 -58 0 -84C-24 -58 -22 -20 0 4Z', VF)) for i in range(5))
    for n, r, w, k, de in ((6, 34, 32, 2, 0), (5, 25, 27, 1, 20), (5, 15, 21, 2, 50), (4, 8, 15, 0, 10)):
        for i in range(n): s += g(f'rotate({a+de+i*360/n:.1f})', el(0, -r, w, w*.82, c[3] if k == 2 else c[2])+el(0, -r-3.5, w-1, w*.82-2, c[k]))
    return s+tr('M-6 3C-12 -8 2 -16 9 -7C15 3 2 13 -9 8', c[3], 4)
def tige(a, l): return g(f'rotate({a})', tr(f'M0 0Q14 {l*.5} 0 {l}', VN, 11)+''.join(p(f'M{4} {y}C{sg*20} {y-26} {sg*56} {y-24} {sg*66} {y-2}C{sg*48} {y+18} {sg*18} {y+16} 4 {y}Z', VF)+tr(f'M8 {y}Q{sg*30} {y-8} {sg*52} {y-3}', VN, 3.5) for sg, y in ((1, l*.52), (-1, l*.74))))
def _fige(q): return re.sub(r'#[0-9a-f]{6}', lambda m: '#'+m[0][1:].upper(), q)
def livre_haut(k, a=0., seed=1, cri=False, o=1.):
    """Un grand livre ouvert, vu du dessus : deux pages pareilles, des lignes d'écriture. o : 0 fermé, sur la tranche, 1 grand ouvert."""
    r = random.Random(seed); sx = S(o*PI/2); L = 206*sx+20*(1-sx); dos = dep(9, 13, rect(-L, -134, 2*L, 268, NN, op=.55))+rect(-L, -134, 2*L, 268, BF)+(rect(-L+7, -122, 5, 244, BC) if sx < .5 else ''); s = ''
    pg = lambda sg, e, c: p(f'M0 {-116+e}C{sg*40} {-134+e} {sg*120} {-130+e} {sg*(194-e)} {-122+e}V{122-e}C{sg*120} {114-e} {sg*40} {110-e} 0 {126-e}Z', c)
    for e, c in ((0, PN), (4, PF), (8, PC)): s += (_fige if cri and e == 8 else str)(pg(-1, e, c)+pg(1, e, c))      # sous la sirène, les pages restent blanches : on voit toujours un livre
    s += p('M0 -108C-8 -112 -16 -115 -24 -117V106C-16 108 -8 112 0 117C8 112 16 108 24 106V-117C16 -115 8 -112 0 -108Z', PF)+tr('M0 -106V116', PN, 4)      # le creux de la reliure, le même des deux côtés
    for sg in (-1, 1):
        x0, x1 = (-168, -44) if sg < 0 else (44, 168)
        for i in range(9):
            y = -88+i*21; fin_ = x1-(r.uniform(34, 76) if i in (3, 8) else r.uniform(0, 9)); x = x0+(18 if i in (0, 4) else 0)
            s += tr(f'M{x} {y+(x+168 if sg < 0 else 168-x)*-.02:.1f}Q{(x+fin_)/2:.0f} {y-4} {fin_:.0f} {y}', teinte(PC, BN, rampe(.30, .65, sx)), 6.5)
    return g(f'rotate({a}) scale({k:.4f})', dos+g(f'scale({sx:.4f} 1)', s) if sx > .12 else dos)
def cornet_haut(x, y, a, k):
    """Un haut-parleur du plafond, tout près de nous, tourné vers le centre."""
    return mets(x, y, k, p('M-26 -190H26V-60H-26Z', NN)+p('M-30 -70H30L104 96H-104Z', NN)+p('M8 -70H30L104 96H52Z', '#1b2c55')+el(0, 96, 104, 26, VN)+el(0, 98, 88, 19, NN)+tr('M-104 96A104 26 0 0 0 104 96', VE, 6), a)


# ------------------------------------------------------------ le sol : une rosace de dalles, née des arches de la nef
RAYONS = (118, 214, 318, 430, 552, 684, 826, 980)
DALLES = (6, 12, 12, 18, 24, 24, 30, 36)
JOUR = ((PC, PC, PC), (PC, '#f1f0dd', PC), ('#cfe3d2', '#d2e4d3', '#c4dccb'), ('#7db7ad', '#74afa8', '#6fa9a3'), ('#41848a', '#3b7c86', '#3f8582'), ('#1f5566', '#1f4d68', '#1d5a63'), ('#16364f', '#16354a', '#142f4d'), ('#122448', '#142a4a', '#101d3c'))
NUIT = ('#3a6ea6', '#2f5f97', '#254f85', '#1d4172', '#18355f', '#142b50', '#112344', '#0f1c38')
_F = np.linspace(0, 1, 241)
def _arches(t):
    """Les huit arches de la nef à l'instant t, de la porte vers nous : du pied gauche au pied droit."""
    cam = cam8(temps(t)); z = FP+.5; pl = lambda w, h: [(w, 0, z)]+[(w*C(a), h+w*S(a), z) for a in np.linspace(0, PI, 30)]+[(-w, 0, z)]
    L = [pl(1.6, 2.6), pl(2.0, 2.6), lancette(3.15, 5.4, FP+.84, 0)]+[lancette(4.2, 8.6, max(-1.6+2.9*i, cam.o[2]+.7+.35*(i-2)), 0) for i in (6, 5, 4, 3, 2)]
    return [regulier(np.array([cam.pt(q) for q in P[::-1]]), 241) for P in L]
def _cercle(r): a = PI/2+2*PI*_F; return np.c_[CX+r*np.cos(a), CY+r*np.sin(a)]
CERCLES = [_cercle(r) for r in RAYONS]
def tour(t): return rampe(19.5, 21.05, t)                        # 0 : des arches ; 1 : des cercles
def lum(k, t): return rampe(19.85+.10*k, 20.55+.10*k, t)      # la lumière sort du rond et gagne le sol, cercle par cercle
def bords(t):
    q = tour(t); return CERCLES if q >= 1 else [mix(a, c, q) for a, c in zip(_arches(t), CERCLES)]
def sol(t, nuit):
    B = bords(t); s = ''; o = B[0].mean(0); P = lambda k, f: (np.interp(f % 1, _F, B[k][:, 0]), np.interp(f % 1, _F, B[k][:, 1])) if k >= 0 else tuple(o)
    for k in range(7, -1, -1):
        n = DALLES[k]; de = PI/n*(k % 2); l = lum(k, t); fr = lambda i: (i/n+de/(2*PI)-.25); aube = lambda x: teinte(NN, NUIT[k], l/.4) if l < .4 else teinte(NUIT[k], x, (l-.4)/.6)      # la nuit, le bleu, puis la couleur
        if l <= 0 and k > 1: continue
        for i in range(n):
            c = teinte(JOUR[k][(i*7+k*3+i*i % 5) % 3], NUIT[k], .94*nuit); jo = teinte(teinte(JOUR[k][0], NUIT[k], .94*nuit), NN, .55)
            if k > 1: c, jo = aube(c), (teinte(NN, BL, l/.4) if l < .4 else teinte(BL, jo, (l-.4)/.6))
            else: c0 = PC if k == 0 else VE; c, jo = teinte(c0, c, l), teinte(c0, jo, l)
            f = np.linspace(fr(i), fr(i+1), 9); s += p(poly([P(k, x) for x in f]+[P(k-1, x) for x in f[::-1]]), c, jo, 4)
    return s
def filets(t):
    """Les arêtes des ogives : elles restent allumées quand la nef s'éteint, s'arrondissent, et deviennent les joints du sol."""
    B = bords(t); s = ''; g_ = rampe(19.3, 19.8, t)
    for k in range(7, 0, -1):
        l = lum(k, t)
        if l < 1: s += p('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in B[k]), 'none', teinte(VF if k == 1 else teinte(BC, BL, k/7), teinte(JOUR[k][0], NN, .55), l), mix(6, 4, l), g_)
    return s


# ------------------------------------------------------------ les bébés : (rayon d'arrivée, angle, ombre, décalage)
RANGS = ((354, 6, .04, .30), (596, 6, .30, .82), (818, 12, .62, .56))
BEBES = [(r+14*S(i*3.1+r_*2), 2*PI*i/n+de+.05*S(i*2.7+r_), ob, i, r_) for r_, (r, n, ob, de) in enumerate(RANGS) for i in range(n)]
SIRENE = 23.06
def pas(t, i, r_):
    """(chemin qui reste avant le livre, demi-tour en degrés, chemin de fuite, sursaut)."""
    x = _f(20.1, SIRENE+.12, t); reste = (440+30*S(i*1.9+r_))*(1-x)**1.35; d = SIRENE+.14+.045*((i*5+r_*3) % 5); v = max(0, t-d-.30); u = t-SIRENE
    return reste, 180*rampe(d, d+.55, t)*(1 if (i+r_) % 2 else -1), 235*(v-.3*(1-math.exp(-v/.3))), .10*math.exp(-u*7)*S(min(PI, u*16)) if u > 0 else 0
def bebes(t, nuit, cri):
    s = ''
    for r, a, ob, i, r_ in BEBES:
        reste, tr_, fuite, sa = pas(t, i, r_); R = r+reste+fuite; x, y = CX+R*C(a), CY+R*S(a)
        if not (-170 < x < 1250 and -170 < y < 1530): continue
        c, o = ((VE, VF), (BC, BL), ('#a5d0c3', VF))[(i+r_) % 3]; ph = i*.37+r_*.21+(reste-fuite)/-104+abs(tr_)/180*1.2; d = math.degrees(a)-90+tr_
        l = lum(min(7, max(0, sum(R > q for q in RAYONS))), t); k = .76*(1+sa)
        s += ('' if cri else mets(x+C(a)*14, y+S(a)*14, .76, el(0, -6, 84, 118, NN, op=.45), d))+mets(x, y, k, noir(bebe_haut(ph, c, o, teinte(PC, BC, nuit)), .95 if cri else max(ob, (.62+.12*r_)*nuit, 1-l)), d)
    return s


# ------------------------------------------------------------ au milieu : le livre s'ouvre, les roses éclosent, puis se défont
ROSES = ((-160, 70, 10, .80), (-98, 134, 40, .98), (-8, 158, 75, .76), (164, -64, 100, .88), (98, -136, 20, 1.0), (8, -160, 55, .74))
TIGES = ((-118, 176), (-62, 170), (28, 176), (62, 178), (118, 172), (152, 176))
def _petales():
    r = random.Random(11); L = []
    for i in range(15): a, d = i*2.4+r.uniform(-.3, .3), r.uniform(225, 430); L.append((CX+d*C(a), CY+d*S(a), r.uniform(.34, .48), r.uniform(0, 360), 24.15+.09*i))
    return L
PETALES = _petales(); VOL = (742, 868, .46, 20, 24.3)            # VOL : celui qui ira se poser sur l'oreiller
def chute(q, t):
    """Un pétale glisse de sous la rose la plus proche et se pose."""
    x, y, k, a, t0 = q; X, Y = min(((CX+u, CY+v) for u, v, *_ in ROSES), key=lambda c: (c[0]-x)**2+(c[1]-y)**2); m = sort(t0, t0+1.0, t)
    return mets(mix(X, x, m), mix(Y, y, m), k, petale(1, 2*PI*m), a+70*(1-m)) if t > t0 else ''
def milieu(t, nuit, cri):
    gr = rampe(20.45, 21.1, t); o = rampe(20.8, 21.65, t); cote = sort(21.25, 21.95, t); fl = [rampe(21.45+.1*i, 22.05+.1*i, t) for i in (0, 1, 2, 3, 4, 5)]
    if gr <= 0: return ''
    m = '' if cri else el(CX+10, CY+18, 214*o*gr, 190*o*gr, VF, op=.45)
    for (a, l), f in zip(TIGES, fl): m += dep(CX, CY, g(f'scale({max(.01, f):.3f})', tige(a, l))) if f > 0 else ''
    if nuit: m += ''.join(chute(q, t) for q in PETALES)
    if cote > 0: m += dep(CX-112*cote, CY-88*cote, livre_haut(.42, 8-42*cote, 2, cri))+dep(CX+120*cote, CY+96*cote, livre_haut(.42, 188-40*cote, 3, cri))
    m += dep(CX, CY, livre_haut(.84*mix(.12, 1, gr), 8-50*(1-o), 1, cri, o))
    for (x, y, a, k), f in zip(ROSES, fl):
        if f > 0: q = mets(CX+x*mix(.72, 1, f), CY+y*mix(.72, 1, f), k*f, rose_haut(a-80*(1-f))); m += ('' if cri else el(CX+x+7*f, CY+y+10*f, 58*k*f, 56*k*f, NN, op=.35))+(_fige(noir(q, .80, NN)) if cri else q)
    return noir(m, .95, NN) if cri else noir(m, .34*nuit, BN)


def salle(t, cri=False):
    """La salle vue du ciel. cri : l'éclat de la sirène, tout en noir sur des rayons."""
    nuit = rampe(23.95, 24.8, t); pt = lambda r, a: (CX+r*C(a), CY+r*S(a)); s = fond(NN)
    if cri:
        for i in range(30): a, b = 2*PI*i/30+.02, 2*PI*(i+1)/30+.02; s += p(poly([(CX, CY), pt(1700, a), pt(1700, b)]), (PC, VE, VC)[i % 3])
        r_ = random.Random(3)
        for i in range(40): a, d = r_.uniform(0, 2*PI), 230+(r_.uniform(0, 760)+900*(t-SIRENE)) % 760; s += tr('M%.0f %.0fL%.0f %.0f' % (*pt(d, a), *pt(d+90+d*.06, a)), NN, 5+d*.006)
    else: s += sol(t, nuit)+(filets(t) if t < 21.6 else '')
    s += milieu(t, nuit, cri)+bebes(t, nuit, cri); h = sort(20.7, 21.6, t); tb = 5*S(t*61) if cri else 0; l = rampe(20.9, 21.6, t)
    if not cri and l > 0: s += rais([(CX-40, -400), (CX+40, -400), (CX+330, CY+60), (CX-330, CY+60)], PC, .07*(1-nuit)*l)+f'<g opacity="{l:.3f}">{poussiere(t, 250, 830, 300, 980, 16, teinte(PC, BC, nuit), 4)}</g>'
    for x, sg in ((40, -1), (1040, 1)): q = cornet_haut(x+sg*230*(1-h), 84-230*(1-h)+tb, 46*sg, .95); s += noir(q, .95, NN) if cri else q
    return s
def sirene(t):
    """Deux éclats : la salle vire au blanc, tout devient noir."""
    k = max(rampe(23.04, 23.09, t)*(1-rampe(23.42, 23.5, t)), rampe(23.62, 23.68, t)*(1-rampe(23.92, 24.02, t)))
    return salle(t, True) if k > .6 else noir(salle(t), k, VC)


# ------------------------------------------------------------ 8 → 9 · la nef s'éteint, la porte devient le rond de lumière
def entree(t):
    from usine import plan8
    if t >= 20.4: return salle(t)
    u = temps(t); cam = cam8(u); f, b = plan8(u); q = rampe(19.3, 20.35, t); s = noir(f+b, q); B = bords(t)
    # la lumière de la porte mange les berceaux du fond, puis l'arche s'arrondit
    ec = rampe(19.3, 19.95, t); z = FP+.5; A = mix(regulier(np.array([cam.pt(v) for v in ([(1.8, 0, z)]+[(1.8*C(a), 2.6+1.8*S(a), z) for a in np.linspace(0, PI, 30)]+[(-1.8, 0, z)])[::-1]]), 241), _cercle(166), tour(t))
    return s+f'<g opacity="{ec:.3f}">'+p(poly(B[1]), teinte(VF, VE, rampe(19.3, 19.85, t)))+p(poly(A), VE)+p(poly(B[0]), PC)+'</g>'+(sol(t, 0) if t > 19.85 else '')+filets(t)


# ------------------------------------------------------------ 11 → 12 · on recule : la salle ronde était la rosace du dortoir ; le pétale se pose sur l'oreiller
RECUL = (24.95, 27.05)
def recul12(t):
    u = t-2; q = rampe(*RECUL, t); v = voix(u+2); X, Y = cam12(u).pt((0, 6.0, 30.)); R = 2150/(30-cam12(u).o[2]); Z0 = 905/R; Z = zoom(Z0, 1, q); k = (Z-1)/(Z0-1); tx, ty = X+(CX-X)*k, Y+(CY-Y)*k
    te = rampe(26.45, 27.0, t); col = teinte(BL, PC, .35+.6*voix(u)); ro = R*rampe(26.5, 27.05, t)
    dedans = clip(f'M{X-R:.2f} {Y:.2f}a{R:.2f} {R:.2f} 0 1 0 {2*R:.2f} 0a{R:.2f} {R:.2f} 0 1 0 {-2*R:.2f} 0Z', g(f'translate({X:.3f} {Y:.3f}) scale({R/905:.6f}) translate({-CX} {-CY})', noir(salle(t), te, col)))
    ray = tr(''.join(f'M{X:.1f} {Y:.1f}L{X+ro*C(i*PI/4):.1f} {Y+ro*S(i*PI/4):.1f}' for i in range(8)), NN, 3)+el(X, Y, ro*.52, ro*.52, 'none', NN, 3)+el(X, Y, ro*.2, ro*.2, NN) if ro > 0 else ''
    s = g(f'translate({tx:.3f} {ty:.3f}) scale({Z:.5f}) translate({-X:.3f} {-Y:.3f})', dortoir(u)+dedans+ray)
    x, y, ke, a, _ = VOL; w = rampe(24.98, 26.95, t); ox, oy = oreiller(u); return s+mets(mix(x, ox, w)+46*S(w*2*PI)*(1-w), mix(y, oy, w)-150*S(PI*w), mix(ke, .60, w), petale(1, 4*PI*w), mix(a, -8, w)+26*S(w*2*PI))
def passage(t):
    if t < 23: return entree(t)
    if t < 24.1: return sirene(t)
    if t < RECUL[0]: return salle(t)+chute(VOL, t)
    return recul12(t)
