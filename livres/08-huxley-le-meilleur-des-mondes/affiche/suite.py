"""Livre 8 · plans 13 à 36."""
from commun import *
from affiche import _f
import pilotes as PI_
from usine import ville, flacon as _fl
from enfance import dortoir, petale, oreiller


# ------------------------------------------------------------ 13-14 · l'ascenseur aux dos identiques ; le comprimé descend
def ascenseur(t):
    s = fond(BN); v = 430; sc = rampe(27.0, 27.5, t)
    for i in range(-1, 5):                                      # les étages passent, vus par la vitre
        y = (i*380+v*(t-27)) % 1900-300; s += rect(-10, y, 1100, 250, BF)+rect(-10, y+250, 1100, 26, VC)+rect(-10, y+276, 1100, 60, NO)
        for j in range(4): X = 70+j*262; s += p(f'M{X} {y+250}V{y+110}Q{X+75} {y+20} {X+150} {y+110}V{y+250}Z', VN)+p(f'M{X+14} {y+250}V{y+114}Q{X+75} {y+40} {X+136} {y+114}V{y+250}Z', (VF, BL, VE, BL)[(i*3+j) % 4])
    for x in (-10, 344, 716, 1060): s += rect(x, -10, 26, 1400, NN)+rect(x, -10, 7, 1400, VF)
    s += rect(-10, -10, 1100, 74, NN)+rect(-10, 58, 1100, 10, VE)
    b = rampe(27.75, 28.3, t)*(1-rampe(29.75, 30.25, t)); br = lambda i: 3*S(t*2.2+i)
    for y, k, X in ((800, .92, (-20, 190, 400, 620, 840, 1060)), (960, 1.22, (60, 356, 664, 980)), (1190, 1.62, (-60, 330, 750, 1140))):
        for i, x in enumerate(X):
            lui = k == 1.22 and i == 2; s += mets(x, y+br(i+y), k, habitant(0, (VE, BC, VE)[i % 3 if k < 1 else 0], (VF, BL, VF)[i % 3 if k < 1 else 0], 9*b if lui else 0, 26*b if lui else 0, bas=420))
    return noir(s, 1-sc)
def tube(x, w, k=1.):
    """Le tube de verre du distributeur ; k : visible."""
    return rect(x-w-16, -10, 32, 1400, VC)+rect(x-w-6, -10, 8, 1400, PC)+rect(x+w-14, -10, 28, 1400, VF)+rect(x+w-14, -10, 8, 1400, VC)
CF = Cam((0, 0, 0), 0, 0, f=1000, cx=0, cy=0)
def pastille(x, y, R, a=0., b=0., rainure=0., tons=(PC, PF, PN)):
    """Le comprimé en gros, à l'écran ; a, b : inclinaisons."""
    c = Cam((0, 0, 0), 0, 0, f=1000, cx=x, cy=y); return comprime(c, (0, 0, 5), (S(a)*C(b), S(b), -C(a)*C(b)), R/1000*5, .34, tons, rainure)
SX, SY = 640, 300
def pilule(t):
    q = sort(28.75, 29.75, t); g_ = douce(30.0, 30.88, t); x = 540; y = mix(-240, 560, q)+10*S(t*2); s = ascenseur(t); k = rampe(28.3, 28.75, t)
    s = noir(s, .62*rampe(29.6, 30.2, t)+.38*g_)
    tb = p(f'M{x-190} -10H{x+190}V1400H{x-190}Z', BF)+tube(x, 190); ty = mix(1420, 0, k)
    s += dep(0, -ty, noir(tb, g_)) if g_ < 1 else ''
    if t > 28.7: s += pastille(mix(x, SX, g_), mix(y, SY, g_), mix(150, 172, g_), 1.05*(1-rampe(28.8, 30.3, t)), .5*(1-rampe(28.8, 30.4, t)), 2.4*(1-rampe(28.8, 30.4, t)), (PC, teinte(PF, PC, g_), teinte(PN, PC, g_)))
    return s


# ------------------------------------------------------------ 15 · on passe la dune et la clôture
def dune(t):
    k = douce(30.75, 33.35, t)*1.0; y = mix(470, 1560, k); e = mix(1.0, 1.5, k); vent = 6*S(t*3.1); s = ''
    s += p(f'M-10 {y+40:.0f}C200 {y-40:.0f} 420 {y+10:.0f} 620 {y+50:.0f}S980 {y-10:.0f} 1100 {y+30:.0f}V1500H-10Z', PF)+p(f'M-10 {y+64:.0f}C200 {y-10:.0f} 420 {y+44:.0f} 620 {y+84:.0f}S980 {y+30:.0f} 1100 {y+70:.0f}V1500H-10Z', PA)
    for i in range(4): yy = y+230+i*190*e; s += p(f'M-10 {yy:.0f}C300 {yy-50:.0f} 640 {yy+60:.0f} 1100 {yy-20:.0f}V{yy+26:.0f}C640 {yy+96:.0f} 300 {yy:.0f} -10 {yy+34:.0f}Z', PF)
    P = [(40, 30), (400, 60), (760, 96), (1090, 40)]; P = [(540+(a-540)*e*1.25, y+b) for a, b in P]
    for q in (330, 230, 130): s += ''.join(tr(f'M{a[0]:.0f} {a[1]-q*e:.0f}Q{(a[0]+b[0])/2:.0f} {(a[1]+b[1])/2-q*e+16+vent:.0f} {b[0]:.0f} {b[1]-q*e:.0f}', NO, 5)+''.join(tr(f'M{mix(a[0], b[0], u)-9:.0f} {mix(a[1], b[1], u)-q*e+32*u*(1-u)-9:.0f}l18 18m0 -18l-18 18', NO, 4) for u in (.25, .5, .75)) for a, b in zip(P, P[1:]))
    for a, b in P: s += p(f'M{a-17*e:.0f} {b+30:.0f}L{a-13*e:.0f} {b-372*e:.0f}L{a+12*e:.0f} {b-380*e:.0f}L{a+17*e:.0f} {b+30:.0f}Z', NO)+p(f'M{a-13*e:.0f} {b-372*e:.0f}L{a-4*e:.0f} {b-375*e:.0f}L{a-8*e:.0f} {b+30:.0f}H{a-17*e:.0f}Z', VN)
    return s
def desert(t):
    s = PI_.reserve(t); k = 1-rampe(30.86, 31.35, t)
    if k > 0: s = noir(s, k)+pastille(SX, 300+0, 172, 0, 0, 0, (PC, PC, PC))+mets(640, 552, .40, p(poly(lissage(john(0, 8), 6)), NO))
    return s+(noir(dune(t), k) if t < 33.5 else '')


