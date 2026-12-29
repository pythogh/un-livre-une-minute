# Livre 04 · Crime et Châtiment

Aussi dans ce dossier : [raccords](raccords.md) · [refus](refus.md) · [historique](historique.md) (anciennes versions, à ne pas lire pour reprendre).

**État.** Épisode refait, 33 plans, 89 secondes. Validé par l'artiste le 27 décembre 2026, 2 h 12 (« je pense que c'est bon »), mis en ligne ensuite.

**Sauts restants**, trouvés par `ruptures.py` le 27 décembre, à corriger si l'artiste est d'accord :
- 46,95 s (21) : un morceau de ciel rouge devient jaune ;
- 49,46 s (22) : le mur du juge apparaît d'un coup autour de la porte ;
- 52,30 s (23) : la fumée passe d'ocre à blanc ;
- 74,02 s (30) : le contour noir du soleil disparaît.

Corrigés le 27 décembre, 14 h 32 : le cordon de la hache remonte et sort par le haut (30,0 s) ; le cachet descend depuis le haut du cadre, avec son ombre (74,7 s) ; les nez de marche raccordent au pixel près (31,4 s).

Le 29 décembre, 1 h 28, à la demande de l'artiste : au 20, le rouble est en métal, épais, et roule debout sans se plier ; le 33 dure une seconde de plus (silence ajouté à la fin de la voix, le reste est inchangé), l'oiseau s'éloigne et disparaît vers 88,6 s.

Voulus : les deux coups de hache, la pierre qui tombe, les fenêtres qui s'éteignent.

## Direction

- **Palette** : rouge #d0142c, ocre #c9a227, ivoire, noir aubergine. Peu de lumière, une seule source par image. Trame de points et tapisserie à tulipes.
- **Le soleil est le fil** : il devient le rouble, la porte du juge, la feuille signée ; un rond de fumée devient la lune.
- **Silhouettes toutes noires, sans contour ni visage.** Raskolnikov a les mains dans les poches ; un seul modèle, `raskolnikov.py`. L'usurière, Lizaveta, Sonia et le juge : `femmes.py`. Sonia mesure 0,92 fois Raskolnikov.
- **Le bicorne** marque sa théorie (2, 7, 25, 33) ; au 33 il s'envole et devient un oiseau.
- **Le meurtre** est vu par ses yeux. La hache n'est visible qu'au moment du coup, la vieille ne la voit pas venir ; aucune victime, pas de sang, plus de foulard.
- **La caméra bouge toujours** (règle de l'artiste).
- **29 et 32** : le geste de l'agenouillement est celui de l'ancienne vidéo (`geste.py`, `genou6`).
- **31** : l'étendue blanche, la palissade et la tour au loin, rien au premier plan. Composition gardée par l'artiste ; ne plus proposer de variante.
- **Écart avec le livre** : l'usurière y est frappée avec le dos du fer.

## Bruitages

Posés par l'artiste, inchangés. Deux ne tombent plus sur l'image, à décaler par elle dans le lecteur :
- premier coup : l'image frappe à 36,4 s, le son s'entend à 36,7 s ;
- deuxième coup : l'image frappe à 40,95 s, le son s'entend à 40,75 s.

## Refaire

Depuis `pistes-lumiere/` : `python3 acte3_anim.py planche <pas> <debut> <fin> <colonnes> <sortie.jpg>` pour regarder, `python3 acte3_anim.py rendre <debut> <fin>` pour calculer (images dans `out/crime-acte2`). Les images 0 à 165 viennent de `passages.py` (`out/crime-passages`). Tout réunir dans `out/crime-tout`, puis, depuis la racine : `python3 outils/decoupe.py crime out/crime-tout`.

`acte3_anim.py` lit `acte3_suite.py`, `acte3_retouches.py`, `acte4.py`, `acte4_fin.py`, puis `acte5.py` à `acte15.py` : **le dernier qui définit une fonction l'emporte**. Une retouche va dans un nouveau fichier, à la suite. Contrôle des apparitions, depuis la racine : `python3 outils/ruptures.py livres/04-dostoievski-crime-et-chatiment/pistes-lumiere tout <debut> <fin>` (tout l'épisode : environ 25 minutes).

L'entrée `crime` d'`index.html` porte `"continu": 1` : les images sont lues à 15 par seconde et traversent les coupes. Traduction de référence : Derély, 1884.
