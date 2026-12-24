# Règles de dessin, par sujet

Complément de [direction.md](direction.md), qui passe en premier et l'emporte en cas de désaccord. Ici : les règles de détail apprises sur les livres 01 à 11. À consulter par sujet, quand on dessine ce sujet. Les refus correspondants sont dans [refus.md](refus.md).

Affiches modèles, dans `outils/bibliotheque/` : `affiches-gary.jpg` d'abord ; `affiches-kafka.jpg`, `affiches-huxley.jpg` et `affiches-la-chute.jpg` pour les masses et la palette. S'en inspirer pour le niveau, jamais pour recopier une composition.

## Composer

- **Chaque plan est une affiche** : une seule idée, comprise en une seconde, en petit, avec la phrase qu'on entend. Partir de la phrase, jamais d'une ancienne planche.
- **« Trop PowerPoint » parle de composition, jamais de technique.** Des formes propres posées sur un fond uni, toutes aussi claires, un décor vu en élévation avec des gens devant : recomposer. La réponse n'est jamais la 3D.
- **De la profondeur sans 3D** : un point de fuite au centre et des plans découpés qui grandissent chacun à leur vitesse, comme un décor de théâtre. Pas de décor calculé en volume. Seul un objet qui s'ouvre ou qui tourne peut être calculé, puis rendu en aplats.
- **Varier par le lieu, la distance et l'échelle** : une nef, un ciel, un très gros plan d'objet, une vue d'en haut, une vue à travers une fenêtre. Dans une même scène, au contraire, garder le même cadre d'un plan à l'autre.
- **La grandeur vient de l'architecture et de la nature** : ogives, plafond très haut, longue allée, personnages minuscules. Très aimé.
- **La vue subjective** est sûre et immersive quand la caméra avance dans un lieu (pont, rue, sous-bois). Pas d'effets de regard : ni paupières, ni battements.
- **Pas d'empilement de barres horizontales** : marches, bandes d'eau, rayures qui remplissent le cadre.
- **Le sujet reste lisible sur un téléphone**, même petit : contre la lumière, dans l'axe, rien devant.

## Lieux et objets