# ------------------------------------------------------------ 17 · l'orage, la solitude
def orage(t):
    E = [(37.42, 380, 1), (37.60, 400, 2), (38.28, 800, 3)]; L = max([.20]+[math.exp(-(t-a)*6.5) for a, _, _ in E if t >= a]); s = ''
    c = lambda a, b: teinte(a, b, L)
    s += fond(c(NN, BL)); r = random.Random(8); d = 26*(t-36.5)
    for i, (y, h, a, b) in enumerate(((60, 210, NO, BC), (210, 190, '#101a33', BL), (370, 170, NO, BC), (520, 130, '#13203f', VC))):
        P = [(-60+j*130+d*(1+i*.4)-40*(i % 2), y+h*(.55+.45*S(j*1.9+i*2))) for j in range(-2, 11)]; s += p('M-200 -20L'+f'{P[0][0]:.0f} {P[0][1]:.0f}'+''.join(f'Q{(a_[0]+b_[0])/2:.0f} {max(a_[1], b_[1])+46:.0f} {b_[0]:.0f} {b_[1]:.0f}' for a_, b_ in zip(P, P[1:]))+'V-20Z', c(a, b)) if i == 0 else p(f'M-200 {y}L{P[0][0]:.0f} {P[0][1]:.0f}'+''.join(f'Q{(a_[0]+b_[0])/2:.0f} {max(a_[1], b_[1])+40:.0f} {b_[0]:.0f} {b_[1]:.0f}' for a_, b_ in zip(P, P[1:]))+f'L1300 {y-60}Q540 {y-130} -200 {y}Z', c(a, b))
    for a, x, sd in E:
        u = t-a
        if 0 <= u < .30:
            q = random.Random(sd); X, Y = x, 230; D = f'M{X} {Y}'; w = 15*(1-u/.34)
            while Y < 860: X += q.uniform(-64, 58); Y += q.uniform(56, 104); D += f'L{X:.0f} {min(Y, 880):.0f}'
            s += tr(D, BC, w+16)+tr(D, PC, w)
    s += p('M-10 1010L90 900L210 880L300 960L420 930L560 1000L700 960L880 830L1010 850L1100 930V1400H-10Z', c(NO, VN))+p('M880 830L1010 850L1100 930V1010L960 930Z', c(NO, VE))
    s += p('M-10 1120C200 1040 360 1060 520 1040S900 1080 1100 1030V1400H-10Z', c('#0a1020', NO))
    w = 11*S(t*8.3)+7*S(t*13.1+1); J = poly(lissage(john(1, 14+w*1.6), 8)); s += mets(540, 1066, .92, bord(J, c(NN, NO), c('#26355f', PC), 6, 5))
    pl = ''.join(f'M{(i*97+t*520) % 1240-80:.0f} {(i*211+t*1500) % 1500-80:.0f}l-20 74' for i in range(56)); return s+tr(pl, c('#31507f', PC), 3.4)


# ------------------------------------------------------------ le livre de Shakespeare : un seul dessin, en volume (18, 34)
def feuille(cam, x0, z0, larg, haut, a, c, y=0., n=9, cour=.5):
    """Une page tenue par la reliure (axe z) et soulevée d'un angle a ; elle plie."""
    P = [(0., 0.)]; q = a+cour
    for i in range(n): P.append((P[-1][0]+larg/n*C(q), P[-1][1]+larg/n*S(q))); q -= 2*cour/n*(1.25 if a < PI/2 else .5)
    A = [(x0+u, y+max(0, v), z0) for u, v in P]; B = [(x0+u, y+max(0, v), z0+haut) for u, v in P]; return cam.face(A+B[::-1], c), A, B
def bouquin(cam, x, y, z, t, vent=1., titre=True, L=1.):
    """Vieux volume ouvert, à plat ; reliure en x, pages de 1 de large et 1.45 de haut."""
    w, h, e = 1.0*L, 1.45*L, .16*L; s = cam.plat(x-w-.09*L, x+w+.09*L, y+.01, z-.07*L, z+h+.07*L, BF)+cam.cote(x-w-.09*L, x+w+.09*L, y-.03*L, y+.01, z-.07*L, BN)
    for sg in (-1, 1):
        for i in range(5): yy = y+.02+e*i/5; a, b = sorted((x, x+sg*w*(1-.012*i))); s += cam.cote(a, b, yy, yy+e/5, z, (PN, PF, PN, PF, PF)[i])
        n = 12; T = [(x+sg*w*j/n, y+.02+e*(1+.42*S(PI*min(1, j/n*1.25))*(1-j/n))*(1 if j else .72), 0) for j in range(n+1)]; s += cam.face([(a, b, z) for a, b, _ in T]+[(a, b, z+h) for a, b, _ in T[::-1]], PA if sg < 0 else PC)
        s += cam.face([(a, b, z) for a, b, _ in T]+[(x+sg*w, y+.02+e*.8, z), (x, y+.02+e*.5, z)], PF)
        for r in range(13):
            if titre and sg < 0 and 7 < r: continue
            zz = z+h*(.10+.062*r); q = .16+.05*(r % 3 == 2); A = [(a, b+.004, zz) for a, b, _ in T[2:11]]; s += cam.fil(A[:9 if r % 4 else 6], PN, .017*L) if hasattr(cam, 'fil') else fil([cam.pt(q_) for q_ in A[:9 if r % 4 else 6]], PN, .017*L*cam.f/cam.z(A[0]))
        if titre and sg < 0:
            a = cam.pt((x-w*.86, y+e*1.24, z+h*.70)); b = cam.pt((x-w*.10, y+e*1.30, z+h*.70)); k = math.hypot(b[0]-a[0], b[1]-a[1]); s += g(f'translate({(a[0]+b[0])/2:.1f} {(a[1]+b[1])/2:.1f}) rotate({math.degrees(math.atan2(b[1]-a[1], b[0]-a[0])):.2f})', mots('SHAKESPEARE', k*.122, NO))
    for i in (2, 1, 0):                                         # les pages que le vent soulève
        q = .5+.5*S(t*5.2*vent-i*.75); a = (.16, .42, .80)[2-i]*(1.0-.30*i)+q*(1.05-.28*i); s += feuille(cam, x, z+.02, w*.97, h*.97, a, (PA, PC, PA)[i], y+.02+e*.72, cour=.42*(.4+.6*q))[0]
    return s
