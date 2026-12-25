"""Livre 8 · planches 9 à 11, proposition : la salle vue du ciel. Image fixe, pas encore montée.
Des bébés arrivent de tous les côtés vers un livre ouvert et des roses, posés dans la seule lumière. ph : la phase de la marche à quatre pattes, prête pour l'animation.
PYTHONPATH=outils python3 livres/08-huxley-le-meilleur-des-mondes/affiche/ciel.py <dossier>"""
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
def _fige(q): return re.sub(r'#[0-9a-f]{6}', lambda m: '#'+m[0][1:].upper(), q)
def livre_haut(k, a=0., seed=1, cri=False):
    """Un grand livre ouvert, vu du dessus : deux pages pareilles, des lignes d'écriture."""
    r = random.Random(seed); s = dep(9, 13, p('M-206 -134H206V134H-206Z', NN, op=.55))+p('M-206 -134H206V134H-206Z', BF)
    pg = lambda sg, e, c: p(f'M0 {-116+e}C{sg*40} {-134+e} {sg*120} {-130+e} {sg*(194-e)} {-122+e}V{122-e}C{sg*120} {114-e} {sg*40} {110-e} 0 {126-e}Z', c)
    for e, c in ((0, PN), (4, PF), (8, PC)): s += (_fige if cri and e == 8 else str)(pg(-1, e, c)+pg(1, e, c))      # sous la sirène, les pages restent blanches : on voit toujours un livre
    s += p('M0 -108C-8 -112 -16 -115 -24 -117V106C-16 108 -8 112 0 117C8 112 16 108 24 106V-117C16 -115 8 -112 0 -108Z', PF)+tr('M0 -106V116', PN, 4)      # le creux de la reliure, le même des deux côtés
    for sg in (-1, 1):
        x0, x1 = (-168, -44) if sg < 0 else (44, 168)
        for i in range(9):
            y = -88+i*21; fin_ = x1-(r.uniform(34, 76) if i in (3, 8) else r.uniform(0, 9)); x = x0+(18 if i in (0, 4) else 0)
            s += tr(f'M{x} {y+(x+168 if sg < 0 else 168-x)*-.02:.1f}Q{(x+fin_)/2:.0f} {y-4} {fin_:.0f} {y}', BN, 6.5)
    return g(f'rotate({a}) scale({k})', s)
def cornet_haut(x, y, a, k):
    """Un haut-parleur du plafond, tout près de nous, tourné vers le centre."""
    return mets(x, y, k, p('M-26 -190H26V-60H-26Z', NN)+p('M-30 -70H30L104 96H-104Z', NN)+p('M8 -70H30L104 96H52Z', '#1b2c55')+el(0, 96, 104, 26, VN)+el(0, 98, 88, 19, NN)+tr('M-104 96A104 26 0 0 0 104 96', VE, 6), a)
