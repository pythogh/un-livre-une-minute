#!/usr/bin/env python3
"""Voyage au bout de la nuit (N° 06) : encres bleu Céline #3a7cb8 + rouge garance #c8373a, mode gravure inversée.
Règle du livre : la nuit gagne. Chaque planche est un trou de lumière taillé dans le noir, avec une seule source
(lampe de terrasse, lanterne, lampe de bureau, fenêtre, réverbère) ; la zone éclairée se resserre au fil de
l'épisode ; seul le dernier plan s'ouvre sur l'aube. Bleu et garance = l'uniforme de 1914 (capote, pantalon).
Jamais de sang ; la violence reste hors champ.
Visages : toujours en contre-jour (profil noir découpé sur la lumière, liseré clair), aucun trait dessiné.
Plans 1 à 6 (v1-v6) : Bardamu se lève pendant que le drapeau passe (hook, un geste court puis l'image tient), les
poings sur la table, le cercle de silhouettes, le livre fermé sous la lampe (pas de texte dessiné), l'étudiant en
médecine devant la fenêtre, la dispute place Clichy.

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


# ================================================================ BARDAMU : la tête de profil, en contre-jour
# Choix validé : aucun trait de visage dessiné. Profil noir découpé sur la lumière, double bleu décalé,
# liseré clair le long du front, du nez, des lèvres et du menton ; éclat dans l'œil ; oreille taillée.
FACE = [(-92, 10), (-96, -40), (-80, -84), (-40, -112), (14, -118), (58, -100), (76, -70), (80, -46), (92, -34),
        (100, -10), (126, 26), (114, 36), (98, 36), (104, 48), (98, 56), (92, 62), (100, 72), (94, 84), (82, 98),
        (60, 112), (26, 116), (-6, 108), (-30, 90), (-52, 66), (-76, 44)]
HAIR = [(-96, 14), (-104, -40), (-90, -92), (-50, -128), (6, -136), (52, -126), (72, -106), (76, -90), (50, -94),
        (12, -96), (-24, -86), (-50, -62), (-62, -24), (-74, 10)]


def bardamu_head(p, x, y, s=1.0, flip=1, eye="open", mouth=None, shade=BLUE, brow=0, face=None, hair=None, rim=True):
    """Tête de profil en contre-jour (tournée vers la droite ; flip=-1 vers la gauche). mouth="open" : il parle."""
    T = lambda pts: [(x + flip * s * a, y + s * b) for a, b in pts]
    face = list(face or FACE)
    if mouth == "open":   # entaille de la bouche ouverte dans le profil
        i = face.index((98, 56))
        face[i:i + 2] = [(96, 56), (84, 62), (94, 66)]
    hair = hair or HAIR
    p.raw(f'<path d="{p.hand(T(face), 0.6, True)}" fill="{shade}" transform="translate({-DX * 1.6 * flip},{-DY})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(T(face), 0.6, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{p.hand(T(hair), 0.6, True)}" fill="{INK}"/>')
    if rim:
        r = face[5:21]
        w = max(2.5, 3.6 * s)
        cut(p, T(r[:6]), w, None, "x"); cut(p, T(r[5:12]), w * 0.8, None, "x"); cut(p, T(r[11:]), w * 0.9, None, "x")
    cut(p, T([(52, -40), (70, -42)]), max(2.5, 3 * s))                     # éclat de l'œil
    cut(p, T([(-40, -20), (-52, -4), (-44, 14)]), max(2, 2.2 * s))        # oreille
    cut(p, T([(-80, -100), (-40, -126), (20, -132)]), max(2, 2.6 * s))    # brosse


def arthur_head(p, x, y, s=1.0, flip=1, mouth=None):
    """Arthur Ganate en contre-jour : visage plus rond, moustache, canotier de paille (clair, ruban garance)."""
    T = lambda pts: [(x + flip * s * a, y + s * b) for a, b in pts]
    face = [(-90, 0), (-92, -50), (-60, -100), (0, -116), (60, -96), (84, -56), (86, -20), (112, 8), (100, 22),
            (124, 34), (118, 46), (96, 44), (92, 60), (80, 90), (40, 110), (0, 106), (-40, 80), (-76, 40)]
    bardamu_head(p, x, y, s, flip, face=face, hair=[(-94, -10), (-98, -70), (-60, -112), (-20, -110), (-50, -70), (-66, -20)], shade=RED)
    cr = [(-80, -86), (-76, -150), (56, -150), (60, -86)]
    p.raw(f'<path d="{p.hand(T(cr), 0.5, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="{max(3, 5 * s):.1f}" stroke-linejoin="round"/>')
    p.raw(f'<path d="{taper_d(T([(-78, -106), (-10, -108), (58, -106)]), 22 * s, "x")}" fill="{RED}"/>')
    brim = [(-130, -84), (0, -96), (120, -88), (124, -74), (0, -80), (-130, -70)]
    p.raw(f'<path d="{p.hand(T(brim), 0.5, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="{max(3, 5 * s):.1f}" stroke-linejoin="round"/>')
    for k in range(6):
        p.line(T([(-66 + k * 22, -146), (-66 + k * 22, -112)]), max(1.5, 2.4 * s), 0.3)


def bust_suit(p, x, y, s=1.0, flip=1):
    """Cou + buste en veston (aplat noir à double bleu), col blanc, cravate garance ; sous la tête posée en (x, y)."""
    T = lambda pts: [(x + flip * s * a, y + s * b) for a, b in pts]
    neck = [(-70, 40), (30, 100), (40, 176), (-78, 176)]
    p.raw(f'<path d="{p.hand(T(neck), 0.6, True)}" fill="{INK}"/>')
    cut(p, T([(30, 104), (38, 170)]), max(2, 3 * s), None, "x")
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
def flag_pass(p, t):
    """Le drapeau et les clairons dépassent du store : ils traversent vite, porteurs cachés."""
    x = lerp(-260, 560, t)
    pole = [(x, 120), (x - 6, 470)]
    p.line(pole, 8, 0.3, ink=PAPER)
    wave = 14 * math.sin(t * 9)
    for k, col in enumerate((BLUE, PAPER, RED)):
        x0 = x + 4 + k * 70
        fl = [(x0, 126 + wave * k * 0.2), (x0 + 70, 128 + wave * (k + 1) * 0.2), (x0 + 70, 258 + wave * (k + 1) * 0.2), (x0, 256 + wave * k * 0.2)]
        p.raw(f'<path d="{p.hand(fl, 0.6, True)}" fill="{col}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    p.raw(f'<circle cx="{x:.1f}" cy="112" r="10" fill="{RED}" stroke="{PAPER}" stroke-width="3"/>')
    for k in range(2):   # deux clairons levés, pavillons garance
        bx = x + 300 + k * 110
        p.line([(bx - 40, 470), (bx, 300)], 10, 0.3, ink=PAPER)
        bell = [(bx - 8, 300), (bx + 30, 238), (bx + 58, 256), (bx + 14, 312)]
        p.el(p.hand(bell, 0.4, True), RED, True, 4)


def terrace_bg(t=1.0):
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
    flag_pass(p, t)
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
    """Bardamu au premier plan à droite, en contre-jour sur la vitrine, qui se lève d'un coup (t = 0 -> 1)."""
    p = Pen(seed)
    rise = ease(t)
    y = lerp(720, 520, rise)
    x = 860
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


