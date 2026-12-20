"""Crime et châtiment p24 — trois compositions, style v2, décor enrichi et vivant.
A : Sonia de face (cadrée à la poitrine), Raskolnikov de dos au premier plan.
B : Sonia de dos au premier plan, Raskolnikov de face (visage coupé).
C : leurs deux profils en silhouettes découpées, face à face autour de la bougie ; leurs ombres immenses au mur."""
import sys, math
import os; sys.path.insert(0, os.environ.get('RISO_OUTILS', os.path.join(os.getcwd(), 'outils')))
import riso as R
R.use_palette(c1="#d0142c", c2="#c9a227", shadow="#2a0a0e"); R.use_finish("propre")
R.STK_R = 10
W, H = R.W, R.H
C1, C2, INK, PAPER, WHITE = R.C1, R.C2, R.INK, R.PAPER, R.WHITE
L0, L1, L2 = R.LW
N = 6


def flick(k):
    return 1 + 0.06 * math.sin(k * 2.1) + 0.03 * math.sin(k * 4.7)


# ---------------------------------------------------------------- le décor, enrichi
def decor(cx, cy, ty, wob=0.3):
    b = R.Pen(1); b.raw(R.paper_rect())
    b.raw(f'''<defs><pattern id="pp" width="64" height="88" patternUnits="userSpaceOnUse">
      <rect width="64" height="88" fill="{C2}"/><rect x="40" width="10" height="88" fill="{PAPER}" opacity="0.45"/>
      <path d="M20,30 l7,12 l-7,12 l-7,-12 Z" fill="{C1}" opacity="0.85"/><circle cx="20" cy="76" r="3" fill="{INK}" opacity="0.6"/></pattern></defs>''')
    b.raw(f'<rect width="{W}" height="{ty}" fill="url(#pp)" filter="url(#spk)"/>')
    # le papier peint fatigué : un lé décollé, une tache d'humidité, des fissures
    R.forme(b, [(470, 300), (534, 300), (534, 420), (520, 470), (470, 440)], C2, L2, n=3)
    b.raw(f'<path d="{R.lisse([(470, 440), (520, 470), (534, 420), (510, 400)], n=4)}" fill="{PAPER}" stroke="{INK}" stroke-width="{L2}"/>')
    b.raw(f'<path d="{R.lisse(R.ell(700, 380, 90, 60, 20))}" fill="{INK}" opacity="0.12"/>')
    for pts in ([(660, 300), (680, 360), (664, 410), (686, 470)], [(350, 640), (334, 700), (356, 760)]):
        R.trait(b, pts, L2 * 0.8, n=2)
    # icône dans son cadre en relief, sa veilleuse rouge sur l'étagère
    R.boite(b, 90, 320, 140, 190, 18, face=C2, cote=INK, dessus=PAPER, lw=L1)
    R.forme(b, [(108, 338), (212, 338), (212, 492), (108, 492)], PAPER, L1, n=1)
    R.forme(b, R.ell(160, 395, 32, 40, 20), C2, L2)
    R.forme(b, [(80, 540), (250, 540), (250, 558), (80, 558)], PAPER, L1, n=1)
    R.forme(b, [(152, 558), (172, 558), (168, 590), (156, 590)], C1, L2, n=2)
    R.forme(b, [(150, 510), (174, 510), (172, 540), (152, 540)], C1, L2, n=2)
    # une seconde étagère : une cruche, un bol, deux livres
    R.forme(b, [(560, 560), (760, 560), (760, 578), (560, 578)], PAPER, L1, n=1)
    R.forme(b, [(580, 560), (576, 500), (596, 470), (624, 470), (640, 500), (636, 560)], PAPER, L1, n=6)
    R.trait(b, [(640, 500), (662, 510), (650, 540)], L1)
    R.forme(b, [(660, 530), (720, 530), (712, 560), (668, 560)], C1, L2, n=3)
    for x, hh, col in ((730, 70, C1), (746, 60, INK)):
        R.forme(b, [(x, 560 - hh), (x + 14, 560 - hh), (x + 14, 560), (x, 560)], col, L2, n=1)
    # le manteau pendu à une patère, à droite
    R.forme(b, R.ell(1040, 330, 10, 10, 12), INK, 0)
    R.forme(b, [(1040, 330), (1000, 360), (980, 520), (990, 700), (1080, 710), (1090, 500), (1080, 360)], INK, L1, n=6)
    R.trait(b, [(1030, 380), (1040, 690)], L2, PAPER)
    # fenêtre de nuit, rideau, lune
    R.forme(b, [(800, 230), (960, 222), (960, 470), (800, 478)], INK, L1, n=1)
    b.raw(f'<path d="{R.lisse([(900, 262), (922, 290), (920, 328), (900, 350), (910, 306)], n=6)}" fill="{C2}"/>')
    R.trait(b, [(880, 226), (880, 474)], L1, PAPER, n=1); R.trait(b, [(802, 350), (958, 346)], L1, PAPER, n=1)
    R.forme(b, [(786, 474), (974, 466), (974, 490), (786, 498)], PAPER, L1, n=1)
    R.drape(b, [(770, 210), (830, 210), (820, 500), (780, 520)], C1, folds=2, seed=7, lw=L2)
    # plafond mansardé qui plonge, poutre
    b.raw(f'<path d="{R.lisse([(-10, -10), (W + 10, -10), (W + 10, 110), (-10, 280)], n=2)}" fill="{INK}"/>')
    R.forme(b, [(-10, 276), (W + 10, 106), (W + 10, 136), (-10, 310)], C2, L2, n=1)
    # la nuit : les bords s'enfoncent dans l'ombre, la bougie garde un rond de papier
    m = R.Reserve("halo", 3); m.disc(cx, cy - 40, 320, soft=230); b.raw(m.defs()); b.raw(m.open())
    R.dot_ramp(b, -10, 280, W + 10, ty, INK, 3.0, 2.2, 9, 30, 0.8)
    b.raw(m.close())
    b.raw(R.toile(0.4, 5)); b.raw(R.gaufrage(0.55, 7))
    return R.doc(b.svg(), 1, False, wob=wob)


