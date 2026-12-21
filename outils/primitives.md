# Primitives riso v2.2 et contrôle des bords

À lire en priorité pour `outils/riso.py` : signatures et rôle des fonctions utiles au style v2. Si une fonction manque ici,
chercher sa seule signature (`grep -n "^def nom" outils/riso.py`) puis lire uniquement cette fonction.

## Mise en place d'un plan

```python
import riso as R
R.use_palette(c1="#ff6c2f", c2="#00a35a", shadow="#3b1606")   # avant tout dessin
from render import make_plans, contact_sheet
W, H = R.W, R.H            # 1080 × 1360
C1, C2, INK, PAPER, WHITE = R.C1, R.C2, R.INK, R.PAPER, R.WHITE
L0, L1, L2 = R.LW          # 6,5 / 3,8 / 2,6 : sujet, objets, décor
```

- Décor : `R.use_finish("brouillon")` → `b = R.Pen(seed); b.raw(R.paper_rect())` → formes → `b.raw(R.toile(0.4, seed))`,
  `b.raw(R.gaufrage(0.55, seed))` → `R.doc(b.svg(), seed, False, wob=3.5)` → puis `R.use_finish("propre"); R.STK_R = 10`.
- Calque animé du décor (sans contour) : `R.doc(p.svg(), seed + k, False, wob=1.2)`, une image par k.
- Calque mobile avec ombre douce, sans bordure blanche : `R.sticker_doc(p.svg(), seed, tilt=0, shadow=(10, 14, 8, 0.28), k=None, n=6, amp=0.35, pivot=None)` ;
  `k` seulement si le sujet doit frémir (sinon il est figé : le rendre une fois et le réutiliser dans toutes les images).
- Un plan = liste d'images, chaque image = liste de calques `[fond, animé…, sticker…]`.
  `make_plans({"r1": frames, …}, "out", "img", draft=False, book=slug, plan_of=None)` ; `draft=True` pour un essai rapide.
  `contact_sheet(paths, dest, w=540, h=680, cols=None)`. Mouvement unique : `R.once_seeds(n)` (~8 images/s de plan).

## Formes et traits (finition nette)

| Fonction | Rôle |
|---|---|
| `forme(p, pts, fill, lw=None, close=True, ink=None, n=12)` | Forme pleine à contour régulier (`fill=None` : contour seul ; `fill="url(#motif)"` accepté) |
| `trait(p, pts, lw=None, ink=None, n=10, dash=None)` | Trait ouvert ; `ink` = couleur du trait |
| `lisse(pts, close=True, n=12)` | Chemin SVG lisse (pour `ombre_trame`, `p.raw`) |
| `sm(pts, close=True, n=8)`, `ell(cx, cy, rx, ry, n=16, rot=0)` | Contour lisse ; points d'une ellipse |
| `taper_d(pts, w, prof="mid")` | Trait en fuseau plein (mèche, taille, herbe) : `p.raw(f'<path d="{…}" fill="{INK}"/>')` |
| `reflet(p, pts, lw=None)` | Trait blanc courbe sur un objet brillant |
| `Pen(seed)` : `.raw(s)`, `.svg()`, `.text(x, y, s, size, family, italic, fill, anchor, rotate)`, `.R` (random) | Calque |

