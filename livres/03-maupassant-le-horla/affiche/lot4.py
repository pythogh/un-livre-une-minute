"""Livre 3 · plans repris au choix de l'artiste : 2 (la fenêtre, le guéridon), 11 (son verre resté plein), 23 (la place vide parmi les portraits), 31 (les pages envolées)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lot3 import *
from pilotes import S, R, _f, LINF, LANCE, geste26
from ecriture import MOTS
import re
C = math.cos


# ------------------------------------------------------------ 1 → 2 : la carafe se remplit, on recule : elle est toute petite, le matin prend toute la place
def soleil(t): return rampe(4.75, 6.35, t), rampe(8.0, 8.6, t)        # le rai glisse du parquet au journal ; puis les rideaux s'ouvrent, tout s'éclaire
def journal2(t, v, si, li):
    """Le journal ouvert. si : le rai arrive ; li : la page entière au soleil ; v : le vent soulève la page de droite."""
    ou = [(mix(a, c, li)-(1-si)*900, mix(b, d, li)) for a, b, c, d in ((-330, -380, -620, -1100), (-190, -380, 620, -1100), (70, 60, 600, 90), (-170, 60, -600, 90))]
    s = p('M-428 19L-470 84H409L440 19Z', VN, op=.5)+p('M-436 34L-352 -352H352L436 34V66H-436Z', INK)+p('M-430 40H430V54H-430Z', '#0d0a13')
    G1, D1 = 'M0 4C-100 -34 -290 -26 -412 12L-334 -318C-226 -350 -84 -348 0 -312Z', 'M0 4C100 -34 290 -26 412 12L334 -318C226 -350 84 -348 0 -312Z'
    s += g('translate(0 10)', p(G1, '#bda4ef')+p(D1, '#bda4ef'))+g('translate(0 5)', p(G1, PAP)+p(D1, PAP))+p(G1, LIL)+p(D1, LIL)+clip(G1+D1, p(poly(ou), PAP))
    s += p('M0 4C-30 -8 -58 -15 -88 -18L-72 -338C-46 -334 -22 -324 0 -312Z', teinte('#b79bf0', LIL, li))
    for sg, n in ((-1, 7),):                        # des lignes calmes, comme au livre du 17 (gribouillis refusés)
        for i in range(n):
            y = -270+i*37; q = (y+318)/330; a, b = 80+16*q, 334+78*q-52; b = mix(a, b, .5) if i == n-1 else b; m = (a+b)/2
            s += tr(f'M{sg*a:.0f} {y-6:.0f}Q{sg*m:.0f} {y-20:.0f} {sg*b:.0f} {y+8 if i < n-1 else y-10:.0f}', VF, 7)
    # la page de droite : il y écrit trois lignes ; puis le vent la tourne, d'un seul geste, jusqu'à l'autre côté
    th = math.pi*v; ku = .55*S(th)+.05*S(11*t)*S(th); q3 = lambda r, y, o: (r*C(th+ku*o), y-.66*r*max(0, S(th+ku*o)))
    c1, c2, fin = q3(100, -34, 1), q3(290, -26, .5), q3(412, 12, 0); B = bez(f'M0 4C{c1[0]:.2f} {c1[1]:.2f} {c2[0]:.2f} {c2[1]:.2f} {fin[0]:.2f} {fin[1]:.2f}', 60); B0 = bez('M0 4C100 -34 290 -26 412 12', 60)
    H = [(x*.811, y-316-14*min(1, abs(x)/200)-10*S(th)*S(math.pi*i/len(B))) for i, (x, y) in enumerate(B)]; d = poly([tuple(q) for q in B]+H[::-1]); recto = fin[0] > 0; X = fin[0]
    if v: s += clip(D1 if recto else G1, p(f'M0 4L{X*1.08:.1f} 14L{X*.9:.1f} -350H0Z', '#a98aee', op=round(.6*S(th), 3)))
    s += p(d, LIL)+(clip(d, p(poly(ou), PAP)+(p(poly([tuple(q) for q in B[:22]]+H[:22][::-1]), LIL, op=round(S(th), 3)) if v else '')) if recto else p(d, PAP, op=round(rampe(.5, 1, v), 3)))
    if recto:
        for i, (b, a0, a1) in enumerate(((330, 6.9, 7.42), (345, 7.42, 7.95), (215, 7.97, 8.32))):
            u = _f(a0, a1, t); u -= S(6*math.pi*u)/(6*math.pi)*.8; a = 88+12*i; m = .17+.112*i; L = []      # par mots : la plume avance, se lève à peine, repart
            if u <= 0: continue
            for x in np.linspace(a, a+(b-a)*max(u, .01), 9):
                w = float(np.interp(x, B0[:, 0], np.arange(len(B0)))); n = int(w); w -= n; n1 = min(n+1, len(B)-1); P1 = [mix(B[n][z_], B[n1][z_], w) for z_ in (0, 1)]; P0 = [mix(H[n][z_], H[n1][z_], w) for z_ in (0, 1)]; L.append((mix(P0[0], P1[0], m), mix(P0[1], P1[1], m)))
            s += fil(L, VF, 7)
    if v: s += fil([tuple(q) for q in B], '#a98aee', 4*min(1, 3*S(th)))
    return s
Z0, X0, Y0 = 1.17, 540-585*1.17, 680-800*1.17             # le cadre du 2 : la chambre dans l'image
def devant(t, N=-640.):
    """Le guéridon et ce qui est posé dessus, dans l'image : un seul dessin, de loin (q = 0) puis de près (q = 1), et il descend quand on sort."""
    q = approche(t); si, li = soleil(t); v = rampe(8.62, 9.8, t); M = lambda a, b: mix(a, b, q); c = max(0., min(q, 1.))
    x, y, rx, ry = M(723.7, 560), M(1043.9, 1240), M(276, 980), M(46.8, 356); e = f'M{x-rx:.1f} {y:.1f}a{rx:.1f} {ry:.1f} 0 1 0 {2*rx:.1f} 0a{rx:.1f} {ry:.1f} 0 1 0 {-2*rx:.1f} 0Z'; k = rx/236; P = lambda a, b: (x+a*rx, y+b*ry)
    s = el(x, y+211*k, 210*k, 24*k, VN, op=.5)+tr(f'M{x} {y+9*k}V{y+179*k}M{x} {y+179*k}L{x-95*k} {y+207*k}M{x} {y+179*k}L{x+95*k} {y+207*k}M{x} {y+179*k}V{y+211*k}', INK, 18*k)+el(x, y+M(10.5, 26), rx, ry*1.03, INK)+p(e, VF)
    s += clip(e, p(poly([P(mix(a, c_, li)-1.25*(1-si), b) for a, c_, b in ((-.26, -.46, -1.15), (-.11, .38, -1.15), (.27, .78, 1.1), (-.03, -.92, 1.1))]), teinte('#b79bf0', V, li)))
    X, Y, k = M(604.35, 212), M(1038.02, 998), M(.234, .54)
    s += p(poly([(X+a*c, Y+b*c) for a, b in ((-100, 2), (-152, 82), (-272, 192), (-402, 252), (-222, 292), (-122, 202), (-2, 92), (60, 2))]), VN, op=.6) if c > .02 else ''
    s += p(poly([(X+a*li, Y+b*li) for a, b in ((-82, 14), (-122, 82), (-192, 152), (-262, 202), (-202, 222), (-122, 162), (-32, 82), (8, 14))]), G, op=.75) if li > .02 else ''
    s += el(X-4*k, Y+30*k, 230*k, 36*k, VN, op=.6)+g(f'translate({X:.2f} {Y:.2f}) scale({k:.4f})', carafe(N, t, 1, houle=1-.75*_f(5, 6, t)))
    s += g(f'translate({M(805.6, 590):.2f} {M(1060.2, 1240):.2f}) scale({M(.2496, .86):.4f} {M(.160, .86):.4f})', journal2(t, v, si, li))
    k = M(.421, .92); s += el(M(948, 962), M(1041, 965), 61*k, 11*k, VN, op=.6)+g(f'translate({M(946, 948):.2f} {M(1040.4, 962):.2f}) scale({k:.4f})', encrier(t))
    o = _f(8.95, 10.5, t); o = o*o*(1.6-.6*o); return g(f'translate(560 {1000+1050*o:.1f}) scale({1+.45*o:.4f}) translate(-560 -1000)', s) if o else s
