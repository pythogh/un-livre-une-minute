"""EXEMPLE DE RÉFÉRENCE DU STYLE V2 — Camus p24 (le procureur), méthode finale : tête de face travaillée (caractère), décor détaillé (finition propre), sticker accentué."""
import sys, math
import os; sys.path.insert(0, os.environ.get('RISO_OUTILS', os.path.join(os.getcwd(), 'outils')))
import riso as R
R.use_palette(c1="#ffb612", c2="#1f6fc4", shadow="#14203a"); R.use_finish("propre")
R.STK_R = 15                                   # sticker accentué
W, H = R.W, R.H
C1, C2, INK, PAPER, WHITE = R.C1, R.C2, R.INK, R.PAPER, R.WHITE
L0, L1, L2 = R.LW

def decor():
    b = R.Pen(1); b.raw(R.paper_rect())
    b.raw(f'<rect width="{W}" height="640" fill="url(#dots2)" opacity="0.35"/>')
    # trois hautes fenêtres : chambranle, stores jaunes à lames, cordon ; la lumière tombe en biais sur le mur
    for x in (40, 400, 760):
        R.lumiere(b, [(x + 20, 640), (x + 260, 640), (x + 420, 1080), (x + 160, 1080)], WHITE, 0.45, 18)
        R.forme(b, [(x - 14, 76), (x + 294, 76), (x + 294, 644), (x - 14, 644)], PAPER, L1, n=1)
        R.forme(b, [(x, 92), (x + 280, 92), (x + 280, 628), (x, 628)], C1, L2, n=1)
        for y in range(116, 620, 26):
            R.trait(b, [(x + 4, y), (x + 276, y)], L2 * 0.8, n=1)
        R.reflet(b, [(x + 30, 130), (x + 30, 300)], L2 * 1.2)
        R.trait(b, [(x + 250, 92), (x + 250, 520)], L2 * 0.7, n=1); R.forme(b, R.ell(x + 250, 530, 9, 14, 12), C2, L2 * 0.8)
    # plafond : corniche à denticules, deux ventilateurs, horloge
    R.forme(b, [(-10, -10), (W + 10, -10), (W + 10, 54), (-10, 54)], PAPER, L1, n=1)
    for x in range(0, W, 36):
        R.forme(b, [(x + 6, 54), (x + 26, 54), (x + 26, 68), (x + 6, 68)], PAPER, L2 * 0.7, n=1)
    R.forme(b, R.ell(580, 34, 34, 34, 30), PAPER, L1)
    for k in range(12):
        a = math.radians(k * 30); R.trait(b, [(580 + math.cos(a) * 24, 34 + math.sin(a) * 24), (580 + math.cos(a) * 30, 34 + math.sin(a) * 30)], L2 * 0.7, n=1)
    R.trait(b, [(580, 34), (580, 14)], L2, n=1); R.trait(b, [(580, 34), (594, 40)], L2, n=1)
    # boiseries bleues : panneaux à double moulure, ombre en trame sous la cimaise
    R.forme(b, [(-10, 640), (W + 10, 640), (W + 10, H + 10), (-10, H + 10)], C2, L1, n=1)
    b.raw(f'<rect y="640" width="{W}" height="{H - 640}" fill="url(#hatch2)" opacity="0.5"/>')
    R.forme(b, [(-10, 636), (W + 10, 636), (W + 10, 660), (-10, 660)], PAPER, L1, n=1)
    R.ombre_trame(b, R.poly([(-10, 660), (W + 10, 660), (W + 10, 720), (-10, 720)]), 0, 660, W, 720, INK, 3.0, 0.3, 9)
    R.forme(b, [(-10, 860), (W + 10, 860), (W + 10, 896), (-10, 896)], PAPER, L1, n=1)
    for x in range(20, W, 60):
        R.forme(b, [(x, 896), (x + 14, 896), (x + 14, 1000), (x, 1000)], PAPER, L2 * 0.8, n=1)
    # la tribune de l'accusation au premier plan, le dossier posé dessus
    R.forme(b, [(-10, 1180), (W + 10, 1180), (W + 10, H + 10), (-10, H + 10)], PAPER, L1, n=1)
    b.raw(f'<rect y="1180" width="{W}" height="{H - 1180}" fill="url(#hatch1)" opacity="0.5"/>')
    b.raw(R.toile(0.22, 3))
    return R.doc(b.svg(), 1, False, wob=0.4)

