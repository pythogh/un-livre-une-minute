"""Le Horla p24, deux pistes : 1 = cadrage serré (tête et épaule en amorce, la glace pour sujet) ;
2 = le petit homme en pied devant l'armoire immense. Dans la glace : la chambre, la flamme, pas lui ; la brume."""
import sys, math
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.environ.get('RISO_OUTILS', os.path.join(os.getcwd(), 'outils')))
import horla_v2 as HV
R = HV.R
W, H = R.W, R.H
C1, C2, INK, PAPER, WHITE = R.C1, R.C2, R.INK, R.PAPER, R.WHITE
L0, L1, L2 = R.LW
N = 8
from shapely.geometry import Polygon
from shapely.ops import unary_union


def setup(gx0, gx1, gy0, gy1, fl, rf):
    HV.GX0, HV.GX1, HV.GY0, HV.GY1, HV.FL, HV.RF = gx0, gx1, gy0, gy1, fl, rf


def brume_at(k, cx, cy, s=1.0):
    p = R.Pen(60)
    p.raw(f'<clipPath id="gl2"><rect x="{HV.GX0}" y="{HV.GY0}" width="{HV.GX1 - HV.GX0}" height="{HV.GY1 - HV.GY0}"/></clipPath><g clip-path="url(#gl2)">')
    p.raw('<filter id="bm"><feGaussianBlur stdDeviation="16"/></filter>')
    for i in range(6):
        t = 2 * math.pi * (k / N) + i * 1.3
        x = cx + (70 * math.sin(t) + (i - 2.5) * 34) * s
        y = cy + (i - 2.5) * 70 * s - 30 * math.cos(t)
        p.raw(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{(130 + 20 * math.sin(t)) * s:.1f}" ry="{(40 + 8 * math.cos(t)) * s:.1f}" fill="{WHITE}" opacity="0.7" filter="url(#bm)"/>')
    for i in range(4):
        t = 2 * math.pi * (k / N) + i * 2.1
        y = cy - 140 * s + i * 100 * s
        R.trait(p, [(cx - 120 * s + 20 * math.sin(t), y), (cx - 40 * s, y - 40 * s + 15 * math.cos(t)), (cx + 40 * s, y + 10 * s), (cx + 120 * s + 20 * math.cos(t), y - 30 * s)], L1, WHITE)
    p.raw('</g>')
    return R.doc(p.svg(), 60, False, wob=1.5)


# ---------------------------------------------------------------- piste 1 : cadrage serré
def piste1():
    setup(250, 1000, 120, 1220, (280, 1000), (720, 760))
    bg = HV.decor()
    def homme(k):
        r = R.Pen(90)
        hx, hy = 150, 1180                      # la tête en amorce, coin inférieur gauche, coupée par le cadre
        head = Polygon(R.crom([(hx - 150, hy + 60), (hx - 156, hy - 60), (hx - 116, hy - 160), (hx, hy - 204), (hx + 116, hy - 160),
                               (hx + 156, hy - 60), (hx + 150, hy + 60), (hx + 110, hy + 160), (hx, hy + 200), (hx - 110, hy + 160), (hx - 150, hy + 60)], 8))
        ear = Polygon(R.ell(hx + 156, hy + 10, 18, 40, 14))
        shoulder = Polygon([(hx - 300, H + 40), (hx - 260, hy + 150), (hx + 60, hy + 140), (hx + 340, hy + 230), (hx + 420, H + 40)]).buffer(30).buffer(-30)
        g = unary_union([head.buffer(0), ear.buffer(0), shoulder.buffer(0)])
        d = R.poly(list(g.exterior.coords))
        r.raw(f'<path d="{d}" fill="{C2}" transform="translate(10,-5)"/><path d="{d}" fill="{INK}"/>')
        R.trait(r, [(hx - 20, hy - 196), (hx - 10, hy - 90)], L2, PAPER)
        R.trait(r, [(hx + 120, hy + 40), (hx + 112, hy + 120)], L2, C2)
        # la main et la bougie montent du bas du cadre (le bras est hors champ : aucun raccord à dessiner)
        x, y = HV.FL
        arm = R._sweep([(x + 150, H + 40), (x + 130, y + 330), (x + 104, y + 226)], [84, 72, 64, 58, 50])
        fist = R._mitten((x + 104, y + 226), (x + 130, y + 330), 150, "poing", -1)
        g2 = unary_union([arm, fist])
        r.raw(f'<path d="{R.poly(list(g2.exterior.coords))}" fill="{C2}" transform="translate(8,-4)"/><path d="{R.poly(list(g2.exterior.coords))}" fill="{INK}"/>')
        R.trait(r, [(x + 92, y + 330), (x + 160, y + 322)], L2, PAPER)       # le poignet de la chemise de nuit
        HV.bougie(r, x, y, 1.0, k)
        return R.sticker_doc(r.svg(), 91, 0, k=k, n=N, amp=0.2, pivot=(150, H))
    return [[bg, brume_at(k, 620, 820, 1.3), HV.reflet_bougie(k), HV.lueur(k), homme(k)] for k in range(N)]


# ---------------------------------------------------------------- piste 2 : petit homme en pied devant l'armoire immense
def piste2():
    setup(300, 880, 150, 1170, (628, 862), (680, 760))
    bg = HV.decor()
    def homme(k):
        r = R.Pen(95)
        P = dict(R.pose("de_dos"))
        P["bras_p"] = [(0.7, 6.42), (1.55, 5.8), (2.1, 6.3)]            # le bras droit replié, la bougie à hauteur d'épaule
        P["main_p"] = "poing"
        fig = R.Figure(P, 470, 1200, 560, flip=1, coat=True, sig=dict(manteau="long"))
        d = fig.path()
        r.raw(f'<path d="{d}" fill="{C2}" transform="translate(8,-3)"/><path d="{d}" fill="{INK}"/>')
        hx, hy = fig.T(P["tete"])
        R.trait(r, [(hx, hy - 34), (hx - 2, hy + 4)], L2 * 0.8, PAPER)
        wx, wy = fig.T(P["bras_p"][2])
        HV.bougie(r, wx - 50, wy - 150, 0.6, k)
        return R.sticker_doc(r.svg(), 96, 0, k=k, n=N, amp=0.2, pivot=(470, 1200))
    return [[bg, brume_at(k, 590, 900, 1.0), HV.reflet_bougie(k), HV.lueur(k), homme(k)] for k in range(N)]


if __name__ == "__main__":
    from render import make_plans
    from PIL import Image, ImageDraw, ImageFont
    out = "out"
    for name, fn in (("hp1", piste1), ("hp2", piste2)):
        fr = fn()
        make_plans({name: fr}, out, None)
        ims = [Image.open(f"{out}/{name}_full_{i}.png").convert("RGB").resize((540, 680)) for i in range(N)]
        ims[0].save(f"{out}/horla_{name}.gif", save_all=True, append_images=ims[1:], duration=125, loop=0)
    font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 26)
    S = Image.new("RGB", (1220, 800), "white"); d = ImageDraw.Draw(S)
    for i, (n_, t) in enumerate((("hp1", "1. Cadrage serré"), ("hp2", "2. Petit homme, armoire immense"))):
        d.text((i * 620 + 6, 8), t, fill="black", font=font)
        S.paste(Image.open(f"{out}/{n_}_full_0.png").convert("RGB").resize((600, 755)), (i * 620, 44))
    S.save(f"{out}/horla_pistes.jpg", quality=87)