# ################################################################ PLAN 3 : le cercle de silhouettes (boucle, sous-titres en haut)
def soldier_sil(p, x, by, h, back=BLUE, facing=True):
    """Fantassin en silhouette noire (capote évasée, képi, fusil), double bleu décalé : il regarde vers le centre."""
    u = h / 8.0
    def shape():
        coat = [(x - 0.5 * u, by - 7.0 * u), (x + 0.5 * u, by - 7.0 * u), (x + 1.15 * u, by - 6.7 * u), (x + 1.05 * u, by - 4.6 * u),
                (x + 1.0 * u, by - 2.9 * u), (x + 0.55 * u, by - 2.8 * u), (x + 0.5 * u, by), (x + 0.08 * u, by), (x, by - 2.6 * u),
                (x - 0.08 * u, by), (x - 0.5 * u, by), (x - 0.55 * u, by - 2.8 * u), (x - 1.0 * u, by - 2.9 * u),
                (x - 1.05 * u, by - 4.6 * u), (x - 1.15 * u, by - 6.7 * u)]
        head = ell(x, by - 7.5 * u, 0.55 * u, 0.65 * u, 14)
        kepi = [(x - 0.55 * u, by - 7.7 * u), (x - 0.5 * u, by - 8.6 * u), (x + 0.5 * u, by - 8.6 * u), (x + 0.6 * u, by - 7.7 * u)]
        visor = [(x - 0.62 * u, by - 7.75 * u), (x + 0.68 * u, by - 7.75 * u), (x + 0.6 * u, by - 7.55 * u), (x - 0.56 * u, by - 7.55 * u)]
        gun = [(x + 1.05 * u, by - 1.2 * u), (x + 1.25 * u, by - 9.0 * u), (x + 1.4 * u, by - 9.0 * u), (x + 1.25 * u, by - 1.2 * u)]
        bayo = [(x + 1.27 * u, by - 9.0 * u), (x + 1.31 * u, by - 10.6 * u), (x + 1.38 * u, by - 9.0 * u)]
        return [p.hand(coat, 0.8, True), p.hand(head, 0.6, True), p.hand(kepi, 0.4, True), poly(visor), poly(gun), poly(bayo)]
    for d in shape():
        p.raw(f'<path d="{d}" fill="{back}" transform="translate({-DX * 1.4},{-DY * 0.8})" filter="url(#spk)"/>')
    for d in shape():
        p.raw(f'<path d="{d}" fill="{INK}"/>')
    cut(p, [(x - 0.6 * u, by - 6.7 * u), (x - 1.0 * u, by - 5.0 * u), (x - 1.25 * u, by - 2.6 * u)], max(2, 0.08 * u), None, "x")