def ventilos(k, n):
    """Calque animé : les deux ventilateurs tournent (un tour de pale par boucle)."""
    v = R.Pen(40 + k)
    for x in (220, 860):
        R.trait(v, [(x, 0), (x, 52)], L1, n=1)
        ang = 360 / n * k / 2
        for s in range(4):
            a_ = math.radians(ang + s * 90)
            ca, sa = math.cos(a_), math.sin(a_)
            blade = [(x + ca * 20, 60 + sa * 20 * 0.25), (x + ca * 150 - sa * 22, 60 + (sa * 150 + ca * 22) * 0.25),
                     (x + ca * 150 + sa * 22, 60 + (sa * 150 - ca * 22) * 0.25)]
            R.forme(v, blade, PAPER, L2, n=3)
        R.forme(v, R.ell(x, 58, 20, 13, 14), INK, 0)
    return R.doc(v.svg(), 40 + k, False, wob=0.3)


def jures(k):
    """Calque animé : le rang de jurés frémit (graine différente à chaque image, petits mouvements de tête)."""
    b = R.Pen(60)
    import random as _r
    rr = _r.Random(k)
    for j, x in enumerate(range(70, 1060, 118)):
        dy = rr.uniform(-4, 4); dx = rr.uniform(-3, 3)
        b.raw(f'<g transform="translate({dx:.1f},{dy:.1f})">')
        b.raw(f'<path d="{R.lisse(R.ell(x, 770, 38, 46, 20))}" fill="{INK}"/>')
        b.raw(f'<path d="{R.lisse([(x - 66, 870), (x - 50, 812), (x, 800), (x + 50, 812), (x + 66, 870)])}" fill="{INK}"/>')
        if j % 3 == 0:
            b.raw(f'<path d="{R.lisse(R.ell(x, 728, 62, 11, 16))}" fill="{INK}"/><path d="{R.lisse([(x - 36, 728), (x - 32, 694), (x + 32, 694), (x + 36, 728)], n=4)}" fill="{INK}"/>')
        elif j % 3 == 1:
            R.forme(b, [(x - 58, 724), (x + 58, 724), (x + 58, 732), (x - 58, 732)], PAPER, L2 * 0.8, n=1)
            R.forme(b, [(x - 34, 724), (x - 32, 700), (x + 32, 700), (x + 34, 724)], "url(#hatch1)", L2 * 0.8, n=1)
        b.raw('</g>')
    return R.sticker_doc(b.svg(), 70 + k * 13, 0, shadow=(6, 8, 5, 0.25))


def poussiere(k):
    """Calque animé : grains de poussière qui dérivent dans les rais de lumière."""
    p = R.Pen(80)
    import random as _r
    rr = _r.Random(5)
    for i in range(40):
        x0, y0 = rr.uniform(80, 1100), rr.uniform(660, 1060)
        x, y = x0 + k * 4 + math.sin(i + k) * 3, y0 - k * 6 % 60
        p.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr.uniform(1.5, 3.2):.1f}" fill="{WHITE}" opacity="0.8"/>')
    return R.doc(p.svg(), 80, False, wob=0)


