"""ARCHIVE · prototypes de raccords testés le 21 décembre 2026 (2 → 3 pièce, 18 → 19 ombre, 23 → 24 fumée et lune).
Non branchés : pour les réutiliser, importer ce module dans animation.py et appeler HOOKS[n](z, t) juste avant le rendu,
et jouer les plans de ONCE une seule fois. À supprimer une fois les raccords définitifs faits.

Raccords entre plans du livre 4 : retouches de la fin d'un plan et du début du suivant.

Chaque raccord ajoute une fonction appelée par animation.frame(n, t) juste avant le rendu :
elle modifie l'arbre SVG du plan au temps t (0 = début du plan, 1 = fin), joué une seule fois.
"""
import math, xml.etree.ElementTree as ET

INK, GOLD = '#241e21', '#c49a36'


def ease(a, b, t):
    f = max(0.0, min(1.0, (t - a) / (b - a)))
    return f * f * (3 - 2 * f)


def lin(a, b, t):
    return max(0.0, min(1.0, (t - a) / (b - a)))


# La pièce de la planche 2 (même dessin dans les deux plans).
COIN = ('<ellipse cx="4" cy="6" rx="54" ry="54" fill="#241e21"/>'
        '<ellipse cx="0" cy="0" rx="53" ry="53" fill="#c49a36" stroke="#241e21" stroke-width="5"/>'
        '<ellipse cx="0" cy="0" rx="42" ry="42" fill="none" stroke="#241e21" stroke-width="3"/>'
        '<path d="M-13 -13L2 -27V24M-13 25H16" fill="none" stroke="#241e21" stroke-width="9" '
        'stroke-linecap="round" stroke-linejoin="round"/>')


def coin(x, y, s, sx, sy, angle=0):
    """Pièce centrée en (x, y), échelle s, aplatie en sx (tranche) ou sy (à plat)."""
    return ET.fromstring(f'<g transform="translate({x:.1f} {y:.1f}) rotate({angle:.1f}) '
                         f'scale({s * sx:.3f} {s * sy:.3f})">{COIN}</g>')


# ---------------------------------------------------------------- 2 → 3 : la pièce qui roule
# Plan 2 : sur « l'argent », la grosse pièce du bas se redresse sur la tranche,
# puis roule vers le haut et sort du cadre : l'argent ne compte pas.
ROLL_UP = 0.13      # début du redressement (« l'argent »)
ROLL_GO = 0.27      # la pièce est sur la tranche et part
ROLL_OUT = 1.02     # elle sort par le haut pile à la coupe


def plan2(z, t):
    shadow, piece = z[16], z[17]
    if t < ROLL_UP:
        return
    up = ease(ROLL_UP, ROLL_GO, t)
    sx = 1 - 0.78 * up                       # face → tranche
    go = lin(ROLL_GO, ROLL_OUT, t)
    go = go * go * (1.6 - 0.6 * go)          # démarre doucement, file vers le haut
    x = 492 + 70 * go + 10 * math.sin(go * 9) * up
    y = 1190 - 10 * math.sin(up * math.pi) - 1330 * go
    wobble = 6 * math.sin(t * 40) * up * (1 - go)
    piece.set('transform', f'translate({x:.1f} {y:.1f}) rotate({wobble:.1f}) scale({1.45 * sx:.3f} 1.45)')
    # L'ombre suit, plus courte quand la pièce est debout.
    shadow.set('transform', f'translate({x - 40 + 22 * up:.1f} {y + 42 - 8 * up:.1f}) rotate(-15) '
                            f'scale({1.45 * (1 - 0.7 * up):.3f} {1.45 * (1 - 0.35 * up):.3f})')


# Plan 3 : la pièce entre par le bas à la même taille, ralentit dans le rai de lumière,
# tournoie et tombe à plat devant la porte du commissariat, sur « l'arrêter ».
HORIZON, NEAR = 735, 1360          # ligne d'horizon du couloir, bas de l'image
FALL_A, FALL_B = 0.50, 0.70        # tournoiement puis chute
LAND_X, LAND_Y = 548, 1010         # point de chute, devant la porte


def depth(y):
    return (y - HORIZON) / (NEAR - HORIZON)


def plan3(z, t):
    f = lin(0, FALL_A, t)
    roll = 1 - (1 - f) ** 2                                     # entre lancée, ralentit
    y = 1330 - (1330 - LAND_Y) * roll
    k = max(0.25, depth(y))
    x = 548 + 8 * math.sin(roll * 7) * (1 - roll)
    s = 1.6 * k
    spin = ease(FALL_A - 0.06, FALL_B, t)
    if spin <= 0:
        sx, sy, angle = 0.22, 1.0, 4 * math.sin(t * 30)
    else:
        # La pièce tournoie sur sa tranche de plus en plus vite, puis se couche.
        lay = ease(FALL_A + 0.06, FALL_B, t)
        phase = (spin ** 1.6) * 7 * math.pi
        sx = 0.22 + 0.78 * lay + 0.25 * abs(math.sin(phase)) * (1 - lay)
        sy = 1 - 0.66 * lay
        angle = 10 * math.sin(phase) * (1 - lay)
        x += 6 * math.sin(phase) * (1 - lay)
        y += 18 * s * lay                       # elle se pose sur le sol
    # Ombre portée vers nous : la lumière vient de la porte.
    shade = ET.fromstring(f'<ellipse cx="{x:.1f}" cy="{y + 50 * s * sy + 10 * k:.1f}" rx="{58 * s * (0.35 + 0.65 * sx):.1f}" '
                          f'ry="{20 * s:.1f}" fill="{INK}" opacity="0.38"/>')
    z.insert(89, shade)
    z.insert(90, coin(x, y, s, sx, sy, angle))
    # La caméra suit la pièce et s'approche doucement de son point de chute.
    push = 1 + 0.22 * ease(0.05, 0.85, t)
    for el in z:
        if el.tag != 'filter':
            el.set('transform', f'translate({LAND_X} {LAND_Y - 120}) scale({push:.4f}) '
                                f'translate({-LAND_X} {-(LAND_Y - 120)}) ' + el.get('transform', ''))


