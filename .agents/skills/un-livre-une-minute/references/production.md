# Produire un épisode

## Le chemin, en six étapes

| Étape | On montre à l'artiste | Elle décide |
| --- | --- | --- |
| 1. Script | plusieurs hooks, le script, la citation exacte | le texte, puis elle enregistre la voix |
| 2. Transposition | cinq lignes : la lumière et ce qu'elle traverse, les couleurs, la matière, les lieux, ce qui traverse l'épisode | la direction du livre |
| 3. Découpage | en texte : une idée par plan, et pour chaque coupe ce qui la traverse | les plans et les raccords |
| 4. Images fixes | la planche entière, puis l'épisode en images fixes dans le lecteur, avec la voix | chaque image avec sa phrase |
| 5. Animation | tout l'épisode d'un coup, avec la voix, déjà relu | ses corrections, en une fois |
| 6. Livraison | le lecteur en ligne | la publication |

Ne jamais sauter l'étape 4 : une image fixe se refait en quelques lignes, animée elle coûte dix fois plus. Avant chaque envoi des étapes 4 et 5, passer [relecture.md](relecture.md). Un accord vaut pour l'étape, pas pour toujours : si un raccord ou une remarque montre qu'une planche validée ne tient pas, la recomposer et le dire.

## Refaire un livre existant dans la nouvelle direction

**Acquis** : le texte, la voix, le minutage, les coupes, les sons. **À refaire** : toutes les images et tous les raccords.

1. Lire la fiche du livre : fidélité, personnages, « Écarté, ne pas y revenir ». Ces décisions restent vraies.
2. Écrire la **transposition** en cinq lignes, et la faire valider.
3. **Regarder chaque ancien plan, en image**, avant de dire s'il se garde. Quatre cas : on garde ; bonne image, raccord à refaire ; bonne idée, dessin à refaire ; à repenser. Un plan que l'artiste aime se garde, même s'il enfreint une règle : c'est la règle qu'on discute. (Livre 10 : tri fait sur les règles seules, de très bons plans écartés.) Puis refaire le découpage en partant des phrases.
4. Continuer à l'étape 4. L'ancienne version reste en ligne tant que la nouvelle n'est pas validée en images fixes ; ne pas supprimer ses scripts avant.
5. Comparer à la fin avec les autres livres de la collection : même famille, pas de lieu ni de personnage repris.

## Le détail

Méthode pour tout livre, une fois le script validé et la voix calée. Pour corriger un livre déjà publié, le texte, la voix, le minutage, les sons et les coupes restent acquis.

1. **Lire** la fiche du livre, [direction.md](direction.md) en entier, [refus.md](refus.md), [raccords.md](raccords.md), regarder `outils/bibliotheque/affiches-gary.jpg`, puis les phrases et leurs mots minutés (`voix/<slug>.timings.json`), et `montage.json`. Pour un livre déjà publié, regarder aussi ses images.
2. **Partir de la phrase.** Pour chaque phrase, chercher ce qu'on veut voir en l'entendant. Pour un livre déjà publié, garder l'idée et la composition des plans qui marchent.
3. **Proposer en texte** le découpage complet, sans rien dessiner : pour chaque plan, la phrase, l'idée unique, le cadrage, le mouvement ; pour chaque coupe, le raccord et le mot qui le déclenche, ou « coupe franche ». Lister les éléments récurrents et leur dessin unique. Repérer les plans qui reposaient sur un visage et leur trouver une ombre, un objet ou une trace. Remplir en même temps le [contrôle de fidélité](#contrôle-de-fidélité-des-images). Attendre l'accord.
3 bis. **La planche complète, en images fixes** (livre 11, 24 décembre 2026) : une image clé par plan, tous les plans sur une seule feuille, avant toute animation. L'artiste y voit toute la minute, ce que quatre pilotes ne permettent pas, et refuse ici compositions, personnages et décors. Passer chaque image aux huit questions de [refus.md](refus.md), corriger, puis montrer. Un plan se refait alors en quelques lignes ; animé, il coûte dix fois plus. N'animer qu'après son accord.
3 ter. **L'épisode en images fixes, dans le lecteur** (process validé par l'artiste le 24 décembre 2026) : dès que la planche et la voix existent, ajouter l'entrée du livre à `index.html`, puis `python3 outils/decoupe.py <id> out/<dossier> --fixe` (une image brute par plan, `p01.jpg`…) et publier. L'artiste contrôle l'image avec la voix et les sous-titres, et note les plans à refaire. Corriger, republier, autant de fois qu'il faut. **Ne pas animer avant son accord explicite.** Avant de publier, pour chaque plan : la phrase et l'image disent-elles la même chose, sans explication ? Mettre le sous-titre en haut quand il cache un personnage. À l'animation, relancer `decoupe.py` sans `--fixe`.
3 quater. **Des planches fixes à l'animation : le théâtre de papier** (livre 11, `affiche/anim.py`, à reprendre). `COU('nom')` marque les couches dans chaque planche ; la classe `Pile` les empile, la caméra avance dedans, les plus proches vont plus vite. Sans horloge, la planche redonne l'image validée.
   - **Un raccord tient en une phrase et en un seul mouvement** : une chose reste (personnage, objet, lune), la caméra avance ou recule, ou le sol défile. S'il faut animer plus de deux groupes de calques, l'idée est trop compliquée : en changer. « La beauté n'est pas dans la complexité, elle est dans l'élégance des mouvements. »
   - **Une planche validée n'est pas une prison** : pour un raccord simple entre N et N+1, recomposer N+1 (lui donner le même astre, la même place, la même taille), ou réunir deux plans courts (moins d'une seconde et demie) en un seul.
   - Exemples à suivre : livre 11, 2 à 4 (un seul travelling, le plan du milieu sert de raccord), 8 à 11 (un seul vol, chaque chose posée à sa distance dans le paysage), 12 → 13 (on traverse la lucarne), 13 → 14 (la lune devient étoile).
   - **Simple n'est pas vide** : le mouvement est simple, l'image reste riche (matière du paysage, premier plan, lointain). Une silhouette, un arbre et un fond uni ne font pas une affiche.
   - **Un astre ne s'éteint pas et ne tombe pas** : il reste, ou il devient autre chose.
   - Quand une planche change, ses deux raccords sont à refaire, pas à garder.
   - **Avant de coder un raccord, écrire ce qui traverse la coupe** : un personnage, le soleil, une forme, un lieu, la caméra. Si rien ne traverse, le raccord n'existe pas : changer d'idée.
   - Pendant que cela traverse, l'ancien décor sort du cadre couche par couche et le nouveau entre, en même temps. Aucune image noire ou presque vide, aucun objet qui bouche le cadre pour cacher le changement.
   - **Faire arriver les choses comme elles arrivent dans la vie** : un arbre pousse, une feuille s'ouvre, une porte tourne sur ses gonds, une pierre se pose, un feu prend, un personnage marche. Aides prêtes dans `affiche/` du livre 11 : `pousse`, `eclore`, `grossir`, `assembler`, `battants2`. Ne pas faire glisser les calques en bloc.
   - **Une silhouette, un seul dessin à travers la coupe** : jamais deux versions du même personnage superposées, jamais de fondu d'un corps à l'autre (`dos19`, du plan 17 au 20). Un sol commun se transforme, il ne se remplace pas (`sol56`).
   - Un objet du plan suivant peut passer tout près et couvrir l'image un instant (cerf-volant 7-8), s'il reste ensuite le sujet du plan. Un drap ou un voile posé pour cacher a été refusé.
   - **Personne n'est une statue** : `vivre()` (commun.py) fait respirer chaque silhouette, passer le poids d'une jambe à l'autre, suivre la tête ; pour se déplacer, toujours `outils/marche.py`. À appliquer à tous les personnages, dans tous les plans.
   - **Contrôler les deux bords de chaque passage** (`outils/bords.py`) : l'image juste avant et juste après doit être la même. Un décor qui arrive doit partir de tout à fait hors du cadre. L'écart d'ombre qui reste se dépose en quelques images (`SOUDE`), jamais un décor.
   - Dans les plans, une action franche quand la phrase en porte une (les papiers filent dans le feu) ; les plans contemplatifs gardent le vent, la lumière et la lente avancée.