def procureur():
    f = R.Pen(2)
    P = dict(R.pose("face")); P["bras_p"] = [(0.7, 6.42), (1.7, 6.0), (2.55, 6.45)]
    u = 1500 / 8
    fig = R.Figure(P, 640, 760 + 6.75 * 1500 / 8, 1500, flip=-1, sleeve=True, head=False)
    hx, hy = fig.T(P["tete"]); s = u * 1.6 / 300; cy = hy - 0.5 * u
    R.visage(f, hx, cy, s, neck_to=fig.T(P["cou"])[1] + 0.4 * u, forme="carre", yeux="amande", regard=(-12, 0),
             sourcils="epais", nez="busque", bouche="aucune", cheveux="chauve", age=("rides",), joues="trame")
    # caractère : bajoues, double menton, pattes d'oie, poches sous les yeux, veine de colère, poils de sourcils
    g = R.Pen(3); lw = L2 / s
    def T(pts): return [(hx + x * s, cy + y * s) for x, y in pts]
    for sx in (-1, 1):
        R.trait(g, T([(sx * 112, 70), (sx * 132, 120), (sx * 112, 160)]), L2)
        R.trait(g, T([(sx * 98, -30), (sx * 118, -18)]), L2 * 0.8); R.trait(g, T([(sx * 98, -16), (sx * 116, -2)]), L2 * 0.8)
        R.trait(g, T([(sx * 80, 2), (sx * 58, 10), (sx * 36, 4)]), L2 * 0.8)
        for k in range(4):
            R.trait(g, T([(sx * (30 + k * 18), -86 - k * 2), (sx * (38 + k * 18), -100 - k * 2)]), L2 * 0.7)
    mouth = T([(-62, 104), (-30, 96), (0, 100), (30, 96), (62, 104), (48, 142), (0, 160), (-48, 142)])
    R.forme(g, mouth, INK, L2, n=6)
    R.forme(g, T([(-52, 106), (0, 104), (52, 106), (46, 118), (0, 116), (-46, 118)]), WHITE, 0, n=4)   # dents du haut
    R.trait(g, T([(-74, 92), (-62, 104)]), L2); R.trait(g, T([(74, 92), (62, 104)]), L2)                  # commissures
    R.trait(g, T([(-56, 200), (0, 214), (56, 200)]), L2)
    R.trait(g, T([(-60, -150), (-48, -130), (-56, -112)]), L2 * 0.9, C2)
    fig.draw(f, "trait", fill=INK, skin=PAPER)
    f.raw(g.svg())
    # grande manche de robe : elle pend sous l'avant-bras (volume, plis), poignet de chemise blanc
    ex, ey = fig.T(P["bras_p"][1]); wx, wy = fig.T(P["bras_p"][2])
    dx = ex - wx
    sleeve = [(ex + 10, ey - 10), (wx + dx * 0.12, wy + 4), (wx + dx * 0.22, wy + 120), (wx + dx * 0.6, wy + 175), (ex + 20, ey + 150)]
    R.forme(f, sleeve, INK, fig.lw(), n=6)
    R.trait(f, [(wx + dx * 0.3, wy + 40), (wx + dx * 0.4, wy + 140)], L2, PAPER)
    R.trait(f, [(wx + dx * 0.55, wy + 40), (wx + dx * 0.65, wy + 150)], L2, PAPER)
    R.forme(f, [(wx + dx * 0.1, wy - 34), (wx + dx * 0.16, wy - 34), (wx + dx * 0.16, wy + 30), (wx + dx * 0.1, wy + 30)], PAPER, L1, n=1)   # poignet de chemise
    cx_, cy_ = fig.T(P["cou"])
    # rabat blanc et épitoge d'hermine sur l'épaule
    for sx in (-1, 1):
        R.forme(f, [(cx_ + sx * 4, cy_ + 16), (cx_ + sx * 34, cy_ + 16), (cx_ + sx * 40, cy_ + 156), (cx_ + sx * 8, cy_ + 160)], PAPER, L1, n=1)
    ep = [(cx_ + 140, cy_ + 40), (cx_ + 200, cy_ + 60), (cx_ + 196, cy_ + 420), (cx_ + 150, cy_ + 420)]
    R.forme(f, ep, PAPER, L1, n=1)
    for k in range(7):
        y = cy_ + 80 + k * 46; x = cx_ + 164 + (k % 2) * 16
        R.forme(f, [(x - 6, y), (x + 6, y), (x + 3, y + 24), (x - 3, y + 24)], INK, 0, n=3)
    R.forme(f, [(cx_ + 146, cy_ + 420), (cx_ + 200, cy_ + 420), (cx_ + 204, cy_ + 450), (cx_ + 142, cy_ + 450)], C1, L1, n=1)
    t = R.Pen(4)   # le dossier, posé sur la tribune (devant lui)
    R.forme(t, [(690, 1150), (1000, 1136), (1010, 1206), (698, 1210)], PAPER, L1, n=1)
    t.text(850, 1184, "AFFAIRE MEURSAULT", 22, family="Liberation Sans, sans-serif", weight=700, anchor="middle", rotate=-2)
    R._dossier = R.sticker_doc(t.svg(), 6, 0)
    return R.sticker_doc(f.svg(), 5, -1, shadow=(14, 18, 10, 0.38))

if __name__ == "__main__":
    from render import make_plans
    from PIL import Image
    pr = procureur(); bg = decor(); ds = R._dossier
    N = 6
    frames = [[bg, ventilos(k, N), jures(k), poussiere(k), pr, ds] for k in range(N)]
    make_plans({"pv3": frames}, "out", None)   # 6 images en boucle
    ims = [Image.open(f"out/pv3_full_{k}.png").convert("RGB").resize((540, 680)) for k in range(N)]
    ims[0].save("out/procureur_anime.gif", save_all=True, append_images=ims[1:] * 1, duration=125, loop=0)