def table(ty, book=True, wob=0.3):
    t = R.Pen(25)
    R.forme(t, [(-10, ty), (W + 10, ty), (W + 10, H + 10), (-10, H + 10)], PAPER, L1, n=1)
    t.raw(f'<rect y="{ty}" width="{W}" height="{H - ty}" fill="url(#hatch2)" opacity="0.6"/>')
    R.ombre_trame(t, R.poly([(-10, ty + 120), (W + 10, ty + 120), (W + 10, H + 10), (-10, H + 10)]), 0, ty + 120, W, H, INK, 0.5, 3.4, 9)
    R.forme(t, [(-10, ty + 60), (W + 10, ty + 60), (W + 10, ty + 96), (-10, ty + 96)], C1, L2, n=1)
    for x in range(10, W, 46):
        R.trait(t, [(x, ty + 96), (x + 4, ty + 126)], L2 * 0.8, n=1)           # frange de la nappe
    return R.doc(t.svg(), 26, False, wob=wob)


def bougie(k, cx, cy, ty, big=1.0):
    p = R.Pen(30 + k)
    f = flick(k) * big
    R.forme(p, [(cx - 34, ty + 30), (cx - 30, cy + 180), (cx - 14, cy + 140), (cx + 14, cy + 140), (cx + 30, cy + 180), (cx + 34, ty + 30)], C2, L1, n=4)
    R.reflet(p, [(cx + 16, cy + 190), (cx + 18, ty)], L2)
    R.forme(p, [(cx - 12, cy + 30), (cx + 12, cy + 30), (cx + 12, cy + 140), (cx - 12, cy + 140)], PAPER, L1, n=1)
    R.trait(p, [(cx - 10, cy + 60), (cx - 4, cy + 80)], L2, PAPER)
    lean = 6 * math.sin(k * 1.7)
    R.forme(p, [(cx + lean * big, cy - 44 * f), (cx + 16 * big, cy), (cx, cy + 24 * big), (cx - 16 * big, cy)], WHITE, L2, n=6)
    R.forme(p, [(cx + lean * 0.5, cy - 14 * f), (cx + 6 * big, cy + 4), (cx, cy + 14 * big), (cx - 6 * big, cy + 4)], C2, 0, n=6)
    return R.sticker_doc(p.svg(), 31, 0, shadow=(8, 10, 6, 0.25), k=k, n=N, amp=0.5, pivot=(cx, ty))


