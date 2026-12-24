# Dessiner un sujet précis

À ouvrir quand on dessine ce sujet. Rien ici ne répète les [règles](regles.md), la [direction](direction.md) ni les [raccords](raccords.md).

## Lieux et objets

- **Profondeur** : des plans découpés les uns derrière les autres, comme un décor de théâtre. Seul un objet qui s'ouvre ou qui tourne peut être calculé en volume, puis rendu en aplats.
- **Porte** : chaque livre dessine la sienne ; seule la façon de s'ouvrir est commune. Elle tourne sur ses gonds, montre sa tranche dès qu'elle pivote, garde sa taille et prend environ deux secondes. Serrure à hauteur de main, une vraie matière. Mécaniques à reprendre : `battant` (`livres/03-maupassant-le-horla/affiche/lot1.py`, une porte) et `battants7` (`livres/10-suskind-le-parfum/affiche/acte1.py`, deux battants).
- **Véhicule** : construit en volume, rendu en trois tons francs, avec beaucoup de noir.
- **Arbre** : tronc un peu courbe, pied pris dans l'herbe, feuillage en deux ou trois tons proches. Une forêt se prépare de loin, sur plusieurs rangs.
- **Eau** : dans un lieu (berge, pont, horizon), avec un reflet brisé.
- **Texte dans l'image** : à éviter, sans onomatopée. Si l'histoire en demande un, une vraie police convertie en tracés.
- **Gris** : jamais un gris moyen fade ; un charbon franc ou un crème chaud.

## Personnages

- **Un signe le nomme** (manteau, chapeau, écharpe), le même de près et de loin. Deux personnages ne se ressemblent pas, ni côte à côte, ni d'un livre à l'autre. Une figure historique connue (Socrate) peut être dessinée.
- **En entier et petit**, de dos, de profil ou de trois quarts ; un morceau de corps isolé se lit mal.
- **Filet de lumière** : d'un seul côté, calculé sur la forme (la forme moins la même forme décalée).
- **Tête de dos** : une nuque, des oreilles, un col. Un chapeau tient droit sur la tête.
- **Bras** : il pivote à l'épaule puis au coude, sans s'allonger. Au repos, la main arrive à mi-cuisse. Un bras levé remplace le bras baissé.
- **Émotion** : par la situation (seul, minuscule, encerclé), puis par la posture.

## Gestes

- **Marcher, se tourner, s'asseoir** : `outils/marche.py`. Garder le squelette, le rythme et les jambes ; n'adapter que le costume. De profil, `en_marche`. De dos, `de_dos` si l'on voit bien les pieds, `s_eloigne` au loin ou sous une robe longue ; dans le doute, essayer les deux et regarder.
- **Les autres gestes** : `outils/corps.py`. On fait pivoter des articulations, on ne déforme pas une silhouette et on ne mélange pas deux poses.
- **Appuis** : fixer le pivot là où ça touche, prolonger la forme derrière son support, accrocher l'ombre au pied.
- **Oiseaux** : `oiseaux()` dans `outils/affiche.py`, les ailes battent.
- Ni flash, ni ondulation, ni paupières ou battements d'yeux en vue subjective.

## Technique

- 15 images par seconde. Images livrées **sans grain ni gaufrage** : l'artiste règle la matière dans le lecteur.
- Garder des aplats proches des encres `col.or`, `col.gr` et du noir. Au moins 5 px (sur 1080) pour tout trait qui doit se lire ; plus fin pour l'herbe et les feuilles.
- Laisser respirer la zone du sous-titre (`st`).
- `outils/affiche.py` : formes, rythme (`rampe`, `douce`, `amorti`), rendu. Contrôles : [relecture](relecture.md).