def plan2(t):
    if t >= 5.5: return plan2b(t)
    return plan2a(t)
def plan2a(t, chambre=False):
    k = douce(3.9, 5.5, t); jo = rampe(3.8, 4.45, t); ou = mix(.10, 1, douce(8.05, 9.0, t)); TX, CX, CY = 742, 640, 1106
    ZC = zoom(1.047, .2*Z0, k); Z = ZC/.2; X, Y = mix(540, X0+CX*Z0, k), mix(1111, Y0+CY*Z0, k)
    w_ = rampe(3.8, 4.62, t); yw = mix(1385, -60, w_); N = max(-640, min(-10, (yw-Y)/ZC))      # la ligne du jour est celle de l'eau
    s = fond(LIL)+papier(-270, 1400, -300, 1080, '#bda4ef', 155, 1.29)+R(-900, 1050, 2000, 1082, PAP)+R(-900, 1082, 2000, 2400, V)
    if chambre: jo = 1; X, Y, Z = CX, CY, 1
    f = ou; s += p(f'M{520-270*f:.1f} 1082H{520+270*f:.1f}L{520+440*f+206*(1-f)*soleil(t)[0]:.1f} 1400H{520-460*f:.1f}Z', PAP)+''.join(tr(f'M{520+i*150} 1082L{520+i*250} 1400', VF, 5, .5) for i in range(-3, 5))
    s += R(222, 72, 818, 1082, VF)
    if chambre: s = clip_trou(s)
    else: s += clip('M250 100H790V1082H250Z', g('translate(520 100) scale(1.62)', paysage(1.)+g('scale(.32)', oiseaux(t, [(-300, 420, .9), (-160, 330, .7), (80, 400, .6)], 8, 40, GN))))
    go = 26*math.exp(-((t-8.9)/.4)**2); ec = rampe(9.2, 11.5, t) if chambre else 0
    s += rideau(120, mix(mix(512, 318, ou), 205, ec), 40, 1072, t, vent=(mix(6, 60, ou)+go)*(1-ec))+rideau(920, mix(mix(526, 722, ou), 835, ec), 40, 1072, t+1, vent=(-mix(6, 52, ou)-go)*(1-ec))+R(80, 22, 960, 44, INK)+el(80, 33, 20, 20, INK)+el(960, 33, 20, 20, INK)
    if chambre: return s
    gu = g(f'scale({1/Z0:.6f}) translate({-X0:.3f} {-Y0:.3f})', devant(t, N))      # le même guéridon que de près
    s = g(f'translate({X:.1f} {Y:.1f}) scale({Z:.4f}) translate({-CX} {-CY})', s+gu)
    if w_ < 1:                                             # au-dessus de l'eau, encore la nuit ; au-dessous, déjà le 8 mai
        q = ZC/1.047; on = lambda x: yw+9*S(x*.011+5*t)*min(1, 6*w_*(1-w_)+.2); P = [(x, on(x)) for x in range(-20, 1120, 30)]
        nu = fond(INK)+g(f'translate({X:.1f} {Y:.1f}) scale({q:.4f}) translate(-540 -1111)', plan12(min(t, 3.8), seul=True))+g(f'translate({X:.1f} {Y:.1f}) scale({ZC:.4f})', carafe(N, t, 0))
        s = nu+clip(poly(P+[(1120, 1500), (-20, 1500)]), s)+fil(P, PAP, 7, .9)
    return s