# ---------------------------------------------------------------- 18 → 19 : la même ombre
# Plan 18 : la grande ombre diagonale du plancher se resserre et se raccourcit jusqu'à prendre
# exactement la forme et la place de l'ombre du réverbère. Plan 19 (retourné en miroir pour que
# l'ombre parte dans le même sens) : l'ombre est là, le réverbère se dresse au-dessus, et la rue
# défile. L'ombre de la hache le suit dans sa fuite.
LAMP_OFFSET = 105                       # position du réverbère au début du 19 (au lieu de 350)
SHADOW_A = 0.55                         # l'ombre commence à se resserrer après « frappe »


def lamp_shadow_18():
    """Ombre du réverbère au début du 19, exprimée dans les coordonnées du plan 18."""
    pts = [(-13, 1103), (59, 1103), (-160, 1370), (-281, 1370)]
    out = []
    for lx, ly in pts:
        x = 1080 - (358 + LAMP_OFFSET + 0.89 * lx)       # réverbère, puis miroir
        y = 114 + 0.89 * ly
        X, Y = 540 + 1.12 * (x - 540), 680 + 1.12 * (y - 680)   # zoom du plan 19
        out.append((540 + (X - 540) / 1.04, 680 + (Y - 680) / 1.04))  # zoom de fin du plan 18
    # ordre du polygone d'origine : haut gauche, bas gauche, bas droite, haut droite
    (b0, b1, t0, t1) = out
    top = sorted([b0, b1]); bot = sorted([t0, t1])
    return [top[0], bot[0], bot[1], top[1]]


SHADOW_FROM = [(234, 853), (773, 1400), (889, 1400), (390, 723)]
SHADOW_TO = lamp_shadow_18()


def plan18(z, t):
    k = ease(SHADOW_A, 1.0, t)
    if k <= 0:
        return
    pts = [(a + (c - a) * k, b + (d - b) * k) for (a, b), (c, d) in zip(SHADOW_FROM, SHADOW_TO)]
    # le bas de l'ombre reste hors cadre
    pts = [(x, max(y, 1400) if y > 1300 else y) for x, y in pts]
    z[18].set('d', 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z')


def plan19(z, t):
    z[-1].set('transform', f'translate({LAMP_OFFSET - 350} 0) ' + z[-1].get('transform', ''))
    for el in z:
        if el.tag != 'filter':
            el.set('transform', 'matrix(-1 0 0 1 1080 0) ' + el.get('transform', ''))


# ---------------------------------------------------------------- 23 → 24 : la fumée devient la lune
# Plan 23 : la fumée de la cigarette du juge monte et se rassemble en un nuage rond, juste au-dessus
# du bout incandescent. Plan 24 : le même nuage est devant le ciel rouge, à la place exacte de la lune ;
# il se dissipe et la lune apparaît dessous.
CREAM = '#f6e8cb'
MOON = (627, 387, 123)                  # lune du plan 24 (centre, rayon)
EMBER = (596, 499)                      # bout de la cigarette du plan 23
PUFFS = [(-.45, -.30, .55), (.40, -.38, .52), (.00, -.55, .50), (-.55, .20, .50), (.50, .18, .52),
         (-.10, .45, .52), (.20, -.05, .62), (-.25, -.08, .58), (.30, .48, .45)]


def puffs(cx, cy, R, gather, spread=0.0, alpha=0.6):
    g = ET.Element('g')
    n = len(PUFFS)
    for i, (dx, dy, r) in enumerate(PUFFS):
        p = ease(i / n * 0.45, 0.55 + i / n * 0.45, gather)   # chaque bouffée part à son tour
        if p <= 0:
            continue
        fx, fy = cx + dx * R * (1 + spread), cy + dy * R * (1 + spread) - spread * R * 0.4
        x = EMBER[0] + (fx - EMBER[0]) * p
        y = EMBER[1] + (fy - EMBER[1]) * p
        rr = R * r * (0.25 + 0.75 * p) * (1 + 0.3 * spread)
        ET.SubElement(g, 'circle', cx=f'{x:.1f}', cy=f'{y:.1f}', r=f'{rr:.1f}', fill=CREAM,
                      opacity=f'{alpha * (1 - spread) ** 1.5:.3f}')
    return g


def plan23(z, t):
    gather = lin(0.35, 1.0, t)
    if gather <= 0:
        return
    cx, cy, R = MOON
    # au dernier instant le plan 23 est zoomé à 1,04 : le nuage tombe pile sur la lune du 24
    cx, cy, R = 540 + (cx - 540) / 1.04, 680 + (cy - 680) / 1.04, R / 1.04
    z.append(puffs(cx, cy, R, gather))


def plan24(z, t):
    spread = lin(0.0, 0.38, t)
    if spread >= 1:
        return
    cx, cy, R = MOON
    z.insert(6, puffs(cx, cy, R, 1.0, spread))


HOOKS = {2: plan2, 3: plan3, 18: plan18, 19: plan19, 23: plan23, 24: plan24}
ONCE = set(HOOKS)
