"""Le lit de la chambre (plan 22) : un lit de fer, à la bonne taille, posé sur ses pieds. Lila s'assoit au bout.
lit(c) : c, la caméra de la chambre ; ton(couleur) l'assombrit quand l'ombre de l'officier passe dessus."""
from lumiere import *
L, Z0, Z1, H = .94, 3.2, 4.38, .40                                                            # demi-largeur, bout, tête, dessus du matelas (mètres)
def bout(e): return mix(Z1-.10, Z0, e)                                                         # e : 0, rangé contre sa tête ; 1, avancé jusqu'à elle
def sol(e): return 560+860*1.75/bout(e)                                                       # la ligne du sol, au bout du lit
def lit(c, ton=lambda q: q, e_=1.):
    Zb = bout(e_); m = Z0/Zb; zd = lambda z: mix(Z1-.03, Zb, (Z1-.03-z)/(Z1-.03-Z0))             # Zb : où en est le bout ; m : sa taille à cette distance
    P = lambda x, y, z: c(x, y, z); F = '#160d08'; fer = ton(F); clair = ton('#8a4a1e'); s = ''; X = lambda *q: tuple(P(*q))
    def barre(a, b, w, fi=True): return tr(f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}', fer, w)+(tr(f'M{a[0]+w*.28:.1f} {a[1]:.1f}L{b[0]+w*.28:.1f} {b[1]:.1f}', clair, 1.8) if fi else '')
    # la tête de lit : deux montants, un cintre, des barreaux
    cintre = [P(-L+2*L*i/24, 1.10+.26*math.sin(math.pi*i/24)**.9, Z1) for i in range(25)]; d = 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in cintre)
    for i in range(1, 10): x = -L+2*L*i/10; s += barre(X(x, .45, Z1), X(x, 1.10+.26*math.sin(math.pi*i/10)**.9, Z1), 5.5, False)
    s += tr(f'M{P(-L, .98, Z1)[0]:.1f} {P(-L, .98, Z1)[1]:.1f}H{P(L, .98, Z1)[0]:.1f}', fer, 6)+tr(d, fer, 11)+g('translate(0 -3)', tr(d, clair, 2))
    for z in (-1, 1): s += barre(X(z*L, 0, Z1), X(z*L, 1.16, Z1), 12)+el(*P(z*L, 1.21, Z1), 11, 11, ton(AC))+el(P(z*L, 1.21, Z1)[0]+3, P(z*L, 1.21, Z1)[1]-3, 3.4, 3.4, ton(BL))
    # les pieds du bout, puis le sommier dans l'ombre
    for z in (-1, 1): s += barre(X(z*(L-.07), .03, Zb+.02), X(z*(L-.07), .3, Zb+.02), 11*m)+el(*P(z*(L-.07), .03, Zb+.02), 7*m, 7*m, fer)
    s += D([P(-L+.03, .15, Zb+.03), P(L-.03, .15, Zb+.03), P(L-.03, .3, Zb+.03), P(-L+.03, .3, Zb+.03)], ton('#1d110b'))
    # le matelas et le drap : un dessus, un devant, les coins ronds
    a, b, e, f = P(-L, H, Zb), P(L, H, Zb), P(L-.02, H, Z1-.03), P(-L+.02, H, Z1-.03)
    s += S([(f[0], f[1], 1), (e[0], e[1], 1), (b[0]+3, b[1]-8*m), (b[0]+4, b[1]+12), (b[0], b[1]+40*m, 1), (a[0], b[1]+40*m, 1), (a[0]-4, a[1]+12), (a[0]-3, a[1]-8*m)], ton(I))
    for x0, x1, z0, z1 in ((-.62, -.50, zd(3.62), zd(4.05)), (-.2, -.27, zd(3.62), zd(3.98)), (.24, .33, zd(3.60), zd(4.02)), (.66, .56, zd(3.64), zd(4.08))):      # quelques plis du drap, qui filent vers la tête
        u, v = P(x0, H, z0), P(x1, H, z1); s += S([(u[0]-7, u[1]), (mix(u[0], v[0], .5)-1, mix(u[1], v[1], .5)), (v[0], v[1]), (mix(u[0], v[0], .5)+4, mix(u[1], v[1], .5)), (u[0]+7, u[1])], ton(IO))
    # deux oreillers contre la tête : du volume, un creux, l'ombre dessous
    for z in (-1, 1):
        x, y = P(z*.45, H, max(4.16, Zb+.05)); w, h = 76, 58; s += S([(x-w-2, y+3), (x-w*.4, y+10), (x+w*.4, y+10), (x+w+2, y+3), (x+w*.5, y-4), (x-w*.5, y-4)], ton('#b9ab84'))
        q = [(x-w, y+1), (x-w-3, y-h*.45), (x-w-4, y-h-3, 1), (x-w*.45, y-h+1), (x, y-h-3), (x+w*.45, y-h+1), (x+w+4, y-h-3, 1), (x+w+3, y-h*.45), (x+w, y+1), (x+w*.5, y+5), (x, y+4), (x-w*.5, y+5)]
        s += S(q, ton(I))+clip(poly(lissage(q, 6)), S([(x-w-9, y-6), (x-w*.4, y-13), (x+w*.3, y-11), (x+w+9, y-20), (x+w+9, y+12), (x-w-9, y+12)], ton(IO)))+S([(x-26, y-h*.60), (x, y-h*.46), (x+26, y-h*.60), (x, y-h*.52)], ton(IO))
    # la couverture, pliée sur le bout du lit : elle couvre le bord et retombe devant, jamais jusqu'au sol
    zc = Zb+.36*max(.12, e_); k0, k1 = P(-L-.015, H+.03, zc), P(L+.015, H+.03, zc); a, b = P(-L-.02, H+.03, Zb), P(L+.02, H+.03, Zb); yb = P(0, .13, Zb)[1]; n = 13; bas = [(mix(b[0]+2, a[0]-2, i/n), yb+m*(4.5*math.sin(i*2.1+.6)+2*math.sin(i*3.7))) for i in range(n+1)]
    s += S([(k0[0], k0[1], 1), (k1[0], k1[1], 1), (b[0]+3, b[1]-6*m), (b[0]+5, b[1]+12)]+bas+[(a[0]-5, a[1]+12), (a[0]-3, a[1]-6*m)], ton('#8a4a1e'))
    s += S([(k0[0], k0[1], 1), (k1[0], k1[1], 1), (b[0]+3, b[1]-5*m), (b[0]-6, b[1]+4), (540, b[1]+6), (a[0]+6, a[1]+4), (a[0]-3, a[1]-5*m)], ton('#b8733a'))+tr(f'M{k0[0]+3:.1f} {k0[1]+1:.1f}H{k1[0]-3:.1f}', ton(BL), 4)
    for i, (x, w, h) in enumerate(((-.80, 13, .9), (-.60, 9, .7), (-.36, 14, 1.), (-.12, 9, .75), (.13, 12, .95), (.37, 9, .7), (.58, 14, 1.), (.81, 11, .85))):      # les plis tombent du bord
        u = P(x, H, Zb); w = w*m; y0 = u[1]+9*m; y1 = mix(y0, yb, h); s += S([(u[0]-2, y0), (u[0]+w*.5, mix(y0, y1, .5)), (u[0]+w, y1, 1), (u[0]-w*.5, y1, 1), (u[0]-3, mix(y0, y1, .5))], ton('#5a2c14'))
    s += tr('M'+'L'.join(f'{x:.1f} {y-13*m:.1f}' for x, y in lissage(bas, 5)[:-10]), ton('#d79a5c'), 3)
    return s