def clip_trou(s):
    _T[0] += 1; return f'<clipPath id="tr{_T[0]}"><path clip-rule="evenodd" d="M-2000 -2000H4000V4000H-2000ZM250 100H790V1082H250Z"/></clipPath><g clip-path="url(#tr{_T[0]})">{s}</g>'
_T = [0]
@lru_cache(None)
def sortie():
    """L'instant où le cadre de la fenêtre a quitté l'image ; après, on est dehors pour de bon."""
    for i in range(130, 200):
        cx, cy, z, *_ = vers_seine(i/15); w = 166*z
        if 540-cx*z-w < 0 and 540-cx*z+w > 1080 and 640+(606-cy)*z > 1360 and 640-cy*z < 0: return i/15-.01
    return 12.6
def plan2b(t):
    """La chambre est un décor percé, posé devant le même paysage que le plan 3 : la caméra le traverse sans s'arrêter."""
    cx, cy, z, *_ = vers_seine(t); s = plan345(t)
    if t >= sortie(): return s
    return s+g(f'translate(540 640) scale({z/1.62:.4f}) translate({-(520+1.62*cx):.2f} {-(100+1.62*cy):.2f})', plan2a(t, True))+(devant(t) if t < 10.5 else '')


# ------------------------------------------------------------ 10 → 11 : il retourne la carafe, une goutte ; il la repose, vide, à côté de son verre resté plein
def plan1011(t):
    ve = douce(28.0, 28.35, t); L = douce(28.35, 28.85, t); T = douce(28.7, 29.35, t); tr_ = 4*S(13*t)*rampe(29.35, 29.5, t)*(1-rampe(29.8, 29.95, t))
    B = rampe(29.95, 30.45, t); re = douce(30.55, 31.0, t); u = t-30.45; ch = amorti(u, 5, 9, 38); K = mix(.7, .54, B)      # B : il la remet d'aplomb et la pose
    gx, gy = mix(mix(420, 540, L), 372, B), mix(mix(630, 490, L), 1110-700*.54, B)-34*S(math.pi*B)+ch; a = mix(-142*T+tr_, 0, B)
    s = table(t, 0)+p('M676 1106H794L590 1212H440Z', VN, op=.5)+p('M690 1112H772L632 1180H542Z', G, op=.8)+p(f'M{gx-95:.0f} 1106H{gx+95:.0f}L{gx-150:.0f} 1230H{gx-400:.0f}Z', VN, op=round(mix(.32, .5, B), 2))
    s += g('translate(736 1110) scale(.54)', gobelet(-262, t, .8+(9*math.exp(-u*3.2) if u > 0 else 0)))
    q = t-29.72; y = 590+(1700*q*q if q > 0 else 0)
    if q > .5: e = sort(.5, .8, q); s += el(475, 1128, 46*e, 9*e, GF)
    ax, ay = mix(1500, gx+2, ve)+1050*re, mix(690, gy, ve)-90*S(math.pi*re)-60*re; pr = lambda q: g(f'translate({ax:.1f} {ay:.1f}) rotate({mix(38+tr_, -20, B):.2f}) scale({mix(.98, .74, B):.3f})', q)      # elle entre, retourne, repose, lâche
    s += pr(pouce_prise())
    s += g(f'translate({gx:.1f} {gy:.1f}) rotate({a:.2f}) scale({K:.4f}) translate(0 700)', carafe(-6, t, 1))
    if t > 29.35 and y < 1125: s += goutte(475, y, GF, 1.5*sort(29.35, 29.7, t))
    # la même main : elle entre, retourne, repose, lâche
    s += pr(main_prise())
    o = douce(27.18, 27.85, t); s = clip(f'M{850-900*o-10:.0f} -10H{850+300*o+10:.0f}V1400H{850-900*o-10:.0f}Z', s) if o < 1 else s
    z = 1+.07*_f(27.2, 30.06, t)*(1-rampe(29.9, 30.95, t)); return fond('#1b0f36')+g(f'translate(540 640) scale({z:.4f}) translate(-540 -640)', s)


