"""Rhinocéros p11, moteur v2.2 : « À la table d'à côté, un logicien démontre : »
Le Logicien de face en gros plan (tête travaillée, registre comique) à la terrasse ; derrière lui, le Vieux Monsieur en
silhouette de profil qui écoute ; sur la table, un chat — l'objet du syllogisme — dont la queue bat."""
import sys, math
import os; sys.path.insert(0, os.environ.get('RISO_OUTILS', os.path.join(os.getcwd(), 'outils')))
import riso as R
R.use_palette(c1="#b8321e", c2="#e3db1c", shadow="#2b1809")
W, H = R.W, R.H
C1, C2, INK, PAPER, WHITE = R.C1, R.C2, R.INK, R.PAPER, R.WHITE
L0, L1, L2 = R.LW
N = 8
TY = 1120


def decor():
    R.use_finish("brouillon")
    b = R.Pen(1); b.raw(R.paper_rect())
    b.raw(f'<rect width="{W}" height="{TY}" fill="url(#dots1)" opacity="0.8"/>')                 # façade crépie
    # le clocher au loin, entre deux toits ; l'horloge
    R.forme(b, [(860, 640), (860, 250), (930, 160), (1000, 250), (1000, 640)], PAPER, L1, n=1)
    R.forme(b, R.ell(930, 330, 40, 40, 20), PAPER, L1)
    R.trait(b, [(930, 330), (930, 302)], L2); R.trait(b, [(930, 330), (948, 340)], L2)
    # fenêtres à volets
    for x in (60, 330):
        R.forme(b, [(x, 340), (x + 150, 340), (x + 150, 600), (x, 600)], INK, L1, n=1)
        for sx in (-1, 1):
            xx = x - 50 if sx < 0 else x + 150
            R.forme(b, [(xx, 340), (xx + 50, 340), (xx + 50, 600), (xx, 600)], C1, L1, n=1)   # volets brique (le jaune = la rhinocérite)
            for y in range(360, 600, 26):
                R.trait(b, [(xx + 6, y), (xx + 44, y)], L2 * 0.7, n=1)
    # l'enseigne de l'épicerie
    R.forme(b, [(560, 380), (800, 380), (800, 470), (560, 470)], PAPER, L1, n=1)
    b.text(680, 438, "ÉPICERIE", 38, "Liberation Serif, serif", 700, anchor="middle", spacing=3)
    # le store rayé de la terrasse
    R.forme(b, [(-10, 640), (W + 10, 640), (W + 10, 700), (-10, 700)], C1, L1, n=1)
    for x in range(0, W, 80):
        R.forme(b, [(x, 640), (x + 40, 640), (x + 40, 700), (x, 700)], PAPER, 0, n=1)
    # mur bas de la terrasse et pavés
    R.forme(b, [(-10, 700), (W + 10, 700), (W + 10, TY), (-10, TY)], PAPER, L1, n=1)
    b.raw(f'<rect y="700" width="{W}" height="{TY - 700}" fill="url(#hatch1)" opacity="0.4"/>')
    for k, y in enumerate(range(TY + 20, H, 44)):
        for x in range((k % 2) * 36, W + 40, 72):
            R.forme(b, R.ell(x, y, 30, 14, 10), None, L2 * 0.8)
    b.raw(R.toile(0.4, 5)); b.raw(R.gaufrage(0.55, 7))
    out = R.doc(b.svg(), 1, False, wob=3.5)
    R.use_finish("propre"); R.STK_R = 10
    return out