def lueur(k, cx, cy):
    """Calque animé : la lueur de la bougie qui pulse (cercles de papier et de jaune, flous)."""
    p = R.Pen(90)
    f = flick(k)
    p.raw(f'<filter id="lb"><feGaussianBlur stdDeviation="30"/></filter>')
    p.raw(f'<circle cx="{cx}" cy="{cy}" r="{230 * f:.1f}" fill="{C2}" opacity="0.35" filter="url(#lb)"/>')
    p.raw(f'<circle cx="{cx}" cy="{cy}" r="{120 * f:.1f}" fill="{WHITE}" opacity="0.55" filter="url(#lb)"/>')
    return R.doc(p.svg(), 90, False, wob=0)


def ombre_mur(k, pts, cx, cy, op=0.42, gx=1.25, gy=1.18, dx=0):
    """L'ombre d'un personnage sur le mur, agrandie par la bougie, qui vacille avec la flamme."""
    p = R.Pen(10)
    f = flick(k)
    q = [(cx + (x - cx) * gx * f + dx, cy + (y - cy) * gy * f - 20) for x, y in pts]
    p.raw(f'<path d="{R.lisse(q)}" fill="{INK}" opacity="{op}" style="mix-blend-mode:multiply" filter="url(#spk)"/>')
    return R.doc(p.svg(), 10, False, wob=0.2)


def cut(svg, ty):
    return f'<clipPath id="cut{ty}"><rect width="{W}" height="{ty + 30}"/></clipPath><g clip-path="url(#cut{ty})">{svg}</g>'


def chale(f, cx_, cy_, u, lw=L1):
    for sx in (-1, 1):
        pan = [(cx_ + sx * 0.3 * u, cy_ + 0.02 * u), (cx_ + sx * 1.0 * u, cy_ + 0.22 * u), (cx_ + sx * 1.0 * u, cy_ + 1.5 * u),
               (cx_ - sx * 0.5 * u, cy_ + 2.2 * u), (cx_ - sx * 0.1 * u, cy_ + 1.2 * u)]
        R.drape(f, pan, C1, folds=2, fringe=True, seed=4 + sx, lw=lw)


SONIA = dict(forme=[(-118, -70), (-114, -166), (-74, -214), (0, -228), (74, -214), (114, -166), (118, -70), (110, 40), (86, 122),
                    (46, 172), (0, 186), (-46, 172), (-86, 122), (-110, 40)],
             yeux="amande", sourcils="tristes", nez="trait", bouche="fine", cheveux="bandeaux", couleur_cheveux=C2, joues="trame", cils=True)
RASK = dict(forme="creuse", yeux="creux", sourcils="fronces", nez="long", bouche="fine", cheveux="raie", age=("creux",), joues=None, coupe=True)


def tete(f, hx, cy, s, spec, incline, extra=None):
    R.visage(f, hx, cy, s, incline=incline, **spec)
    if extra:
        g = R.Pen(99)
        a = math.radians(incline)
        def T(pts):
            return [(hx + x * s * math.cos(a) - (y - 200) * s * math.sin(a), cy + 200 * s + x * s * math.sin(a) + (y - 200) * s * math.cos(a)) for x, y in pts]
        extra(g, T)
        f.raw(g.svg())