# ------------------------------------------------------------ 22 → 24 : le canotier retombe sur la carafe ; à la bougie, l'ombre au mur est quelqu'un, et cette ombre est son reflet
OK, OX, OY = .62, 385, 268                                # l'ombre : la silhouette de la glace, réduite
def plan23g(t):
    x0, y0, x1, y1 = CADRE; k = rampe(58.2, 59.2, t); r = douce(56.1, 57.15, t); nu = rampe(56.1, 56.6, t); lu = sort(56.72, 57.25, t)*(1+.012*S(11*t)+.008*S(23*t)); om = sort(57.12, 57.62, t)
    # la caméra : recul depuis la carafe, puis avance sur l'ombre jusqu'à la confondre avec le reflet
    z = zoom(2.625, 1., r); X, Y = mix(540, 330, r), mix(1253, 1190, r)
    if k: Z = zoom(1, 1/OK, k); q = (1-1/Z)/(1-OK); X, Y, z = mix(330, (330-OX)/OK, q), mix(1190, (1190-OY)/OK, q), Z
    base = teinte(V, VF, nu); s = R(-900, -900, 2000, 1080, base)+papier(-890, 2000, -900, 1080, '#5a30b0', 155, 1.29)
    mur = 'M-900 -900H2000V1080H-900Z'
    if lu > 0: s += clip(mur, ''.join(el(120, 1040, a*lu, a*lu*.98, c) for a, c in ((1080, V), (830, '#8d56ef'), (600, '#a57bf6'), (360, LIL)))+papier(-890, 2000, -900, 1080, '#8a55e6', 155, 1.29).replace('<path ', '<path opacity=".5" ', 0))
    if om > 0:                                            # l'ombre monte au mur ; elle respire avec la flamme
        b = 5*S(9*t)*(1-k)
        s += clip(mur, g(f'translate({OX+b:.1f} {OY+(1-om)*620:.1f}) scale({OK} {OK*(1+.012*S(7*t)*(1-k)):.4f})', p(poly(lissage(LUI, 8)), teinte(VN, INK, k)))+g(f'translate({OX+540*OK+b:.1f} {OY+452*OK+(1-om)*620:.1f}) rotate(-4) scale(1.953)', p(CHAP, teinte(VN, INK, k))))
    s += R(-900, 1080, 2000, 2200, INK)+R(-900, 1080, 2000, 1094, VF)+p('M250 1190H470L900 1130H700Z', '#0d0a11')
    # la carafe, le bateau dedans, le canotier
    u = -232; q_ = clip(CAR, g(f'translate({26-16*(t-53.7)*.6:.1f} {u+4:.1f}) rotate({5*S(2.3*t):.2f}) scale(.232)', navire(t)))
    s += g('translate(330 1190) scale(.40)', q_+carafe(u, t, 0, houle=1.6*(1-r)+.4)+clip(CAR, ''.join(tr(f'M{-250+((i*90+70*t)%480):.0f} {u+34+i*30}h{60+i*8}', PAP, 6, .8) for i in range(5))))
    h = 1-_f(56.08, 56.5, t)**1.7; re = -amorti(t-56.5, 22, 7, 22) if t > 56.5 else 0; s += g(f'translate({330+44*.4*h:.1f} {1190+.4*(-846-138*h)+min(0, re)*.6:.1f}) rotate({mix(-4, 24, h)+amorti(t-56.5, 7, 6, 18):.1f}) scale(.94)', canotier())
    fl = sort(56.70, 56.9, t); s += g('translate(120 1156) scale(1.1)', p('M-52 -2H52L38 18H-38Z', '#3a2a5e')+R(-14, -90, 14, 0, PAP)+R(4, -90, 14, 0, LIL)+tr('M0 -90V-102', INK, 5)+(g(f'translate(0 -98) scale({fl:.2f})', flamme(0, 0, t, 0)) if fl else ''))
    s = g(f'translate({X:.2f} {Y:.2f}) scale({z:.4f}) translate(-330 -1190)', s)
    jo = 1-rampe(56.08, 56.5, t)
    if jo > 0:                                            # le jour du plan 22 s'éteint
        c_ = g(f'translate({X:.2f} {Y:.2f}) scale({z:.4f}) translate(-330 -1190)', g('translate(330 1190) scale(.40)', q_+carafe(u, t, 0, houle=1.6*(1-r)+.4)+clip(CAR, ''.join(tr(f'M{-250+((i*90+70*t)%480):.0f} {u+34+i*30}h{60+i*8}', PAP, 6, .8) for i in range(5))))+g(f'translate({330+44*.4*h:.1f} {1190+.4*(-846-138*h):.1f}) rotate({mix(-4, 24, h):.1f}) scale(.94)', canotier()))
        s += g('', plan2122(min(t, 56.4), seul=True), round(jo, 3))+c_
    ca = sort(57.98, 58.36, t)                             # un cadre vient se poser autour de l'ombre : c'était la glace. Tout suit la même caméra
    if ca > 0:
        T_ = f'translate({X+(OX-330)*z:.3f} {Y+(OY-1190)*z:.3f}) scale({z*OK:.5f})'; f = rampe(58.36, 58.85, t); o = rampe(58.45, 59.1, t)
        if f > 0: s += g('', g(T_, reflet_plein(t)), round(f, 3))
        if o > 0: s += g('', g(T_, f'<path fill-rule="evenodd" d="M-2000 -2000H3000V3000H-2000ZM{x0} {y0}H{x1}V{y1}H{x0}Z" fill="{VN}"/>'), round(o, 3))
        s += g(T_, g(f'translate(0 {-1500*(1-ca)+amorti(t-58.36, 16, 9, 34):.1f})', cadre()))
    if t > 59.0: s += bras_bougie(300-420*(1-sort(59.0, 59.6, t)), 1010+4*S(2.1*t), t, 2*S(2*t), lisere=1.)
    return s
def reflet_plein(t):
    x0, y0, x1, y1 = CADRE; return clip(f'M{x0} {y0}H{x1}V{y1}H{x0}Z', reflet(t)+p(f'M{x0} 760L{x1} 250V420L{x0} 930Z', PAP, op=.10)+p(f'M{x0} 980L{x1} 470V520L{x0} 1030Z', PAP, op=.10))


# ------------------------------------------------------------ 27 : la bougie tombe, le rideau prend ; un seul recul : la fenêtre, les volets, la maison, la Seine
TOMBE, D27 = 65.98, 1400                                   # la bougie touche le sol ; la distance entre la glace et la fenêtre, le long du même mur
def chambre_feu(t):
    """La chambre vue par sa fenêtre, plus haute que le cadre (de -160 à 1520)."""
    b = _f(66.42, 67.3, t); lu = 1+.02*S(13*t)+.02*S(21*t); fc = 1
    s = R(-10, -200, 1090, 1080, VF)+papier(-270, 1400, -200, 1080, '#5a30b0', 155, 1.29)
    s += clip('M-10 -200H1090V1080H-10Z', el(690, 860, mix(260, 760, b)*lu, mix(240, 900, b)*lu, V)+el(700, 900, mix(120, 520, b)*lu, mix(110, 640, b)*lu, '#a57bf6'))
    s += R(-10, 1030, 1090, 1080, VN)+R(-10, 1080, 1090, 1600, INK)+R(452, 150, 830, 1080, INK)+R(480, 178, 802, 1052, VN)+clip('M480 178H802V1052H480Z', el(600, 420, 74, 74, PAP)+p('M480 820C560 790 700 840 802 800V1052H480Z', GN))
    for sg, d in ((-1, 66.2), (1, 66.36)):               # « il l'enferme » : les deux volets claquent
        k = sort(d, d+.13, t); a = 480 if sg < 0 else 802; w = 161*k
        if k: s += p(f'M{a} 150L{a-sg*w:.1f} {150+(1-k)*60:.1f}V{1080-(1-k)*60:.1f}L{a} 1080Z', INK)+''.join(tr(f'M{a-sg*8} {190+i*46}L{a-sg*max(8, w-12):.1f} {190+i*46+(1-k)*(1 if i > 9 else -1)*-20:.1f}', '#3d2280', 24) for i in range(19))
    s += R(632, 150, 650, 1080, INK) if t > 66.42 else ''
    s += rideau(330, 476, 110, 1064, t, LINF, vent=16, n=3)+rideau(960, 800, 110, 1064, t+1, LINF, vent=-14, n=3)+R(290, 92, 1000, 114, INK)+el(290, 103, 20, 20, INK)+el(1000, 103, 20, 20, INK)
    if b: f = b**.8; s += feu(t, 860-150*f, 900+170*f, 1084, 860*f, LIL, 4, 2)+feu(t+.5, 850-90*f, 900+110*f, 1086, 590*f, PAP, 3, 4)+feu(t+.9, 860-50*f, 890+70*f, 1088, 310*f, V, 3, 7)
    return s+(bougie_sol(t) if t >= TOMBE else '')