def frange(k):
    """Calque animé : la frange du store qui bat au vent."""
    p = R.Pen(5)
    for x in range(0, W, 40):
        a = 6 * math.sin(2 * math.pi * k / N + x * 0.02)
        col = PAPER if (x // 40) % 2 else C1
        R.forme(p, [(x, 700), (x + 40, 700), (x + 20 + a, 760)], col, L2, n=1)
    return R.doc(p.svg(), 5, False, wob=0.5)


def vieux():
    """Le Vieux Monsieur, en silhouette de profil, à la table voisine : rond, chapeau melon, canne."""
    v = R.Pen(10)
    fig = R.Figure(R.pose("assis_accoude"), 860, TY, 640, flip=-1, coat=True, hat="melon", sig=dict(carrure=1.3, voute=10, moustache=True))
    d = fig.path()
    v.raw(f'<path d="{d}" fill="{C1}" transform="translate(10,5)"/><path d="{d}" fill="{INK}"/>')
    R.trait(v, [(720, 1110), (700, 840)], L1 * 1.6)                                   # la canne
    R.forme(v, R.ell(700, 836, 22, 12, 12), INK, 0)
    return R.sticker_doc(v.svg(), 11, 0)


def logicien():
    """De face, en gros plan, coupé par la table : canotier, lorgnon, bouc ; il lève la main ouverte pour démontrer."""
    f = R.Pen(20)
    P = dict(R.pose("face"))
    P["bras_p"] = [(0.7, 6.42), (1.6, 5.6), (1.5, 7.0)]; P["main_p"] = "ouverte"
    u = 1300 / 8
    fig = R.Figure(P, 400, TY + 3.2 * u, 1300, flip=-1, sleeve=True, head=False)
    hx, hy = fig.T(P["tete"]); s = u * 1.5 / 300; cy = hy - 0.5 * u
    R.visage(f, hx, cy, s, neck_to=fig.T(P["cou"])[1] + 0.4 * u, incline=-4,
             forme="long", yeux="rond", regard=(12, -6), sourcils="leves", nez="long", bouche="aucune", barbe="bouc",
             accessoire="lorgnon", chapeau="canotier", cheveux="court", joues=None)
    g = R.Pen(21)
    def T(pts):
        a = math.radians(-4)
        return [(hx + x * s * math.cos(a) - (y - 200) * s * math.sin(a), cy + 200 * s + x * s * math.sin(a) + (y - 200) * s * math.cos(a)) for x, y in pts]
    R.trait(g, T([(-40, 110), (-10, 122), (30, 108), (44, 98)]), L2)            # sourire satisfait, en coin
    R.trait(g, T([(44, 98), (54, 104)]), L2)
    R.trait(g, T([(-90, 20), (-74, 40)]), L2 * 0.8); R.trait(g, T([(90, 20), (74, 40)]), L2 * 0.8)   # pommettes
    R.trait(g, T([(-30, -170), (0, -176), (30, -170)]), L2 * 0.8)               # front plissé de savant
    fig.draw(f, "trait", fill=INK, skin=PAPER, collar=True, tie=C1)
    f.raw(g.svg())
    cx_, cy_ = fig.T(P["cou"])
    R.forme(f, [(cx_ - 0.34 * u, cy_ + 0.5 * u), (cx_ + 0.34 * u, cy_ + 0.5 * u), (cx_ + 0.3 * u, cy_ + 2.2 * u), (cx_ - 0.3 * u, cy_ + 2.2 * u)], "url(#hatch1)", L1, n=1)   # gilet (pas de jaune : il n a pas encore cédé)
    R.trait(f, [(cx_ - 0.1 * u, cy_ + 1.2 * u), (cx_ + 0.2 * u, cy_ + 1.4 * u), (cx_ + 0.3 * u, cy_ + 1.3 * u)], L2)   # chaîne de montre
    body = f'<clipPath id="tb"><rect width="{W}" height="{TY + 30}"/></clipPath><g clip-path="url(#tb)">{f.svg()}</g>'
    return R.sticker_doc(body, 22, -1)


def table():
    t = R.Pen(30)
    R.forme(t, R.ell(540, TY + 40, 620, 110, 40), PAPER, L0)
    t.raw(f'<path d="{R.lisse(R.ell(540, TY + 50, 590, 90, 40))}" fill="url(#hatch1)" opacity="0.4"/>')
    for gx, full in ((640, True), (760, False)):
        R.forme(t, [(gx - 34, TY - 120), (gx + 34, TY - 120), (gx + 26, TY + 10), (gx - 26, TY + 10)], None, L1, n=1)
        if full:
            R.forme(t, [(gx - 31, TY - 70), (gx + 31, TY - 70), (gx + 25, TY + 6), (gx - 25, TY + 6)], C1, 0, n=1)
        R.reflet(t, [(gx + 16, TY - 110), (gx + 12, TY - 10)], L2)
    return R.sticker_doc(t.svg(), 31, 0)


def chat(k):
    """Le chat du syllogisme, assis sur la table, dos à nous : sa queue bat."""
    c = R.Pen(40)
    x, y = 900, TY + 20
    body = [(x - 60, y), (x - 70, y - 90), (x - 40, y - 150), (x - 46, y - 200), (x - 20, y - 230), (x - 30, y - 270), (x - 6, y - 250),
            (x + 6, y - 250), (x + 30, y - 270), (x + 20, y - 230), (x + 46, y - 200), (x + 40, y - 150), (x + 70, y - 90), (x + 60, y)]
    R.forme(c, body, INK, L1, n=6)
    a = 2 * math.pi * k / N
    tail = [(x + 50, y - 10), (x + 110, y - 20 + 10 * math.sin(a)), (x + 140 + 20 * math.sin(a), y - 90), (x + 120 + 30 * math.sin(a), y - 150)]
    c.raw(f'<path d="{R.taper_d(tail, 30, "end")}" fill="{INK}"/>')
    return R.sticker_doc(c.svg(), 41, 0, k=k, n=N, amp=0.2, pivot=(x, y))


if __name__ == "__main__":
    import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.environ.get('RISO_OUTILS', os.path.join(os.getcwd(), 'outils')))
    from render import make_plans
    from PIL import Image
    bg, vm, lg, tb = decor(), vieux(), logicien(), table()
    frames = [[bg, frange(k), vm, lg, tb, chat(k)] for k in range(N)]
    make_plans({"r11": frames}, "out", None)
    ims = [Image.open(f"out/r11_full_{i}.png").convert("RGB").resize((540, 680)) for i in range(N)]
    ims[0].save("out/rhino_v2.gif", save_all=True, append_images=ims[1:], duration=125, loop=0)