def niche(t):
    u = t-38.55; k = rampe(38.85, 39.88, t); cam = Cam((mix(.1, -.50, k), mix(3.0, .70, k), mix(-1.9, .92, k)), mix(44, 88, k), mix(-3, 0, k), f=1000); s = fond(NN)
    s += p('M-10 -10H1100V620Q900 420 760 470T420 400T120 520L-10 480Z', NO)+p('M120 -10H560L470 180L520 330L330 400L180 300L210 130Z', BN)+p('M700 -10H1100V300L960 380L820 250Z', BN)
    s += cam.face([(-3.2, -.02, -1.2), (3.4, -.02, -1.0), (3.0, -.02, 2.9), (1.0, -.02, 3.4), (-2.6, -.02, 3.0)], VN)+cam.face([(-1.9, -.01, -.6), (2.0, -.01, -.7), (1.7, -.01, 2.3), (-1.8, -.01, 2.2)], VF)
    return s+bouquin(cam, 0, 0, 0, t-38.5, 1.)


# ------------------------------------------------------------ 19-20 · deux ombres près du feu ; puis la foule se détourne
MERE = [(-190, 60, 1), (-196, -120), (-176, -260), (-130, -360), (-60, -410), (-40, -436), (-70, -480), (-72, -540), (-30, -590), (30, -590), (72, -550), (70, -490), (44, -444), (60, -412), (130, -380), (176, -300), (190, -160), (200, 60, 1)]
MEREB = [(-190, 60, 1), (-206, -120), (-196, -250), (-150, -350), (-60, -404), (-20, -430), (-36, -472), (-22, -530), (28, -572), (86, -558), (112, -508), (98, -450), (72, -420), (110, -384), (214, -300), (262, -170), (250, 60, 1)]
def ombres(t, c, k=1.):
    f = 1+.018*S(t*9)+.012*S(t*15.3); b = rampe(40.2, 41.3, t); s = ''
    M = poly(lissage([tuple(mix(a, b_, b) for a, b_ in zip(p1[:2], p2[:2]))+p1[2:] for p1, p2 in zip(MERE, MEREB)], 8)); E = poly(lissage(john(0, 6), 8))
    return g(f'translate(540 1000) scale({f*1.18:.4f} {f*1.18*k:.4f}) translate(-540 -1000)', mets(mix(470, 520, b), 1000, 1.08, p(M, c)+el(mix(-82, -50, b), mix(-520, -500, b), 34, 38, c)+p(forme([(-200, 60, 1), (-214, -80), (-198, -230), (-120, -330), (0, -300), (40, 60, 1)]), c))+mets(mix(792, 800, b), 1004, 1.02, p(E, c)))
def foyer(t):
    v = S(t*9)*.5+S(t*15.3)*.3; s = fond(PF)+el(540, 700, 760+14*v, 800+16*v, PA)+el(540, 690, 520+16*v, 590+18*v, PC)
    for x, y, l in ((80, 160, 150), (820, 110, 180), (920, 640, 120), (40, 760, 130), (200, 420, 90), (860, 330, 90)): s += tr(f'M{x} {y}q{l/2} -14 {l} 4M{x+30} {y+22}q{l/3} -8 {l*.6:.0f} 2', PF, 6)
    s += p('M-10 1000C260 984 800 1010 1100 992V1400H-10Z', PN)+p('M-10 1060C300 1040 700 1070 1100 1050V1400H-10Z', '#7d6448')
    return s
def feu(t):
    """Le bord du foyer, tout près de nous."""
    s = ''
    for i in range(9):
        x = 270+i*68; h = 150+60*S(i*2.4)+34*S(t*7+i*1.7); w = 20*S(t*5.1+i*2.2); s += p(f'M{x-58} 1400C{x-70} {1300-h*.2:.0f} {x-26+w:.0f} {1330-h*.7:.0f} {x+w*1.6:.0f} {1310-h:.0f}C{x+30+w:.0f} {1330-h*.6:.0f} {x+70} {1310-h*.1:.0f} {x+58} 1400Z', PF if i % 2 else PC)
    for i in range(7): x = 300+i*82; h = 70+30*S(t*8+i*2.3); s += p(f'M{x-36} 1400Q{x-30+10*S(t*6+i):.0f} {1330-h*.4:.0f} {x+8*S(t*7+i):.0f} {1330-h:.0f}Q{x+36} {1330-h*.3:.0f} {x+36} 1400Z', PC)
    for x, a in ((230, 5), (820, -6)): s += g(f'translate({x} 1356) rotate({a})', rect(-190, -30, 400, 70, NO)+rect(-190, -30, 400, 14, BN))
    return s
MAMAN = 43.35
def detourne(t):
    """Londres : la foule, de dos, devant les deux ombres. Au mot « maman », les têtes se détournent rang par rang."""
    s = ''; e = rampe(41.75, 42.6, t)
    for r_, (y, k, X) in enumerate(((770, .80, (-40, 130, 300, 800, 970, 1130)), (900, 1.05, (30, 250, 860, 1080)), (1080, 1.42, (-70, 236, 880, 1190)), (1290, 1.9, (60, 1030)))):
        for i, x in enumerate(X):
            sg = 1 if x > 540 else -1; q = rampe(MAMAN+.10*(3-r_)+.03*i, MAMAN+.32+.10*(3-r_)+.03*i, t)
            Y = y+(1-sort(41.7+.1*r_, 42.5+.1*r_, t))*900+4*S(t*2+i*1.3+r_); s += mets(x+sg*26*q*k, Y, k, g(f'scale({-sg} 1)', habitant(q, (VE, BC, VC, VE)[r_], (VF, BL, VE, VF)[r_], -7*q, 5*q, bas=500)))
    return s
def famille(t):
    ld = rampe(41.55, 42.15, t); s = foyer(t)
    if ld > 0: # le mur de terre devient un mur de Londres : mêmes ombres, même place
        s = noir(s, ld, VC) if ld < 1 else fond(VC)
        s += noir(''.join(rect(x, -10, 12, 1010, VE) for x in (150, 345, 735, 930))+rect(-10, 150, 1100, 12, VE)+rect(-10, 990, 1100, 420, VE)+rect(-10, 984, 1100, 18, VF), 1-ld, VC)
    q = rampe(MAMAN+.45, MAMAN+1.05, t); s += ombres(t, teinte(NO, VC, q)) if q < 1 else ''
    if t < 42.3: s += dep(0, 460*rampe(41.5, 42.1, t), feu(t))
    return s+(detourne(t) if t > 41.7 else '')