# ---------------------------------------------------------------- A : Sonia de face (poitrine), lui de dos
def compo_a():
    ty, cx = 930, 575
    cy = ty - 330
    f = R.Pen(20)
    P = dict(R.pose("face")); P["bras_p"] = [(0.7, 6.42), (0.92, 5.0), (0.8, 3.4)]; P["bras_l"] = [(-0.7, 6.42), (-0.92, 5.0), (-0.8, 3.4)]
    u = 1000 / 8
    fig = R.Figure(P, 320, ty + 3.0 * u, 1000, flip=1, sleeve=True, head=False)
    hx, hy = fig.T(P["tete"])
    def larme(g, T):
        R.forme(g, T([(70, 4), (80, 30), (74, 46), (64, 46), (60, 30)]), WHITE, L2, n=4)
        R.trait(g, T([(-30, 128), (0, 122), (30, 128)]), L2)
    tete(f, hx, hy - 0.5 * u, u * 1.45 / 300, dict(SONIA, regard=(14, 8)), 6, larme)
    fig.draw(f, "trait", fill="url(#dots2)", skin=PAPER)
    cx_, cy_ = fig.T(P["cou"]); chale(f, cx_, cy_, u)
    so = R.sticker_doc(cut(f.svg(), ty), 22, -1)
    r = R.Pen(40); x0 = 960
    body = [(x0 - 70, 760), (x0 + 30, 750), (x0 + 130, 790), (x0 + 220, 880), (x0 + 250, H + 30), (x0 - 330, H + 30), (x0 - 300, 900), (x0 - 230, 820), (x0 - 140, 780)]
    d = R.lisse(body, n=8); r.raw(f'<path d="{d}" fill="{C1}" transform="translate(-12,6)"/><path d="{d}" fill="{INK}"/>')
    hd = R.lisse(R.rot(R.ell(x0 - 40, 660, 104, 120, 30), x0 - 40, 660, 14), n=8)
    r.raw(f'<path d="{hd}" fill="{C1}" transform="translate(-12,6)"/><path d="{hd}" fill="{INK}"/>')
    R.trait(r, [(x0 - 150, 820), (x0 - 50, 800), (x0 + 50, 820)], L2, PAPER)
    R.trait(r, [(x0 - 230, 900), (x0 - 250, 1200)], L2, PAPER)
    ra = R.sticker_doc(r.svg(), 41, 1.5, shadow=(14, 18, 10, 0.4))
    sh = [(180, ty), (170, 700), (220, 520), (280, 440), (330, 410), (400, 440), (440, 520), (470, 700), (480, ty)]
    bg, tb = decor(cx, cy, ty), table(ty)
    return [[bg, ombre_mur(k, sh, cx, cy, dx=-60), so, tb, bougie(k, cx, cy, ty), ra] for k in range(N)]


