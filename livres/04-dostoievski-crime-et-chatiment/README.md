# Livre 04 · Crime et Châtiment

Le lecteur en ligne montre la version en affiches, animée d'un bout à l'autre : 33 plans, 1 310 images, 88 secondes, calés sur la voix. Statut : à valider.

## Recomposition (21 décembre 2026)

Une image fixe par plan dans `recomposition/planches/`. Les anciens plans 26 et 27 sont dédoublés. Dans les scripts et cette fiche : 26a, 26b, 27a, 27b, 28 à 31 ; dans le lecteur : 26, 27, 28, 29, 30 à 33.

- **Règle.** De grandes masses, une idée par image, deux ou trois couleurs, presque pas de contour. Écarter tout ce qui
  fait illustration au trait ou vectoriel. Aucun portrait de face : ombre, silhouette ou trace.
- **Matière.** `recomposition/matiere.py`, appliquée à toutes les images au rendu (gaufrage, foulage, encre irrégulière, grain).
- **Éléments récurrents.** `recomposition/personnages.py` : bicorne, étudiant de dos et de profil. Un seul dessin pour tout l'épisode.
- **Mouvement.** Aucun personnage ne glisse : au 09 il est immobile, seule son ombre s'allonge ; au 29 ils marchent à pas lents.
- **Coupes.** Les images suivent les coupes automatiques du lecteur. Après une coupe déplacée ou une voix changée, relancer `storyboard.py`.
- **À trancher.** Le bruitage du 16 (`pot-brise`) date de l'ancien dessin ; l'image montre maintenant la lame qui fend le plancher.

| Script | Rôle |
| --- | --- |
| `affiches.py` | 02, 09, 11, 12, 16, 17 |
| `affiches2.py` | 18, 20, 23, 26a, 26b (ses 27a et 27b sont écartés) |
| `affiches3.py` | 27a, 27b |
| `harmonise.py` | 07, 25, 26a, 31 |
| `anim_1_3.py`, `piece3d.py` | plans 1 à 3 animés, raccords compris |
| `anim_4_10.py` | plans 4 à 10 animés, raccords compris (demande aussi svgelements et shapely) |
| `anim_11_20.py` | plans 11 à 20 animés, raccords compris |
| `anim_21_31.py` | plans 21 à 31 animés, raccords compris (utilise `essais/raccords_prototypes.py`) |
| `storyboard.py` | découpe la séquence selon la voix ; met à jour les images du lecteur, l'entrée du livre et les mots alignés |
| `planches.py` | outils de dessin communs ; ses compositions sont écartées |

Depuis la racine, avec Pillow, NumPy, OpenCV et resvg-py : `PYTHONPATH=outils python3 livres/04-dostoievski-crime-et-chatiment/recomposition/affiches.py`.
Les fixes sortent sans matière dans `out/crime-affiches`.

## Direction artistique

Affiche en rouge, ocre et noir, sans liseré blanc. Préserver la silhouette, le bicorne et la hache entre les plans. Sur le 06, raccorder les deux parties de l’ombre. Sur le 08, maintenir le corps derrière le rebord.

## Raccords

Méthode : `.agents/skills/un-livre-une-minute/references/raccords.md`.