# ------------------------------------------------------------ 21 · Londres, vu de la bulle d'un hélicoptère
def survol(t):
    k = douce(44.3, 47.9, t); b = .3*S(t*1.1); cam = Cam((mix(20, 0, k)+b, mix(50, 19, k), mix(-66, -9.5, k)), mix(33, 62, k), mix(-15, 0, k)+1.2*S(t*.9), f=960, roulis=mix(-7, 0, k)+1.4*S(t*1.3))
    s = ville(cam, t, -PI*.42, 11., rampe(45.6, 47.2, t))
    hz = cam.pt((cam.o[0], cam.o[1], cam.o[2]+400))[1]
    if hz > -10: s = fond(VC)+p(f'M-300 {hz:.0f}H1400V{hz+60:.0f}H-300Z', VE)+clip(f'M-300 {hz+8:.0f}H1400V1500H-300Z', s)
    v = 3*S(t*31); s = g(f'translate(0 {v*.4:.1f})', s)                  # la bulle : montants, tableau de bord
    B = 'M-60 -60H1140V1420H-60Z'+'M540 20C860 20 1050 260 1050 640C1050 940 930 1120 800 1200H280C150 1120 30 940 30 640C30 260 220 20 540 20Z'
    s += p(B, NN).replace('<path ', '<path fill-rule="evenodd" ')+tr('M540 20C860 20 1050 260 1050 640C1050 940 930 1120 800 1200H280C150 1120 30 940 30 640C30 260 220 20 540 20Z', VF, 16)
    s += tr('M540 20C480 240 470 460 476 640M540 20C600 240 610 460 604 640', NN, 0)+p('M524 20H556L550 340H530Z', NN)+p('M30 640C200 610 300 600 330 596L334 616C260 624 160 640 32 668Z', NN)+p('M1050 640C880 610 780 600 750 596L746 616C820 624 920 640 1048 668Z', NN)
    s += p('M240 1210C360 1140 720 1140 840 1210L900 1420H180Z', BN)+p('M240 1210C360 1140 720 1140 840 1210L846 1230C720 1164 360 1164 234 1230Z', VF)
    for i, x in enumerate((370, 540, 710)): a = -.8+1.5*k+.12*S(t*3+i); s += el(x, 1268, 52, 48, NN)+el(x, 1268, 42, 38, VC)+tr(f'M{x} 1268l{30*S(a):.0f} {-28*C(a):.0f}', NO, 6)
    a = t*40; return s+p(f'M{540-900*abs(C(a)):.0f} -6L540 8L{540+900*abs(C(a)):.0f} -6V6L540 22L{540-900*abs(C(a)):.0f} 6Z', NO)


# ------------------------------------------------------------ 22-23 · la salle ; l'ombre de John à genoux
def salle(t): return noir(_salle(t), .30*rampe(49.4, 50.2, t), BN)
def _salle(t):
    k = douce(47.6, 50.7, t); z0 = mix(-1.0, 10.9, k); cam = Cam((mix(0, .0, k), mix(2.3, 2.55, k), z0), mix(4, 30, rampe(49.2, 50.8, t)), 0, f=1000); L = 3.6; F = 15.2; s = fond(VC)
    s += cam.cote(-L, L, 0, 5, F, VE)+cam.plat(-L, L, 5, z0, F, VC)+cam.plat(-L, L, 0, z0, F, '#9ccbbd')+cam.plat(-.9, .9, .003, z0, F, VC)
    for sg in (-1, 1):
        s += cam.flanc(sg*L, 0, 5, z0, F, VE if sg < 0 else '#93c6b9')+cam.flanc(sg*(L-.01), 0, 1.0, z0, F, VF)
        for i in range(8): z = .5+i*1.9; s += cam.flanc(sg*(L-.02), 2.5, 4.4, z, z+1.0, BC)+cam.flanc(sg*(L-.03), 2.6, 4.3, z+.08, z+.92, PC)
    off = rampe(49.35, 49.62, t)
    def lit(x0, x1, z, der=False):
        a = cam.cote(x0-.03, x1+.03, .1, 1.25, z+1.93, VF)+cam.cote(x0+.08, x1-.08, .8, 1.15, z+1.92, VE)
        m = (x0+x1)/2; cr = off if der else 0; a += cam.cote(m-.04, m+.04, 1.25, 1.75, z+1.95, VN)+cam.cote(m-.52, m+.52, 1.7, 2.45, z+1.94, NO)+cam.cote(m-.45, m+.45, 1.77, 2.38, z+1.93, teinte((BC, VE, PC)[int(t*4+z) % 3] if not der or off == 0 else BC, NN, cr))
        a += cam.cote(x0, x1, .12, .5, z, VF)+cam.plat(x0, x1, .68, z, z+1.9, PA)+cam.cote(x0, x1, .5, .68, z, PF)+cam.plat(x0, x1, .72, z, z+1.15, BL)+cam.cote(x0, x1, .48, .72, z-.01, BF)+cam.plat(x0, x1, .73, z+1.0, z+1.2, VC)
        o = [((x0+x1)/2+.42*math.copysign(abs(C(q))**.6, C(q)), .80, z+1.55+.26*math.copysign(abs(S(q))**.6, S(q))) for q in np.linspace(0, 2*PI, 26, endpoint=False)]; a += cam.face([(x, y-.09, zz-.03) for x, y, zz in o], PF)+cam.face(o, PC)
        if der:                                                # il reste un creux dans l'oreiller
            el_ = lambda rx, rz, y, dx=0: [(m+dx+rx*C(q), y, z+1.54+rz*S(q)) for q in np.linspace(0, 2*PI, 24, endpoint=False)]; a += cam.face(el_(.21, .14, .805), PF)+cam.face(el_(.15, .10, .806, .02), PN)
            for dx in (-.30, .30): q0, q1 = cam.pt((m+dx, .81, z+1.62)), cam.pt((m+dx*.7, .81, z+1.55)); a += tr(f'M{q0[0]:.0f} {q0[1]:.0f}L{q1[0]:.0f} {q1[1]:.0f}', PF, 5)
        else: a += cam.face([(m+.17*C(q), .86, z+1.52+.13*S(q)) for q in np.linspace(0, 2*PI, 20)], NO)
        return a
    s += lit(-.62, .62, F-2.0, True)
    for i in range(6, -1, -1):
        z = -.4+i*1.95
        for sg in (-1, 1):
            if z+2 > z0+.3: s += lit(*sorted((sg*1.25, sg*2.55)), z)
    return s
