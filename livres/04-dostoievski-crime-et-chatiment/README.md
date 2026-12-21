# Livre 04 · Crime et Châtiment

Les 31 plans du lecteur en ligne sont la version précédente ; la recomposition ci-dessous la remplace plan par plan. Le montage compte 680 images en 68 secondes avant calage vocal.

## Recomposition (en cours, 21 décembre 2026)

Treize planches refaites en affiches dans `recomposition/planches/` : 02, 09, 11, 12, 16, 17, 18, 20, 23, 26a, 26b, 27a, 27b. Les
plans 26 et 27 sont dédoublés, l'épisode passe de 31 à 33 plans. Le lecteur en ligne montre encore les anciennes images.

- **Règle.** De grandes masses, une idée par image, deux ou trois couleurs, presque pas de contour. Écarter tout ce qui
  fait illustration au trait ou vectoriel. Aucun portrait de face : ombre, silhouette ou trace.
- **Matière.** `recomposition/matiere.py`, appliquée à toutes les images au rendu (gaufrage, foulage, encre irrégulière, grain).
- **Reste à faire.** Animer les plans 4 à 31, recaler les voix des plans dédoublés, passer les images dans le lecteur.
- **Continuité à trancher.** La porte est entrouverte au 12 alors qu'elle s'ouvre au 14.

| Script | Rôle |
| --- | --- |
| `affiches.py` | 02, 09, 11, 12, 16, 17 |
| `affiches2.py` | 18, 20, 23, 26a, 26b (ses 27a et 27b sont écartés) |
| `affiches3.py` | 27a, 27b |
| `anim_1_3.py`, `piece3d.py` | essai animé des plans 1 à 3, raccords compris |
| `planches.py` | outils de dessin communs ; ses compositions sont écartées |

Depuis la racine, avec Pillow, NumPy, OpenCV et resvg-py : `PYTHONPATH=outils python3 livres/04-dostoievski-crime-et-chatiment/recomposition/affiches.py`.
Les fixes sortent sans matière dans `out/crime-affiches`.

## Direction artistique

Affiche en rouge, ocre et noir, sans liseré blanc. Préserver la silhouette, le bicorne et la hache entre les plans. Sur le 06, raccorder les deux parties de l’ombre. Sur le 08, maintenir le corps derrière le rebord.

## Raccords (en cours)

Méthode : `.agents/skills/un-livre-une-minute/references/raccords.md`. Prototypes testés (code archivé dans `essais/raccords_prototypes.py`, non branché, à supprimer à la fin) : 2 → 3 la pièce, 18 → 19 l'ombre qui devient celle du réverbère (plan 19 en miroir), 23 → 24 la fumée qui devient la lune. Les autres sont des propositions.

| Coupe | Raccord | Retouches |
| --- | --- | --- |
| 1 → 2 | Objet → ombre : l'œil se ferme, le rouge s'éteint, la hache devient noire à la même place ; la pièce d'or se lève derrière elle | animé |
| 2 → 3 | Mouvement : sur « idée », la hache s'abat ; la pièce bascule sur sa tranche, remonte tout le couloir et disparaît dans la porte sur « l'arrêter » | animé |
| 3 → 4 | Forme : l'arche de la porte devient la coupole, puis le cadre s'ouvre sur la ville (« Tout commence ») | coupole du 4 sur l'arche du 3 |
| 4 → 5 | Élément fixe : le soleil reste, passe du jaune au rouge ; la ville devient les toits ; les oiseaux continuent | soleil et oiseaux du 5 placés comme au 4 |
| 5 → 6 | Sens : la silhouette à la lucarne prend la place de l'ombre du roi | lucarne agrandie, ombre du roi sur la silhouette |
| 6 → 7 | Même mur : le papier peint et la diagonale ne bougent pas, la couronne devient le bicorne | motif et angle de lumière alignés |
| 7 → 8 | Le trait rouge sur les yeux se prolonge jusqu'à la fenêtre de la vieille (« il choisit ») | trait ajouté au début du 8 |
| 8 → 9 | Lumière : la diagonale glisse sur la façade et continue sur la place du 9 | ombre animée au 8 |
| 9 → 10 | Coupe franche (choc) | — |
| 10 → 11 → 12 | La hache du mur passe dans le manteau ; le manteau se referme, le fil de la lame devient le rai de lumière de la porte | proposé |
| 16 → 17 | La fente du plancher s'éclaire et s'élargit jusqu'au rectangle de lumière de la porte | proposé |
| 17 → 18 | Élément fixe : même mur, même rectangle, tout passe au rouge | proposé |
| 18 → 19 | Même ombre : la grande ombre du plancher se resserre jusqu'à devenir celle du réverbère ; le 19 est retourné en miroir pour que l'ombre parte dans le même sens | prototype fait |
| 23 → 24 | Mouvement : la fumée de la cigarette du juge se rassemble en nuage rond ; au 24, il se dissipe devant le ciel rouge et découvre la lune à la même place | prototype fait, à mieux dessiner |
| 26b → 27a | Coupe franche, dans le silence | — |
| 27a → 27b | Couleur : le soleil rouge sur ciel ocre devient ocre sur ciel rouge ; la masse de la foule s'affaisse et devient le sol | proposé |
| 27b → 28 | Forme : le soleil rétrécit et devient le cachet de cire de la déposition | proposé |

## Reproduction

Depuis la racine avec Pillow, NumPy et resvg-py, lancer `PYTHONPATH=outils python3 livres/04-dostoievski-crime-et-chatiment/animation.py`. Le script lit `dessins.json`, génère les boucles dans `out/crime` et les JPEG du lecteur dans `img/04-dostoievski-crime-et-chatiment`. Les anciens essais, le script historique et le dossier `valides` documentent la recherche initiale.

La voix, les sous-titres et les coupes publiées restent inchangés. Les plans jouent une fois sur leur durée effective. Traduction de référence de 1884, Derély.
