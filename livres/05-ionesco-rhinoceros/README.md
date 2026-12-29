# 05 · Ionesco, Rhinocéros

Aussi dans ce dossier : [découpage](decoupage.md) · [raccords](raccords.md) · [refus](refus.md) · [historique](historique.md) (anciennes versions, à ne pas lire pour reprendre).

<!-- sauts -->
**Sauts restants**, trouvés à l’audit du 27 décembre 2026, à corriger si l’artiste est d’accord :
- 6,73 s (3) : la caméra s’arrête complètement pendant 1,2 seconde sur l’horloge (un peu visible) ;
- 16,84 s (6) : les verres changent de taille et de contour en une image, au moment où ils décollent (presque invisible) ;
- 21,90 s (10) : la baguette qui déroule l’affiche « DEUX ! » disparaît d’un coup (un peu visible) ;
- 21,98 s (10) : le canotier saute de travers avant de s’envoler (un peu visible) ;
- 26,17 s (12) : une tache orange surgit entre la queue du chat et le buste (un peu visible) ;
- 35,00 s (16) : une feuille de papier apparaît en bas à gauche, déjà entière dans l’image (un peu visible) ;
- 35,10 s (16) : le centre de l’escalier change d’un coup : la rampe gagne un tour (presque invisible) ;
- 37,16 s (16) : de grandes planches apparaissent devant le rhinocéros sans venir de nulle part (jusqu’à 37,5 s) (un peu visible) ;
- 47,26 s (22) : l’abat-jour passe du blanc au gris et l’ampoule double de taille, juste avant le choc (un peu visible).
<!-- /sauts -->

## État

**Bruitages** : troupeau V2 validé, de 50,52 s à 54,32 s, à −9 dB.

État au 26 décembre 2026 : version 25 en ligne, en relecture. Refaits : pigeons (3), raccords 5/6, 9/10 et 17/18, décor du 15, escalier du 16, rue des 8 et 9, porte du 24. La place n'apparaît plus au 6 : tout se passe à la terrasse.

**Plan 15, choisi** : la déchirure, `affiche/papier.py`. Le papier ne reçoit pas de relief gravé (`MAT` dans `commun.py`, appliqué par `episode.py`) : c'est lui qui faisait plastique.

**Plan 14, choisi** : Botard derrière son journal (`dessin_14`, `lot2.py`) ; la page est la même que celle qui se déchire au 15.

**Gardés, vus avec l'artiste** : les passages 7/8 (la nappe devient le soleil), 19/20, 25/26, 26/27 et 29/30.

- **Acquis** : texte, voix (72,2 s), minutage. Les plans 7 et 17 n'ont qu'environ 0,3 s.
- **Parti pris** : la ville est rouge et devient jaune ; le dernier rouge est Bérenger et son écharpe (`echarpe()`, son seul signe, du 1 au 32). Le troupeau va vers la droite, Bérenger vers la gauche. Le 32 revient à la fenêtre du 1.
- **Palette** : rouge #b8321e, jaune #e3db1c, papier #f5ecd9, noir #221813 ; rouges foncés #8f2415, #651a10, #3f130d ; jaunes foncés #c2b417, #8f8412. « Verdit » (22) : olive #5c560f.
- **Cornes** : toujours blanches, chez Jean aussi (22 à 24).
- **Le rhinocéros** (29 décembre) : dessin C, une seule corne, à anneaux, partout ; de face dans `bete.py`, de profil dans `commun.py` (`tete`, `rhino_c`). Seule exception, l'affiche « DEUX ! » du 10, qui répond à la voix.
- **Dessins uniques** : `commun.py` (buste qui devient rhinocéros, tête, rhinocéros entier en noir ou en couleur). Jamais rien de pointu dans les cheveux de Bérenger : cela se lit comme une corne.
- **Volume** : `prisme()` pour le bois qui casse, `nappe()` pour la table de la terrasse, `fondues()` pour deux ombres qui se rejoignent, `derapage()` pour la charge de face qui finit de profil (16 à 18).
- **Ni mains ni doigts**, dans aucun plan. Un personnage se montre en buste de profil, en ombre ou de dos ; pas de bras articulé visible. `souple()` donne une silhouette d'un seul tenant, `verre3d()` un verre en volume.
- **Déjà là** : la bouteille (4), l’affiche roulée (10), la porte entrouverte (21) et le miroir (27) sont dans l’image avant de servir ; le soleil du 23 naît de la lampe.
- **Raccords** : le tableau est dans [raccords](raccords.md). Ce qui est commun reste en place ; pas de zoom jusqu'à un aplat vide.
- **Lecture continue** (`continu` dans `index.html`) : l'image ne se fige plus aux coupes. La garder.
- **Pattes** : à l'appui, le pied recule de 47 unités par radian ; la phase d'une bête vaut donc distance / (47 × échelle), sinon elle glisse.
- **Sous-titres** : en bas partout ; ils couvrent l'image de 880 à 1040 environ. L'action se joue au-dessus.

| Script (`affiche/`) | Plans |
| --- | --- |
| `pilotes.py` | 1, 2, 31 |
| `lot1.py` | 3 à 9 ; pigeons, terrasse, rhinocéros, rue, chat |
| `rue.py` | la rue des 8, 9 et 20 ; le chat et le collier ; les plis de la bête de face |
| `lot2.py` | recul du 9 vers le 10, puis 10 à 15 ; affiches, logicien, Botard |
| `bureau.py` | le décor des 14 et 15 ; archive, fenêtre, bureau, machine, piles |
| `papier.py` | la une du journal, la déchirure (15) |
| `lot3.py` | 16 à 24 ; escalier, Madame Bœuf, rue, ombre de Jean (21 à 23, une seule scène), porte |
| `porte.py` | 24 : la porte, le trou, la corne |
| `mari.py` | 16 à 20 : la charge de face, l'ombre du mari, le mur qui tombe |
| `bete.py` | le rhinocéros de face (dessin C, une corne) : 8 à 10, 16 à 19 |
| `lot4.py` | 25 à 32 ; troupeau, Daisy, miroir, fenêtre finale |
| `episode.py` | l'épisode entier ; c'est lui qu'on lance |

```sh
PYTHONPATH=outils python3 livres/05-ionesco-rhinoceros/affiche/episode.py            # environ 4 min
PYTHONPATH=outils python3 livres/05-ionesco-rhinoceros/affiche/episode.py 34.8 41    # un passage
python3 outils/decoupe.py rhinoceros out/rhino-episode
```

**Œuvre protégée** : deux citations courtes, le syllogisme du Logicien et « Je ne capitule pas ! ».
