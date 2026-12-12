#!/usr/bin/env python3
"""Voyage au bout de la nuit (N° 06) : encres bleu Céline #3a7cb8 + rouge garance #c8373a, mode gravure inversée.
Règle du livre : la nuit gagne. Chaque planche est un trou de lumière taillé dans le noir, avec une seule source
(lampe de terrasse, lanterne, lampe de bureau, fenêtre, réverbère) ; la zone éclairée se resserre au fil de
l'épisode ; seul le dernier plan s'ouvre sur l'aube. Bleu et garance = l'uniforme de 1914 (capote, pantalon).
Jamais de sang ; la violence reste hors champ.
Plans 1 à 6 (v1-v6) : la terrasse et le régiment qui passe (hook, une fois), les poings sur la table, LÂCHE à la
craie (texte qui s'écrit), « Ça a débuté comme ça. » à la plume (texte qui s'écrit), le portrait de l'étudiant en
médecine, la dispute place Clichy.

Organisation : BIBLIOTHÈQUE DE L'ÉPISODE (lumière, tête de Bardamu, corps), puis une section par plan, puis plans().
Rien ici ne vient d'un autre livre, rien ici ne servira à un autre livre.
Lancer depuis la racine du dépôt :
    python livres/06-celine-voyage-au-bout-de-la-nuit/06-celine-voyage-au-bout-de-la-nuit.py --brouillon v1 v2
    python livres/06-celine-voyage-au-bout-de-la-nuit/06-celine-voyage-au-bout-de-la-nuit.py v1 v2
"""
import math, os, sys
_args = sys.argv[1:]
_here = os.path.dirname(os.path.abspath(__file__))
_sd = next((d for d in (os.path.join(_here, "..", "..", "outils"), os.path.join(os.getcwd(), "outils"))
            if os.path.exists(os.path.join(d, "riso.py"))), "outils")
sys.path.insert(0, _sd)
import riso as R
R.use_palette(c1="#3a7cb8", c2="#c8373a", shadow="#0b1220")
from riso import *
from render import make_plans, contact_sheet
BOOK = "06-celine-voyage-au-bout-de-la-nuit"

BLUE, RED = C1, C2
_uid = [0]


def uid(s="c"):
    _uid[0] += 1
    return f"{s}{_uid[0]}"


def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def lerp(a, b, t):
    return a + (b - a) * t


