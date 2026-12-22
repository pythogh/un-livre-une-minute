"""Livre 7 · plan 24 : la porte 101. Elle était là, dans le noir, devant lui. Une lampe s'allume, le vantail blindé s'ouvre vers nous, on entre."""
from volume import *
from affiche import _f
from papier import plis_texte
W, H, EP, MUR = .72, 2.18, .17, .34                            # demi-largeur, hauteur, épaisseur du vantail, du mur
SANS = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
CHIFFRES = plis_texte('101', .60, SANS)


class Vantail:
    """Repère du vantail : u depuis les gonds (à gauche), v en hauteur, e en saillie vers l'extérieur."""
    def __init__(s, cam, a): s.cam, s.a = cam, a
    def V(s, u, v, e=0.): return (-W+u*C_(s.a)-e*S_(s.a), v, -u*S_(s.a)-e*C_(s.a))
    def q(s, u0, v0, u1, v1, c, e=0., **k): return s.cam.face([s.V(u0, v0, e), s.V(u1, v0, e), s.V(u1, v1, e), s.V(u0, v1, e)], c, **k)
    def panneau(s, u0, v0, u1, v1, e, h, c, clair, sombre):
        """Une plaque rapportée, d'épaisseur h : chants éclairés d'en haut, ombre dessous."""
        P = lambda A, B, f: s.cam.face([s.V(*A, e), s.V(*B, e), s.V(*B, e+h), s.V(*A, e+h)], f); r = s.q(u0-.012, v0-.035, u1+.018, v1-.01, '#04090b', e, op=.55)
        r += P((u0, v1), (u1, v1), clair)+P((u0, v0), (u1, v0), sombre)+P((u0, v0), (u0, v1), sombre)+P((u1, v0), (u1, v1), clair)+s.q(u0, v0, u1, v1, c, e+h)
        return r+s.cam.fil([s.V(u0, v1, e+h), s.V(u1, v1, e+h)], clair, .007)+s.cam.fil([s.V(u0, v0, e+h), s.V(u0, v1, e+h)], clair, .004)
    def boulon(s, u, v, e, r=.022):
        x, y = s.cam.pt(s.V(u, v, e+.012)); k = r*s.cam.ech(s.V(u, v, e)); w = max(.25, abs(C_(s.a))); return el(round(x+.25*k, 1), round(y+.35*k, 1), round(k*w, 1), round(k, 1), '#04090b')+el(round(x, 1), round(y, 1), round(k*w, 1), round(k, 1), '#2f8186')+el(round(x-.25*k*w, 1), round(y-.3*k, 1), round(.42*k*w, 1), round(.42*k, 1), TC)


def porte(cam, ouv, l):
    """ouv : 0 fermée, 1 ouverte ; l : la lampe."""
    a = math.radians(112)*ouv; d = Vantail(cam, a); L = 2*W-.02; ox, _, oz = cam.o; n = (-S_(a), -C_(a)); c0 = d.V(L/2, 1, 0); dehors = n[0]*(ox-c0[0])+n[1]*(oz-c0[2]) > 0; s = ''
    ch = [d.V(L, 0, 0), d.V(L, 0, EP), d.V(L, H, EP), d.V(L, H, 0)]
    if dehors:
        e = EP; s += d.q(0, 0, L, H, '#134a50', e); r = random.Random(9)
        for i in range(26): u, v = r.uniform(.03, L-.05), r.uniform(.2, H); w_, h_ = r.uniform(.008, .035), r.uniform(.15, .7); s += d.q(u, max(0, v-h_), u+w_, v, r.choice(('#0d3a40', '#0f4248', '#1a5a60')), e, op=.6)
        s += d.panneau(.10, .10, L-.10, .74, e, .035, '#17565c', '#4aa3a6', '#0a2b30')+d.panneau(.10, 1.02, L-.10, H-.055, e, .035, '#17565c', '#4aa3a6', '#0a2b30')
        for i in range(9): u = .17+i*(L-.34)/8; s += d.boulon(u, .155, e+.035, .017)+d.boulon(u, .685, e+.035, .017)
        # deux traverses, les gonds, le judas
        s += d.panneau(.0, .80, L, .96, e, .06, '#1c646a', '#6cc3c4', '#0a2b30')+''.join(d.boulon(u, .88, e+.06, .024) for u in (.08, .30, L-.30, L-.08))
        # le numéro, peint au pochoir, usé
        t = ''.join(poly([(round(x, 1), round(y, 1)) for x, y in cam.pol([d.V(L/2+q[0], 1.945+q[1], e+.036) for q in C]) ]) for C in CHIFFRES); s += p(t, PA).replace('<path ', '<path fill-rule="evenodd" ')
        for i in range(24): u, v = r.uniform(.34, L-.34), r.uniform(1.83, 2.06); s += cam.fil([d.V(u, v, e+.037), d.V(u+r.uniform(-.05, .05), v-r.uniform(.03, .10), e+.037)], '#17565c', r.uniform(.004, .013))
        s += d.panneau(L/2-.17, 1.40, L/2+.17, 1.56, e+.035, .03, '#0f4248', '#6cc3c4', '#0a2b30')+d.q(L/2-.13, 1.44, L/2+.13, 1.52, '#04090b', e+.066)
        # la poignée : une barre ronde sur deux pattes
        for v in (1.12, 1.52): s += cylindre(cam, d.V(L-.17, v, e+.03), d.V(L-.17, v, e+.12), .020, ('#04090b', '#1c646a', TU))
        s += cylindre(cam, d.V(L-.17, 1.06, e+.12), d.V(L-.17, 1.58, e+.12), .026, ('#04090b', '#1c646a', TU, TC, PA))
        s += cam.face([d.V(0, 0, e+.001), d.V(L, 0, e+.001), d.V(L, .5, e+.001), d.V(0, .5, e+.001)], '#04090b', op=.30)
    else:                                                      # la face intérieure, renforcée
        s += d.q(0, 0, L, H, '#1f7f84', 0)
        for v0, v1 in ((.12, .70), (.82, 1.40), (1.52, 2.06)): s += d.q(.12, v0, L-.12, v1, '#176167', -.001)+d.q(.12, v1-.03, L-.12, v1, '#0c363b', -.002)
        s += ''.join(d.boulon(u, v, 0, .02) for u in (.06, L-.06) for v in np.arange(.1, 2.1, .25))
    X = d.V(L, 1, 0); nx, nz = C_(a), -S_(a)
    if nx*(ox-X[0])+nz*(oz-X[2]) > 0 and ouv > .01:            # le chant, tout en épaisseur, avec ses pênes
        s += cam.face(ch, '#2a8d91')+cam.face([d.V(L, 0, EP*.72), d.V(L, 0, EP), d.V(L, H, EP), d.V(L, H, EP*.72)], '#8fd0d0')+cam.face([d.V(L, 0, 0), d.V(L, 0, EP*.12), d.V(L, H, EP*.12), d.V(L, H, 0)], '#0f4248')
        for v in (.35, .62, 1.10, 1.58, 1.85): s += cylindre(cam, d.V(L, v, EP*.45), d.V(L+.07, v, EP*.45), .030, ('#04090b', '#1c646a', TU, TC))
    for v in (.32, 1.86): s += cylindre(cam, (-W-.03, v-.13, -EP-.02), (-W-.03, v+.13, -EP-.02), .042, ('#04090b', '#0f4248', '#2a8d91', TC))
    return s