4. **Tout l'épisode d'un coup**, une fois les images fixes validées : une minute ne se juge pas sur quatre plans pilotes. Animer tous les plans avec leurs raccords, [se relire](relecture.md), mettre dans le lecteur ; l'artiste relit l'ensemble et donne toutes ses corrections en une fois. Revenir aux pilotes seulement si elle le demande.
5. **Avancer par lots** d'environ dix plans, animés directement avec leurs raccords, sans s'arrêter entre deux. Contrôler chaque raccord sur une planche contact (`planche()`), chercher les images figées, puis montrer une vidéo de l'épisode avec la voix (`outils/scene.py` fait les deux).
6. **Refaire le contrôle de fidélité** sur la vidéo finie, puis **passer dans le lecteur** : `python3 outils/decoupe.py <id> out/<dossier>`, réécrire les descriptions des plans et les positions `st` dans l'entrée, contrôler la lecture complète et la vignette de la page de garde (plan et image choisis dans `cover`), publier sur GitHub dès que c'est contrôlé, pour la relecture. Les images et l'entrée du livre changent ensemble : une planche publiée ailleurs que dans `img/<slug>/` ne se voit pas dans le lecteur.
7. **Mettre à jour la fiche** : décisions, raccords, commandes. Vérifier que chaque son correspond encore à l'image.

Garder le nombre de plans si possible. Sinon, modifier ensemble l'entrée, les voix et mots du minutage, les sons et les coupes, puis passer `--cle` à `decoupe.py`.

Écrire un seul script par lot dans `livres/<slug>/affiche/`, avec une fonction par plan et une fonction `dessin(t)` en temps absolu. Ne supprimer les anciens scripts du livre qu'après validation de l'épisode.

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

## Raccord par défaut : elle reste, le monde change

Garder le personnage au centre, immobile ou à son pas, et transformer autour de lui : le soleil devient un mur éclairé, le chemin devient la lumière au sol, le bois devient la rue. Caméra de face, à vitesse égale. Sinon, un seul panoramique vertical : on baisse ou on relève les yeux vers le lieu suivant. La lumière ne s'éteint jamais. Modèle : `livres/11-gary-les-cerfs-volants/affiche/anim.py`, fonctions `elle`, `cafe`, `r26`, `r27`.

## Quand un plan est refusé

Ne pas retoucher : proposer deux idées différentes, l'une nouvelle, l'autre plus proche d'une image que l'artiste aime déjà. Corriger aussi les plans voisins si le raccord change.

## Économie

- Une conversation par livre. Grouper les remarques, puis corriger en une passe.
- Contrôler quelques instants (`instants=[…]`) avant un rendu complet. Ne recalculer que le passage modifié.
- Pour trouver un défaut, regarder un passage avec `outils/regarder.py` avant de lancer un rendu complet (une dizaine de minutes).
