"""Baisser la tête, vu de dos (plan 32). La tête est un volume qui pivote sur la base du cou : le crâne descend et s'éloigne, l'arrière remonte,
la nuque se découvre, le bord du chapeau se lève derrière. Jamais une tête qui s'enfonce tout droit dans les épaules.
b : 0, tête droite (exactement commun.tete) ; 1, tête baissée."""
from commun import *
YP, HC, ZC = 34, 40, -4                                                                      # la base du cou, puis le centre du crâne : hauteur, avancée
def baissee(k, c, l, b, angle=46.):
    if b <= .001: return tete(k, c, l)
    if k == 'feutre': angle *= .78                                                           # un bord large cache vite tout : on penche un peu moins
    th = math.radians(angle*b); co, si = math.cos(th), math.sin(th); Y = lambda y, z: YP-((YP-y)*co+z*si-7*b*b)
    sil = Y(YP-HC, ZC)-(YP-HC)                                                               # de combien descend le contour du crâne
    zs = lambda x, y: 27*math.sqrt(max(.12, 1-((YP-y-HC)/33)**2-(x/44)**2))+ZC               # l'arrière du crâne, vers nous
    def cap(P, haut, bas, dz=0., s=sil):                                                     # une coiffe : son sommet suit le contour, son bord arrière suit la peau
        o = []
        for x, y, *r in P: w = _sm(np.array(float(y)), haut, bas); o.append((x, float(mix(y+s, Y(y, zs(x, y)+dz), w)), *r))
        return o
    s = S([(-15, 40, 1), (-13.5, 8+.5*sil, 1), (13.5, 8+.5*sil, 1), (15, 40, 1)], c)+S([(x, y+sil) for x, y in ((0, -36), (17, -30), (23, -8), (18, 14), (0, 23), (-18, 14), (-23, -8), (-17, -30))], c)
    if k == 'beret': return s+S(cap([(-27, -14), (-33, -27), (-10, -41), (18, -41), (35, -26), (28, -13), (0, -9)], -32, -12, 2, .72*sil), l)+tr(f'M2 {-40+.72*sil:.1f}v{-7*co:.1f}', l, 4)
    if k == 'casquette': return s+S(cap([(-25, -10), (-28, -30), (-9, -44), (13, -43), (29, -29), (25, -10), (0, -6)], -34, -10, 1, .86*sil), l)
    if k == 'nu': return s+S(cap([(0, -39), (18, -32), (23.6, -10), (17, 6), (0, 9), (-17, 6), (-23.6, -10), (-18, -32)], -26, 2), l)
    if k == 'chignon': y_ = Y(5, 27)-5; return s+S(cap([(0, -40), (19, -33), (25, -8), (19, 10), (0, 14), (-19, 10), (-25, -8), (-19, -33)], -26, 4), l)+S([(x, y+y_) for x, y in ((-12, 2), (0, -8), (12, 2), (10, 17), (0, 22), (-10, 17))], c)
    if k == 'foulard':
        n = lambda y: Y(14, 22)+(y-14)*mix(1, .82, b); return s+S([(x, y+sil if y < -5 else n(y)) if y != -8 else (x, y+.8*sil) for x, y in ((0, -41), (20, -34), (27, -8), (22, 16), (9, 27), (0, 44), (-9, 27), (-22, 16), (-27, -8), (-20, -34))], l)+tr(f'M-22 {n(14):.1f}Q0 {n(26):.1f} 22 {n(14):.1f}', c, 4)
    # le feutre : la calotte bascule derrière, le bord arrière se lève et montre son dessous
    H_ = lambda y: Y(y, ZC); att = Y(-10, 21); cy, ry = H_(-15)-5*b, 7+6.5*b; kc = 1-.10*b
    f = S([(-18*kc, H_(-16), 1), (-20*kc, H_(-44)), (-7, H_(-52)), (0, H_(-47)), (7, H_(-52)), (20*kc, H_(-44)), (18*kc, H_(-16), 1)], l)+D([(-18.6, H_(-26)), (18.6, H_(-26)), (18, H_(-17)), (-18, H_(-17))], c)
    f += S([(40*math.sin(q*math.pi/8), cy-ry*math.cos(q*math.pi/8)) for q in range(16)], teinte(l, c, .28*b))
    tete_ = [(-23, -8), (-18, 14), (0, 23), (18, 14), (23, -8)]                              # le crâne sort de dessous le bord
    cr = S([(-20, att+2), (0, att-2), (20, att+2)]+[(x, max(y+sil, att+7)) for x, y in tete_[::-1]], c)
    return S([(-15, 40, 1), (-13.5, 8+.5*sil, 1), (13.5, 8+.5*sil, 1), (15, 40, 1)], c)+f+cr
from commun import _sm