GENOUX = [(-176, 0, 1), (-186, -26), (-150, -44), (-104, -52), (-112, -110), (-116, -180), (-92, -252), (-44, -304), (-8, -322), (-18, -352), (-6, -390), (22, -414), (60, -418), (98, -402), (122, -372), (136, -340, 1), (112, -346), (108, -322), (126, -300), (138, -252), (132, -196), (108, -176), (76, -190), (62, -170), (62, -128), (112, -100), (152, -66), (164, -28), (156, 0, 1)]
def larmes(t):
    s = fond(VC); u = t-50.8
    for i in range(-7, 8): s += tr(f'M{540+i*100} -10L{540+i*300} 1400', VE, 5)
    for y in (40, 120, 230, 380, 580, 840, 1180): s += tr(f'M-10 {y}H1100', VE, 5)
    s += p('M700 -10H1100V170H760Z', PA)+p('M700 -10H1100V24H704Z', BL)+rect(812, 150, 28, 70, VF)+rect(1010, 150, 28, 70, VF)
    h = 1+.020*S(u*13)*rampe(51.2, 51.5, t); P = lissage([(x+(8*S(u*13) if y < -230 else 0), y) if len(q) < 3 else (x, y, 1) for q in GENOUX for x, y in [q[:2]]], 8)
    s += g(f'translate(520 880) skewX(-12) scale({1.75} {1.75*h:.4f})', p(poly(P), NO)+p(forme([(74, -224), (102, -214), (106, -258), (100, -292), (82, -270)]), VC))
    for i, x in enumerate((-10, 178, 366, 554, 742, 930, 1110)):        # les jumeaux : la même curiosité, la même inclinaison
        s += mets(x, 1236+640*(1-sort(50.95+.05*i, 51.7+.05*i, t))+3*S(t*2+i), .92, habitant(0, BC, BL, 15*rampe(51.75, 52.1, t)-24*rampe(52.25, 52.6, t), 0, bas=420))
    return s


# ------------------------------------------------------------ 24 · une marée de têtes, les boîtes de comprimés
def boite(x, y, k, c=1):
    return mets(x, y, k, p('M-110 -70L-92 -108H92L110 -70Z', PC)+rect(-110, -70, 220, 120, PA)+rect(-110, -30, 220, 34, VE)+p('M40 -70H110V50H60Z', PF)+p('M46 -30H110V4H52Z', VF)+el(-30, -13, 24, 24, PC)+tr('M-46 -13H-14', PF, 4))