def ring_bg():
    p = Pen(603)
    night(p)
    gouge_sky(p, 360)
    p.raw(f'<rect x="0" y="420" width="{W}" height="{H - 420}" fill="{INK}"/>')
    # la lueur derrière le cercle (brume éclairée) et la petite flaque au centre, sur la terre battue
    light_pool(p, 560, 700, 620, 300, core=0.36, gap=15)
    light_pool(p, 560, 1050, 300, 130, core=0.3, gap=13)
    gouge_rows(p, -20, W + 20, 1200, H, 40, 2, 4, seg=(80, 260), holes=(40, 140))
    # le cercle du fond : silhouettes tournées vers lui
    for x, by, h in ((150, 900, 430), (300, 860, 400), (460, 840, 380), (650, 840, 380), (810, 860, 400), (960, 900, 430)):
        soldier_sil(p, x, by, h)
    p.raw(grain())
    return p.svg()


def ring_front():
    """Les deux silhouettes du premier plan, de dos, coupées par le cadre (calque devant Bardamu)."""
    p = Pen(613)
    soldier_sil(p, 60, 1560, 1100, back=BLUE)
    soldier_sil(p, 1040, 1600, 1150, back=BLUE)
    return p.svg()


def soldier_back(i):
    """Bardamu de dos, petit, sous la lanterne : képi, capote bleue, pantalon garance."""
    p = Pen(6300 + i)
    x, by, h = 560, 1080, 290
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


