# 01 · Kafka, La Métamorphose

Aussi dans ce dossier : [découpage](decoupage.md) · [refus](refus.md).

Statut : refait en affiche et validé le 22 décembre 2026 ; chambre (14, 15), portes et plan 8 repris et validés le 25 décembre. 26 plans, 985 images, 66,1 s. Texte, voix, minutage et coupe publiée du plan 22 (52,24 s) inchangés. Il reste à l'artiste à régler la matière dans le lecteur et à la publier.

Planches : [les 26 affiches](../../outils/bibliotheque/affiches-kafka.jpg) et [dix raccords](../../outils/bibliotheque/raccords-kafka.jpg).

<!-- sauts -->
**Sauts restants**, trouvés à l’audit du 27 décembre 2026, à corriger si l’artiste est d’accord :
- 2,86 s (2) : les picots d’une patte passent d’un côté à l’autre (presque invisible) ;
- 4,42 s (2) : l’ombre transparente devient noire d’un coup et avale la tête et les antennes (très visible) ;
- 14,86 s (6) : le haut-de-forme surgit en bas du cadre, déjà haut de 250 pixels sur 1360, au lieu d’entrer par le bord (un peu visible) ;
- 18,66 s (8) : toute la chambre et la clé se décalent de quelques pixels (presque invisible) ;
- 19,96 s (9) : la jambe pliée du chef change de forme (presque invisible) ;
- 21,52 s (10) : le bras levé du père change de forme (presque invisible) ;
- 27,41 s (13) : la porte saute de quelques pixels et la lumière apparaît dessous d’un coup (un peu visible) ;
- 27,72 s (13) : quatre mouches sur cinq disparaissent d’un coup, l’assiette s’assombrit (un peu visible) ;
- 32,16 s (14) : les jambes du père passent de croisées à écartées (un peu visible) ;
- 32,97 s (15) : l’ombre sous Gregor change d’un coup (presque invisible) ;
- 33,62 s (15) : la pomme saute hors de la main du père et la manchette disparaît (presque invisible) ;
- 40,63 s (17 → 18) : la porte passe du vert sombre au vert vif en une image (très visible) ;
- 46,80 s (19 → 20) : les trois têtes descendent d’un coup d’une dizaine de pixels (un peu visible) ;
- 48,78 s (21) : les jambes de Grete passent d’écartées à jointes (un peu visible) ;
- 54,16 s (22) : un crochet et une tache d’ombre au sol apparaissent (un peu visible) ;
- 57,60 s (23) : le tas s’affaisse et change de forme en une image (presque invisible).
<!-- /sauts -->

## Décisions

- **Palette.** Orange #ff6c2f, vert #00a35a, papier #f6e8cb, noir #241e21. Foncés : orange #b8431a, vert #0b5a3c, nuit #0d2c21. Le vert est à Gregor et à sa chambre, l'orange aux autres.
- **Gregor.** Son costume vide, son ombre, ses pattes, ce que les autres voient. Entier seulement aux plans 2, 14 et 15 ; là, il a la taille du lit.
- **La porte.** La même partout, environ 2,05 m, serrure à hauteur de main. Vue du salon, la serrure est à gauche ; vue de la chambre, à droite. Chaque silhouette se mesure à elle. Un seul battant épais pour toutes celles qui s'ouvrent : `battant3d` (`pilotes.py`). Fermée, elle est au ras du mur ; la tranche ne se voit qu'ouverte. Côté chambre, cadre vert ; côté salon, cadre blanc.
- **La chambre (14, 15).** Une vraie pièce en profondeur qui remplit le cadre : plancher orange, plafond clair, papier peint vert à fleurs, lit rayé, commode et cruche, fenêtre, cadre. Pas de noir autour. Tout nouveau détail d'un plan de la chambre doit exister dans les autres.
- **Les autres.** En entier et de profil : le chef (haut-de-forme, canne), le père (boutons orange, canne), la mère (chignon), Grete (ruban orange), la bonne (foulard).
- **La famille en ville.** Marche de `outils/marche.py`, un pas et demi par seconde. Plan large et caméra presque fixe : ce sont eux qui avancent, jamais le décor qui défile sous leurs pieds. Seuls dans le tram, comme dans le livre.
- **À ne plus toucher.** Le voile (25 → 26) et le dernier plan.

- **Rien ne surgit.** L'assiette est aux pieds de Grete quand la porte s'ouvre, centrée dans l'embrasure, avec un bord, un creux et un pied. Le père puise ses pommes dans un compotier. Les mouches arrivent du bord du cadre. Les cordes se tendent de Grete vers nous. Les pattes se déplient hors du tas.

## Scripts

Dans `affiche/`, en temps absolu de la voix, 15 images par seconde.

| Script | Plans |
| --- | --- |
| `pilotes.py` | 1, 2, 4, 5, 22 ; porte, costume, serrure, wagons |
| `lot1.py` | 3, 6 à 8, 10, 11 ; chef, mère, père, salon |
| `lot2.py` | 12 à 19, 21 ; Grete, chambre qui tourne, violon |
| `lot3.py` | 9, 23 à 26 ; bonne, rue, tram, voile, ombres |
| `scandale.py` | 20 |
| `episode.py` | l'épisode entier ; c'est lui qu'on lance |

```sh
PYTHONPATH=outils python3 livres/01-kafka-la-metamorphose/affiche/episode.py            # environ 4 min
PYTHONPATH=outils python3 livres/01-kafka-la-metamorphose/affiche/episode.py 47 52.24    # un passage
python3 outils/decoupe.py kafka out/kafka-episode
```

`decoupe.py` ne change ni les descriptions ni les positions de sous-titres : tous les sous-titres sont en bas (remise à zéro du 22 décembre 2026) ; le plan 12, muet, n’en a pas.

## Sons

5 horloge, 8 serrure, 11 trois coups de canne, 12 porte, 13 mouche, 21 serrure, 23 balai, 24 tramway. Calés sur les nouvelles images dans `sons/placements.json`.