def under(p, d, fill, lw=6, k=1.0, base=PAPER):
    """Forme claire, couleur décalée, trait d'encre."""
    p.raw(f'<path d="{d}" fill="{base}"/>')
    if fill:
        p.raw(f'<path d="{d}" fill="{fill}" transform="translate({DX * k},{DY * k})" filter="url(#spk)"/>')
    p.raw(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{lw}" stroke-linecap="round" stroke-linejoin="round"/>')


def clip_open(p, d):
    cid = uid("k")
    p.raw(f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">')


def clip_close(p):
    p.raw('</g>')


# ################################################################ BIBLIOTHÈQUE DE L'ÉPISODE (Voyage seulement)
# ================================================================ LA LUMIÈRE : un trou taillé dans le noir
def night(p):
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')


def light_pool(p, cx, cy, rx, ry, core=0.34, gap=15):
    """Halo de gravure : anneaux de tailles de plus en plus larges vers le centre, cœur papier."""
    for f, w in ((1.0, 2.2), (0.8, 4.5), (0.6, 8.5)):
        clip_open(p, p.hand(ell(cx, cy, rx * f, ry * f, 24), 3, True))
        gouge_rows(p, cx - rx - 60, cx + rx + 60, cy - ry * f - 10, cy + ry * f + 10, gap, w, w, seg=(70, 240), holes=(6, 26), wave=3)
        clip_close(p)
    clip_open(p, p.hand(ell(cx, cy, rx * core * 1.25, ry * core * 1.25, 20), 2.5, True))
    gouge_rows(p, cx - rx, cx + rx, cy - ry * core * 1.3, cy + ry * core * 1.3, gap * 0.8, gap * 0.62, gap * 0.62, seg=(90, 300), holes=(3, 12), wave=2)
    clip_close(p)


def rays(p, x, y, angs, l0, l1, w):
    for a in angs:
        r = math.radians(a)
        cut(p, [(x + math.cos(r) * l0, y + math.sin(r) * l0), (x + math.cos(r) * l1, y + math.sin(r) * l1)], w, None, "start")


def lamp_globe(p, x, y, r, chain=None):
    """Globe de lampe allumé (papier), auréole bleue taillée."""
    if chain:
        p.line([(x, chain), (x, y - r)], 5, 0.6, ink=PAPER)
    p.raw(f'<path d="{p.hand(ell(x, y, r * 2.3, r * 2.3, 20), 2, True)}" fill="url(#dots1)" opacity="0.55"/>')
    p.el(p.hand(ell(x, y, r, r * 1.1, 16), 1, True), RED, True, 4, offset=True)
    p.raw(f'<path d="{p.hand(ell(x - r * 0.2, y - r * 0.25, r * 0.45, r * 0.5, 12), 1, True)}" fill="{WHITE}"/>')
    rays(p, x, y, range(0, 360, 30), r * 1.4, r * 2.1, 5)


def cobbles(p, x0, x1, y0, y1, rows=7, dens=1.0, col=None):
    """Pavés taillés en clair, plus grands vers le bas (perspective)."""
    y = y0
    k = 0
    while y < y1:
        t = (y - y0) / max(1, y1 - y0)
        h = 16 + 40 * t
        wv = 50 + 90 * t
        x = x0 - (k % 2) * wv * 0.5
        while x < x1:
            if p.R.random() < dens:
                c = [(x + 6, y + 4), (x + wv - 8, y + 2 + p.R.uniform(-3, 3)), (x + wv - 4, y + h - 6), (x + 4, y + h - 4)]
                p.raw(f'<path d="{p.hand(c, 1.2, True)}" fill="none" stroke="{col or PAPER}" stroke-width="{2 + 2.5 * t:.1f}" stroke-linecap="round"/>')
            x += wv
        y += h
        k += 1


# ================================================================ BARDAMU : la tête de profil
def head_pts():
    """Tête de profil tournée vers la droite, centre ~ (0, 0), ~220 px de large (s = 1)."""
    face = [(-92, 10), (-96, -40), (-80, -84), (-40, -112), (14, -118), (58, -100), (78, -66), (84, -36), (90, -24),
            (102, -4), (124, 26), (118, 34), (100, 34), (104, 46), (100, 54), (92, 60), (98, 70), (92, 80), (84, 92),
            (66, 104), (34, 110), (4, 104), (-22, 88), (-46, 66), (-74, 44)]
    hair = [(-96, 14), (-104, -40), (-90, -92), (-50, -126), (6, -134), (52, -124), (74, -104), (78, -84), (52, -92),
            (12, -94), (-24, -84), (-50, -60), (-62, -22), (-74, 10)]
    return face, hair


def bardamu_head(p, x, y, s=1.0, flip=1, eye="open", mouth=None, shade=BLUE, brow=0):
    """Bardamu : cheveux en brosse, nez fort, menton net, oreille ouverte. flip=-1 : tourné vers la gauche."""
    T = lambda pts: [(x + flip * s * a, y + s * b) for a, b in pts]
    face, hair = head_pts()
    p.el(p.hand(T(face), 0.7, True), None, True, max(3, 5 * s))
    # ombre de couleur côté nuque + joue en trame
    back = [(-80, 30), (-60, 20), (-30, 60), (10, 100), (-22, 88), (-46, 66), (-74, 44)]
    p.raw(f'<path d="{sm(T(back), n=4)}" fill="{shade}" filter="url(#spk)"/>')
    cheek = [(14, 20), (60, 22), (80, 70), (60, 98), (20, 96)]
    p.raw(f'<path d="{sm(T(cheek), n=3)}" fill="url(#dots2)" opacity="0.5"/>')
    # cheveux en brosse : masse noire, pointes taillées sur le dessus
    p.raw(f'<path d="{p.hand(T(hair), 0.7, True)}" fill="{INK}"/>')
    for k in range(5):
        cut(p, T([(-60 + k * 22, -116 + abs(k - 2) * 4), (-54 + k * 22, -100 + abs(k - 2) * 4)]), max(1.5, 4 * s))
    # oreille ouverte
    p.line(T([(-30, -24), (-46, -30), (-56, -8), (-50, 18), (-34, 22)]), max(2, 4.5 * s), 0.4)
    p.line(T([(-38, -10), (-44, 4)]), max(1.5, 3 * s), 0.3)
    # sourcil, œil
    p.line(T([(46, -62 + brow), (78, -56)]), max(2.5, 7 * s), 0.4)
    if eye == "open":
        p.raw(f'<path d="{sm(T([(50, -40), (62, -48), (76, -40), (62, -34)]), n=3)}" fill="{INK}"/>')
        p.line(T([(46, -50), (62, -56), (78, -48)]), max(1.5, 3 * s), 0.3)
    elif eye == "narrow":
        p.line(T([(48, -42), (64, -44), (78, -40)]), max(2, 5 * s), 0.3)
    # narine, bouche
    p.line(T([(100, 22), (108, 30)]), max(1.5, 3 * s), 0.3)
    if mouth == "open":
        p.raw(f'<path d="{sm(T([(84, 58), (98, 56), (96, 72), (84, 72)]), n=3)}" fill="{INK}"/>')
    else:
        p.line(T([(76, 64), (88, 60), (98, 62)]), max(1.5, 4 * s), 0.3)
        p.line(T([(82, 74), (92, 74)]), max(1, 2.5 * s), 0.2)
    p.line(T([(64, 92), (78, 86)]), max(1.5, 3 * s), 0.3)   # pli du menton


def bust_suit(p, x, y, s=1.0, flip=1):
    """Cou + buste en veston (aplat noir à double bleu), col blanc, cravate garance ; sous la tête posée en (x, y)."""
    T = lambda pts: [(x + flip * s * a, y + s * b) for a, b in pts]
    neck = [(-70, 40), (30, 98), (44, 176), (-78, 176)]
    p.el(p.hand(T(neck), 0.6, True), None, True, max(3, 5 * s))
    p.raw(f'<path d="{sm(T([(-74, 60), (-20, 100), (-10, 172), (-76, 172)]), n=3)}" fill="{BLUE}" filter="url(#spk)"/>')
    body = [(-150, 200), (-70, 158), (40, 160), (120, 200), (170, 300), (190, 520), (190, 700), (-210, 700), (-200, 420), (-180, 260)]
    p.silhouette_fill(p.hand(T(body), 1.2, True), back=BLUE)
    collar = [(-56, 160), (30, 158), (52, 196), (6, 214), (-20, 190), (-46, 214), (-70, 190)]
    p.el(p.hand(T(collar), 0.6, True), None, True, max(2.5, 4 * s))
    tie = [(-14, 196), (2, 196), (14, 300), (-4, 330), (-22, 300)]
    p.el(p.hand(T(tie), 0.6, True), RED, True, max(2.5, 4 * s))
    # revers taillés
    cut(p, T([(-70, 200), (-40, 260), (-20, 360)]), max(2, 6 * s))
    cut(p, T([(50, 200), (40, 270), (20, 360)]), max(2, 6 * s))
    for k in range(3):
        p.raw(f'<circle cx="{x + flip * s * 8:.1f}" cy="{y + s * (420 + k * 70):.1f}" r="{max(3, 8 * s):.1f}" fill="{PAPER}"/>')


def fist(p, x, y, s=1.0, flip=1, sleeve=None, sleeve_from=None, cuff=True):
    """Poing posé, vu de côté : dos de la main, doigts repliés groupés, pouce visible. sleeve = couleur de manche."""
    T = lambda pts: [(x + flip * s * a, y + s * b) for a, b in pts]
    if sleeve_from:
        sx, sy = sleeve_from
        arm = [(sx, sy), ((sx + x - flip * 60 * s) / 2, (sy + y) / 2 - 10 * s), (x - flip * 70 * s, y - 6 * s)]
        p.raw(f'<path d="{taper_d(arm, 120 * s, "x")}" fill="{INK}"/>')
        if sleeve:
            p.raw(f'<path d="{taper_d(arm, 120 * s, "x")}" fill="{sleeve}" transform="translate({-DX},{-DY})" filter="url(#spk)" opacity="0.9"/>')
            p.raw(f'<path d="{taper_d(arm, 120 * s, "x")}" fill="{INK}"/>')
        cut(p, [(sx * 0.7 + x * 0.3, sy * 0.7 + y * 0.3 - 30 * s), (sx * 0.3 + x * 0.7, sy * 0.3 + y * 0.7 - 34 * s)], 6 * s)
    if cuff:
        c = [(-92, -54), (-56, -58), (-50, 44), (-88, 48)]
        p.el(p.hand(T(c), 0.6, True), None, True, max(3, 5 * s))
    # dos de la main ; à l'avant, les quatre doigts repliés en escalier ; le pouce couché par-dessus
    hand = [(-62, -46), (-20, -60), (30, -60), (62, -52), (80, -36), (78, -24), (86, -12), (84, 2), (88, 14), (84, 28),
            (86, 38), (72, 50), (20, 54), (-36, 50), (-64, 20)]
    under(p, p.hand(T(hand), 0.6, True), "url(#dots2)", max(3, 6 * s), 0.8)
    for yy in (-24, 2, 26):
        p.line(T([(84, yy), (60, yy - 2)]), max(2, 4 * s), 0.2)
    th = [(-20, -56), (20, -70), (58, -66), (70, -52), (48, -44), (10, -42), (-14, -44)]
    under(p, p.hand(T(th), 0.5, True), None, max(3, 5 * s))
    p.line(T([(54, -62), (62, -52)]), max(2, 3 * s), 0.2)   # ongle du pouce
    p.line(T([(-30, 10), (10, 20), (40, 18)]), max(1.5, 3 * s), 0.4)   # pli de la paume


def open_hand(p, x, y, s=1.0, flip=1):
    """Main ouverte paume en l'air, doigts serrés en moufle, pouce écarté (geste « enfin, voyons »)."""
    T = lambda pts: [(x + flip * s * a, y + s * b) for a, b in pts]
    hd = [(-40, -10), (20, -22), (90, -24), (112, -14), (100, 0), (40, 10), (-36, 18)]
    under(p, p.hand(T(hd), 0.5, True), "url(#dots2)", max(3, 6 * s), 0.8)
    th = [(0, -16), (14, -50), (30, -58), (36, -46), (24, -18)]
    under(p, p.hand(T(th), 0.5, True), None, max(3, 5 * s))
    p.line(T([(40, -8), (96, -12)]), max(1.5, 3 * s), 0.3)


# ################################################################ PLAN 1 : la terrasse, le régiment passe (hook, une fois)
def terrace_bg():
    """Façade de brasserie la nuit, store garance, la plus grande lueur de l'épisode sur la terrasse."""
    p = Pen(601)
    night(p)
    # façades et toits au fond (tailles fines)
    gouge_rows(p, -20, W + 20, 20, 300, 30, 2, 3, seg=(40, 160), holes=(30, 120))
    for x0 in (40, 260, 820):
        for k in range(2):
            win = [(x0, 60 + k * 120), (x0 + 70, 58 + k * 120), (x0 + 72, 150 + k * 120), (x0 + 2, 152 + k * 120)]
            lit = (x0 == 260 and k == 0) or (x0 == 820 and k == 1)
            p.raw(f'<path d="{p.hand(win, 1.2, True)}" fill="{PAPER if lit else "none"}" stroke="{PAPER}" stroke-width="4"/>')
            if lit:
                p.raw(f'<path d="{p.hand(win, 1.2, True)}" fill="url(#dots1)"/>')
                p.line([(x0 + 36, 60 + k * 120), (x0 + 37, 150 + k * 120)], 5, 0.5)
    # enseigne
    band = [(120, 300), (960, 296), (962, 360), (118, 364)]
    p.raw(f'<path d="{p.hand(band, 1, True)}" fill="{INK}" stroke="{PAPER}" stroke-width="5"/>')
    p.text(540, 348, "BRASSERIE", 52, "Liberation Serif, serif", 700, fill=PAPER, anchor="middle", spacing=14)
    # store rayé garance / papier
    n = 10
    sw = (W + 40) / n
    for k in range(n):
        x = -20 + k * sw
        st = [(x, 372), (x + sw, 372), (x + sw, 420), (x + sw / 2, 446), (x, 420)]
        p.el(p.hand(st, 0.8, True), RED if k % 2 == 0 else None, True, 4, base=k % 2 == 1, offset=False)
    # vitrine éclairée sous le store
    vit = [(60, 460), (1020, 456), (1024, 700), (56, 704)]
    p.raw(f'<path d="{p.hand(vit, 1.2, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand(vit, 1.2, True)}" fill="url(#dots1)" opacity="0.6"/>')
    for x in (300, 540, 780):
        p.line([(x, 458), (x + 2, 702)], 10, 0.8)
    # comptoir et bouteilles en ombre derrière la vitrine
    p.raw(f'<path d="{p.hand([(70, 620), (1010, 616), (1012, 700), (68, 702)], 1, True)}" fill="{INK}"/>')
    for k, x in enumerate((120, 160, 210, 640, 690, 735, 880)):
        b = [(x, 620), (x, 560), (x + 8, 540), (x + 8, 512), (x + 22, 512), (x + 22, 540), (x + 30, 560), (x + 30, 620)]
        p.raw(f'<path d="{p.hand(b, 0.5, True)}" fill="{INK}"/>')
    # lampes suspendues
    lamp_globe(p, 200, 520, 26, chain=446)
    lamp_globe(p, 880, 520, 26, chain=446)
    # sol de la terrasse : grande lueur
    p.raw(f'<rect x="0" y="704" width="{W}" height="{H - 704}" fill="{INK}"/>')
    light_pool(p, 540, 900, 640, 260, core=0.38, gap=16)
    cobbles(p, -20, W + 20, 1030, H + 10, dens=0.55)
    # deux chaises vides au fond
    for cx, f in ((120, 1), (980, -1)):
        leg = lambda a, b: p.line([a, b], 6, 0.6)
        leg((cx, 800), (cx - 10 * f, 900)); leg((cx + 40 * f, 800), (cx + 46 * f, 900))
        p.line([(cx - 6 * f, 800), (cx + 50 * f, 800)], 8, 0.5)
        p.line([(cx - 6 * f, 800), (cx - 14 * f, 720)], 7, 0.5)
    p.raw(grain())
    return p.svg()


def soldier(p, x, by, h, step=0, flag=False, bugle=False):
    """Fantassin de 1914 de profil, en marche vers la droite : képi garance, capote bleue, pantalon garance."""
    u = h / 8.0
    sw = (1 if step % 2 else -1) * 0.5 * u
    # jambes (pantalon garance)
    for d in (sw, -sw):
        leg = [(x, by - 3.6 * u), (x + d * 0.6, by - 1.8 * u), (x + d, by - 0.2 * u)]
        p.raw(f'<path d="{sm(leg, False, n=4)}" fill="none" stroke="{INK}" stroke-width="{0.75 * u + 6:.1f}" stroke-linecap="round"/>')
        p.raw(f'<path d="{sm(leg, False, n=4)}" fill="none" stroke="{RED}" stroke-width="{0.75 * u:.1f}" stroke-linecap="round"/>')
        p.raw(f'<path d="{sm(ell(x + d + 0.2 * u, by, 0.4 * u, 0.18 * u, 10), n=3)}" fill="{INK}"/>')
    # capote bleue, pans boutonnés relevés
    coat = [(x - 0.7 * u, by - 6.8 * u), (x + 0.6 * u, by - 6.8 * u), (x + 0.95 * u, by - 5.0 * u), (x + 1.05 * u, by - 3.0 * u),
            (x - 1.0 * u, by - 3.0 * u), (x - 0.9 * u, by - 5.0 * u)]
    under(p, p.hand(coat, 0.6, True), None, max(3, 0.12 * u), base=BLUE)
    p.line([(x - 0.9 * u, by - 4.4 * u), (x + 0.95 * u, by - 4.4 * u)], max(3, 0.14 * u), 0.4)   # ceinturon
    for k in range(3):
        p.raw(f'<circle cx="{x + 0.35 * u:.1f}" cy="{by - (6.2 - k * 0.7) * u:.1f}" r="{0.08 * u:.1f}" fill="{PAPER}"/>')
    # tête de profil (petite) + képi
    hx, hy = x + 0.1 * u, by - 7.5 * u
    hd = [(hx - 0.5 * u, hy - 0.4 * u), (hx + 0.3 * u, hy - 0.5 * u), (hx + 0.55 * u, hy), (hx + 0.7 * u, hy + 0.2 * u),
          (hx + 0.5 * u, hy + 0.35 * u), (hx + 0.4 * u, hy + 0.65 * u), (hx - 0.3 * u, hy + 0.7 * u), (hx - 0.55 * u, hy + 0.2 * u)]
    under(p, p.hand(hd, 0.4, True), None, max(2.5, 0.1 * u))
    kepi = [(hx - 0.55 * u, hy - 0.25 * u), (hx - 0.5 * u, hy - 1.05 * u), (hx + 0.45 * u, hy - 0.95 * u), (hx + 0.5 * u, hy - 0.25 * u)]
    p.el(p.hand(kepi, 0.3, True), None, True, max(2.5, 0.1 * u), base=False)
    p.raw(f'<path d="{p.hand(kepi, 0.3, True)}" fill="{RED}"/>')
    p.raw(f'<path d="{p.hand([(hx - 0.56 * u, hy - 0.45 * u), (hx + 0.5 * u, hy - 0.42 * u), (hx + 0.5 * u, hy - 0.22 * u), (hx - 0.55 * u, hy - 0.25 * u)], 0.3, True)}" fill="{BLUE}"/>')
    p.raw(f'<path d="{taper_d([(hx + 0.2 * u, hy - 0.25 * u), (hx + 0.9 * u, hy - 0.15 * u)], 0.16 * u, "x")}" fill="{INK}"/>')   # visière
    # bras + fusil à l'épaule, ou drapeau, ou clairon
    sx, sy = x - 0.1 * u, by - 6.4 * u
    if flag:
        pole = [(x + 0.6 * u, by - 3.6 * u), (x + 0.2 * u, by - 12.5 * u)]
        p.line(pole, max(4, 0.12 * u), 0.3)
        wave = 0.25 * u * (1 if step % 2 else -1)
        for k, col in enumerate((BLUE, PAPER, RED)):
            x0 = x + 0.2 * u + k * 0.95 * u
            fl = [(x0, by - 12.4 * u + wave * k * 0.3), (x0 + 0.95 * u, by - 12.3 * u + wave * (k + 1) * 0.3),
                  (x0 + 0.95 * u, by - 10.4 * u + wave * (k + 1) * 0.3), (x0, by - 10.5 * u + wave * k * 0.3)]
            p.raw(f'<path d="{p.hand(fl, 0.4, True)}" fill="{col}" stroke="{INK}" stroke-width="{max(2.5, 0.09 * u):.1f}" stroke-linejoin="round"/>')
        arm = [(sx, sy), (x + 0.4 * u, by - 5.0 * u), (x + 0.6 * u, by - 4.6 * u)]
    elif bugle:
        bx, by_ = x + 1.2 * u, by - 7.3 * u
        p.raw(f'<path d="{p.hand([(hx + 0.6 * u, hy + 0.3 * u), (bx + 0.6 * u, by_ - 0.2 * u)], 0.3)}" fill="none" stroke="{INK}" stroke-width="{0.2 * u:.1f}" stroke-linecap="round"/>')
        bell = [(bx + 0.4 * u, by_ - 0.5 * u), (bx + 1.1 * u, by_ - 0.9 * u), (bx + 1.1 * u, by_ + 0.5 * u), (bx + 0.4 * u, by_ + 0.1 * u)]
        under(p, p.hand(bell, 0.3, True), RED, max(2.5, 0.09 * u))
        arm = [(sx, sy), (x + 0.7 * u, by - 6.0 * u), (hx + 0.8 * u, hy + 0.4 * u)]
    else:
        gun = [(x - 0.2 * u, by - 5.6 * u), (x - 0.6 * u, by - 10.2 * u)]
        p.line(gun, max(4, 0.13 * u), 0.3)
        p.line([(x - 0.6 * u, by - 10.2 * u), (x - 0.66 * u, by - 10.9 * u)], max(2, 0.06 * u), 0.2, ink=PAPER)
        arm = [(sx, sy), (x + 0.3 * u, by - 5.3 * u), (x - 0.1 * u, by - 5.2 * u)]
    p.raw(f'<path d="{sm(arm, False, n=4)}" fill="none" stroke="{INK}" stroke-width="{0.42 * u + 5:.1f}" stroke-linecap="round"/>')
    p.raw(f'<path d="{sm(arm, False, n=4)}" fill="none" stroke="{BLUE}" stroke-width="{0.42 * u:.1f}" stroke-linecap="round"/>')
    p.raw(f'<circle cx="{arm[-1][0]:.1f}" cy="{arm[-1][1]:.1f}" r="{0.2 * u:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>')


def regiment(t, seed):
    """La colonne traverse le cadre de gauche à droite (t = 0 -> 1), une seule fois."""
    p = Pen(seed)
    off = lerp(-1220, 300, t)
    k = 0
    for i in range(11):
        x = off + i * 150
        if -120 < x < W + 120:
            soldier(p, x, 900, 380, step=(k + int(t * 14)) % 2, flag=(i == 9), bugle=(i == 10))
        k += 1
    return p.svg()


def bardamu_rising(t, seed):
    """Bardamu au premier plan à droite, tourné vers la gauche (vers le régiment), qui se lève (t = 0 -> 1)."""
    p = Pen(seed)
    rise = ease(min(1.0, t * 1.4))
    y = lerp(700, 500, rise)
    x = 900
    bust_suit(p, x, y, 0.95, flip=-1)
    bardamu_head(p, x, y, 0.95, flip=-1, eye="open", brow=-4 if rise > 0.5 else 0)
    return p.svg()


def terrace_table():
    """Le guéridon au premier plan (devant Bardamu) : plateau de marbre, verres, journal plié."""
    p = Pen(611)
    top = [(640, 1000), (820, 966), (1010, 962), (1110, 990), (1110, 1060), (650, 1070)]
    under(p, p.hand(top, 1, True), "url(#dots1)", 7)
    p.raw(f'<path d="{p.hand([(650, 1068), (1110, 1058), (1110, 1380), (670, 1380)], 1, True)}" fill="{INK}"/>')
    for k in range(3):
        cut(p, [(720 + k * 130, 1100), (740 + k * 130, 1300)], 4)
    for gx, lvl in ((720, 0.5), (800, 0.2)):
        g = [(gx, 930), (gx + 46, 930), (gx + 40, 1000), (gx + 6, 1000)]
        p.el(p.hand(g, 0.5, True), None, True, 4)
        liq = [(gx + 4, 930 + 70 * (1 - lvl)), (gx + 42, 930 + 70 * (1 - lvl)), (gx + 40, 1000), (gx + 6, 1000)]
        p.raw(f'<path d="{p.hand(liq, 0.3, True)}" fill="{RED}" opacity="0.85"/>')
        p.line([(gx + 10, 940), (gx + 12, 990)], 3, 0.2, ink=WHITE)
    paper = [(880, 990), (1030, 970), (1050, 1004), (900, 1026)]
    under(p, p.hand(paper, 0.6, True), None, 4)
    for k in range(3):
        p.line([(900 + k * 4, 998 + k * 8), (1010 + k * 4, 984 + k * 8)], 2.5, 0.4)
    return p.svg()


# ################################################################ PLAN 2 : les poings sur la table (boucle)
def table_close_bg():
    p = Pen(602)
    night(p)
    gouge_rows(p, -20, W + 20, 20, 260, 34, 1.8, 2.6, seg=(40, 140), holes=(40, 160))
    # rebord de banquette et mur du fond
    p.raw(f'<path d="{p.hand([(-20, 220), (W + 20, 210), (W + 20, 250), (-20, 262)], 1, True)}" fill="{BLUE}" filter="url(#spk)"/>')
    for k in range(9):
        cut(p, [(40 + k * 120, 120), (60 + k * 120, 200)], 5)
    # le plateau de marbre, ovale, dans la lueur de la lampe
    top = [(40, 560), (300, 370), (780, 360), (1050, 520), (1040, 900), (760, 1080), (300, 1090), (40, 900)]
    p.raw(f'<path d="{p.hand(top, 2, True)}" fill="{PAPER}"/>')
    clip_open(p, p.hand(top, 2, True))
    for f, w in ((1.0, 9), (0.75, 4), (0.5, 0)):
        pass
    p.raw(f'<path d="{p.hand(ell(540, 720, 620, 420, 22), 2, True)}" fill="none" stroke="{INK}" stroke-width="120" opacity="0.92"/>')
    gouge_rows(p, 0, W, 360, 1100, 22, 3, 3, seg=(60, 200), holes=(20, 80), col=INK)
    for k in range(5):   # veines du marbre
        y = 480 + k * 110
        p.line([(120 + k * 30, y), (400, y + 40), (700, y - 10), (960, y + 30)], 2, 3, ink=BLUE)
    clip_close(p)
    p.raw(f'<path d="{p.hand(top, 2, True)}" fill="none" stroke="{PAPER}" stroke-width="7"/>')
    # rond de verre et miettes (décor)
    p.raw(f'<path d="{p.hand(ell(780, 520, 50, 22, 14), 1, True)}" fill="none" stroke="{RED}" stroke-width="5"/>')
    # sol sous la table
    cobbles(p, -20, W + 20, 1110, H + 10, dens=0.4)
    p.raw(grain())
    return p.svg()


def newspaper_bg():
    """Le journal plié sur la table (décor : il porte du texte)."""
    p = Pen(612)
    pg = [(380, 560), (700, 520), (740, 740), (420, 790)]
    under(p, p.hand(pg, 0.8, True), None, 5)
    p.text(560, 612, "LE TEMPS", 46, "Liberation Serif, serif", 700, anchor="middle", rotate=-7)
    for k in range(5):
        y = 650 + k * 24
        p.line([(420 + k * 2, y + 18 - k * 2), (700 + k * 2, y - 22 - k * 2)], 3, 0.8)
    p.line([(560, 548), (590, 770)], 2.5, 0.6)
    return p.svg()


def fists(i):
    """Deux poings posés de part et d'autre, deux verres ; à chaque image l'un des poings frappe."""
    p = Pen(6200 + i)
    hit = i % 2
    lift = [(0, 26), (22, 0), (0, 20), (26, 0)][i % 4]
    # verres : le vin tremble
    for k, (gx, gy) in enumerate(((300, 470), (820, 450))):
        tl = [-3, 4, -2, 3][(i + k) % 4]
        g = rot([(gx, gy), (gx + 70, gy), (gx + 60, gy + 130), (gx + 10, gy + 130)], gx + 35, gy + 130, tl)
        p.el(p.hand(g, 0.5, True), None, True, 5)
        lv = rot([(gx + 6, gy + 50 + tl * 2), (gx + 64, gy + 50 - tl * 2), (gx + 60, gy + 130), (gx + 10, gy + 130)], gx + 35, gy + 130, tl)
        p.raw(f'<path d="{p.hand(lv, 0.3, True)}" fill="{RED}" opacity="0.9"/>')
        p.line(rot([(gx + 16, gy + 14), (gx + 20, gy + 110)], gx + 35, gy + 130, tl), 4, 0.2, ink=WHITE)
    # poing de Bardamu (manche bleue, depuis la gauche) et poing d'Arthur (manche noire, depuis la droite)
    fist(p, 330, 840 - lift[0], 1.5, flip=1, sleeve=BLUE, sleeve_from=(-120, 1010))
    fist(p, 760, 850 - lift[1], 1.5, flip=-1, sleeve=RED, sleeve_from=(1200, 1020))
    if lift[0] == 0:
        motion_lines(p, [((240, 720), (210, 690)), ((420, 716), (446, 686)), ((330, 700), (330, 664))], 6)
    if lift[1] == 0:
        motion_lines(p, [((670, 730), (644, 700)), ((850, 726), (876, 696)), ((760, 708), (760, 672))], 6)
    return p.svg()


# ################################################################ PLAN 3 : LÂCHE à la craie (texte qui s'écrit, sous-titres en haut)
WORD = "LÂCHE"
# tracés des lettres (repère 0-100 de large, 0-110 de haut)
LETTERS = [
    [[(10, 0), (8, 55), (10, 108), (80, 104)]],                                              # L
    [[(0, 108), (40, 8), (50, 6), (92, 106)], [(22, 66), (74, 64)], [(26, -10), (46, -30), (68, -8)]],   # Â
    [[(88, 16), (60, 0), (24, 6), (4, 50), (16, 96), (52, 110), (90, 94)]],                  # C
    [[(8, 0), (6, 108)], [(86, 2), (84, 110)], [(8, 54), (84, 52)]],                          # H
    [[(84, 2), (12, 0), (10, 108), (88, 106)], [(10, 54), (70, 52)]],                         # E
]


def wall_bg(n_letters, seed=603):
    p = Pen(seed)
    night(p)
    # pierres du mur de caserne : joints taillés, très fins (le mur reste noir)
    y = 40
    row = 0
    while y < 1120:
        x = -40 - (row % 2) * 90
        while x < W:
            w = p.R.uniform(150, 210)
            st = [(x + 8, y + 6), (x + w - 8, y + 4), (x + w - 6, y + 92), (x + 6, y + 94)]
            p.raw(f'<path d="{p.hand(st, 2, True)}" fill="none" stroke="{PAPER}" stroke-width="2" opacity="0.55"/>')
            if p.R.random() < 0.25:
                cut(p, [(x + 30, y + 30), (x + 90, y + 46)], 3)
            x += w
        y += 100
        row += 1
    # la lanterne murale à droite et sa petite lueur
    light_pool(p, 760, 1000, 320, 260, core=0.2, gap=18)
    lx, ly = 900, 800
    p.line([(lx + 70, ly - 60), (lx, ly - 60), (lx, ly - 30)], 6, 0.4, ink=PAPER)
    cage = [(lx - 30, ly - 30), (lx + 30, ly - 30), (lx + 36, ly + 50), (lx - 36, ly + 50)]
    p.el(p.hand(cage, 0.6, True), RED, True, 5, offset=True)
    p.raw(f'<path d="{p.hand(ell(lx, ly + 12, 16, 22, 12), 0.6, True)}" fill="{WHITE}"/>')
    for k in (-1, 0, 1):
        p.line([(lx + k * 18, ly - 28), (lx + k * 20, ly + 48)], 3, 0.3)
    # sol de terre battue
    p.raw(f'<path d="{p.hand([(-20, 1130), (W + 20, 1120), (W + 20, H + 20), (-20, H + 20)], 1, True)}" fill="{INK}"/>')
    p.line([(-20, 1128), (W + 20, 1118)], 5, 1.5, ink=PAPER)
    gouge_rows(p, 300, W + 20, 1150, H, 30, 2, 6, seg=(40, 160), holes=(20, 90))
    # le mot à la craie, lettre par lettre, tracé à main levée au milieu du mur
    for k, strokes in enumerate(LETTERS[:n_letters]):
        ox = 110 + k * 178
        for st in strokes:
            pts = [(ox + x * 1.5, 470 + y * 2.0 + (k % 2) * 6) for x, y in st]
            p.raw(f'<path d="{p.hand(pts, 2.5)}" fill="none" stroke="{BLUE}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round" transform="translate(9,8)" opacity="0.7" filter="url(#spk)"/>')
            p.raw(f'<path d="{p.hand(pts, 2.5)}" fill="none" stroke="{PAPER}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round" filter="url(#spk)"/>')
    p.raw(grain())
    return p.svg()


def soldier_back(i):
    """Bardamu de dos, petit, sous la lanterne : képi, capote bleue, pantalon garance."""
    p = Pen(6300 + i)
    x, by, h = 720, 1250, 330
    u = h / 8.0
    sway = [0, 3, -2, 1][i % 4]
    for d in (-0.42, 0.42):
        leg = [(x + d * u, by - 3.4 * u), (x + d * u * 1.1, by - 1.6 * u), (x + d * u * 1.05, by - 0.1 * u)]
        p.raw(f'<path d="{sm(leg, False, n=4)}" fill="none" stroke="{INK}" stroke-width="{0.7 * u + 7:.1f}" stroke-linecap="round"/>')
        p.raw(f'<path d="{sm(leg, False, n=4)}" fill="none" stroke="{RED}" stroke-width="{0.7 * u:.1f}" stroke-linecap="round"/>')
        p.raw(f'<path d="{sm(ell(x + d * u * 1.05, by, 0.38 * u, 0.18 * u, 10), n=3)}" fill="{INK}"/>')
    coat = [(x - 0.75 * u, by - 6.8 * u), (x + 0.75 * u, by - 6.8 * u), (x + 1.15 * u, by - 4.8 * u), (x + 1.25 * u, by - 2.6 * u),
            (x - 1.25 * u, by - 2.6 * u), (x - 1.15 * u, by - 4.8 * u)]
    under(p, p.hand(coat, 0.6, True), None, 6, base=BLUE)
    p.line([(x, by - 6.6 * u), (x + 0.04 * u, by - 2.7 * u)], 4, 0.6)   # fente du dos
    p.line([(x - 1.1 * u, by - 4.6 * u), (x + 1.1 * u, by - 4.6 * u)], 6, 0.4)
    for sgn in (-1, 1):   # bras pendants, mains en poing
        arm = [(x + sgn * 0.85 * u, by - 6.5 * u), (x + sgn * 1.25 * u, by - 5.0 * u), (x + sgn * 1.25 * u, by - 3.6 * u)]
        p.raw(f'<path d="{sm(arm, False, n=4)}" fill="none" stroke="{INK}" stroke-width="{0.46 * u + 7:.1f}" stroke-linecap="round"/>')
        p.raw(f'<path d="{sm(arm, False, n=4)}" fill="none" stroke="{BLUE}" stroke-width="{0.46 * u:.1f}" stroke-linecap="round"/>')
        p.raw(f'<circle cx="{x + sgn * 1.25 * u:.1f}" cy="{by - 3.4 * u:.1f}" r="{0.24 * u:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
    hx, hy = x + sway, by - 7.45 * u
    p.el(p.hand(ell(hx, hy, 0.55 * u, 0.62 * u, 14), 0.4, True), None, True, 5)
    p.raw(f'<path d="{sm(ell(hx, hy + 0.1 * u, 0.5 * u, 0.5 * u, 12), n=3)}" fill="{INK}"/>')   # nuque, cheveux ras
    kepi = [(hx - 0.56 * u, hy - 0.2 * u), (hx - 0.48 * u, hy - 1.1 * u), (hx + 0.48 * u, hy - 1.1 * u), (hx + 0.56 * u, hy - 0.2 * u)]
    p.raw(f'<path d="{p.hand(kepi, 0.3, True)}" fill="{RED}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    p.raw(f'<path d="{p.hand([(hx - 0.58 * u, hy - 0.42 * u), (hx + 0.58 * u, hy - 0.42 * u), (hx + 0.56 * u, hy - 0.18 * u), (hx - 0.56 * u, hy - 0.18 * u)], 0.3, True)}" fill="{BLUE}" stroke="{INK}" stroke-width="4"/>')
    return p.svg()


# ################################################################ PLAN 4 : « Ça a débuté comme ça. » à la plume (texte qui s'écrit)
STEPS = [("Ça", ""), ("Ça a", ""), ("Ça a débuté", ""), ("Ça a débuté", "comme"), ("Ça a débuté", "comme ça.")]
PEN_AT = [(340, 565), (430, 565), (712, 572), (480, 750), (735, 760)]


def desk_bg(step, seed=604):
    l1, l2 = STEPS[min(step, len(STEPS) - 1)]
    p = Pen(seed)
    night(p)
    gouge_rows(p, -20, W + 20, 20, 300, 36, 1.6, 2.4, seg=(40, 140), holes=(40, 180))
    # bureau, lueur de la lampe
    p.raw(f'<path d="{p.hand([(-20, 300), (W + 20, 290), (W + 20, H + 20), (-20, H + 20)], 1, True)}" fill="{INK}"/>')
    light_pool(p, 560, 660, 620, 470, core=0.3, gap=17)
    # la lampe (pied et abat-jour en haut à gauche)
    shade = [(30, 120), (230, 110), (290, 250), (-20, 262)]
    under(p, p.hand(shade, 1, True), RED, 6)
    p.line([(130, 262), (140, 330)], 10, 0.5, ink=PAPER)
    rays(p, 135, 270, range(30, 150, 20), 60, 140, 9)
    # le cahier ouvert
    pg = [(130, 380), (540, 360), (960, 384), (950, 1010), (540, 990), (140, 1012)]
    under(p, p.hand(pg, 1.2, True), None, 6)
    p.line([(540, 362), (542, 990)], 5, 0.8)
    p.raw(f'<path d="{p.hand([(530, 364), (550, 364), (552, 988), (532, 988)], 0.6, True)}" fill="url(#dots1)" opacity="0.6"/>')
    for k in range(13):   # lignes réglées bleues
        y = 440 + k * 44
        p.line([(170, y), (510, y - 6)], 2, 0.6, ink=BLUE)
        p.line([(580, y - 6), (920, y)], 2, 0.6, ink=BLUE)
    p.line([(220, 400), (220, 990)], 2.5, 0.6, ink=RED)    # marge
    # encrier, livres, buvard
    ink_ = [(860, 1060), (960, 1056), (970, 1160), (850, 1164)]
    under(p, p.hand(ink_, 0.8, True), "url(#hatch1)", 5)
    p.raw(f'<path d="{p.hand(ell(910, 1060, 34, 12, 12), 0.6, True)}" fill="{INK}"/>')
    for k, (y, col) in enumerate(((1100, BLUE), (1150, RED), (1200, None))):
        bk = [(60 + k * 10, y), (420 - k * 14, y - 6), (424 - k * 14, y + 44), (64 + k * 10, y + 48)]
        under(p, p.hand(bk, 0.8, True), col, 5)
    # le texte, à la plume, encre bleue
    if l1:
        p.text(250, 560, l1, 96, "Cardo, serif", 400, italic=True, fill=BLUE, rotate=-3)
    if l2:
        p.text(300, 740, l2, 96, "Cardo, serif", 400, italic=True, fill=BLUE, rotate=-2)
    p.raw(grain())
    return p.svg()


def quill(i, step):
    """Le porte-plume, pointe sur la fin du mot écrit."""
    p = Pen(6400 + i)
    x, y = PEN_AT[min(step, len(PEN_AT) - 1)]
    jig = [(0, 0), (4, -3), (-2, 2), (3, 1)][i % 4]
    x += jig[0]; y += jig[1]
    body = [(x, y), (x + 40, y - 70), (x + 250, y - 420), (x + 276, y - 402), (x + 56, y - 56)]
    under(p, p.hand(body, 0.5, True), BLUE, 5)
    nib = [(x - 2, y + 4), (x + 20, y - 40), (x + 50, y - 54), (x + 36, y - 20)]
    under(p, p.hand(nib, 0.4, True), None, 4, base=WHITE)
    p.line([(x + 6, y - 6), (x + 28, y - 34)], 2.5, 0.2)
    p.line([(x + 120, y - 190), (x + 220, y - 360)], 4, 0.5, ink=WHITE)
    return p.svg()


# ################################################################ PLAN 5 : l'étudiant en médecine (boucle)
def classroom_bg():
    p = Pen(605)
    night(p)
    # fenêtre haute à droite : la seule lumière
    win = [(700, 60), (1040, 50), (1046, 560), (706, 570)]
    p.raw(f'<path d="{p.hand(win, 1.2, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand(win, 1.2, True)}" fill="url(#dots1)" opacity="0.5"/>')
    p.line([(872, 56), (876, 566)], 10, 0.8); p.line([(702, 310), (1044, 302)], 10, 0.8)
    for k in range(10):   # rayons qui traversent la salle
        x = 700 + k * 34
        cut(p, [(x, 580), (x - 220, 900), (x - 380, 1160)], max(2, 9 - k * 0.6))
    # le squelette de démonstration, à gauche, sur sa potence (tailles claires)
    sx = 190
    p.line([(sx, 60), (sx, 1120)], 7, 0.6, ink=PAPER)
    p.line([(sx - 90, 1120), (sx + 90, 1120)], 8, 0.6, ink=PAPER)
    skull = ell(sx, 210, 58, 66, 16)
    p.raw(f'<path d="{p.hand(skull, 1, True)}" fill="{PAPER}"/>')
    for ex in (-22, 22):
        p.raw(f'<path d="{sm(ell(sx + ex, 204, 15, 17, 10), n=3)}" fill="{INK}"/>')
    p.raw(f'<path d="{sm([(sx - 6, 232), (sx + 6, 232), (sx, 246)], n=2)}" fill="{INK}"/>')
    for k in range(5):
        p.line([(sx - 26 + k * 13, 258), (sx - 26 + k * 13, 274)], 3, 0.2)
    p.line([(sx, 276), (sx, 660)], 9, 0.4, ink=PAPER)    # colonne
    for k in range(6):   # côtes
        y = 340 + k * 38
        w = 90 - abs(k - 2) * 8
        p.line([(sx, y), (sx - w, y + 24), (sx - w + 10, y + 44)], 6, 0.6, ink=PAPER)
        p.line([(sx, y), (sx + w, y + 24), (sx + w - 10, y + 44)], 6, 0.6, ink=PAPER)
    p.line([(sx - 80, 330), (sx - 130, 520), (sx - 140, 700)], 7, 0.6, ink=PAPER)   # bras
    p.line([(sx + 80, 330), (sx + 120, 520), (sx + 110, 700)], 7, 0.6, ink=PAPER)
    pel = [(sx - 70, 660), (sx + 70, 660), (sx + 50, 720), (sx - 50, 720)]
    p.raw(f'<path d="{p.hand(pel, 1, True)}" fill="none" stroke="{PAPER}" stroke-width="7"/>')
    for d in (-30, 30):
        p.line([(sx + d, 720), (sx + d * 1.4, 900), (sx + d * 1.2, 1080)], 7, 0.6, ink=PAPER)
    # étagère de bocaux en haut au centre
    p.line([(330, 330), (660, 322)], 8, 0.6, ink=PAPER)
    for k, x in enumerate((360, 450, 540, 610)):
        jar = [(x, 326), (x, 250), (x + 10, 236), (x + 56, 236), (x + 66, 250), (x + 66, 326)]
        p.el(p.hand(jar, 0.6, True), BLUE if k % 2 else RED, True, 4)
    # tableau noir au fond, quelques traits de craie (sans texte lisible)
    p.raw(f'<path d="{p.hand([(330, 420), (660, 412), (664, 640), (334, 648)], 1, True)}" fill="none" stroke="{PAPER}" stroke-width="5"/>')
    p.line([(360, 470), (520, 460)], 3, 1.5, ink=PAPER); p.line([(370, 520), (600, 512)], 3, 1.5, ink=PAPER)
    p.raw(f'<path d="{p.hand(ell(560, 580, 50, 30, 12), 1, True)}" fill="none" stroke="{PAPER}" stroke-width="3"/>')
    # bas allégé : parquet en gouges larges et calmes
    gouge_rows(p, -20, W + 20, 1150, H, 44, 2, 4, seg=(120, 320), holes=(30, 120))
    p.raw(grain())
    return p.svg()


def student(i):
    """Bardamu en buste, de profil vers la droite, un gros livre d'anatomie serré sous le bras."""
    p = Pen(6500 + i)
    x, y = 600, 520
    s = 1.55
    bob = [0, 3, 1, -2][i % 4]
    y += bob
    bust_suit(p, x, y, s, flip=1)
    bardamu_head(p, x, y, s, flip=1, eye="open")
    # le livre sous le bras gauche (au premier plan) : tranche bleue, titre
    bk = [(430, 860), (760, 820), (790, 1110), (450, 1150)]
    under(p, p.hand(bk, 0.8, True), BLUE, 7)
    for k in range(5):
        p.line([(450 + k * 4, 1124 - k * 6), (780 + k * 3, 1086 - k * 6)], 2.5, 0.4)
    p.text(600, 960, "ANATOMIE", 46, "Liberation Serif, serif", 700, anchor="middle", rotate=-6, spacing=3)
    p.line([(500, 990), (700, 966)], 3, 0.6)
    # l'avant-bras qui serre le livre, poing en dessous
    arm = [(420, 700), (380, 920), (470, 1060), (620, 1080)]
    p.raw(f'<path d="{taper_d(arm, 110, "x")}" fill="{INK}"/>')
    p.raw(f'<path d="{taper_d(arm, 110, "x")}" fill="{BLUE}" transform="translate({-DX},{-DY})" filter="url(#spk)"/>')
    p.raw(f'<path d="{taper_d(arm, 110, "x")}" fill="{INK}"/>')
    cut(p, [(400, 760), (390, 900)], 6)
    fist(p, 660, 1078, 0.85, flip=1, cuff=True)
    return p.svg()


# ################################################################ PLAN 6 : la dispute place Clichy (boucle)
def clichy_bg():
    p = Pen(606)
    night(p)
    gouge_sky(p, 260)
    # façades d'immeubles haussmanniens, quelques fenêtres allumées
    for x0, x1, top in ((-20, 300, 200), (300, 640, 160), (640, 1100, 220)):
        p.raw(f'<path d="{p.hand([(x0, top), (x1, top - 6), (x1, 760), (x0, 760)], 1, True)}" fill="{INK}"/>')
        p.line([(x0, top), (x1, top - 6)], 5, 1, ink=PAPER)
        for r in range(4):
            for c in range(int((x1 - x0) / 80)):
                wx, wy = x0 + 26 + c * 80, top + 40 + r * 120
                win = [(wx, wy), (wx + 40, wy), (wx + 40, wy + 70), (wx, wy + 70)]
                lit = p.R.random() < 0.18
                p.raw(f'<path d="{p.hand(win, 1, True)}" fill="{PAPER if lit else "none"}" stroke="{PAPER}" stroke-width="2.5"/>')
                if lit:
                    p.raw(f'<path d="{p.hand(win, 1, True)}" fill="url(#dots1)" opacity="0.6"/>')
    # colonne Morris à gauche
    cm = [(40, 420), (160, 420), (166, 900), (34, 900)]
    under(p, p.hand(cm, 1, True), None, 6, base=INK)
    p.raw(f'<path d="{p.hand([(40, 420), (100, 360), (160, 420)], 1, True)}" fill="{INK}" stroke="{PAPER}" stroke-width="5"/>')
    for k, col in enumerate((RED, BLUE)):
        af = [(52, 480 + k * 170), (150, 480 + k * 170), (150, 620 + k * 170), (52, 620 + k * 170)]
        p.el(p.hand(af, 0.8, True), col, True, 4)
        p.line([(66, 520 + k * 170), (136, 520 + k * 170)], 6, 0.5)
    # réverbère à droite + la lueur de la terrasse (plus petite qu'au plan 1)
    p.line([(930, 940), (934, 380)], 12, 0.6, ink=PAPER)
    lamp_globe(p, 934, 350, 34)
    p.raw(f'<rect x="0" y="760" width="{W}" height="{H - 760}" fill="{INK}"/>')
    light_pool(p, 560, 960, 500, 230, core=0.3, gap=16)
    cobbles(p, -20, W + 20, 1080, H + 10, dens=0.45)
    p.raw(grain())
    return p.svg()


def seated(p, x, by, s, flip, arm_ang, hat=None, moustache=False, back=BLUE, rise_fist=False):
    """Homme attablé de profil : buste en aplat, tête de profil, avant-bras qui gesticule."""
    T = lambda pts: [(x + flip * s * a, by + s * b) for a, b in pts]
    torso = [(-70, -380), (40, -390), (90, -300), (100, -120), (60, 0), (-100, 0), (-110, -200)]
    p.silhouette_fill(p.hand(T(torso), 1, True), back=back)
    thigh = [(-60, -30), (120, -40), (130, 20), (-70, 30)]
    p.silhouette_fill(p.hand(T(thigh), 1, True), back=back)
    p.raw(f'<path d="{taper_d(T([(120, -10), (130, 120), (120, 230)]), 46 * s, "x")}" fill="{INK}"/>')
    p.raw(f'<path d="{sm(ell(x + flip * s * 150, by + s * 236, 40 * s, 14 * s, 10), n=3)}" fill="{INK}"/>')
    cut(p, T([(-20, -360), (40, -200), (30, -60)]), 5 * s)
    # col blanc
    p.el(p.hand(T([(-30, -392), (30, -394), (40, -360), (-20, -356)]), 0.4, True), None, True, 3)
    # tête
    if hat == "canotier":
        head_y = by - s * 470
    else:
        head_y = by - s * 470
    hs = 0.62 * s
    if moustache:
        p_head = profile_other(p, x + flip * s * 10, head_y, hs, flip, hat)
    else:
        bardamu_head(p, x + flip * s * 10, head_y, hs, flip, eye="narrow" if rise_fist else "open", mouth="open")
    # bras : épaule -> coude -> poing (angle en degrés, 0 = horizontal vers l'avant, 90 = levé)
    sx, sy = x + flip * s * 20, by - s * 330
    a = math.radians(arm_ang)
    ex, ey = sx + flip * s * 120, sy + s * 70
    hx, hy = ex + flip * math.cos(a) * s * 130, ey - math.sin(a) * s * 130
    p.raw(f'<path d="{sm([(sx, sy), (ex, ey), (hx, hy)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="{56 * s:.1f}" stroke-linecap="round"/>')
    p.raw(f'<path d="{sm([(sx, sy), (ex, ey), (hx, hy)], False, n=4)}" fill="none" stroke="{back}" stroke-width="{56 * s:.1f}" stroke-linecap="round" transform="translate({-DX},{-DY})" filter="url(#spk)" opacity="0.7"/>')
    p.raw(f'<path d="{sm([(sx, sy), (ex, ey), (hx, hy)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="{48 * s:.1f}" stroke-linecap="round"/>')
    if hat == "canotier":
        open_hand(p, hx + flip * 10 * s, hy, 0.75 * s, flip=flip)
    else:
        p.raw(f'<g transform="rotate({-flip * arm_ang * 0.8:.1f} {hx:.1f} {hy:.1f})">')
        fist(p, hx + flip * 24 * s, hy, 0.6 * s, flip=flip, cuff=False)
        p.raw('</g>')
    return hx, hy


def profile_other(p, x, y, s, flip, hat):
    """Arthur Ganate : visage plus rond, moustache, canotier."""
    T = lambda pts: [(x + flip * s * a, y + s * b) for a, b in pts]
    face = [(-90, 0), (-92, -50), (-60, -100), (0, -116), (60, -96), (84, -56), (86, -20), (112, 8), (96, 20), (98, 40),
            (90, 60), (80, 90), (40, 110), (0, 106), (-40, 80), (-76, 40)]
    p.el(p.hand(T(face), 0.7, True), None, True, max(3, 5 * s))
    p.raw(f'<path d="{sm(T([(-90, 0), (-92, -50), (-50, -20), (-20, 40), (0, 106), (-40, 80), (-76, 40)]), n=4)}" fill="{RED}" filter="url(#spk)"/>')
    p.raw(f'<path d="{taper_d(T([(60, 36), (90, 30), (122, 40)]), 22 * s, "x")}" fill="{INK}"/>')   # moustache
    p.line(T([(50, -54), (78, -50)]), max(2.5, 6 * s), 0.3)
    p.raw(f'<path d="{sm(T([(52, -34), (64, -40), (76, -34), (64, -28)]), n=3)}" fill="{INK}"/>')
    p.line(T([(-34, -20), (-48, -14), (-50, 10), (-36, 18)]), max(2, 4.5 * s), 0.3)
    p.raw(f'<path d="{p.hand(T([(-94, -10), (-98, -70), (-60, -112), (-20, -110), (-50, -70), (-66, -20)]), 0.6, True)}" fill="{INK}"/>')
    if hat == "canotier":
        cr = [(-80, -86), (-76, -150), (56, -150), (60, -86)]
        p.raw(f'<path d="{p.hand(T(cr), 0.5, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="{max(3, 5 * s):.1f}" stroke-linejoin="round"/>')
        p.raw(f'<path d="{taper_d(T([(-78, -106), (-10, -108), (58, -106)]), 22 * s, "x")}" fill="{RED}"/>')
        brim = [(-130, -84), (0, -96), (120, -88), (124, -74), (0, -80), (-130, -70)]
        p.raw(f'<path d="{p.hand(T(brim), 0.5, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="{max(3, 5 * s):.1f}" stroke-linejoin="round"/>')
        for k in range(6):
            p.line(T([(-66 + k * 22, -146), (-66 + k * 22, -112)]), max(1.5, 2.4 * s), 0.3)


def disputants(i):
    p = Pen(6600 + i)
    # la table entre eux
    top = [(380, 900), (720, 896), (732, 930), (370, 934)]
    under(p, p.hand(top, 0.8, True), "url(#dots1)", 6)
    p.line([(550, 934), (552, 1130)], 12, 0.5)
    p.line([(470, 1140), (640, 1134)], 10, 0.5)
    for gx in (470, 600):
        g = [(gx, 840), (gx + 34, 840), (gx + 30, 896), (gx + 4, 896)]
        p.el(p.hand(g, 0.5, True), None, True, 4)
        p.raw(f'<path d="{p.hand([(gx + 4, 866), (gx + 30, 866), (gx + 30, 896), (gx + 4, 896)], 0.3, True)}" fill="{RED}"/>')
    # Bardamu à gauche (poing levé qui monte et descend), Arthur à droite (main qui tranche)
    a1 = [72, 84, 66, 88][i % 4]
    a2 = [12, 20, 8, 18][i % 4]
    seated(p, 250, 1000, 1.0, 1, a1, back=BLUE, rise_fist=True)
    seated(p, 850, 1000, 1.0, -1, a2, hat="canotier", moustache=True, back=RED)
    fx = 250 + 120 + math.cos(math.radians(a1)) * 130
    fy = 1000 - 330 + 70 - math.sin(math.radians(a1)) * 130
    motion_lines(p, [((fx - 70, fy - 40), (fx - 96, fy - 58)), ((fx + 90, fy - 30), (fx + 118, fy - 44))], 5)
    return p.svg()


# ################################################################ PLANS
def plans():
    P = {}
    # plan 1 (1,9 s, une fois) : le régiment traverse, Bardamu se lève -> 15 images
    b1, tb1 = terrace_bg(), terrace_table()
    n = 15
    P["v1"] = []
    for i, s in enumerate(once_seeds(n)):
        t = i / (n - 1)
        P["v1"].append([doc(b1, s, False, wob=4.5), doc(regiment(t, 1000 + i), s, True, (8, 10, 6, 0.4)),
                        doc(bardamu_rising(t, 1100 + i), s, True, (14, 18, 10, 0.45)), doc(tb1, s, True, (10, 12, 8, 0.4))])
    # plans 2, 5, 6 (boucle, 4 images)
    b2, np2, b5, b6 = table_close_bg(), newspaper_bg(), classroom_bg(), clichy_bg()
    P["v2"], P["v5"], P["v6"] = [], [], []
    for i, s in enumerate(SEEDS[:4]):
        P["v2"].append([doc(b2, s, False, wob=4.5), doc(np2, s, False, wob=4.5), doc(fists(i), s, True, (14, 18, 10, 0.45))])
        P["v5"].append([doc(b5, s, False, wob=4.5), doc(student(i), s, True, (14, 18, 10, 0.45))])
        P["v6"].append([doc(b6, s, False, wob=4.5), doc(disputants(i), s, True, (12, 16, 10, 0.45))])
    # plan 3 (seq) : L, LÂ, LÂC, LÂCH, puis LÂCHE + 2 images de frémissement
    P["v3"] = []
    for i, s in enumerate([3, 21, 40, 57, 74, 91, 108]):
        P["v3"].append([doc(wall_bg(min(i + 1, 5)), s, False, wob=4.5), doc(soldier_back(i), s, True, (10, 12, 8, 0.45))])
    # plan 4 (seq) : Ça / Ça a / Ça a débuté / + comme / + comme ça. + 2 images de frémissement
    P["v4"] = []
    for i, s in enumerate([3, 21, 40, 57, 74, 91, 108]):
        st = min(i, 4)
        P["v4"].append([doc(desk_bg(st), s, False, wob=4.5), doc(quill(i, st), s, True, (12, 16, 10, 0.45))])
    return {k: P[k] for k in ("v1", "v2", "v3", "v4", "v5", "v6")}


if __name__ == "__main__":
    draft = "--brouillon" in _args
    only = [a for a in _args if not a.startswith("--")]
    P = plans()
    if only:
        P = {k: v for k, v in P.items() if k in only}
    print(make_plans(P, "out", "img", draft=draft, book=BOOK))