# ################################################################ PLAN 4 : le livre fermé sous la lampe (boucle, pas de texte dessiné)
def desk_bg(seed=604):
    p = Pen(seed)
    night(p)
    gouge_rows(p, -20, W + 20, 20, 300, 36, 1.6, 2.4, seg=(40, 140), holes=(40, 180))
    p.raw(f'<path d="{p.hand([(-20, 300), (W + 20, 290), (W + 20, H + 20), (-20, H + 20)], 1, True)}" fill="{INK}"/>')
    light_pool(p, 540, 700, 560, 420, core=0.3, gap=17)
    # la lampe : abat-jour garance en haut à gauche, rayons taillés
    shade = [(30, 120), (230, 110), (290, 250), (-20, 262)]
    under(p, p.hand(shade, 1, True), RED, 6)
    p.line([(130, 262), (140, 330)], 10, 0.5, ink=PAPER)
    rays(p, 135, 270, range(30, 150, 20), 60, 140, 9)
    # encrier et porte-plume, à droite
    ink_ = [(860, 520), (960, 516), (970, 620), (850, 624)]
    under(p, p.hand(ink_, 0.8, True), "url(#hatch1)", 5)
    p.raw(f'<path d="{p.hand(ell(910, 520, 34, 12, 12), 0.6, True)}" fill="{INK}"/>')
    p.line([(900, 516), (980, 380)], 7, 0.4, ink=PAPER)
    # lunettes rondes posées, à gauche
    for cx in (190, 290):
        p.raw(f'<path d="{p.hand(ell(cx, 560, 44, 34, 14), 0.8, True)}" fill="none" stroke="{PAPER}" stroke-width="6"/>')
    p.line([(234, 556), (246, 556)], 6, 0.3, ink=PAPER)
    p.line([(146, 552), (90, 520)], 5, 0.5, ink=PAPER)
    # feuillets en désordre sous le livre
    for k, (dx, a) in enumerate(((-30, -6), (40, 4), (0, -2))):
        sh = rot([(300 + dx, 640), (820 + dx, 630), (830 + dx, 1000), (310 + dx, 1010)], 560, 820, a)
        under(p, p.hand(sh, 1, True), None, 4)
        for j in range(6):
            yy = 690 + j * 46
            p.line(rot([(340 + dx, yy), (780 + dx, yy - 4)], 560, 820, a), 2, 0.8, ink=BLUE)
    p.raw(grain())
    return p.svg()


def closed_book(i):
    """Le livre fermé, posé de trois quarts sur les feuillets : toile bleue, dos garance, tranche papier, signet."""
    p = Pen(6400 + i)
    lift = [0, 2, -1, 1][i % 4]
    cover = [(330, 600 + lift), (790, 580 + lift), (840, 880 + lift), (360, 910 + lift)]
    edge = [(360, 910 + lift), (840, 880 + lift), (842, 930 + lift), (362, 962 + lift)]
    spine = [(300, 610 + lift), (330, 600 + lift), (360, 910 + lift), (362, 962 + lift), (326, 966 + lift), (296, 664 + lift)]
    under(p, p.hand(edge, 0.6, True), None, 6)
    for k in range(4):
        p.line([(380, 922 + k * 10 + lift), (830, 892 + k * 10 + lift)], 2, 0.6)
    under(p, p.hand(spine, 0.6, True), RED, 6)
    for y in (680, 860):
        p.line([(304, y + lift), (346, y - 6 + lift)], 5, 0.3)
    under(p, p.hand(cover, 0.8, True), "url(#hatch1)", 7)
    frame = [(380, 640 + lift), (770, 624 + lift), (806, 848 + lift), (404, 870 + lift)]
    p.raw(f'<path d="{p.hand(frame, 0.8, True)}" fill="none" stroke="{INK}" stroke-width="4"/>')
    p.raw(f'<path d="{p.hand(ell(594, 744 + lift, 60, 46, 16), 0.8, True)}" fill="none" stroke="{INK}" stroke-width="4"/>')
    sw = [0, 6, -4, 3][i % 4]
    ribbon = [(600, 930 + lift), (624, 930 + lift), (630 + sw, 1040), (614 + sw, 1026), (598 + sw, 1044)]
    p.el(p.hand(ribbon, 0.4, True), RED, True, 4)
    return p.svg()


