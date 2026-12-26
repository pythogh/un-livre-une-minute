"""Livre 2 · quatre feuilles qui ont l'allure d'un vrai télégramme (images fixes, à choisir ; en attendant, c'est l'idée A de plan3.py).
1 : le ruban du télégraphe, d'un seul tenant. 2 : l'imprimé des postes. 3 : le papier bleu à bords détachables. 4 : le morse au-dessus des mots.
PYTHONPATH=outils python3 …/plan3b.py"""
import plan3 as P3
from plan3 import *
OUT = 'out/camus-plan3b'
CR3, OMB3, DOS = '#fffdf6', '#cdb988', '#dccda3'
BC = '#bfd8f2'                                               # un bleu très clair, le papier des télégrammes
def titre(y, m, h, c, f='Liberation Serif', e=6, x=440): return f'<text x="{x+e/2}" y="{y}" text-anchor="middle" font-family="{f}" font-weight="bold" font-size="{h}" letter-spacing="{e}" fill="{c}">{m}</text>'
def frappe(x, y, m, h, seed=1, c=INK):
    r = random.Random(seed); return ''.join(T(round(x+i*h*.6, 1), round(y+r.uniform(-2.2, 2.2), 1), a, h, c) for i, a in enumerate(m) if a != ' ')
def dents(x0, x1, y0, y1, n=5, a=10):
    """Une bande aux deux bouts crantés."""
    e = (y1-y0)/n/2; return f'M{x0} {y0:.1f}H{x1}'+''.join(f'l{-a if i % 2 == 0 else a} {e:.1f}' for i in range(2*n))+f'H{x0}'+''.join(f'l{a if i % 2 == 0 else -a} {-e:.1f}' for i in range(2*n))+'Z'


def F1():
    """Le ruban sort de la machine et zigzague sur la feuille : il passe derrière lui-même d'une ligne à l'autre."""
    q = carre(0, 0, 880, 1222, PAP)+titre(118, 'TÉLÉGRAMME', 74, BL, e=8)+tr('M60 158H820', BL, 7)+tr('M60 172H820', BL, 2.5)
    H = 104; y1, y2, y3 = 270, 470, 670                      # le haut de chaque passage
    for a, b, s_ in ((y1, y2, 1), (y2, y3, -1)):             # les passages derrière, plus sombres
        x0, x1 = (846, 34) if s_ > 0 else (34, 846)
        if s_ > 0: q += p(f'M{x0} {a}V{a+H}L{x1} {b+H}V{b}Z', DOS)
    q += g('translate(5 8)', p(f'M34 {y2}H846V{y2+H}H34Z', OMB3)+p(f'M34 {y1}H846V{y1+H}H34Z', OMB3))
    q += p(f'M34 {y1}H846V{y1+H}H34'+''.join(f'l{10 if i % 2 == 0 else -10} {-H/10:.1f}' for i in range(10))+'Z', CR3)
    q += p(f'M34 {y2}H846'+''.join(f'l{-10 if i % 2 == 0 else 10} {H/10:.1f}' for i in range(10))+'H34Z', CR3)
    return feuille(q+frappe(66, y1+76, 'MÈRE DÉCÉDÉE.', 66, 3)+frappe(66, y2+76, 'ENTERREMENT DEMAIN.', 66, 8))


def F2():
    """L'imprimé : cadre double, grand titre, un tampon rond très pâle ; les rubans traversent toute la feuille."""
    q = carre(0, 0, 880, 1222, PAP)+carre(22, 22, 836, 142, BL)+titre(126, 'TÉLÉGRAMME', 92, '#fffaf0', 'Liberation Serif', 8)
    q += f'<path d="M22 22H858V1186H22Z" fill="none" stroke="{BL}" stroke-width="7"/>'+tr('M22 178H858', BL, 3)
    c = '#dfcfa3'; q += el(226, 880, 118, 118, 'none', c, 8)+el(226, 880, 76, 76, 'none', c, 5)+''.join(tr(f'M{226+97*C(a)-7*C(a):.1f} {880+97*S(a)-7*S(a):.1f}L{226+97*C(a)+9*C(a):.1f} {880+97*S(a)+9*S(a):.1f}', c, 8) for a in np.linspace(0, 2*math.pi, 25)[:-1])+tr('M168 862H284M168 896H284', c, 9)
    q += tr('M22 660H858', BL, 3)
    for y, m, sd in ((370, 'MÈRE DÉCÉDÉE.', 3), (540, 'ENTERREMENT DEMAIN.', 8)): q += g('translate(3 9)', p(dents(40, 846, y-68, y+30), OMB3))+p(dents(40, 846, y-68, y+30), CR3)+frappe(66, y, m, 66, sd)
    return feuille(q)


def F3():
    """Le papier bleu : un bord à détacher tout autour, percé de petits trous ; on vient de l'ouvrir."""
    q = carre(0, 0, 880, 1222, BC)+''.join(el(x, y, 5.5, 5.5, BL) for x in range(36, 850, 22) for y in (36, 1186))+''.join(el(x, y, 5.5, 5.5, BL) for y in range(58, 1186, 22) for x in (36, 844))
    q += titre(144, 'TÉLÉGRAMME', 76, BF, e=8)+tr('M96 186H784', BF, 6)
    q += frappe(72, 390, 'MÈRE DÉCÉDÉE.', 65, 3)+frappe(72, 520, 'ENTERREMENT DEMAIN.', 65, 8)
    return feuille(q)


MORSE = dict(M='--', E='.', R='.-.', D='-..', C='-.-.', N='-.', T='-', A='.-', I='..', È='.-..-', É='..-..')
def morse(x, y, m, larg, h=13, c=BL):
    U = []; a = 0
    for mot in m.strip('.').split(' '):
        for l in mot:
            for s_ in MORSE[l]: w = 1 if s_ == '.' else 3; U.append((a, w)); a += w+1
            a += 2
        a += 4
    k = min(larg/(a-7), 13); return ''.join(p(f'M{x+u*k+h/2:.1f} {y}H{x+(u+w)*k-h/2+(h-k if w == 1 else 0):.1f}', 'none') if 0 else tr(f'M{x+u*k:.1f} {y}h{max(.1, (w-1)*k):.1f}', c, min(h, k*.95)) for u, w in U)
def F4():
    """Le message en morse, puis en lettres : le même ruban porte les deux."""
    q = carre(0, 0, 880, 1222, PAP)+carre(0, 0, 880, 26, BL)+titre(122, 'TÉLÉGRAMME', 66, BL, e=10)
    for y, m, sd in ((380, 'MÈRE DÉCÉDÉE.', 3), (588, 'ENTERREMENT DEMAIN.', 8)):
        w = len(m)*65*.6+52; b = dents(36, 36+w, y-116, y+32, 7); q += g('translate(5 9)', p(b, OMB3))+p(b, CR3)+morse(64, y-86, m, w-60)+frappe(62, y, m, 65, sd)
    return feuille(q)
P3.IDEES[:] = [F1, F2, F3, F4]


if __name__ == '__main__':
    V = [(i, t) for i in range(4) for t in (4.02, 4.6, 5.7)]
    rendre(lambda k: dessin3(*V[int(round(k))][::-1]), OUT, 0, 0, instants=list(range(len(V))))