# ---------------------------------------------------------------- B : Sonia de dos, lui de face (visage coupé)
def compo_b():
    ty, cx = 960, 520
    cy = ty - 330
    g = R.Pen(50)
    P = dict(R.pose("face")); P["bras_p"] = [(0.7, 6.42), (0.95, 5.0), (0.85, 3.4)]; P["bras_l"] = [(-0.7, 6.42), (-0.95, 5.0), (-0.85, 3.4)]
    u = 1000 / 8
    fig = R.Figure(P, 760, ty + 3.0 * u, 1000, flip=-1, coat=True, sig=dict(manteau="long"), head=False)
    hx, hy = fig.T(P["tete"])
    def caractere(g2, T):
        for k in range(14):           # barbe de plusieurs jours, en points
            x = -60 + (k % 7) * 20; y = 130 + (k // 7) * 22
            g2.raw(f'<circle cx="{T([(x, y)])[0][0]:.1f}" cy="{T([(x, y)])[0][1]:.1f}" r="2.6" fill="{INK}"/>')
        R.trait(g2, T([(-80, 40), (-70, 90)]), L2)                       # pli de la joue creuse
        R.forme(g2, T([(-100, -150), (-92, -128), (-98, -116), (-108, -128)]), WHITE, L2 * 0.8, n=4)   # sueur
        R.trait(g2, T([(-34, 118), (0, 126), (34, 116)]), L2)
    tete(g, hx, hy - 0.5 * u, u * 1.4 / 300, dict(RASK, regard=(-10, 10)), -5, caractere)
    fig.draw(g, "trait", fill=INK, skin=PAPER)
    cx_, cy_ = fig.T(P["cou"])
    ra = R.sticker_doc(cut(g.svg(), ty), 52, 1)
    s = R.Pen(60); x0 = 220
    body = [(x0 - 40, 780), (x0 + 60, 770), (x0 + 200, 830), (x0 + 290, 940), (x0 + 310, H + 30), (x0 - 300, H + 30), (x0 - 280, 940), (x0 - 200, 830)]
    d = R.lisse(body, n=8); s.raw(f'<path d="{d}" fill="{C2}" transform="translate(12,6)"/><path d="{d}" fill="{INK}"/>')
    hd = R.lisse(R.ell(x0 + 10, 680, 96, 110, 30), n=8)
    s.raw(f'<path d="{hd}" fill="{C2}" transform="translate(12,6)"/><path d="{hd}" fill="{C2}"/>')    # ses cheveux blonds, de dos
    for dx_ in (-40, 0, 40):   # les mèches tirées vers le chignon
        R.trait(s, [(x0 + 10 + dx_ * 1.6, 600), (x0 + 10 + dx_ * 0.6, 690), (x0 + 10, 740)], L2)
    s.raw(f'<path d="{R.lisse(R.ell(x0 + 10, 760, 50, 40, 20), n=6)}" fill="{C2}" stroke="{INK}" stroke-width="{L1}"/>')   # le chignon bas
    R.forme(s, [(x0 - 230, 860), (x0 + 10, 790), (x0 + 250, 860), (x0 + 290, 1080), (x0 + 10, 1180), (x0 - 270, 1080)], C1, L1, n=6)   # le châle
    R.trait(s, [(x0 - 120, 880), (x0 - 140, 1100)], L2, PAPER); R.trait(s, [(x0 + 130, 880), (x0 + 150, 1100)], L2, PAPER)
    for k in range(12):
        x = x0 - 260 + k * 46; y = 1080 + (0 if k < 6 else 0) + 100 * math.sin(math.pi * k / 11)
        R.trait(s, [(x, y), (x + 3, y + 26)], L2 * 0.8, n=1)
    so = R.sticker_doc(s.svg(), 61, -1.5, shadow=(14, 18, 10, 0.4))
    sh = [(580, ty), (590, 700), (640, 520), (700, 440), (760, 410), (830, 440), (870, 520), (900, 700), (910, ty)]
    bg, tb = decor(cx, cy, ty), table(ty)
    return [[bg, ombre_mur(k, sh, cx, cy, dx=120), ra, tb, bougie(k, cx, cy, ty), so] for k in range(N)]


# ---------------------------------------------------------------- C : deux profils en silhouettes découpées
PROF_M = [(-120, -40), (-104, -120), (-40, -170), (40, -160), (96, -110), (110, -50), (118, -30), (112, -8), (150, 34), (118, 50),
          (124, 64), (114, 74), (120, 86), (108, 116), (86, 134), (40, 138), (34, 190), (90, 230), (220, 300), (260, 520),
          (-260, 520), (-220, 300), (-120, 230), (-70, 170), (-100, 110), (-124, 40)]
PROF_F = [(-116, -40), (-100, -116), (-40, -160), (36, -152), (90, -106), (104, -50), (110, -30), (104, -10), (128, 30), (106, 46),
          (112, 60), (104, 70), (110, 80), (98, 108), (78, 124), (36, 128), (30, 180), (80, 220), (200, 290), (240, 520),
          (-240, 520), (-200, 290), (-100, 220), (-60, 160), (-94, 104), (-118, 40)]


def profil(p, pts, x, y, s, flip, back):
    q = [(x + flip * px * s, y + py * s) for px, py in pts]
    d = R.lisse(q, n=6)
    p.raw(f'<path d="{d}" fill="{back}" transform="translate({-flip * 12},6)"/><path d="{d}" fill="{INK}"/>')
    return q


def compo_c():
    ty, cx = 1040, 540
    cy = ty - 190
    S_F, S_M = 0.74, 0.78                         # bustes plus petits : le mur et les ombres respirent
    yF, yM = 790, 780
    s = R.Pen(70)
    profil(s, PROF_F, 300, yF, S_F, 1, C2)
    s.raw(f'<path d="{R.lisse(R.ell(300 - 140 * S_F, yF - 70 * S_F, 56 * S_F, 52 * S_F, 20))}" fill="{INK}"/>')
    R.forme(s, [(300 - 250 * S_F, yF + 360 * S_F), (300 + 40 * S_F, yF + 300 * S_F), (300 + 280 * S_F, yF + 380 * S_F), (300 + 300 * S_F, ty + 40), (300 - 280 * S_F, ty + 40)], C1, L1, n=6)
    R.forme(s, [(300 + 132 * S_F, yF - 6), (300 + 146 * S_F, yF + 4), (300 + 140 * S_F, yF + 18)], WHITE, L2 * 0.8, n=3)
    so_b = cut(s.svg(), ty)
    r = R.Pen(72)
    profil(r, PROF_M, 780, yM, S_M, -1, C1)
    r.raw(f'<path d="{R.lisse([(780 + 90 * S_M, yM - 150 * S_M), (780 + 160 * S_M, yM - 60 * S_M), (780 + 170 * S_M, yM + 100 * S_M), (780 + 130 * S_M, yM + 200 * S_M), (780 + 100 * S_M, yM + 60 * S_M)], n=6)}" fill="{INK}"/>')
    R.forme(r, [(780 - 40 * S_M, yM + 190 * S_M), (780 + 60 * S_M, yM + 150 * S_M), (780 + 190 * S_M, yM + 250 * S_M), (780 + 40 * S_M, yM + 290 * S_M)], INK, L2, n=3)
    R.trait(r, [(780 + 30 * S_M, yM + 300 * S_M), (780 + 60 * S_M, ty)], L2, PAPER)
    ra_b = cut(r.svg(), ty)
    shF = [(x * S_F + 300, y * S_F + yF) for x, y in PROF_F]
    shM = [(-x * S_M + 780, y * S_M + yM) for x, y in PROF_M]
    # le décor : un peu de trait vivant et de matière riso (finition « net »), les personnages restent nets
    R.use_finish("brouillon"); bg, tb = decor(cx, cy, ty, wob=4), table(ty, wob=3)
    R.use_finish("propre"); R.STK_R = 10
    return [[bg, lueur(k, cx, cy), ombre_mur(k, shF, cx, cy, op=0.6, gx=1.7, gy=2.1, dx=0),
             ombre_mur(k, shM, cx, cy, op=0.6, gx=1.7, gy=2.1, dx=0),
             R.sticker_doc(so_b, 71, -1, k=k, n=N, pivot=(300, ty)), R.sticker_doc(ra_b, 73, 1, k=k, n=N, pivot=(780, ty)),
             tb, bougie(k, cx, cy, ty, 1.3)] for k in range(N)]


if __name__ == "__main__":
    from render import make_plans
    from PIL import Image, ImageDraw, ImageFont
    out = "out"
    sel = sys.argv[1:] or ["a", "b", "c"]
    for k in sel:
        make_plans({"c4" + k: globals()["compo_" + k]()}, out, None)
        ims = [Image.open(f"{out}/c4{k}_full_{i}.png").convert("RGB").resize((540, 680)) for i in range(N)]
        ims[0].save(f"{out}/crime_{k}.gif", save_all=True, append_images=ims[1:], duration=125, loop=0)
    font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 26)
    tw, th = 480, 604
    S = Image.new("RGB", (3 * (tw + 10), th + 44), "white"); d = ImageDraw.Draw(S)
    for i, (k, t) in enumerate((("a", "A. Sonia de face, lui de dos"), ("b", "B. Sonia de dos, lui de face"), ("c", "C. Deux profils découpés"))):
        d.text((i * (tw + 10) + 6, 8), t, fill="black", font=font)
        S.paste(Image.open(f"{out}/c4{k}_full_0.png").convert("RGB").resize((tw, th)), (i * (tw + 10), 44))
    S.save(f"{out}/crime_3compos.jpg", quality=87)