# ################################################################ PLAN 5 : l'étudiant en médecine (boucle)
def classroom_bg():
    p = Pen(605)
    night(p)
    # fenêtre haute à droite : la seule lumière
    win = [(600, 40), (1046, 30), (1052, 700), (606, 710)]
    p.raw(f'<path d="{p.hand(win, 1.2, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand(win, 1.2, True)}" fill="url(#dots1)" opacity="0.5"/>')
    p.line([(826, 36), (830, 706)], 10, 0.8); p.line([(602, 360), (1050, 352)], 10, 0.8)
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
    p.raw('<g transform="translate(110,-110)">')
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
    p.raw('</g>')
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
    vit = [(200, 440), (920, 432), (926, 760), (196, 764)]
    p.raw(f'<path d="{p.hand(vit, 1.2, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand(vit, 1.2, True)}" fill="url(#dots1)" opacity="0.55"/>')
    for x in (440, 680):
        p.line([(x, 436), (x + 2, 762)], 10, 0.8)
    p.raw(f'<path d="{p.hand([(196, 690), (926, 686), (926, 764), (196, 764)], 1, True)}" fill="{INK}"/>')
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
        arthur_head(p, x + flip * s * 10, head_y, hs, flip)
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
    # plan 1 (1,9 s, une fois) : un seul geste court -> il se lève en 0,9 s pendant que drapeau et clairons passent,
    # puis l'image tient (frémissement) jusqu'à la fin du plan ; 15 images
    tb1 = terrace_table()
    n = 15
    P["v1"] = []
    for i, s in enumerate(once_seeds(n)):
        t = ease(min(1.0, i / 7))
        P["v1"].append([doc(terrace_bg(t), s, False, wob=4.5),
                        doc(bardamu_rising(t, 1100 + i), s, True, (14, 18, 10, 0.45)), doc(tb1, s, True, (10, 12, 8, 0.4))])
    # plans 2, 5, 6 (boucle, 4 images)
    b2, np2, b5, b6 = table_close_bg(), newspaper_bg(), classroom_bg(), clichy_bg()
    b3, f3, b4 = ring_bg(), ring_front(), desk_bg()
    P["v3"], P["v4"] = [], []
    P["v2"], P["v5"], P["v6"] = [], [], []
    for i, s in enumerate(SEEDS[:4]):
        P["v2"].append([doc(b2, s, False, wob=4.5), doc(np2, s, False, wob=4.5), doc(fists(i), s, True, (14, 18, 10, 0.45))])
        P["v5"].append([doc(b5, s, False, wob=4.5), doc(student(i), s, True, (14, 18, 10, 0.45))])
        P["v6"].append([doc(b6, s, False, wob=4.5), doc(disputants(i), s, True, (12, 16, 10, 0.45))])
        P["v3"].append([doc(b3, s, False, wob=4.5), doc(soldier_back(i), s, True, (10, 12, 8, 0.45)), doc(f3, s, False, wob=4.5)])
        P["v4"].append([doc(b4, s, False, wob=4.5), doc(closed_book(i), s, True, (14, 18, 10, 0.45))])
    return {k: P[k] for k in ("v1", "v2", "v3", "v4", "v5", "v6")}


if __name__ == "__main__":
    draft = "--brouillon" in _args
    only = [a for a in _args if not a.startswith("--")]
    P = plans()
    if only:
        P = {k: v for k, v in P.items() if k in only}
    print(make_plans(P, "out", "img", draft=draft, book=BOOK))