RANGS = ((354, 6, .04, .30), (596, 6, .30, .82), (818, 12, .62, .56))      # rayon, nombre, ombre, départ
def ciel(t=0., av=0., cri=False, nuit=0., fuite=0.):
    """av : de combien ils ont avancé, en pixels. cri : l'éclat de la sirène, tout en noir sur des rayons. fuite : demi-tour fait, de combien ils sont repartis. nuit : la lumière s'est éteinte."""
    s = fond(NN); R = (0, 118, 214, 318, 430, 552, 684, 826, 980); pt = lambda r, a: (CX+r*C(a), CY+r*S(a)); O = lambda q: noir(q, .95, NN) if cri else q
    jour = ((PC, PC, PC), (PC, '#f1f0dd', PC), ('#cfe3d2', '#d2e4d3', '#c4dccb'), ('#7db7ad', '#74afa8', '#6fa9a3'), ('#41848a', '#3b7c86', '#3f8582'), ('#1f5566', '#1f4d68', '#1d5a63'), ('#16364f', '#16354a', '#142f4d'), ('#122448', '#142a4a', '#101d3c'))
    if cri:
        for i in range(30): a, b = 2*PI*i/30+.02, 2*PI*(i+1)/30+.02; s += p(poly([(CX, CY), pt(1700, a), pt(1700, b)]), (PC, VE, VC)[i % 3])
        r_ = random.Random(3)
        for i in range(40): a, d = r_.uniform(0, 2*PI), r_.uniform(250, 900); s += tr('M%.0f %.0fL%.0f %.0f' % (*pt(d, a), *pt(d+90+d*.06, a)), NN, 5+d*.006)
    else:
        sol = ''
        if nuit: jour = tuple(tuple(teinte(c, f, .94*nuit) for c in q) for q, f in zip(jour, ('#3a6ea6', '#2f5f97', '#254f85', '#1d4172', '#18355f', '#142b50', '#112344', '#0f1c38')))      # la nuit : la même rosace, en bleus
        for k in range(8):                                       # le sol : une rosace de dalles, claire au centre, éteinte au bord ; des tons voisins, pour ne pas disputer l'image au livre
            n = (6, 12, 12, 18, 24, 24, 30, 36)[k]; de = PI/n*(k % 2)
            for i in range(n):
                A = np.linspace(2*PI*i/n+de, 2*PI*(i+1)/n+de, 8); sol += p(poly([pt(R[k], a) for a in A]+[pt(R[k+1], a) for a in A[::-1]]), jour[k][(i*7+k*3+i*i % 5) % 3], teinte(jour[k][0], NN, .55), 4)
        s += sol
    # au milieu, dans la lumière : les livres et les roses
    m = '' if cri else el(CX+10, CY+18, 214, 190, VF, op=.45)
    for a, l in ((-118, 176), (-62, 170), (28, 176), (62, 178), (118, 172), (152, 176)): m += dep(CX, CY, tige(a, l))
    m += dep(CX-112, CY-88, livre_haut(.42, -34, 2, cri))+dep(CX+120, CY+96, livre_haut(.42, 148, 3, cri))+dep(CX, CY, livre_haut(.84, 8, 1, cri))
    for i, (x, y, a, k) in enumerate(((-160, 70, 10, .80), (-98, 134, 40, .98), (-8, 158, 75, .76), (164, -64, 100, .88), (98, -136, 20, 1.0), (8, -160, 55, .74))): m += el(CX+x+7, CY+y+10, 58*k, 56*k, NN, op=.35)+(_fige(noir(mets(CX+x, CY+y, k, rose_haut(a)), .80, NN)) if cri else mets(CX+x, CY+y, k, rose_haut(a)))
    if nuit:                                                     # les roses se défont
        r_ = random.Random(11)
        for i in range(17): a, d = r_.uniform(0, 2*PI), r_.uniform(175, 420); x, y = pt(d, a); m += mets(x, y, r_.uniform(.34, .5), p('M-46 6C-40 -34 -6 -52 30 -40C54 -30 56 0 36 20C12 40 -30 40 -46 6Z', (PC, PA)[i % 2])+tr('M-34 8Q0 -14 36 -12', PF, 4), r_.uniform(0, 360))
    s += O(noir(m, .34*nuit, BN))
    # les bébés, en anneaux ; peu, tous pareils, tous vers le centre, et de l'air entre eux
    for r_, (r, n, ob, de) in enumerate(RANGS):
        for i in range(n):
            a = 2*PI*i/n+de+.05*S(i*2.7+r_); x, y = pt(r+14*S(i*3.1+r_*2)-av+fuite, a); d_ = math.degrees(a)+(90 if fuite else -90)+7*S(i*4.1+r_)*(fuite > 0)
            if not (-150 < x < 1230 and -150 < y < 1510): continue
            c, o = ((VE, VF), (BC, BL), ('#a5d0c3', VF))[(i+r_) % 3]; ph = (.25, .75, .22, .8, .28, .7)[(i*5+r_*2) % 6]+(av+fuite)/110
            s += ('' if cri else mets(x+C(a)*14, y+S(a)*14, .76, el(0, -6, 84, 118, NN, op=.45), d_))+mets(x, y, .76, O(bebe_haut(ph, c, o, PC if not nuit else BC, max(ob, .62*nuit+.12*r_*nuit))), d_)
    if not cri: s += rais([(CX-40, -400), (CX+40, -400), (CX+330, CY+60), (CX-330, CY+60)], PC, .07*(1-nuit))+poussiere(t, 250, 830, 300, 980, 16, teinte(PC, BC, nuit), 4)
    for x, y, a, k in ((40, 84, -46, .95), (1040, 84, 46, .95)): s += O(cornet_haut(x, y, a, k))
    return s
if __name__ == '__main__':
    import sys
    for nom, q in (('9', {}), ('10', dict(cri=True, fuite=30)), ('11', dict(nuit=1, fuite=150))): Image.fromarray(image(ciel(**q), MOTIFS)).save(f'{sys.argv[1]}/planche {nom} - vue du ciel.jpg', quality=95)