def bougie_vol(x, y, ro, k, sol=0., t=0., fa=0.):
    """La bougie de sa main, lancée puis au sol. L'origine : le bas de la bougie ; k : l'échelle, elle vient vers nous."""
    a = math.radians(ro); s = el(x+50, 1246, 150*sol, 16*sol, '#0d0a11') if sol else ''
    s += g(f'translate({x:.1f} {y:.1f}) rotate({ro:.1f}) scale({k:.3f})', R(-12, -96, 12, -4, PAP)+p('M-46 -2H46L34 14H-34Z', '#3a2a5e'))
    return s+g(f'translate({x+101*k*S(a):.1f} {y-101*k*C(a):.1f}) scale({k*1.13:.3f})', flamme(0, 0, t, fa))
def bougie_sol(t): return bougie_vol(640+34*sort(TOMBE, TOMBE+.5, t), 1228-abs(amorti(t-TOMBE, 60, 7, 14)), 90, 1.5, 1., t)
def plan2627(t):
    """26 → 27, un seul mouvement : il jette la bougie, la caméra la suit le long du mur, par-dessus la nuit verte et l'armoire, jusqu'au rideau."""
    P = rampe(64.95, 66.12, t); z = mix(1.0, 1.05, rampe(62.6, 65.6, t)); px = D27*P
    if t < LANCE: return plan26(t)
    u = _f(LANCE, TOMBE, t); x0 = 560+z*(300-34+geste26(LANCE)-560); y0 = 720+z*(742-720)
    X = mix(x0, D27+640, u); Y = y0-1000*u+(1228-y0+1000)*u*u; ro, k = 90*rampe(0, 1, u), mix(1.10, 1.5, u); sx = X-px
    fl = (560+(X+101*k*S(math.radians(ro))-560)/z, 720+(Y-101*k*C(math.radians(ro))-720)/z)
    s = fond(INK)+g(f'translate({D27-px:.1f} 0)', p('M-60 1080H60L200 1400H-60Z', '#0c2b2d'))+(g(f'translate({-px:.1f} 0)', plan26(t, fl)) if px < 1540 else '')
    s += g(f'translate({D27-px:.1f} 0)', clip('M0 -10H1200V1400H150L30 1108H0Z', chambre_feu(t)))
    return s+(bougie_vol(sx, Y, ro, k, _f(.8, 1, u), t, -30*(1-u)) if t < TOMBE else '')