Motifs prêts dans les `defs` : `url(#dots1)`, `#dots1b`, `#dots2`, `#hatch1`, `#hatch2`, `#wall` ; filtre `url(#spk)` (manques d'encre).
Un motif propre au livre : `p.raw('<defs><pattern id="…">…</pattern></defs>')` (couleurs entre guillemets).

## Volume, lumière, nuit

| Fonction | Rôle |
|---|---|
| `ombre_trame(p, d, x0, y0, x1, y1, col=None, r0=0.4, r1=3.4, step=9, ang=15)` | Trame en dégradé découpée dans `d`, côté ombre de (x0, y0) vers (x1, y1) |
| `ombre_couleur(p, pts, col=None, op=0.9)` | Ombre portée au sol, aplat de couleur |
| `ombre_portee(p, d, dx, dy, op=0.35, sx, sy, ox, oy, skew)` | Ombre d'un contour sur le mur ou le sol, déformée |
| `lumiere(p, pts, col=None, op=0.55, flou=14)` | Faisceau ou tache de lumière, bords doux |
| `dot_ramp(p, x0, y0, x1, y1, col, r0, r1, step=11, ang=15, op=0.95)` | Trame dont les points passent de r0 (y0) à r1 (y1) : ciel, mur, eau |
| `ink(p, d, col, op=0.92, shift=True)` | Masse d'encre en surimpression (deux masses = une 3e couleur) : nuit |
| `Reserve(name)` : `.disc(cx, cy, r, soft)`, `.shape(d, soft)`, `.defs()`, `.open()`, `.close()` | Zones de papier nu découpées dans les encres posées entre open et close (lune, bougie) |
| `tailles(p, x0, x1, y0, y1, gap=70, lmin=60, lmax=200, w=7, ang=-3)` | Nuit : tailles blanches longues et espacées |

## Objets et décor

| Fonction | Rôle |
|---|---|
| `boite(p, x, y, w, h, d=40, face, cote, dessus, lw=None, side=1)` | Meuble en volume (façade + côté + dessus) |
| `drape(p, pts, fill, folds=4, fringe=False, lw=None, seed=0)` | Tissu souple : rideau, nappe, châle |
| `livre_ouvert(p, cx, cy, w=320, h=110, couverture=None)` | Livre ouvert posé |
| `motion_lines(p, pairs, lw=6)` | Traits d'agitation ou de choc |

## Personnages

- **Tête de face** : `visage(p, cx, cy, s=1.0, neck_to=None, incline=0, **fiche)` ; visage ≈ 260·s px de large, centre
  du visage en (cx, cy). Clés : `forme` (ovale, long, rond, carre, creuse, anguleux), `yeux` (amande, rond, point,
  mi_clos, creux, fermes ; une autre valeur = rien, pour dessiner ses propres yeux), `regard=(dx, dy)`, `sourcils`
  (droits, epais, leves, fronces, tristes), `nez` (trait, long, busque, rond), `bouche` (fine, pleine, sourire, moue,
  ouverte), `moustache` (fine, guidon, morse), `barbe` (bouc, favoris, pleine), `cheveux` (court, raie, long,
  long_lisse, bandeaux, chauve), `couleur_cheveux`, `age=("rides", "creux")`, `joues="trame"|None`, `accessoire`
  (lorgnon, monocle), `chapeau` (haut, melon, canotier), `ombre=C1`. Ajouter les traits de caractère par-dessus.
- **Tête de profil** : `visage_profil(p, cx, cy, s, flip=1, **fiche)`.
- **Figure** : `Figure(R.pose(nom, phase), cx, by, h, flip=1, coat, sleeve, trousers, hat, skirt, seed, sig, head=True)` puis
  `.draw(p, mode="ombre", back=C1)` (silhouette d'un seul tenant), `.ground_shadow(...)` (ombre au sol, dans le décor),
  `.path()` (contour, pour `ombre_portee`). Poses : debout_profil, assis_profil, assis_poing_leve, assis_accoude,
  bras_leve, bras_croises, de_dos, face, face_poing_leve, face_bras_ouverts, marche et course (phase 0, .25, .5, .75) ;
  `lerp_pose(a, b, t)` pour un geste joué une fois.

## Storyboard (`book.py`)

`durations(voices, target=None, fixed=None, min_d=0.6)`, `stats(P)`, `slug(entry)`, `img_name(entry, n)`, `apply_timings(entry, durees, groups)` ;
en ligne de commande : `python3 outils/book.py list index.html`, `python3 outils/book.py add index.html livre.json <id>`.

## Fonctions v1 (ne pas utiliser en v2)

`gouge_sky`, `gouge_rows`, `cut`, `grass` (gravure inversée), `silhouette`, `old_figure`, `pantin`, `tete_face`, `brushify`,
`Pen.hand`, `Pen.el`, `grain`.

## Bords des calques animés

Déclarer uniquement les zones qui doivent rester couvertes, en pixels du cadre 1080 × 1360, fin exclue. Dans `make_plans`, passer par exemple `edge_checks={"c17": {1: [("right", 960, 1360), ("bottom", 190, 1080)]}}`. Le fond est le calque 0. Tous les instants des plans contrôlés sont vérifiés, même en brouillon. Adapter les intervalles au cadrage. Les quatre côtés sont `left`, `right`, `top`, `bottom`.

Pour un déplacement après rastérisation, prolonger les formes, puis rendre `R.with_bleed(R.doc(...), marge)`. Placer à `offset = (dx - marge, dy - marge)`. Avant chaque composition, appeler `render.check_edges(calque, intervalles, offset=offset, label=f"plan {n} image {k}")` sur le calque RGBA seul. Une marge transparente ou une ombre ne suffit pas. Si le moteur ne fournit pas encore ces fonctions, contrôler le canal alpha sur les mêmes segments. Relire aussi les extrêmes du mouvement à taille réelle.
