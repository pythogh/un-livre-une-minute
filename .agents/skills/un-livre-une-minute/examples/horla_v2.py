"""Le Horla p24, moteur v2.1 : « Un soir, devant sa glace… » Le narrateur de dos, en silhouette, lève sa bougie devant
l'armoire à glace. Dans la glace : la chambre, la flamme, mais pas lui — à sa place, une brume pâle qui dérive (la trace
du Horla, jamais dessiné). Une seule lumière : la bougie."""
import sys, math
import os; sys.path.insert(0, os.environ.get('RISO_OUTILS', os.path.join(os.getcwd(), 'outils')))
import riso as R
R.use_palette(c1="#7b3fe4", c2="#7fd6c2", shadow="#000000")
W, H = R.W, R.H
C1, C2, INK, PAPER, WHITE = R.C1, R.C2, R.INK, R.PAPER, R.WHITE
L0, L1, L2 = R.LW
N = 8
GX0, GX1, GY0, GY1 = 330, 870, 190, 1130          # la glace
FL = (700, 700)                                    # la flamme qu'il tient
RF = (600, 640)                                    # son reflet dans la glace


def flick(k):
    return 1 + 0.06 * math.sin(k * 2.1) + 0.03 * math.sin(k * 4.7)


def tenture(b):
    b.raw(f'''<defs><pattern id="tent" width="64" height="64" patternUnits="userSpaceOnUse"><rect width="64" height="64" fill="{C1}"/>
      <path d="M32,20 q6,6 0,12 q-6,-6 0,-12 M26,26 q6,-6 12,0 q-6,6 -12,0" fill="{C2}"/><circle cx="32" cy="58" r="2.5" fill="{C2}"/></pattern></defs>''')


def decor():
    R.use_finish("brouillon")
    b = R.Pen(1); b.raw(R.paper_rect()); tenture(b)
    b.raw(f'<rect width="{W}" height="1150" fill="url(#tent)" filter="url(#spk)"/>')
    R.forme(b, [(-10, 1150), (W + 10, 1150), (W + 10, H + 10), (-10, H + 10)], C1, L1, n=1)          # parquet
    for y in (1200, 1260, 1320):
        R.trait(b, [(-10, y), (W + 10, y + 6)], L2)
    # l'armoire à glace : corps noir, fronton chantourné, pieds, filets
    R.forme(b, [(GX0 - 80, 140), (GX1 + 80, 140), (GX1 + 80, 1190), (GX0 - 80, 1190)], INK, L1, n=1)
    b.raw(f'<path d="{R.lisse([(GX0 - 110, 150), (GX0 - 80, 80), (GX0 + 60, 100), ((GX0 + GX1) / 2, 30), (GX1 - 60, 100), (GX1 + 80, 80), (GX1 + 110, 150)], n=6)}" fill="{INK}"/>')
    R.forme(b, R.ell((GX0 + GX1) / 2, 90, 40, 24, 16), None, L2, ink=C2)
    for x in (GX0 - 50, GX1 + 50):
        R.trait(b, [(x, 180), (x, 1150)], L2, C2)
        R.forme(b, [(x - 16, 1190), (x + 16, 1190), (x + 10, 1230), (x - 10, 1230)], INK, 0, n=1)
    # la glace : la chambre reflétée (tenture pâlie, fenêtre et lune, lit), sans lui
    R.forme(b, [(GX0, GY0), (GX1, GY0), (GX1, GY1), (GX0, GY1)], PAPER, 0, n=1)
    b.raw(f'<clipPath id="gl"><rect x="{GX0}" y="{GY0}" width="{GX1 - GX0}" height="{GY1 - GY0}"/></clipPath><g clip-path="url(#gl)">')
    b.raw(f'<rect x="{GX0}" y="{GY0}" width="{GX1 - GX0}" height="{GY1 - GY0}" fill="url(#tent)" opacity="0.35"/>')
    b.raw(f'<rect x="{GX0}" y="{GY0}" width="{GX1 - GX0}" height="{GY1 - GY0}" fill="{C2}" opacity="0.45"/>')
    R.forme(b, [(GX0 + 40, 260), (GX0 + 200, 252), (GX0 + 200, 500), (GX0 + 40, 508)], INK, L2, n=1)       # la fenêtre reflétée
    b.raw(f'<path d="{R.lisse([(GX0 + 150, 290), (GX0 + 168, 316), (GX0 + 166, 350), (GX0 + 150, 372), (GX0 + 158, 330)], n=6)}" fill="{C2}"/>')
    R.trait(b, [(GX0 + 120, 256), (GX0 + 120, 504)], L2, PAPER); R.trait(b, [(GX0 + 42, 380), (GX0 + 198, 376)], L2, PAPER)
    R.forme(b, [(GX0 + 260, 900), (GX1 + 10, 880), (GX1 + 10, 1060), (GX0 + 260, 1080)], C1, L2, n=1)       # le lit reflété
    R.forme(b, [(GX0 + 270, 860), (GX0 + 420, 850), (GX0 + 430, 905), (GX0 + 270, 915)], PAPER, L2, n=4)    # l'oreiller
    b.raw('</g>')
    R.forme(b, [(GX0, GY0), (GX1, GY0), (GX1, GY1), (GX0, GY1)], None, L1, n=1)
    R.trait(b, [(GX0 + 16, GY0 + 16), (GX1 - 16, GY0 + 16), (GX1 - 16, GY1 - 16), (GX0 + 16, GY1 - 16), (GX0 + 16, GY0 + 16)], L2, WHITE, n=1)
    # à gauche : une chaise, son habit jeté dessus
    R.forme(b, [(40, 940), (220, 940), (220, 970), (40, 970)], C2, L1, n=1)
    for x in (52, 208):
        R.trait(b, [(x, 970), (x + 4, 1170)], L1)
    R.trait(b, [(46, 940), (30, 680)], L1); R.trait(b, [(214, 940), (200, 680)], L1); R.trait(b, [(30, 700), (200, 700)], L1)
    R.forme(b, [(20, 690), (150, 700), (170, 840), (140, 1000), (90, 990), (60, 880)], INK, L1, n=6)
    # la nuit : la chambre s'enfonce dans l'ombre, la bougie garde son rond de papier
    m = R.Reserve("halo", 3); m.disc(FL[0], FL[1], 300, soft=240); m.disc(RF[0], RF[1], 120, soft=90)
    b.raw(m.defs()); b.raw(m.open())
    R.dot_ramp(b, -10, -10, W + 10, H + 10, INK, 3.2, 2.6, 9, 30, 0.85)
    b.raw(m.close())
    b.raw(R.toile(0.4, 5)); b.raw(R.gaufrage(0.55, 7))
    out = R.doc(b.svg(), 1, False, wob=3.5)
    R.use_finish("propre"); R.STK_R = 10
    return out