def volets_dehors(t, d0):
    """Les volets vus de dehors : fermés partout, ceux de sa chambre claquent ; puis la lueur passe entre les lames."""
    o = ''; lu = rampe(67.4, 68.0, t)
    for x, y, w, h, d in [(x, y, 17, h, 0) for x, y, h, _ in BAIES]+[(0, -140, 22, 72, d0)]:
        k = sort(d, d+.24, t); a = mix(-1, 1, k); n = int(h//9)      # le volet tourne sur son gond : de rabattu au mur (-1) à fermé (1)
        for sg in (-1, 1):
            X = x+sg*(w+1); b = X-sg*(w+.5)*a; e = 5*(1-abs(a)); o += p(f'M{X} {y-h-1}L{b:.2f} {y-h-1-e:.2f}V{y+1+e:.2f}L{X} {y+1}Z', '#6b4cc0' if a < 0 else '#4a2499')
            if abs(a) > .2: ca = teinte('#4a2f96', teinte('#35186f', PAP, lu*(.85+.15*S(9*t))), rampe(-.2, .5, a)); u0, u1 = sorted((X-sg*3*(1 if a > 0 else -1), b+sg*2*(1 if a > 0 else -1))); o += ''.join(R(u0, y-h+5+i*4.5, u1, y-h+6.6+i*4.5, ca) for i in range(2*n-1)) if u1 > u0 else ''
    return o
def fumee(x, y, k, c, t):
    b = 14*S(1.1*t); return p(f'M{x-34*k} {y}C{x-120*k+b:.0f} {y-160*k} {x-10*k-b:.0f} {y-220*k} {x-60*k} {y-360*k}C{x-110*k+b:.0f} {y-520*k} {x+60*k} {y-560*k} {x+90*k+b:.0f} {y-800*k}C{x+110*k} {y-640*k} {x+240*k-b:.0f} {y-560*k} {x+150*k} {y-420*k}C{x+90*k} {y-310*k} {x+170*k+b:.0f} {y-220*k} {x+34*k} {y}Z', c)
def plan27(t):
    MF = 44/1080; HS = .72; hx, hy = 560, 730; wx, wy = hx, hy-HS*(176+20*MF); m = MF*HS; k = rampe(66.62, 68.5, t); Z = zoom(1/m, 1, k)
    q = (1/Z-m)/(1-m); cx, cy = mix(wx, 540, q), mix(wy, 680, q); k2 = rampe(68.56, 69.62, t); Z2 = 1/(LK*HS)      # « mais » : on s'arrête, et on revient vers la lucarne allumée
    if k2 > 0: Z = zoom(1, Z2, k2); q = (1/Z-1/Z2)/(1-1/Z2); cx, cy = mix(hx, 540, q), mix(hy+HS*(LY-500*LK), 680, q)
    f = rampe(67.45, 68.7, t); lu = 1+.015*S(11*t)
    piece = lambda: g(f'translate(0 -176) scale({MF:.5f}) translate(-540 -700)', chambre_feu(t))
    if k <= 0: return chambre_feu(t)
    s = R(-2000, -2000, 4000, 4000, VN); r_ = random.Random(8); s += ''.join(el(r_.uniform(0, 1080), r_.uniform(0, 520), a, a, LIL) for a in [r_.uniform(1.5, 4) for _ in range(46)])
    s += el(560, 640, mix(250, 430, f)*lu, mix(200, 350, f)*lu, VF)+el(560, 660, mix(150, 300, f)*lu, mix(120, 250, f)*lu, '#8d56ef')
    s += clip(f'M-900 -900H2000V{470-900*0}H-900Z', g(f'translate(0 {760*(1-f):.0f})', fumee(640, 470, .82, '#2d1a57', t)))+p('M-900 700C300 676 760 716 2000 690V800H-900Z', '#0c2b2d')+lisiere(-160, 1240, 696, 34, '#0a2224', 9)+cypres(150, 716, 200, '#0e3335', '#0a2224', '#1c5553')+tilleul(262, 716, 150, '#0e3335', '#0a2224', '#1c5553')+cypres(960, 716, 220, '#0e3335', '#0a2224', '#1c5553')+cypres(1012, 720, 160, '#0e3335', '#0a2224', '#1c5553')+tilleul(866, 714, 140, '#0e3335', '#0a2224', '#1c5553')
    fe = '' if f <= 0 else feu(t, -150, 160, -380, 210*f, V, 5, 2)+feu(t+.5, -110, 120, -384, 100*f, PAP, 4, 5)
    al = rampe(68.4, 68.72, t); luc = (teinte(VN, '#8d56ef', al), domestiques(t, al)) if al else None
    fa = maison(0, luc=luc or (teinte('#2a1557', V, 0),), nuit=1., clos=True)+R(-24, -214, 24, -138, '#b9a2ea')+clip('M-22 -212H22V-140H-22Z', piece() if t < 67.85 else R(-22, -212, 22, -140, INK)); cn = couleurs(1.); av = 1+5*(1-rampe(66.62, 67.32, t))      # le balcon est devant la fenêtre : la caméra, en reculant, le dépasse
    s += g(f'translate({hx} {hy}) scale({HS})', fe+fa+volets_dehors(t, 67.5)+glycine(cn)+g(f'translate({(cx-hx)/HS:.3f} {(cy-hy)/HS:.3f}) scale({av:.4f}) translate({-(cx-hx)/HS:.3f} {-(cy-hy)/HS:.3f})', balcon())+jardin(1.))
    s += p('M-900 738C300 724 760 752 2000 734V2400H-900Z', '#3d2280')+g(f'translate({hx} 752) scale({HS} -.86)', fe+maison(0, luc=luc and luc[:1], nuit=1., clos=True)+volets_dehors(t, 67.5)+glycine(cn)+balcon()+jardin(1.), .62)
    s += ''.join(R(hx+18*S(1.6*t+i)-330, y, hx+18*S(1.6*t+i)+330, y+9+i*.9, '#3d2280') for i, y in enumerate(range(772, 1190, 34)))
    s += eau(t, -80, 1160, 770, 1370, 50, '#8d56ef', '#2a1560', 1.05, 13, .8)+''.join(ride(560+(26+i*5)*S(2.1*i+.9*t), 790+i*44, 150+i*16, 5+i*.4, LIL, .55*lu) for i in range(12))+roseaux(t, -14, 758, 13, 84, '#0a2224', V, 4, 15)+roseaux(t, 930, 754, 13, 74, '#0a2224', V, 5, 15)      # la lueur du feu tremble sur l'eau
    s = g(f'translate(540 680) scale({Z:.4f}) translate({-cx:.3f} {-cy:.3f})', s); u = rampe(69.0, 70.1, t)
    if u: s += feu(t, -160, 1240, 1400, 420*u, V, 7, 1)+feu(t+.5, -160, 1240, 1410, 290*u, LIL, 8, 3)+feu(t+.8, -160, 1240, 1420, 170*u, PAP, 9, 6)
    return s+(voile(t) if t > 69.6 else '')
def domestiques(t, al):
    """Les deux bonnets derrière la vitre, une lampe entre eux."""
    d = el(540, 900, 330, 300, '#a57bf6', op=round(al, 2))+el(*LAMPE, 0, 0, PAP) if al < .02 else el(540, 880, 330, 320, '#a57bf6', op=round(al, 2))+el(LAMPE[0], LAMPE[1], 78*al, 78*al, PAP)
    for x, k, ph in ((428, 1.0, 0), (655, .92, 1.6)):
        y = 850+7*S(13*t+ph); d += g(f'translate({x+9*S(7*t+ph):.1f} {y:.1f}) scale({k})', p(poly(lissage([(-150, 300, 1), (-122, 142), (-40, 104), (-25, 76), (-25, 40, 1), (25, 40, 1), (25, 76), (40, 104), (122, 142), (150, 300, 1)], 8)), INK)+p('M-60 -40C-62 30 -40 74 0 74C40 74 62 30 60 -40Z', INK)+g('translate(0 -34) scale(.92)', coiffe())+p('M-60 118L0 170L60 118L74 146L0 214L-74 146Z', PAP), round(al, 2))
    return d
LAMPE = (540, 610)
def voile(t):
    """29 : la fumée passe devant la vitre ; il ne reste que la lampe, qui devient le soleil pâle du lendemain. La fumée s'éclaircit et s'ouvre sur les ruines."""
    f = rampe(69.62, 70.2, t); c = rampe(70.1, 70.78, t); o = 1-rampe(70.42, 71.0, t); y = mix(1620, -260, f); a, b = teinte(INK, LIL, c), teinte('#2e2440', '#dccff5', c)
    s = p(f'M-60 {y:.0f}'+''.join(f'q62 {-150-30*S(5*t+i*2):.0f} 124 {(-1)**i*20}' for i in range(10))+'V1500H-60Z', a)
    for i in range(7):                                     # de grandes volutes, l'une derrière l'autre, qui montent
        Y = y+190+i*250-(90+14*i)*(t-69.6); d = (-1)**i; q = teinte(a, b, .35+.65*((i*3) % 5)/4)
        s += p(poly([(-80, Y+330)]+[(x, Y-150*abs(S(.0052*(x+d*(170+60*S(.9*t+i))+i*210)))**.7-46*S(.0031*x*d+i)) for x in range(-80, 1180, 20)]+[(1180, Y+330)]), q)
    k = rampe(69.95, 70.75, t); x, yy, r_ = mix(LAMPE[0], 773, k), mix(LAMPE[1], 498, k), mix(78, 191, k)
    D = el(round(x, 1), round(yy, 1), round(r_*1.35, 1), round(r_*1.35, 1), PAP, op=round(.16*(1-c), 3))+el(round(x, 1), round(yy, 1), round(r_, 1), round(r_, 1), PAP)
    return g('', s, round(o, 3))+g('', clip('M-10 -10V520C200 440 420 500 640 480S960 440 1090 500V-10Z', D), round(o, 3))+g('', clip('M-10 1400V520C200 440 420 500 640 480S960 440 1090 500V1400Z', D), round(max(0, 2*o-1)**1.5, 3))

# ------------------------------------------------------------ 30 → 31 → 32 : les pages s'envolent des ruines ; la dernière passe devant nous et découvre la carafe
def page(x, y, a, k, t, i, txt=0):
    """Une feuille au vent. Contour, ombre, lignes et écriture passent par la même déformation W : l'encre suit le papier."""
    pl, q = 11*S(5.2*t+i*1.7), 10*S(4.1*t+i); so = 1 if txt else .80+.20*abs(C(1.6*t+i))
    W = lambda X, Y: (X+q*S(.021*Y+2.6*t+i)+.05*pl*Y*.4, (Y+pl*S(.030*X+3.4*t+i)+5*S(.05*X-2.2*t)*S(.02*Y+i))*so)
    n = 14; H = [(-73+146*j/n, -95) for j in range(n+1)]; B = [(-73+146*j/n, 95) for j in range(n+1)]; V_ = lambda x0: [(x0, -95+190*j/n) for j in range(n+1)]
    P = lambda L: poly([W(*l) for l in L]); s = p(P(H+V_(73)[1:]+B[::-1][1:]+V_(-73)[::-1][1:-1]), '#fffaf0')
    s += p(P([(X+34+9*S(.03*Y+2.6*t+i), Y) for X, Y in V_(0)]+V_(73)[::-1]), '#e6dcf5')
    if txt:
        for mot, k_, x_, y_ in (('Non… non…', .150, -58, -52), ('il n’est pas mort…', .196, -60, -8)): s += p(plie(mot, k_, x_, y_, W), V, V, .5)
    else: s += ''.join(fil([W(-46+(90-(j*17) % 30)*m/8, -52+j*25) for m in range(9)], '#b79bf0', 5) for j in range(5))
    return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({k:.3f})', s)
@lru_cache(None)
def _traces(mot): return re.findall(r'[MLQCHVZ]|-?[\d.]+', MOTS[mot][1])
def plie(mot, k, x0, y0, W):
    """Un mot dont chaque point est déplacé par la déformation W de la feuille."""
    v = _traces(mot); o = []; c = ''; i = 0; X = Y = 0
    while i < len(v):
        if v[i].isalpha():
            c = v[i]; i += 1
            if c == 'Z': o.append('Z')
            else: o.append('L' if c in 'HV' else c)
            continue
        if c == 'H': X = float(v[i]); i += 1
        elif c == 'V': Y = float(v[i]); i += 1
        else: X, Y = float(v[i]), float(v[i+1]); i += 2
        a, b = W(x0+k*X, y0+k*Y); o.append(f'{a:.2f} {b:.2f}')
    return ' '.join(o)
def brule(x, y, h, seed):
    """Un arbre brûlé : le tronc, des branches nues."""
    r_ = random.Random(seed); w = h*.035; s = p(f'M{x-w:.1f} {y}C{x-w*.7:.1f} {y-h*.5:.1f} {x-w*.4:.1f} {y-h*.8:.1f} {x+r_.uniform(-6, 6):.1f} {y-h}C{x+w*.5:.1f} {y-h*.75:.1f} {x+w*.8:.1f} {y-h*.4:.1f} {x+w:.1f} {y}Z', INK)
    for i in range(6): a = .34+.10*i; l = h*(.20-.022*i)*r_.uniform(.8, 1.2); d = (-1)**i; s += tr(f'M{x} {y-h*a:.1f}Q{x+d*l*.55:.1f} {y-h*a-l*.35:.1f} {x+d*l*.8:.1f} {y-h*a-l*1.15:.1f}', INK, max(2.5, w*.75*(1-.1*i)))
    return s
def restes(t):
    """Autour des ruines : la lisière et la Seine n'ont pas bougé ; les arbres de la maison ont brûlé."""
    SE = 'M-1800 -44C-1200 -52 -700 -50 -380 -40C-330 -36 -360 -28 -430 -24C-800 -8 -1300 -2 -1800 6Z'
    s = lisiere(-1700, 1700, -56, 40, '#2f8577', 7)+p('M-1800 -56C-900 -64 900 -64 1800 -52V60H-1800Z', GF)+p(SE, G)+clip(SE, eau(t, -1100, -380, -44, -4, 14, PAP, '#4aa592', .7, 17))+roseaux(t, -520, -14, 8, 40, '#1f6d63', VF, 3, 8)
    return s+''.join(brule(x, 2, h, q) for x, h, q in ((-400, 330, 1), (-338, 270, 2), (352, 350, 3), (420, 290, 4), (486, 220, 6)))
def plan3031(t):
    u = douce(72.55, 74.6, t); hz = mix(560, 1040, u); k = mix(1.02, .66, u); s = fond(LIL)+nuages_((60, 420, 420), (600, 250, 460), (-80, 760, 380), (640, 800, 420), dy=-900*(1-u), t=t)
    s += el(mix(770, 230, u), hz-60, mix(190, 118, u), mix(190, 118, u), PAP)+p(f'M-10 {hz-40:.0f}C200 {hz-mix(120, 86, u):.0f} 420 {hz-60:.0f} 640 {hz-80:.0f}S960 {hz-mix(120, 90, u):.0f} 1090 {hz-60:.0f}V{hz+60:.0f}H-10Z', '#a98aee')
    ru = p('M-272 0V-150L-250 -168L-240 -96L-190 -110V0ZM-196 0V-450L-190 -458H-150V-330L-144 0Z', INK)+p('M150 0V-478H196V-250L204 0ZM60 0L70 -120L96 -84L110 -190L128 0ZM230 0V-230L262 -250L275 -160V0Z', INK)+tr('M-140 -8L40 -210M-60 -10L-20 -150M200 -250L300 -20M-196 -120L-100 -110M110 -130L250 -120', INK, 15)
    ru += ''.join(tr(f'M{x} {y}'+''.join(f'q{(22+8*S(2*t+j))*(-1)**j:.0f} -34 0 -68' for j in range(6)), VF, 13, .75) for x, y in ((-172, -470), (172, -490)))
    X = mix(470, 770, u); cache = g(f'translate({X:.1f} {hz+20:.1f}) scale({k:.3f})', restes(t)+ru)
    sol = p(f'M-10 {hz+40:.0f}L540 {hz+15:.0f}L1090 {hz+40:.0f}V1400H-10Z', PAP); r_ = random.Random(5); sol += ''.join(el(r_.uniform(0, 1080), hz+r_.uniform(70, 780), r_.uniform(5, 14), r_.uniform(3, 6), LIL) for _ in range(46))
    for i in range(9):
        e = sort(70.95+i*.2, 71.07+i*.2, t); q = i/8
        if e: r = k/1.02; sol += empreinte(X+(105-110*q+(-1)**i*(20+70*q))*r, hz+15+(65+(q**1.7)*640)*r, 94+(-1)**i*7, mix(.42, 2.0, q**1.4)*e*r, GF)   # le sol recule avec les ruines : les pas aussi
    P = []
    for i in range(15):                                   # elles montent en tournant, chacune à son rythme, et grandissent en approchant
        d = 72.5+i*.24+(i % 3)*.05; f = (t-d)/(3.0+.25*(i % 3))
        if 0 < f < 1.15: e = f**1.25; x = X-20+(i*47) % 130-65+(-520 if i % 2 else 130)*e+(150+30*(i % 4))*S(3.4*f+i*.9)*e; y = hz-60-1500*e*(.75+.1*(i % 4)); P.append((.13+1.0*e, x, y, -30+50*S(2.3*t+i*1.9), i))
    P.sort(); loin = ''.join(page(x, y, a, c, t, i) for c, x, y, a, i in P if c < .22); pres = ''.join(page(x, y, a, c, t, i) for c, x, y, a, i in P if c >= .22)
    s += loin+cache+sol+pres
    f = rampe(73.7, 75.3, t); ap = _f(76.72, 77.42, t)**2      # la dernière
    if t > 73.7:
        x = mix(mix(X-10, 480, f)+230*S(math.pi*f), 540, ap)+16*S(1.3*t)*(1-ap); y = mix(mix(hz-90, 500, f), 640, ap)+18*S(1.9*t)*(1-ap); s += page(x, y, mix(60, -9, f)*(1-ap)+5*S(1.6*t)*(1-ap), zoom(mix(.14, 2.9, f**1.3), 11.5, ap), t if ap == 0 else 76.72+(t-76.72)*.4, 3, 1)
    z = mix(1.0, 1.05, _f(70.44, 72.55, t))*mix(1, 1/1.05, u); return g(f'translate(540 640) scale({z:.4f}) translate(-540 -640)', s)
def nuages_(*L, dy=0, t=0): return ''.join(p(f'M{x+9*(t-73):.0f} {y+dy:.0f}q{l*.2:.0f} -46 {l*.42:.0f} -20q{l*.22:.0f} -44 {l*.6:.0f} 20z', '#dccff5') for x, y, l in L)
def plan3132(t):
    """La page qui couvre tout s'en va vers le haut ; dessous, la nuit et la carafe du début."""
    f = _f(77.42, 77.95, t); f = f*f*(3-2*f); y = mix(1400, -160, f); return plan32(t)+(p(f'M-10 -200H1090V{y+40*S(3*t):.0f}C800 {y+90:.0f} 420 {y-70:.0f} -10 {y+20:.0f}Z', '#fffaf0')+p(f'M760 -200H1090V{y+40*S(3*t):.0f}C980 {y+60:.0f} 860 {y+50:.0f} 770 {y+30:.0f}C820 {y*.6:.0f} 720 {y*.3:.0f} 760 -200Z', '#e6dcf5') if f < 1 else '')


def dessin4(t):
    if 3.8 <= t < 12.6: return plan2(t)
    if 27.24 <= t < 31.0: return plan1011(t)
    if 56.08 <= t < 59.7: return plan23g(t)
    if 64.45 <= t < 66.13: return plan2627(t)
    if 66.13 <= t < 70.42: return plan27(t)
    if 70.42 <= t < 77.42: return plan3031(t)+(voile(t) if t < 71 else '')
    if 77.42 <= t < 78.0: return plan3132(t)