- **Le décor est un vrai lieu**, de l'époque et du pays : trois à cinq détails justes, loin du sujet. New York se reconnaît à ses immeubles, pas à une idée sur l'argent.
- **Un élément récurrent n'a qu'un seul dessin** dans l'épisode. Modifié une fois, il l'est partout.
- **Chaque forme se nomme au premier regard.** Un disque blanc seul ne dit rien : montrer d'où vient la lumière.
- **Pas de motif de marque** (logo, imprimé reconnaissable).
- **Rien ne flotte** : un objet posé, vissé ou pendu montre son support et son attache.
- **Porte** : il y en a dans presque chaque livre, et chacune a son dessin (la maison du *Horla* n'est pas le hangar du *Parfum*). Ce qui ne change pas, c'est la façon de s'ouvrir : elle tourne sur ses gonds, montre sa tranche dès qu'elle pivote, garde une seule taille, sa serrure est à hauteur de main, et elle prend environ deux secondes. Panneaux, planches, ferrures : elle a une matière. Ni feuille de papier, ni objet 3D lisse. Mécaniques à reprendre : `battant` (`livres/03-maupassant-le-horla/affiche/lot1.py`, vue de face, simple) et `porte` (`livres/10-suskind-le-parfum/affiche/paris.py`, deux battants dans la profondeur).
- **Véhicule** : construit en volume, rendu en trois tons francs, une bonne part de noir.
- **Arbre** : tronc un peu courbe, pied pris dans l'herbe, feuillage en deux ou trois tons proches. Ni fuseau, ni tronc nu, ni tache claire isolée (lue comme un animal). Une forêt se prépare de loin, sur plusieurs rangs.
- **Eau** : dans un lieu (berge, pont, horizon), avec un reflet brisé. Pas de ronds concentriques vus d'en haut.
- **Odeur, souffle** : un voile de plis transparents et quelques fibres. On voit d'où il vient ; il repart, il ne fond pas.
- **Mots dessinés** : à éviter ; pas d'onomatopées. Si l'histoire demande un texte, une vraie police convertie en tracés, pliée avec le papier.
- **Pas de gris moyen fade** : un charbon franc ou un crème chaud. Une lumière qui s'éteint passe par une couleur du livre, jamais par un gris né de la transparence.

## Personnages

- **Implicites au maximum** : ombre, dos, trace, objet. Un œil ou une main en très gros plan seulement s'il porte l'idée.
- **En entier et petit, de dos, de profil ou de trois quarts.** Un morceau de corps isolé se lit mal.
- **Un costume qui le nomme** (manteau, chapeau, écharpe), le même dans tous les plans, de près comme de loin. Aucun trait pour les plis, les coutures ou les mèches.
- **Le filet de lumière se calcule sur la forme** (la forme moins la même forme décalée), d'un seul côté. Il est réservé aux personnages et aux petits objets : sur un toit ou une colline, il fait bizarre.
- **Une tête de dos a une nuque, des oreilles et un col.** Un chapeau tient sur la tête, à un ou deux degrés près.
- **Un bras pivote à l'épaule puis au coude** ; il ne s'allonge pas. Au repos, la main arrive à mi-cuisse. Un bras levé remplace le bras baissé, il ne s'y ajoute pas. Laisser un jour entre le bras et le corps.
- **Une émotion se lit dans la situation** (seul, minuscule, encerclé), puis dans la posture. Pas d'ombre géante qui mime la douleur.
- **Deux personnages côte à côte ne se ressemblent pas** : coiffe, carrure, couleur, et un vrai espace entre eux.
- **Une foule tient au sol** : rangs serrés de dos dont la masse descend jusqu'au bas du cadre, ou vue d'en haut.
- **Une menace** entre lentement, s'arrête et reste. Violence hors champ, sans sang : l'ombre, l'objet, la conséquence.
- **Un corps couché et son visage** suivent le même sens.

## Mouvement

- 15 images par seconde, calées sur les mots. Chaque plan vit : une image presque figée reçoit au moins la lente avancée de la caméra.
- **Un geste s'articule** : `outils/marche.py` pour marcher, se tourner et s'asseoir, `outils/corps.py` pour le reste. Jamais en déformant une silhouette, jamais en mélangeant deux poses. Garder le squelette, le rythme et les jambes ; n'adapter que le costume.
- **Choisir la marche selon le plan** : `en_marche` de profil ; de dos, `de_dos` dès qu'on voit bien les pieds ; `s_eloigne` pour une silhouette lointaine, une robe ou un manteau long qui cache les jambes. De près, `s_eloigne` a été vue comme une marche « en canard » : essayer les deux sur quelques images et regarder.
- **Points d'appui** : repérer ce qui touche le sol ou tient l'objet, fixer le pivot au contact, prolonger la forme derrière son support, ancrer l'ombre au pied. Vérifier les extrêmes du geste et les vides à l'intérieur.
- **Quand un déplacement ne tient pas, il ne bouge plus : c'est la caméra qui avance.**
- Une ombre au sol reste accrochée aux pieds et au sol ; si la caméra avance, les deux bougent ensemble.
- Un détail ne s'éteint jamais d'une image à l'autre.
- Les oiseaux battent des ailes (`oiseaux()` de `outils/affiche.py`).
- Pas d'effet sans raison : ni flash, ni halo de gros points, ni ondulation.

## Matière

Les images sont livrées **sans grain ni gaufrage**. L'artiste règle tout dans le volet « Image » du lecteur, livre par livre, puis publie. Ne rien graver dans les dessins, sauf le foulage posé par `outils/affiche.py`. L'impression sépare l'image selon `col.or`, `col.gr` et le noir : garder des aplats proches de ces encres, et des traits d'au moins 5 px à 1080 pour tout ce qui doit se lire. Pour les brins d'herbe et les feuilles, plus fins est permis : c'est de la matière.

## Texte à l'écran

Sous-titres et accroche sont posés par le lecteur sur une bande de papier. Laisser respirer la zone du bas, ou du haut si `st` vaut `haut`, dès qu'un personnage serait caché.

## Outils

`outils/affiche.py` : dessin SVG, rythme (`rampe`, `douce`, `amorti`), formes, rendu. `outils/marche.py` et `outils/corps.py` : les corps. `outils/scene.py` : contrôle des images figées, aperçu vidéo avec la voix. `outils/regarder.py` : regarder un passage image par image. `outils/decoupe.py` : passage dans le lecteur. Pour la mécanique de la direction, voir la table 7 de [direction.md](direction.md). Reprendre la mécanique, pas les personnages.