def dessous(c, e=1.): z = bout(e); return D([c(-L-.05, 0, Z1), c(L+.05, 0, Z1), c(L+.10, 0, z-.10*e), c(-L-.10, 0, z-.10*e)], '#2a160d', .78)
def bande(c, x, w=.60, e=1.):
    """Là où l'ombre de l'officier passe sur le lit : large comme ses épaules sur le mur, étroite comme sur le sol au bout."""
    W = .98; Zb = bout(e); return poly([c(x-W, 1.6, Z1), c(x+W, 1.6, Z1), c(x+W, H, Z1), c(x+w, H, Zb), c(x+w, 0, Zb), c(x-w, 0, Zb), c(x-w, H, Zb), c(x-W, H, Z1)])
def venu(c, v, e, x=None):
    """v : la tête de lit sort de terre contre le mur, d'une seule pièce, comme les arbres y rentrent ; e : puis le lit s'avance jusqu'à Lila. x : où est l'ombre de l'officier, qui passe dessus."""
    if v <= .001: return ''
    s = lit(c, e_=e)+(clip(bande(c, x, e=e), lit(c, lambda q: teinte(q, '#4a2413', .66), e)) if x is not None and -1.7 < x < 2.1 else ''); y = sol(0); return dessous(c, e)+s if v >= .9995 else clip(f'M-100 -400H1200V{y+3:.1f}H-100Z', g(f'translate(0 {(y-640)*(1-v):.2f})', s))
