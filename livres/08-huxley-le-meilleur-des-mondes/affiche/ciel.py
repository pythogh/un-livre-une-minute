"""Livre 8 · planche 9, proposition : la salle vue du ciel. Image fixe, pas encore montée.
Des bébés arrivent de tous les côtés vers un livre ouvert et des roses, posés dans la seule lumière. ph : la phase de la marche à quatre pattes, prête pour l'animation.
PYTHONPATH=outils python3 livres/08-huxley-le-meilleur-des-mondes/affiche/ciel.py sortie.jpg"""
from commun import *
CX, CY = 540, 640
def bebe_haut(ph, c, o, lu, ob=0.):
    """Un tout-petit vu du dessus, la tête vers le haut ; environ 230 de long. Une main et le genou opposé avancent ensemble. lu : la lumière, devant lui."""
    s = ''; q = S(2*PI*ph)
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
def livre_haut(k, motif, a=0.):
    """Un grand livre d'images ouvert, vu du dessus."""
    s = dep(9, 13, p('M-206 -134H206V134H-206Z', NN, op=.55))+p('M-206 -134H206V134H-206Z', BN)+p('M-206 -134H0V134H-206Z', BF)
    for i, c in enumerate((PN, PF, PA)): e = 4*i; s += p(f'M0 {-118+e}Q-60 {-134+e} {-194+e} {-122+e}V{122-e}Q-60 {112-e} 0 {126-e}Z', c)+p(f'M0 {-118+e}Q60 {-134+e} {194-e} {-122+e}V{122-e}Q60 {112-e} 0 {126-e}Z', (PN, PF, PC)[i])
    s += p('M0 -110Q-22 -120 -40 -121V110Q-22 108 0 118Z', PF)
    if motif == 0: s += p('M-168 0C-146 -52 -96 -52 -68 -12L-44 -36V36L-68 12C-96 52 -146 52 -168 0Z', BL)+el(-138, -9, 7, 7, PC)+tr('M-110 -28Q-94 0 -110 28', BC, 7)+p(poly([(108+(62 if i % 2 == 0 else 27)*S(i*PI/5), -(62 if i % 2 == 0 else 27)*C(i*PI/5)) for i in range(10)]), VF)
    else: s += p('M-172 6C-146 -8 -124 2 -112 16C-100 -26 -72 -50 -42 -54C-48 0 -70 42 -108 48C-136 50 -156 30 -172 6Z', VF)+p('M44 34H168C160 66 144 74 106 74C64 74 52 60 44 34Z', BL)+p('M100 24V-74L48 24ZM112 24V-58L158 24Z', BC)
    return g(f'rotate({a}) scale({k})', s)
def cornet_haut(x, y, a, k):
    """Un haut-parleur du plafond, tout près de nous, tourné vers le centre."""
    return mets(x, y, k, p('M-26 -190H26V-60H-26Z', NN)+p('M-30 -70H30L104 96H-104Z', NN)+p('M8 -70H30L104 96H52Z', '#1b2c55')+el(0, 96, 104, 26, VN)+el(0, 98, 88, 19, NN)+tr('M-104 96A104 26 0 0 0 104 96', VE, 6), a)
def ciel(t=0., av=0.):
    """av : de combien ils ont avancé, en pixels."""
    s = fond(NN); R = (0, 118, 214, 318, 430, 552, 684, 826, 980); pt = lambda r, a: (CX+r*C(a), CY+r*S(a))
    jour = ((PC, PC, PC), (PC, '#e4ecd9', PC), (VC, '#d2e4d3', '#a5d0c3'), (VE, '#6aaaa9', '#5a9c99'), (VF, '#2b6f8c', '#2f6f7c'), (VN, '#1a4470', '#1d5a63'), ('#14304f', '#16354a', BN), (NO, '#122448', '#101d3c'))
    for k in range(8):                                           # le sol : une rosace de dalles, claire au centre, éteinte au bord
        n = (6, 12, 18, 24, 24, 36, 36, 48)[k]; de = PI/n*(k % 2)
        for i in range(n):
            A = np.linspace(2*PI*i/n+de, 2*PI*(i+1)/n+de, 6); s += p(poly([pt(R[k], a) for a in A]+[pt(R[k+1], a) for a in A[::-1]]), jour[k][(i*7+k*3+i*i % 5) % 3], NN, (3, 3, 4, 5, 5, 6, 6, 6)[k])
    rnd = random.Random(4)
    for _ in range(90): r, a, l = rnd.uniform(330, 900), rnd.uniform(0, 2*PI), rnd.uniform(.03, .09); s += fil([pt(r, a), pt(r+3, a+l/2), pt(r, a+l)], teinte(VE, NN, min(.92, r/900)), 3)
    # au milieu, dans la lumière : les livres et les roses
    s += el(CX+10, CY+18, 214, 190, VF, op=.45)
    for a, l in ((-118, 176), (-62, 170), (28, 176), (62, 178), (118, 172), (152, 176)): s += dep(CX, CY, tige(a, l))
    s += dep(CX-112, CY-88, livre_haut(.42, 1, -34))+dep(CX+120, CY+96, livre_haut(.42, 1, 148))+dep(CX, CY, livre_haut(.80, 0, 8))
    for x, y, a, k in ((-150, 64, 10, .82), (-92, 128, 40, .98), (-6, 150, 75, .78), (152, -58, 100, .90), (88, -128, 20, 1.0), (2, -152, 55, .76)): s += el(CX+x+7, CY+y+10, 58*k, 56*k, NN, op=.35)+mets(CX+x, CY+y, k, rose_haut(a))
    # les bébés, en anneaux ; tous pareils, tous vers le centre
    for r_, (r, n, k, ob, de) in enumerate(((1000, 26, .74, .84, .05), (790, 19, .74, .64, .12), (574, 13, .74, .32, .30), (354, 8, .74, .04, .40))):
        for i in range(n):
            a = 2*PI*i/n+de+.035*S(i*2.7+r_); rr = r+14*S(i*3.1+r_*2)-av; x, y = pt(rr, a)
            if -150 < x < 1230 and -150 < y < 1510: c, o = ((VE, VF), (BC, BL), ('#a5d0c3', VF))[(i+r_) % 3]; s += mets(x+C(a)*16, y+S(a)*16, .74, el(0, -6, 84, 118, NN, op=.45), math.degrees(a)-90)+mets(x, y, k, bebe_haut((.25, .75, .22, .8, .28, .7)[(i*5+r_*2) % 6]+av/110, c, o, PC, ob), math.degrees(a)-90)
    s += rais([(CX-40, -400), (CX+40, -400), (CX+330, CY+60), (CX-330, CY+60)], PC, .07)+poussiere(t, 250, 830, 300, 980, 16, PC, 4)
    for x, y, a, k in ((40, 84, -46, .95), (1040, 84, 46, .95)): s += cornet_haut(x, y, a, k)
    return s
if __name__ == '__main__':
    import sys; Image.fromarray(image(ciel(), MOTIFS)).save(sys.argv[1], quality=95)