def brume(k):
    """Calque animé : la brume pâle, à sa place dans la glace, qui dérive (la trace du Horla)."""
    p = R.Pen(60)
    p.raw(f'<clipPath id="gl2"><rect x="{GX0}" y="{GY0}" width="{GX1 - GX0}" height="{GY1 - GY0}"/></clipPath><g clip-path="url(#gl2)">')
    p.raw('<filter id="bm"><feGaussianBlur stdDeviation="14"/></filter>')
    for i in range(5):
        t = 2 * math.pi * (k / N) + i * 1.3
        x = 520 + 70 * math.sin(t) + (i - 2) * 30
        y = 760 + i * 60 - 30 * math.cos(t)
        p.raw(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{120 + 20 * math.sin(t):.1f}" ry="{36 + 8 * math.cos(t):.1f}" fill="{WHITE}" opacity="0.7" filter="url(#bm)"/>')
    for i in range(3):   # volutes nettes, en traits blancs
        t = 2 * math.pi * (k / N) + i * 2.1
        y = 720 + i * 110
        R.trait(p, [(420 + 20 * math.sin(t), y), (500, y - 40 + 15 * math.cos(t)), (580, y + 10), (660 + 20 * math.cos(t), y - 30)], L1, WHITE)
    p.raw('</g>')
    return R.doc(p.svg(), 60, False, wob=1.5)


def lueur(k):
    p = R.Pen(70)
    f = flick(k)
    p.raw('<filter id="lb"><feGaussianBlur stdDeviation="30"/></filter>')
    for (x, y), r in ((FL, 1.0), (RF, 0.6)):
        p.raw(f'<circle cx="{x}" cy="{y}" r="{220 * r * f:.1f}" fill="{C2}" opacity="0.3" filter="url(#lb)"/>')
        p.raw(f'<circle cx="{x}" cy="{y}" r="{110 * r * f:.1f}" fill="{WHITE}" opacity="0.5" filter="url(#lb)"/>')
    return R.doc(p.svg(), 70, False, wob=0)


def bougie(p, x, y, s, k):
    f = flick(k)
    R.forme(p, R.ell(x, y + 196 * s, 78 * s, 18 * s, 18), C1, L1)
    R.forme(p, R.ell(x + 96 * s, y + 192 * s, 22 * s, 16 * s, 12), None, L1)
    R.forme(p, [(x - 16 * s, y + 190 * s), (x + 16 * s, y + 190 * s), (x + 14 * s, y + 52 * s), (x - 14 * s, y + 52 * s)], PAPER, L1, n=1)
    lean = 6 * math.sin(k * 1.7)
    R.forme(p, [(x + lean * s, y - 30 * s * f), (x + 18 * s, y + 18 * s), (x, y + 46 * s), (x - 18 * s, y + 18 * s)], WHITE, L2, n=6)
    R.forme(p, [(x + lean * 0.5 * s, y), (x + 7 * s, y + 22 * s), (x, y + 34 * s), (x - 7 * s, y + 22 * s)], C2, 0, n=6)


def reflet_bougie(k):
    p = R.Pen(80)
    bougie(p, RF[0], RF[1], 0.6, k)
    return R.doc(p.svg(), 80, False, wob=0.4)


def narrateur(k):
    """De dos, en silhouette d'un seul tenant (tête, corps, bras levé et main fusionnés) : la bougie éclaire son flanc
    droit d'un liseré vert d'eau (volume en contre-jour), plis du dos en lignes blanches."""
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    r = R.Pen(90)
    x0 = 320
    body = Polygon(R.crom([(x0 - 40, 800), (x0 + 40, 800), (x0 + 64, 846), (x0 + 180, 880), (x0 + 236, 960), (x0 + 250, H + 30),
                           (x0 - 260, H + 30), (x0 - 250, 960), (x0 - 200, 880), (x0 - 70, 846), (x0 - 40, 800)], 8))
    head = Polygon(R.crom([(x0 - 74, 740), (x0 - 78, 680), (x0 - 58, 628), (x0, 606), (x0 + 58, 628), (x0 + 78, 680), (x0 + 74, 740),
                           (x0 + 56, 790), (x0, 812), (x0 - 56, 790), (x0 - 74, 740)], 8))
    ears = [Polygon(R.ell(x0 + sx * 76, 726, 9, 20, 14)) for sx in (-1, 1)]
    ring = (FL[0] + 96, FL[1] + 192)
    arm = R._sweep([(x0 + 150, 872), (x0 + 300, 990), (ring[0] - 14, ring[1] + 18)], [62, 48, 38, 34, 24])
    fist = R._mitten((ring[0] - 14, ring[1] + 18), (x0 + 300, 990), 105, "poing", 1)
    g = unary_union([body, head, arm, fist] + ears).buffer(6).buffer(-6)
    d = R.poly(list(g.exterior.coords))
    r.raw(f'<path d="{d}" fill="{C2}" transform="translate(10,-5)"/>')      # le liseré de lumière côté bougie
    r.raw(f'<path d="{d}" fill="{INK}"/>')
    R.trait(r, [(x0, 612), (x0 - 4, 690)], L2, PAPER)                        # la raie
    for sx in (-1, 1):
        R.trait(r, [(x0 + sx * 66, 742), (x0 + sx * 62, 792)], L2, C2)       # favoris
    R.trait(r, [(x0 - 130, 870), (x0, 846), (x0 + 130, 870)], L2, PAPER)     # col de la robe de chambre
    R.trait(r, [(x0 - 120, 940), (x0 - 60, 1010), (x0 - 70, 1300)], L2, PAPER)   # plis du dos
    R.trait(r, [(x0 + 60, 960), (x0 + 90, 1060), (x0 + 80, 1300)], L2, PAPER)
    R.trait(r, [(x0 + 210, 940), (x0 + 300, 1000), (ring[0] - 30, ring[1] + 30)], L2, PAPER)   # le pli de la manche
    bougie(r, FL[0], FL[1], 1.0, k)
    return R.sticker_doc(r.svg(), 91, -1, k=k, n=N, pivot=(x0, H), shadow=(14, 18, 10, 0.4))


if __name__ == "__main__":
    import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.environ.get('RISO_OUTILS', os.path.join(os.getcwd(), 'outils')))
    from render import make_plans
    from PIL import Image
    bg = decor()
    frames = [[bg, brume(k), reflet_bougie(k), lueur(k), narrateur(k)] for k in range(N)]
    make_plans({"h24": frames}, "out", None)
    ims = [Image.open(f"out/h24_full_{i}.png").convert("RGB").resize((540, 680)) for i in range(N)]
    ims[0].save("out/horla_v2.gif", save_all=True, append_images=ims[1:], duration=125, loop=0)
