# Produire un épisode

## Le chemin, en six étapes

| Étape | On montre à l'artiste | Elle décide |
| --- | --- | --- |
| 1. Script | plusieurs hooks, le script, la citation exacte | le texte, puis elle enregistre la voix |
| 2. Transposition | cinq lignes : la lumière et ce qu'elle traverse, les couleurs, la matière, les lieux, ce qui traverse l'épisode | la direction du livre |
| 3. Découpage | en texte : une idée par plan, et pour chaque coupe ce qui la traverse | les plans et les raccords |
| 4. Images fixes | la planche entière avec les raccords côte à côte, puis l'épisode dans le lecteur, avec la voix | chaque image avec sa phrase, chaque raccord |
| 5. Animation | tout l'épisode d'un coup, relu par le premier puis par le [deuxième Claude](relecteur.md), avec les preuves | ses corrections, en une fois |
| 6. Livraison | le lecteur en ligne | la publication |

Un accord vaut pour l'étape, pas pour toujours : si un raccord ou une remarque montre qu'une planche validée ne tient pas, la recomposer et le dire.

### 3. Découpage

Partir de la phrase et de ses mots minutés (`voix/<slug>.timings.json`) : que veut-on voir en l'entendant ? Pour chaque plan, la phrase, l'idée unique, le cadrage, le mouvement ; pour chaque coupe, [le raccord](raccords.md). Lister les éléments récurrents et leur dessin unique. Trouver une ombre, un objet ou une trace aux plans qui reposaient sur un visage. Remplir le [contrôle de fidélité](#contrôle-de-fidélité-des-images). Ne rien dessiner avant l'accord.

### 4. Images fixes

Ne jamais sauter cette étape : une image fixe se refait en quelques lignes, animée elle coûte dix fois plus.

1. Une image clé par plan, tous les plans sur une feuille : une minute ne se juge pas sur quatre pilotes. Passer chaque image aux huit questions de [refus.md](refus.md).
2. **Les raccords** : pour chaque coupe, la fin du plan N et le début du plan N+1 côte à côte. L'élément commun y est déjà à la même place et à la même taille.
3. Dans le lecteur : ajouter l'entrée du livre à `index.html`, puis `python3 outils/decoupe.py <id> out/<dossier> --fixe` (une image brute par plan, `p01.jpg`…) et publier. Mettre le sous-titre en haut quand il cache un personnage.
4. L'artiste note, on corrige, on republie, autant de fois qu'il faut. **Ne pas animer avant son accord explicite.**

### 5. Animation

1. Tout l'épisode, par lots d'une dizaine de plans avec leurs raccords, sans s'arrêter entre deux. Un seul script par lot dans `livres/<slug>/affiche/`, une fonction par plan, `dessin(t)` en temps de voix. À l'animation, `decoupe.py` sans `--fixe`.
2. **Décors en couches** (livre 11, `affiche/anim.py`) : `COU('nom')` marque les couches d'une planche, `Pile` les empile et la caméra avance dedans, les plus proches plus vite. Sans horloge, la planche redonne l'image validée. Le sol et ce qui est posé dessus bougent ensemble ; dès qu'on avance au sol, préférer un vrai lieu (`monde.py`, livre 10).
3. **Un raccord tient en une phrase et en un seul mouvement.** S'il faut animer plus de deux groupes de calques, changer d'idée. « La beauté n'est pas dans la complexité, elle est dans l'élégance des mouvements. » Réunir deux plans trop courts (moins d'une seconde et demie) quand cela simplifie. Simple n'est pas vide : l'image reste riche.
4. **Une silhouette, un seul dessin à travers la coupe** (`dos19`, livre 11) ; un sol commun se transforme (`sol56`) ; un astre reste ou devient autre chose, il ne s'éteint pas. Aides : `pousse`, `eclore`, `grossir`, `assembler`, `battants2` (livre 11).
5. **Tout vit** : `vivre()` fait respirer les silhouettes, le vent et la lumière bougent, une action franche quand la phrase en porte une. Un plan dont la première et la dernière image sont identiques est à reprendre.
6. [Se relire](relecture.md), lancer le [deuxième Claude](relecteur.md), refaire le contrôle de fidélité sur la vidéo finie.

### 6. Livraison

`python3 outils/decoupe.py <id> out/<dossier>`, puis mettre à jour les descriptions, les positions `st` et la miniature (`cover`). Contrôler la lecture complète et vérifier que chaque son correspond encore à l'image. Images et entrée du livre changent ensemble. Garder le nombre de plans ; sinon, modifier ensemble l'entrée, la voix, le minutage, les sons et les coupes, puis passer `--cle`. Mettre à jour la fiche : décisions, raccords, commandes. Ne supprimer les anciens scripts qu'après validation. Détail : [storyboard](storyboard.md).

## Refaire un livre existant dans la nouvelle direction

**Acquis** : le texte, la voix, le minutage, les coupes, les sons. **À refaire** : toutes les images et tous les raccords.

1. Lire la fiche du livre : fidélité, personnages, « Écarté, ne pas y revenir ». Ces décisions restent vraies.
2. Écrire la **transposition** en cinq lignes, et la faire valider.
3. **Regarder chaque ancien plan, en image**, avant de dire s'il se garde. Quatre cas : on garde ; bonne image, raccord à refaire ; bonne idée, dessin à refaire ; à repenser. Un plan que l'artiste aime se garde, même s'il enfreint une règle : c'est la règle qu'on discute. (Livre 10 : tri fait sur les règles seules, de très bons plans écartés.) Puis refaire le découpage en partant des phrases.
4. Relever les raccords de l'ancienne version qui marchaient, et les garder. Puis continuer à l'étape 4. L'ancienne version reste en ligne tant que la nouvelle n'est pas validée en images fixes ; ne pas supprimer ses scripts avant.
5. Comparer à la fin avec les autres livres de la collection : même famille, pas de lieu ni de personnage repris.

## Contrôle de fidélité des images

Obligatoire deux fois : sur le découpage, avant de dessiner, puis sur la vidéo finie, avant de publier. Une belle image qui change l'histoire est à refaire. (Livre 02 : le script était juste, mais une lame géante touchait Meursault ; on voyait une légitime défense, l'inverse du roman.)

Relire la scène **dans le texte du livre**, pas de mémoire ni dans un résumé. Puis, pour chaque plan, répondre à ces questions :

1. **Qui agit, sur qui ?** Qui avance, qui attend, qui menace, qui frappe. Celui qui bouge le premier passe pour l'agresseur.
2. **Dans quelle posture, à quelle place ?** Debout, assis, couché ; devant, derrière ; seul ou accompagné.
3. **Quel objet, dans quelle main, à quel moment ?** Une arme ou un objet montré trop tôt invente une préméditation. (Livre 02 : un couteau en ombre entre Meursault et Raymond.)
4. **Pourquoi ?** La cause vue à l'image est celle du livre.
5. **Qu'en comprend quelqu'un qui n'a pas lu le livre ?** Regarder le plan sans le son et écrire en une phrase l'histoire qu'il raconte. Si elle est fausse, l'image est fausse. Vérifier aussi les ombres et les transformations : pendant un raccord, une forme de passage peut dire autre chose.

Une image symbolique est permise si elle dit la même chose que le livre. Elle ne change jamais qui fait quoi, à qui, ni pourquoi.

Noter le résultat dans la fiche du livre, partie « Fidélité au livre » : ce qui est vérifié dans le texte, puis un tableau des écarts (plan, dans le livre, à l'image, pourquoi). **Signaler chaque écart à l'artiste avant de publier ; elle décide.** Une correction demandée en cours de route repasse par ce contrôle : si elle éloigne du livre, le dire. Exemple : la fiche du livre 02.

## Quand un plan est refusé

Ne pas retoucher : proposer deux idées différentes, l'une nouvelle, l'autre plus proche d'une image que l'artiste aime déjà. Corriger aussi les plans voisins si le raccord change.

## Économie

- Une conversation par livre. Grouper les remarques, puis corriger en une passe.
- Contrôler quelques instants (`instants=[…]`) ou un passage (`outils/regarder.py`) avant un rendu complet, qui prend une dizaine de minutes. Ne recalculer que le passage modifié.