def maree(t):
    u = t-52.6; s = fond(VC); a = _f(52.6, 55.2, t)
    s += p('M-10 -10H1100V560H-10Z', PC)+p('M-10 -10H210V560H-10ZM870 -10H1100V560H870Z', VE)+''.join(p(f'M{x} 560V190Q{x+100} 60 {x+200} 190V560Z', VC)+p(f'M{x+24} 560V200Q{x+100} 96 {x+176} 200V560Z', PC) for x in (230, 440, 650))
    for r_ in range(9):
        q = r_/8; y = mix(430, 980, q**1.25)+20*a*(1+2*q); k = mix(.34, 1.16, q**1.15)*(1+.10*a); n = 13-r_; c = teinte(BC, NO, min(1, .18+q*.95)); pas = 300*k*.80
        for i in range(-n//2, n//2+2):
            x = 540+(i+.5*(r_ % 2))*pas+14*k*S(t*3.1+r_*1.1); h = 15*k*abs(S(t*4.2+i*1.7+r_))
            if -200*k < x < 1080+200*k: s += mets(x, y-h, k, p(_EP, c)+p(_TE, c)+tr('M-44 -104Q-30 -134 0 -138Q30 -134 44 -104', teinte(PC, BC, q*.8), 7)+tr('M-126 60Q-110 34 -66 18M126 60Q110 34 66 18', teinte(PC, BC, q*.8), 6))
    s += p('M-10 1120H1100V1400H-10Z', VN)+p('M-10 1120H1100V1150H-10Z', VE)
    for x, y, k in ((130, 1080, 1.05), (372, 1080, 1.05), (930, 1080, 1.05), (250, 962, 1.05), (985, 960, 1.05)): s += boite(x, y, k)
    m = sort(54.35, 55.2, t)**1.0; g_ = douce(54.3, 55.22, t); s += mets(mix(690, 560, g_), mix(1080, 640, g_), zoom(1.05, 5.6, g_), g(f'rotate({-10*g_:.1f})', boite(0, 0, 1)))
    return noir(s, rampe(54.85, 55.2, t))
_EP = forme([(-26, 2), (-70, 16), (-118, 38), (-136, 84), (-142, 320, 1), (142, 320, 1), (136, 84), (118, 38), (70, 16), (26, 2)]); _TE = forme([(-24, 8), (-30, -28), (-52, -56), (-54, -96), (-36, -130), (0, -142), (36, -130), (54, -96), (52, -56), (30, -28), (24, 8)])


# ------------------------------------------------------------ 27-28 · le bureau ; l'ombre monte
def bureau(t):
    k = douce(58.5, 61.0, t); cam = Cam((0, 1.6, PI_.avance(t)), PI_.tangage(t), 0, f=940); y0 = 0.; o = 1.; s = fond(NN)
    s += PI_.bureau(cam, y0-.02, t); K = PI_.ZM; m = rampe(61.9, 63.9, t)
    if t > 59.6:                                               # l'ombre part de nous, court au sol, puis se dresse sur tout ce qu'elle rencontre
        q = rampe(59.7, 60.9, t); J = lissage(john(1, 8+7*S(t*3)), 6); zp = cam.o[2]+.9; L = mix(.1, 5.2, q); s += clip(poly(cam.pol([(-6, 0, zp), (6, 0, zp), (6, 0, K+6.5), (-6, 0, K+6.5)])), cam.face([(x/420*2.2, .02, zp+(-y)/420*L) for x, y in J], NO)) if q > 0 else ''
        if q > .4: s += ''                                  # le fauteuil et le bureau restent devant
        s += fauteuil(cam, t)
    if m > 0:                                                  # dressée : elle couvre le bureau, le fauteuil, la ville
        J = lissage(john(1, 10+8*S(t*2.6)), 8); h = mix(120, 1230, m); s += p(poly([(540+x*h/420*1.12, 1420-(1420-1300)*0+y*h/420) for x, y in J]), NO)
    return s
def fauteuil(cam, t):
    a = .10*S(t*1.3)*rampe(59.6, 60.6, t); z = PI_.ZM+6.6; s = cam.cote(-1.9, 1.9, .95, 1.08, z+1.4, BN)+cam.cote(-1.8, 1.8, 0, .95, z+1.42, BF); D = [(x*C(a), y, z+x*S(a)) for x, y in lissage([(-.62, .5, 1), (-.70, 1.4), (-.66, 2.3), (-.36, 2.72), (.36, 2.72), (.66, 2.3), (.70, 1.4), (.62, .5, 1)], 8)]
    s += cam.cote(-.06, .06, .05, .6, z, NN)+cam.cote(-.5, .5, 0, .09, z, NN)+cam.face([(x, y, zz+.2) for x, y, zz in D], NN)+cam.face(D, BN)+cam.face([(x*.86, .12+y*.93, zz-.01) for x, y, zz in D], BF)
    for x in (-.22, .22): s += cam.cote(x-.012, x+.012, .75, 2.4, z-.02, BN)
    return s


# ------------------------------------------------------------ 29-33 · le phare, toujours dans le même cadre
PX, PY = 540, 1010
PHARE = [(-86, 0, 1), (-62, -560, 1), (-92, -566, 1), (-92, -600, 1), (-54, -604, 1), (-50, -700, 1), (-58, -706, 1), (-30, -748), (0, -764), (30, -748), (58, -706, 1), (50, -700, 1), (54, -604, 1), (92, -600, 1), (92, -566, 1), (62, -560, 1), (86, 0, 1)]
def phare(ton, om, det, fen, porte, eclaire=0.):
    """fen : couleur de la fenêtre ; porte : 0 fermée, 1 grande ouverte."""
    d = poly(lissage(PHARE, 6)); s = p(d, ton)+clip(d, p('M10 -800H120V10H26Z', om))
    s += tr('M-88 -584H88M-56 -704H56', det, 9)+''.join(tr(f'M{x} -600V-634', det, 5) for x in (-84, -56, 56, 84))+tr('M-90 -634H-54M54 -634H90', det, 5)+rect(-34, -694, 68, 84, NO)+tr('M-10 -694V-612M14 -694V-612', det, 5)+tr('M0 -764V-806', det, 6)
    for y in (-450, -300): s += p(f'M-15 {y+44}V{y}Q0 {y-20} 15 {y}V{y+44}Z', NN if y != -300 else fen)
    s += p('M-42 0V-104Q0 -148 42 -104V0Z', det)+p('M-32 0V-100Q0 -134 32 -100V0Z', NN)
    if porte < 1: w = 64*(1-porte*.72); s += p(f'M{32-w:.1f} 0V-{100 if porte < .05 else 104}Q{32-w*.5:.1f} -134 32 -100V0Z', VN if porte < .05 else BF)+(rect(32-w-9*porte, -104, 9*porte, 104+3, BC) if porte > .05 else '')+el(32-w+10, -54, 4.5, 4.5, PA)
    return s+p('M-60 0H60L74 16H-74Z', det)
def lande(t, nuit, bas, sol=None):
    """nuit : 0 crépuscule, 1 nuit noire ; bas : hauteur du soleil ; sol : le soleil est là."""
    c = lambda a, b: teinte(a, b, nuit); s = fond(c(BC, NN))+p('M-10 -10H1100V330C800 260 360 420 -10 300Z', c(BL, NN))+p('M-10 690C300 620 700 700 1100 630V1010H-10Z', c(VC, NO))
    s += el(216, bas, 150, 150, c(VC, NN))+el(216, bas, 104, 104, c(PC, NN)) if nuit < 1 else ''
    for i, (x, y, l) in enumerate(((760, 210, 230), (180, 330, 190), (900, 520, 160))): X = x+9*(t-66); s += p(f'M{X-l:.0f} {y}C{X-l*.4:.0f} {y-26} {X+l*.2:.0f} {y-2} {X+l*.5:.0f} {y-14}S{X+l:.0f} {y-6} {X+l*1.1:.0f} {y+2}C{X+l*.4:.0f} {y+12} {X-l*.4:.0f} {y+10} {X-l:.0f} {y}Z', c(VE, NO))
    s += p('M-10 900C120 860 260 880 380 910S700 930 860 880S1040 880 1100 900V1100H-10Z', c(VF, NO))
    return s
def herbe(t, c, y=1180, n=40, seed=2, h=(40, 110)):
    r = random.Random(seed); s = ''
    for i in range(n): x = r.uniform(-20, 1100); l = r.uniform(*h); w = 16+13*S(t*2.4+x*.012); yy = y+r.uniform(-20, 160); s += p(f'M{x-6:.0f} {yy:.0f}Q{x:.0f} {yy-l*.6:.0f} {x+w:.0f} {yy-l:.0f}Q{x+7:.0f} {yy-l*.5:.0f} {x+7:.0f} {yy:.0f}Z', c)
    return s
def butte(c1, c2, ch): return p('M-10 1080C200 1040 380 1000 540 1002S900 1050 1100 1070V1400H-10Z', c1)+p('M-10 1190C260 1130 700 1150 1100 1200V1400H-10Z', c2)+p('M508 1012H572L700 1400H360Z', ch)
def devant(t, c, lum, monte, saut=1., n=0):
    """La foule, en noir, au premier plan. monte : 0 hors champ, 1 en place."""
    s = ''
    for r_, (y, k, X) in enumerate(((1180, .74, (40, 210, 380, 720, 880, 1050)), (1300, 1.05, (-30, 240, 470, 650, 880, 1110)))):
        for i, x in enumerate(X):
            q = max(0, min(1, monte*1.5-.08*((i*5+r_*3) % 6))); q = q*q*(3-2*q); h = 16*k*abs(S(t*6.3+i*1.9+r_))*saut; s += mets(x, y+(1-q)*420-h, k, p(_EP, c)+p(_TE, c)+tr('M-44 -104Q-30 -134 0 -138Q30 -134 44 -104', lum, 7)+tr('M-126 60Q-110 34 -66 18M126 60Q110 34 66 18', lum, 6))
    return s
def helico(x, y, k, t, i=0):
    a = abs(C(t*38+i)); return mets(x, y, k, p('M-40 0C-40 -34 -10 -44 14 -40C44 -36 50 -14 46 4C40 26 -30 30 -40 0Z', '#2b4a80')+p('M40 -14L150 -26L156 -52L168 -50L164 -10L46 6Z', '#2b4a80')+p('M-36 -2C-34 -26 -14 -34 0 -34V2Z', VE)+tr('M4 -40V-58', '#2b4a80', 7)+p(f'M{4-130*a:.0f} -60H{4+130*a:.0f}V-54H{4-130*a:.0f}Z', '#4f77ad')+tr('M-34 34H40M-20 22V34M24 22V34', '#2b4a80', 6))
HEL = ((180, 330, .95, 1), (890, 250, 1.05, -1), (420, 170, .7, 1), (720, 440, .62, -1))
def scene_phare(t):
    z = 1+.011*max(0, t-64.66); return g(f'translate(540 800) scale({z:.4f}) translate(-540 -800)', _scene_phare(t))
def _scene_phare(t):
    """29 : le soir. 30-31 : la nuit et les projecteurs. 32-33 : le lendemain soir, même cadre."""
    n1 = rampe(66.9, 67.8, t)*(1-rampe(70.95, 71.9, t)); jour2 = t > 70.9; pj = rampe(69.15, 69.5, t)*(1-rampe(70.85, 71.2, t)); s = lande(t, n1, 700 if not jour2 else mix(560, 760, rampe(71, 75.4, t)))
    c = lambda a, b: teinte(a, b, n1); ap = [sort(67.2+.15*i, 69.0+.12*i, t) for i in range(4)]; part = rampe(70.9, 71.6, t)
    pos = [(540+(x-540)*mix(.35, 1, a)+(-700 if sg > 0 else 700)*part, mix(820, y, a)+8*S(t*2+i)-260*part, k*mix(.10, 1, a), sg) for i, ((x, y, k, sg), a) in enumerate(zip(HEL, ap))]
    s += butte(c(VF, '#0d1630'), c(VN, NN), c(VE, '#1a2a4e'))
    lit = pj; T = lambda a, b, l: teinte(teinte(a, b, n1), l, lit)
    if n1 > 0 and t > 67.3 and lit > 0:                         # les faisceaux, coupés sur le phare
        for (x, y, k, sg), w in zip(pos, (150, 170, 110, 110)): s += p(poly([(x-sg*34*k, y-6*k), (x-sg*30*k, y+10*k), (PX-sg*20-w*.5, PY-60), (PX-sg*20+w*.5, PY-520)]), teinte(NO, '#3b5f8f', lit))
    lum = rampe(65.35, 65.6, t)*(1-rampe(66.65, 66.95, t)) if not jour2 else 0
    fen = teinte(NN, PC, rampe(65.0, 65.25, t)) if not jour2 else NN
    s += mets(PX, PY, 1, phare(T(PA, '#1b2b50', PC), T(PF, '#101b38', VC), T(BN, NO, BN), fen, rampe(64.95, 65.35, t)*(1-rampe(66.7, 67.1, t)) if not jour2 else .62))
    if not jour2 and 64.95 < t < 67.1:                           # la porte éclairée, lui sur le seuil, son ombre jusqu'à nous
        o = rampe(64.95, 65.35, t)*(1-rampe(66.7, 67.1, t)); s += clip(f'M{PX+32-64*o:.0f} 1012V880H{PX+32}V1012Z', rect(PX-40, 860, 80, 160, PC)+mets(PX, 1010, .235, p(poly(lissage(john(1, 5*S(t*6)), 6)), NO)))+p(poly([(PX+30-60*o, 1026), (PX+30, 1026), (PX+30+150*o, 1400), (PX-40-210*o, 1400)]), VC)
        J = lissage(john(1, 9*S(t*3)), 6); H = 350*o; s += p(poly([(PX+x*mix(.23, .95, -y/420)*o-26*(-y/420), 1024+H*((-y/420)*.7+.3*(y/420)**2)) for x, y in J]), NO)
    if lit > .02:                                               # son ombre, énorme, sur le phare
        J = lissage(john(1, 10+8*S(t*7)), 6); tr_ = 5*S(t*21)*S(t*3); d = poly(lissage(PHARE, 6)); s += dep(PX, PY, clip(d, mets(-2+tr_, 0, 1.30, p(poly(J), teinte('#1b2b50', NO, lit)))))
    if n1 > 0 or t < 71.7:
        for i, (x, y, k, sg) in enumerate(pos):
            if t > 67.15 and k > .02: s += g(f'translate({x:.0f} {y:.0f}) scale({k*sg:.3f} {k:.3f})', helico(0, 0, 1, t, i)+el(-34, 8, 17, 17, PC))
    s += herbe(t, c(VN, NN), 1150)
    m = rampe(68.1, 69.4, t)*(1-rampe(70.9, 71.5, t)) if t < 71.4 else sort(71.4, 72.6, t); stop = 1-rampe(73.34, 73.42, t)
    return s+(devant(t if t < 73.42 else 73.42, NN if not jour2 else NO, teinte('#26355f', PC, lit) if not jour2 else VE, m, stop) if m > 0 else '')
def dresse(t):
    """L'ombre dressée devient le phare."""
    k = douce(63.95, 64.62, t); a = contour(lissage(john(1, 10), 8), 110); h = 1230/420; A = np.c_[540+a[:, 0]*h*1.12, 1420+a[:, 1]*h]; b = contour(lissage(PHARE, 8), 110); B = np.c_[PX+b[:, 0], PY+b[:, 1]]
    return p(poly(mix(A, B, k)), NO)


# ------------------------------------------------------------ 34-36 · le seuil, le soleil, le comprimé
def seuil(t):
    u = t-74.3; cam = Cam((.5, mix(2.7, 2.45, _f(74.3, 75.5, t)), -2.35), 40, -7, f=1000, cy=640); s = fond(NN)
    s += cam.cote(-6, 6, -.6, 6, 2.3, PF)+cam.cote(-1.25, 1.35, 0, 6, 2.25, NN)+cam.cote(-1.5, -1.25, 0, 6, 2.2, BN)+cam.cote(1.35, 1.6, 0, 6, 2.2, BN)
    s += cam.face([(1.35, 0, 2.2), (.75, 0, 1.25), (.75, 6, 1.25), (1.35, 6, 2.2)], BF)+cam.face([(.75, 0, 1.25), (.62, 0, 1.33), (.62, 6, 1.33), (.75, 6, 1.25)], BC)
    s += cam.plat(-6, 6, -.02, -3, 2.3, VF)+cam.plat(-1.9, 2.0, 0, -.55, 2.25, PA)+cam.cote(-1.9, 2.0, -.16, 0, -.55, PN)+cam.face([(-.4, .004, 2.25), (.6, .004, 1.5), (.2, .004, -.55), (-1.9, .004, -.55), (-1.9, .004, 2.25)], PF)
    s += bouquin(cam, -.1, .01, -.05, t-73.2, .85, True, .92)
    r = random.Random(4)
    for i in range(26): x = r.uniform(-3.2, 3.2); z = r.uniform(-1.6, -.75); a = cam.pt((x, 0, z)); l = r.uniform(60, 150); w = 26+18*S(t*2.6+x); s += p(f'M{a[0]-7:.0f} {a[1]:.0f}Q{a[0]:.0f} {a[1]-l*.6:.0f} {a[0]+w:.0f} {a[1]-l:.0f}Q{a[0]+8:.0f} {a[1]-l*.5:.0f} {a[0]+8:.0f} {a[1]:.0f}Z', VN)
    return s
def couchant(t):
    """Le soleil touche l'horizon, puis redevient le comprimé."""
    k = rampe(75.35, 76.2, t); y = 640; s = fond(BL)+p('M-10 300C300 220 800 380 1100 260V1400H-10Z', BC)+p('M-10 520C300 470 800 570 1100 500V1400H-10Z', VC)+el(540, y, 262, 262, VE)
    s += pastille(540, y, 176, 0, 0, 0, (PC, PC, PC)); hy = mix(770, 716, k)
    s += p(f'M-10 {hy}C200 {hy-20} 400 {hy+14} 560 {hy}S900 {hy-26} 1100 {hy-6}V1400H-10Z', NO)+herbe(t, NO, hy+10, 60, 6, (30, 80))+p(f'M-10 {hy+150}C300 {hy+100} 800 {hy+170} 1100 {hy+110}V1400H-10Z', NN)
    return s
def offre(t):
    """36 · le comprimé, tout près ; il glisse dans le tube et tombe vers un flacon."""
    u = t-76.05; ch = max(0, t-78.05); y = 640+8*S(u*2)-20*rampe(77.7, 78.05, t)+1900*ch*ch*1.0; k = rampe(76.0, 76.6, t); s = fond(teinte(NN, BN, k)); cam_y = 1250*douce(78.0, 78.75, t)
    from usine import rang                                      # les flacons du premier plan, au loin
    s = fond(teinte(NO, NN, mix(1, .42, k)))+(dep(0, -cam_y*1.2, noir(rang(.95+u*.10)[0], mix(1, .42, k))) if k > 0 else '')
    x = 540; tb = p(f'M{x-226} -400H{x+226}V1240H{x-226}Z', BF)+tube(x, 226).replace('1400', '1250'); e = rampe(76.7, 77.5, t)
    s += dep(0, mix(-1500, 0, e)-cam_y, p(f'M{x-226} -900H{x+226}V1240H{x-226}Z', BF)+rect(x-242, -900, 32, 2140, VC)+rect(x-232, -900, 8, 2140, PC)+rect(x+212, -900, 28, 2140, VF)+rect(x+212, -900, 8, 2140, VC)) if e > 0 else ''
    q = rampe(76.15, 77.0, t); w = .55*S(u*1.7)*q
    c_ = dep(0, 2010-cam_y, mets(540, 700, 2.1, _fl(t, 1, .86, 1, 1, 0), 0)) if cam_y > 0 else ''
    return s+c_+dep(0, -cam_y, pastille(540, y, mix(176, 196, rampe(76.0, 76.8, t)), w, .35*q+.15*S(u*1.3)*q+min(.55, 2.5*ch), .5*q, (PC, teinte(PC, PF, q), teinte(PC, PN, q))) if y < 2150 else '')


def suite(t):
    if t < 27.05: return noir(dortoir(t)+mets(*oreiller(t), 1.12, petale(1, 0), -8), rampe(26.62, 27.04, t))
    if t < 28.35: return ascenseur(t)
    if t < 30.88: return pilule(t)
    if t < 36.62: return noir(desert(t), rampe(36.25, 36.62, t))
    if t < 38.62: return noir(orage(t), 1-rampe(36.6, 36.85, t))
    if t < 39.86: return noir(niche(t), max(0, 1-rampe(38.62, 38.74, t)), PC)
    if t < 44.55: return passe(t, 39.86, 39.861, 40.2, lambda: '', lambda: famille(t), PC)
    if t < 45.15:                                               # on s'élève : la foule et le mur descendent, la ville est derrière
        k = douce(44.5, 45.2, t); return survol(t)+dep(0, 1420*k, famille(t))
    if t < 47.95: return noir(survol(t), rampe(47.5, 47.92, t))
    if t < 50.84: return noir(salle(t), max(1-rampe(47.95, 48.3, t), rampe(50.62, 50.84, t)), VC if t > 49 else NN)
    if t < 52.62: return noir(larmes(t), max(1-rampe(50.84, 51.1, t), rampe(52.4, 52.62, t)), VC)
    if t < 55.2: return noir(maree(t), 1-rampe(52.62, 52.95, t), VC)
    if t < 59.62: return noir(PI_.jet(t), 1-rampe(55.2, 55.42, t))
    if t < 63.95: return bureau(t)
    if t < 64.66: return noir(bureau(t), rampe(63.95, 64.3, t), BC)+dresse(t)
    if t < 73.5: return _aube(t)
    if t < 74.36: return noir(_approche(t), rampe(74.05, 74.34, t))
    if t < 75.42: return noir(seuil(t), max(1-rampe(74.36, 74.6, t), rampe(75.25, 75.42, t)))
    if t < 76.06: return noir(couchant(t), 1-rampe(75.42, 75.6, t)) if t < 75.8 else _dernier(t)
    return offre(t)
def _aube(t):
    s = scene_phare(t); k = 1-rampe(64.66, 65.1, t)
    if k > 0: s = noir(s, k, BC)+dep(PX, PY, p(poly(lissage(PHARE, 6)), teinte(PA, NO, k)) if k > .5 else '')
    return s
def _approche(t):
    k = douce(73.4, 74.36, t); z = zoom(1, 3.4, k); X, Y = PX-6, 950; return g(f'translate({mix(X, 540, k):.1f} {mix(Y, 660, k):.1f}) scale({z:.4f}) translate({-X} {-Y})', scene_phare(t))
def _dernier(t): k = rampe(75.8, 76.05, t); return noir(couchant(t), k)+pastille(540, 640, 176, 0, 0, 0, (PC, PC, PC))
