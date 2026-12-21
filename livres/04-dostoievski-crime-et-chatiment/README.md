# Livre 04 · Crime et Châtiment

Les 31 plans fixes et leurs animations sont validés pour le storyboard. Les prochaines retouches partent de cette version. Le montage compte 680 images en 68 secondes avant calage vocal.

## Direction artistique

Affiche en rouge, ocre et noir, sans liseré blanc. Préserver la silhouette, le bicorne et la hache entre les plans. Les portraits des plans 09 et 23 marquent le doute puis l’interrogatoire. Sur le 06, raccorder les deux parties de l’ombre. Sur le 08, maintenir le corps derrière le rebord.

## Raccords (en cours)

Méthode : `.agents/skills/un-livre-une-minute/references/raccords.md`. Prototypes testés (code archivé dans `essais/raccords_prototypes.py`, non branché, à supprimer à la fin) : 2 → 3 la pièce, 18 → 19 l'ombre qui devient celle du réverbère (plan 19 en miroir), 23 → 24 la fumée qui devient la lune. Les autres sont des propositions.

| Coupe | Raccord | Retouches |
| --- | --- | --- |
| 1 → 2 | Objet → ombre : l'œil reflété cligne, le rouge s'éteint ; la hache devient son ombre sur le plancher | ombre du 2 alignée sur la hache du 1 |
| 2 → 3 | Mouvement : sur « l'argent », la grosse pièce se dresse et roule vers le haut ; au 3, elle finit sa course dans le couloir et tombe à plat devant la porte sur « l'arrêter » | prototype fait |
| 3 → 4 | Forme : l'arche de la porte devient la coupole, puis le cadre s'ouvre sur la ville (« Tout commence ») | coupole du 4 sur l'arche du 3 |
| 4 → 5 | Élément fixe : le soleil reste, passe du jaune au rouge ; la ville devient les toits ; les oiseaux continuent | soleil et oiseaux du 5 placés comme au 4 |
| 5 → 6 | Sens : la silhouette à la lucarne prend la place de l'ombre du roi | lucarne agrandie, ombre du roi sur la silhouette |
| 6 → 7 | Même mur : le papier peint et la diagonale ne bougent pas, la couronne devient le bicorne | motif et angle de lumière alignés |
| 7 → 8 | Le trait rouge sur les yeux se prolonge jusqu'à la fenêtre de la vieille (« il choisit ») | trait ajouté au début du 8 |
| 8 → 9 | Lumière : l'ombre glisse sur la façade et s'arrête sur la séparation du visage du 9 | ombre animée au 8 |
| 9 → 10 | Coupe franche (choc) | — |
| 18 → 19 | Même ombre : la grande ombre du plancher se resserre jusqu'à devenir celle du réverbère ; le 19 est retourné en miroir pour que l'ombre parte dans le même sens | prototype fait |
| 23 → 24 | Mouvement : la fumée de la cigarette du juge se rassemble en nuage rond ; au 24, il se dissipe devant le ciel rouge et découvre la lune à la même place | prototype fait, à mieux dessiner |
| 26 → 27 | Caméra : la fumée monte vers l'ombre en croix ; coupe sur la croix du dôme ; la caméra descend jusqu'à l'homme à genoux sur « embrasse la terre » | 27 dessiné plus haut que l'écran (consigne ChatGPT) |

Les plans 26 et 27 restent trop longs à l'écran : les raccourcir, les découper ou leur donner un mouvement continu.

## Reproduction

Depuis la racine avec Pillow, NumPy et resvg-py, lancer `PYTHONPATH=outils python3 livres/04-dostoievski-crime-et-chatiment/animation.py`. Le script lit `dessins.json`, génère les boucles dans `out/crime` et les JPEG du lecteur dans `img/04-dostoievski-crime-et-chatiment`. Les anciens essais, le script historique et le dossier `valides` documentent la recherche initiale.

La voix, les sous-titres et les coupes publiées restent inchangés. Les plans jouent une fois sur leur durée effective. Traduction de référence de 1884, Derély.