def lampe(cam, l):
    x, y = cam.pt((.035*math.sin(cam.balance), 2.62, -.16)); k = cam.ech((0, 2.62, -.16)); s = cylindre(cam, (0, 2.74, 0), (0, 2.74, -.18), .022, ('#04090b', '#0f4248', TF))
    s += p(poly([(x-.20*k, y+.02*k), (x-.07*k, y-.13*k), (x+.07*k, y-.13*k), (x+.20*k, y+.02*k)]), '#0a1f23')+tr(f'M{x-.20*k:.1f} {y+.02*k:.1f}L{x-.07*k:.1f} {y-.13*k:.1f}', TF, .012*k)+el(round(x, 1), round(y+.03*k, 1), round(.10*k, 1), round(.055*k, 1), teinte('#0f4248', PA, l))
    return s


def ouverture(cam, dedans):
    """Le trou dans le mur : la pièce au fond, l'épaisseur du mur autour."""
    A, B = cam.pt((-W, H, MUR)), cam.pt((W, 0, MUR)); s = cam.face([(-W, 0, 0), (W, 0, 0), (W, H, 0), (-W, H, 0)], '#04090b')
    s += clip(cam_rect(cam, 0), clip(f'M{A[0]:.1f} {A[1]:.1f}H{B[0]:.1f}V{B[1]:.1f}H{A[0]:.1f}Z', dedans))
    s += cam.face([(-W, 0, 0), (-W, 0, MUR), (-W, H, MUR), (-W, H, 0)], TF)+cam.face([(W, 0, 0), (W, 0, MUR), (W, H, MUR), (W, H, 0)], '#2a9a9c')+cam.face([(-W, H, 0), (W, H, 0), (W, H, MUR), (-W, H, MUR)], '#0c363b')+cam.face([(-W, 0, 0), (W, 0, 0), (W, 0, MUR), (-W, 0, MUR)], TU)
    return s
def cam_rect(cam, z): return poly(cam.pol([(-W, 0, z), (W, 0, z), (W, H, z), (-W, H, z)]))
def chambranle(cam):
    s = ''; b = .15
    for x0, y0, x1, y1 in ((-W-b, 0, -W, H+b), (W, 0, W+b, H+b), (-W-b, H, W+b, H+b)): s += boite(cam, x0, y0, -.07, x1, y1, 0, '#4aa3a6', '#1c646a', '#0c363b', '#0c363b')
    s += cam.face([(-W-b, H+b, -.07), (W+b, H+b, -.07), (W+b, H+b-.02, -.071), (-W-b, H+b-.02, -.071)], '#6cc3c4')
    for y in np.arange(.2, 2.2, .33):
        for x in (-W-b/2, W+b/2): X, Y = cam.pt((x, y, -.075)); k = .02*cam.ech((x, y, 0)); s += el(round(X, 1), round(Y+.3*k, 1), round(k, 1), round(k, 1), '#04090b')+el(round(X, 1), round(Y, 1), round(.8*k, 1), round(.8*k, 1), '#4aa3a6')
    return s