| Coupe | Raccord | Retouches |
| --- | --- | --- |
| 1 → 2 | Objet → ombre : l'œil se ferme, le rouge s'éteint, la hache devient noire à la même place ; la pièce d'or se lève derrière elle | animé |
| 2 → 3 | Mouvement : sur « idée », la hache s'abat ; la pièce bascule sur sa tranche, remonte tout le couloir et disparaît dans la porte sur « l'arrêter » | animé |
| 3 → 4 | Caméra : la pièce passe la porte, la caméra franchit le seuil ; dehors, c'est Saint-Pétersbourg | animé |
| 4 → 5 | Élément fixe : le soleil reste et rougit ; la ville descend, les toits montent ; les oiseaux continuent | animé |
| 5 → 6 | Sens : on entre par la lucarne, la silhouette de l'étudiant devient l'ombre du roi quand le pion avance | animé |
| 6 → 7 | Même mur : la table et le pion sortent par le bas, l'ombre du roi devient l'étudiant, le bicorne tombe sur « Napoléon » | animé |
| 7 → 8 | Caméra : le mur était l'intérieur d'une fenêtre ; les autres s'éteignent, il choisit la sienne ; la bande rouge devient le col de la vieille | animé |
| 8 → 9 | Lumière : l'ombre de la façade balaie l'image et se pose sur la place | animé |
| 9 → 10 | Coupe franche : l'ombre devient la hache sur « cela », la vraie claque sur ses crochets | animé |
| 10 → 11 → 12 | La hache du mur passe dans le manteau, sur sa doublure de satin rouge ; le manteau se referme, le fil de la lame devient le rai de lumière de la porte | animé |
| 12 → 13 | Coupe sur la sonnette ; la porte du 12 reste fermée | animé |
| 13 → 14 | Caméra : un seul panoramique de la sonnette à la porte, arrêté exactement sur le cadre du 14 | animé |
| 15 → 16 | Mouvement : le coup part dans le mur, la lame arrive dans le plancher | animé |
| 16 → 17 | La fente du plancher s'éclaire et s'élargit jusqu'au rectangle de lumière de la porte | animé |
| 17 → 18 | Élément fixe : même mur, même rectangle, tout passe au rouge | animé |
| 18 → 19 | Même ombre : le manche de la hache devient le réverbère ; vue subjective de la course | animé |
| 19 → 20 | Caméra : la course passe derrière un mur et débouche sur la cour ; la pierre tombe et cache entièrement la pièce | animé |
| 20 → 21 | Noir, puis ses paupières s'ouvrent ; la fièvre trouble et dédouble la vue, elles retombent | animé |
| 21 → 22 | Les paupières se rouvrent sur le bureau du juge ; les menottes glissent et restent ouvertes | animé |
| 22 → 23 | Forme : les menottes de fer deviennent la fumée du juge | animé |
| 23 → 24 | Mouvement : la fumée se rassemble en nuage rond, qui se dissipe et découvre la lune | animé |
| 24 → 25 | Forme : la lune s'étire et devient le miroir ; son chapeau y tremble, puis devient le bicorne sur « le droit » | animé |
| 25 → 26a | Le miroir se fend, puis tombe en morceaux | animé |
| 26a → 26b | Un éclat se plante sur « Non » : son œil, celui du 01, s'ouvre et se ferme sur « tué » | animé |
| 26b → 27a | Noir court, dans le silence | animé |
| 27a → 27b | Couleur : le soleil rouge sur ciel ocre devient ocre sur ciel rouge ; la foule s'affaisse et devient le sol | animé |
| 27b → 28 | Forme : le soleil rétrécit et devient le cachet de cire de la déposition | animé |
| 28 → 29 | Caméra : on entre dans la feuille, qui devient la neige ; les huit encoches se gravent une à une | animé |
| 29 → 30 | Élément fixe : le soleil pâle rougit, la neige s'en va, le fleuve monte | animé |
| 30 → 31 | Forme : le soleil rétrécit et devient la cocarde du bicorne ; à la fin son ombre s'efface, le chapeau reste | animé |

## Reproduction

Depuis la racine, avec Pillow, NumPy, OpenCV, resvg-py, svgelements et shapely (`R=livres/04-dostoievski-crime-et-chatiment/recomposition`) :

```
for a in anim_1_3 anim_4_10 anim_11_20 anim_21_31; do PYTHONPATH=outils python3 $R/$a.py; done
python3 $R/storyboard.py
```

`animation.py`, le script historique et le dossier `valides` documentent la version précédente ; ne plus lancer `animation.py`, il écraserait les images du lecteur.

La voix et le texte restent inchangés. Les plans jouent une fois sur leur durée effective. Traduction de référence de 1884, Derély.
