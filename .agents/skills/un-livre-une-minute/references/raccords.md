# Les raccords entre plans

**Les cinq raccords de la série et ce qui est interdit sont dans [direction.md](direction.md), partie 4.** Ils l'emportent sur tout ce qui suit. Ce document donne la méthode : concevoir, fabriquer, vérifier, tenir le tableau.

Un épisode n'est pas une suite d'affiches : la fin d'un plan prépare le début du suivant. Le raccord est ce qui
évite l'effet diaporama. Il se conçoit au découpage, se dessine dans les deux planches et s'anime avec elles.

Regarder l'épisode 11 dans le lecteur, puis `outils/bibliotheque/raccords-kafka.jpg` : les raccords du livre 01, image par image.

## La règle essentielle

**Dès qu'un raccord facile existe, on le fait. Dans tous les autres cas, on essaie d'abord.** (Répété par l'artiste au livre 10 : « vraiment, dès qu'il y a un raccord facile à faire, on le fait ».)

1. Pour chaque coupe, chercher ce qui est présent des deux côtés : le même personnage, le même objet, un rond (soleil, lune, lanterne, ventre d'un flacon), une flamme. C'est lui le raccord.
2. Il ne quitte jamais l'image. Même place, même taille, même dessin, même filet de lumière sur le contour ; s'il doit changer, il change lentement et sans saut. **Une bougie, un bébé, une lune ne bougent pas pendant qu'un plan devient un autre.**
3. Tout le reste change autour : le décor s'éteint et l'autre s'allume, ou la lumière s'étend à partir de lui.
4. **Jamais de caméra qui monte puis redescend** (ou l'inverse) pour changer de lieu : refusé au livre 10, deux fois. Un seul sens de mouvement.
5. Une forme qui en devient une autre le devient en entier : l'entrée de la grotte devient le flacon, col compris ; jamais un morceau ajouté après.
6. Avant de refaire un épisode dans une nouvelle direction, relever les raccords de l'ancienne version qui marchaient et les garder.

Exemple complet : `livres/10-suskind-le-parfum/affiche/passages.py`.

## Principes

- **Subtil et justifié.** Chaque raccord s'appuie sur ce que dit la voix ou sur le sens du livre. Jamais un effet
  plaqué, jamais le même procédé deux fois de suite, jamais un zoom par défaut.
- **D'abord la continuité.** Chercher dans l'ordre : le même lieu, la même porte, la même caméra, l'objet qu'on suit. Une transformation ne vient que si les deux formes se ressemblent déjà et si le sens est clair.
- **Jamais forcé, jamais pressé.** Si le raccord demande une explication, il est raté : laisser la scène continuer ou couper franchement. Laisser le temps de voir le départ, le passage et l'arrivée.
- **On arrive dans un plan vivant.** Ce que le raccord découvre est déjà en mouvement, jamais une scène figée qui attend.
- **Même dessin des deux côtés.** L'objet qui traverse le raccord garde son contour, son épaisseur de trait, ses couleurs, sa lumière et sa forme. Comparer en grand la dernière image d'un plan et la première du suivant.
- **Retoucher les deux côtés.** Un raccord modifie la fin du plan N et le début du plan N+1 : déplacer, aligner,
  ajouter ou retirer un élément. Les planches ne sont pas figées tant que leurs raccords ne sont pas faits.
- **Tout élément de raccord a une sortie.** Un objet qui sert la transition mais n'a pas de rôle dans la composition
  suivante va au bout de son trajet et disparaît par le décor : il passe une porte, sort du cadre, est avalé par la lumière
  ou par l'ombre. Il ne s'arrête jamais au milieu du plan. S'il reste, il doit avoir un sens dans l'image.
- **Entier et en volume.** L'objet qui porte le raccord tient entier dans le cadre (sauf gros plan voulu). Dès qu'il tourne,
  il montre une épaisseur crédible (tranche, ombre portée), jamais une feuille de papier.
- **Cohérence partout.** Un élément récurrent (chapeau, silhouette, hache, pièce, papier peint) n'a qu'un seul dessin dans
  l'épisode. S'il change dans un plan, il change dans tous les plans où il apparaît, fixes et animés.
- **Une ombre qui passe d'une surface à l'autre** se raccorde exactement sur l'arête commune et part du pied de l'objet.
- **Rien ne surgit d'un coup.** Un élément est là depuis le début, entre dans le cadre, descend, ou naît de la transformation d'un autre.
- **Refusés par l'artiste au livre 01** : un trait lumineux isolé dans le noir, un décor entier qui pivote sur lui-même. Préférer la caméra et la lumière dans un lieu qui reste visible.
- **Pas d'effet sans raison lisible.** Éviter flashs, ondulations de chaleur et déformations d'image.
- **Les oiseaux battent des ailes** : toujours `oiseaux` de `outils/affiche.py`, jamais une simple translation.
- **Un raccord à chaque passage, dès que c'est possible** (demande de l'artiste, 22 décembre 2026). Avant de livrer, passer toutes les coupes en revue. Les
  coupes de choc (une onomatopée, une révélation, un « tchak ») peuvent rester sèches ; elles sont rares et justifiées.
- **Lisible sur téléphone.** L'élément qui porte le raccord fait au moins environ 6 % de la largeur à son plus petit,
  et passe la coupe à la même place et à la même taille.
- **Le mouvement à l'intérieur du plan.** Un raccord donne au plan un vrai mouvement (un objet qui part, une ombre
  qui glisse, une porte qui se rabat). Un plan dont la première et la dernière image sont identiques est un défaut.

## Les familles de raccords

| Famille | Principe | Exemple |
| --- | --- | --- |
| Forme | une forme du plan N devient une autre forme à la même place | l'arche de la porte devient la coupole ; l'ombre du roi devient le bicorne |
| Objet → ombre | l'objet devient son ombre, ou l'inverse | la hache du plan 1 devient son ombre sur le plancher |
| Mouvement | un geste ou un objet continue d'un plan à l'autre, dans le même sens | la pièce qui roule hors du plan 2 finit sa course dans le couloir du 3 |
| Élément fixe | un élément ne bouge pas, le monde change autour | le soleil reste, il passe du jaune au rouge, la ville devient les toits |
| Lumière | la même lumière, la même diagonale, la même ombre d'un lieu à l'autre | la ligne d'ombre de la façade tombe sur la séparation du visage |
| Objet qui nous emmène | l'objet du plan suivant passe tout près, puis on vole avec lui ; jamais un objet sans suite, posé pour cacher | le cerf-volant (7 → 8), livre 11 |
| Caméra | un seul mouvement de caméra traverse la coupe et dit le geste | de la croix de l'ombre à la croix du dôme, puis la caméra descend jusqu'à l'homme à genoux |
| Lieu | la même porte, la même pièce, vue de l'autre côté | la porte du palier (7) s'ouvre de l'intérieur (8), livre 01 |
| Lieu, retourné | on entre dans un détail commun aux deux côtés, la lumière change, on ressort de l'autre côté | la serrure fermée par Grete (21), puis le costume dans la chambre (22), livre 01 |
| Son | un bruit commence avant la coupe ou la traverse | la sonnette du plan 13 résonne sur la porte du 14 |
| Sens | deux images différentes rapprochées pour faire une idée | la silhouette de l'étudiant prend la place de l'ombre du roi |

Le sens de la coupe suit le mouvement déjà présent : si le décor du plan suivant défile vers la gauche, ce qui
sort ou balaie le cadre part aussi vers la gauche.

## Au découpage

Le découpage a une colonne **Raccord** pour chaque coupe (entre le plan N et le plan N+1) :

| Plan | Voix | Image | Raccord vers le plan suivant |
| --- | --- | --- | --- |
| 2 | « Pas pour l'argent : pour vérifier une idée. » | pièces au sol, ombre de la hache | Mouvement : sur « l'argent », la grosse pièce se dresse sur la tranche et roule vers le haut ; elle sort pile à la coupe |
| 3 | « Et pourtant, personne n'aura besoin de l'arrêter. » | couloir du commissariat, porte rouge | — coupe franche |

Écrire en une phrase : la famille, ce qui se passe à la fin du plan N, ce qui se passe au début du plan N+1, et le
mot de la voix qui le déclenche. Noter les retouches de composition que le raccord impose aux deux planches, avant
de dessiner.

Présenter les raccords à l'artiste avec le découpage, coupe par coupe, avant toute fabrication.

## Fabriquer

- Dessiner les planches en respectant les positions imposées par les raccords (même place, même taille, même angle).
- Animer la fin du plan N et le début du plan N+1 ensemble. Un plan avec raccord se joue une seule fois (`once`).
- Une seule fonction `dessin(t)` en temps absolu de la voix : le raccord est une fonction de plus entre deux plans, sans fichier à part.
- Caler les raccords sur les mots, d'après `voix/<slug>.timings.json`, pas sur les durées du script.
- Si un raccord demande un vrai nouveau dessin, rédiger une consigne précise de retouche au lieu de le bricoler.

## Transformer, pas superposer

- Ne jamais fondre deux images l'une sur l'autre. L'élément du raccord est le liant : la même matière change de forme, point par point, sans copie posée par-dessus.
- Pendant la transformation, l'ancien décor sort couche par couche et le nouveau entre en même temps. L'image n'est jamais vide ni noire.
- Faire tourner les deux tracés dans le même sens et faire partir les points du même endroit, sinon la forme se froisse.
- **Rien ne surgit, rien ne disparaît, même un détail** (une ombre au sol, un rideau au bord, un ruban, un halo). Avant tout calcul définitif, lancer `python3 outils/ruptures.py livres/<slug>/affiche <module> debut fin` : il signale chaque coupure du dessin. Les grandes surfaces et les écarts forts sont à corriger ; les filets de quelques pixels dans un mouvement rapide sont normaux. (Livre 07, sixième version.)
- Un changement de décor se fait quand les deux dessins sont identiques à cet instant : même position, même échelle, mêmes ombres. Un personnage garde son ombre d'un décor à l'autre.
- Un objet rouge (ruban, ceinture) qui change de porteur glisse de l'un à l'autre.
- Aucune saccade : après chaque calcul, lancer `python3 outils/saccades.py out/<dossier>` et corriger tout saut non voulu. Un zoom ne dépasse pas 10 à 15 % par image ; s'il faut aller plus loin, le commencer plus tôt.
- Une traversée de porte garde une seule caméra : l'échelle du lointain dépend de celle de la porte, sans changement de vitesse.
- Pour rapprocher un personnage, faire avancer la caméra plutôt que lui : une silhouette qui marche se remarque dès qu'elle est maladroite. S'il doit marcher, ses pieds restent plantés au sol. Un bras levé remplace le bras baissé, il ne s'y ajoute pas.
- La vue subjective (on marche, on traverse) est un raccord sûr et immersif ; la préférer à un objet décoratif (rideau, oiseau) posé pour faire la liaison.
- Un faisceau ou un sol qui passe sous la caméra se coupe au plan de l'objectif ; sinon il disparaît d'un coup.
- Pour changer de lieu, laisser courir le mouvement : la caméra monte, descend ou avance jusqu'au lieu suivant, qui était déjà là. Ni mur qui bouche l'objectif, ni noir commun (règles du livre 09, abandonnées au livre 11).
- Un cadre circulaire fixe reste fixe : son bord se dessine par-dessus l'image découpée, sinon il tremble.
- Un geste du corps se fait avec des articulations à longueurs fixes et des appuis qui ne glissent pas.

## Vérifier

- `python3 outils/regarder.py` sur chaque coupe, d'une seconde avant à une seconde après ([relecture.md](relecture.md), partie B).
- `python3 outils/scene.py out/<dossier>` signale les images figées ou vides.
- Pas d'image vide ou figée de plus de 2 images autour de la coupe.
- Aperçu vidéo des plans N-1 à N+2 avec la voix, pour juger la coupe dans son contexte.
- Après une retouche de planche, revérifier ses deux raccords (avant et après).

## Objectif et tableau des raccords

**Au moins 90 % des coupes d'un épisode sont raccordées.** Une coupe franche reste permise quand un raccord serait forcé
(changement total de lieu ou de temps, effet de choc voulu par la voix), mais elle se justifie.

Chaque livre tient son tableau dans `livres/<slug>/raccords.md`, une ligne par coupe, sans en sauter :

```markdown
| Coupe | Raccord | Type | Raison ou détail |
| --- | --- | --- | --- |
| 1 → 2 | La couverture devient le dos de l'insecte | transformation | même courbe, même place |
| 2 → 3 | — | coupe franche | « Pourtant » : changement de temps, la voix coupe aussi |
```

Types : `continuité` (même lieu, même caméra), `objet suivi`, `caméra`, `transformation`, `coupe franche`. Une coupe
franche porte toujours sa raison. `python3 outils/audit.py raccords <livre>` vérifie que chaque coupe figure au tableau,
que les coupes franches sont justifiées, et calcule le taux. Tenir le tableau à jour à chaque retouche.

## Économie

Concevoir tous les raccords d'un épisode en une fois, au découpage. Les fabriquer par paquets, avec un seul rendu
et une seule planche contact par paquet. Garder la vidéo pour la validation.
- **Une seule vitesse.** Un mouvement lent puis brusquement rapide se voit tout de suite, et un plan ne va pas plus vite que celui d'avant. Quand plusieurs plans partagent un lieu, une seule marche de caméra, lente, du premier au dernier. (Livre 08, plans 8 et 26.)
- **La forme qui fait le raccord ne bouge pas.** Garder le disque, la porte ou la fenêtre exactement au même endroit et à la même taille ; le reste se transforme autour, sans s'éteindre. (Livre 08, plans 8-9, 14-15, 25-26.)
- **Un personnage n'apparaît ni ne disparaît d'un coup** : il sort par le bord, s'enfonce dans l'ombre, ou on passe derrière lui. (Livre 08.)
- **Garder le personnage, changer le monde.** Quand plusieurs plans racontent la même personne, la laisser au même endroit et à la même taille, et transformer ce qui l'entoure (soleil, orage, théâtre). C'est le raccord le plus simple et le plus sûr. (Livre 08, plans 15 à 19.)
- **Une forme gardée reste à sa place dans la profondeur** : une porte du fond ne repasse jamais devant les objets pendant le fondu. Contrôler chaque raccord image par image, pas une sur deux. (Livre 08, plans 8-9.)

**Travelling centré.** Quand un personnage est au milieu, la caméra avance droit sur lui : le même point fixe du premier au dernier plan, un seul mouvement, sans dérive de côté. Même règle si l'image devient un écran ou un tableau : reculer droit, sans décaler ni pencher, et faire entrer le bord de l'image par les bords du cadre, jamais d'un coup. (Livre 08, plans 15 à 20.)

**Ne jamais mélanger deux calculs.** Quand une caméra ou un décor change, recalculer tous les plans qui s'en servent, puis passer `outils/saccades.py` sur les images finales de l'épisode entier, sans se limiter aux secondes modifiées : `ruptures.py` contrôle le code, pas les images déjà calculées. (Livre 07, début du plan 20.)

**La forme du raccord n'existe qu'une fois.** Quand un disque reste pendant que le décor change, le dessiner exactement là où il se trouve à cet instant, pas déjà à sa place d'arrivée : sinon on en voit deux et il saute. Vérifier image par image. (Livre 08, 34 à 35.)

**Un mouvement continu, toujours.** Rien ne s'arrête net avant un raccord : l'objet qui porte le passage finit sa course dans le plan suivant, et le décor bouge avec lui (même caméra), pas lui seul. Laisser au moins une seconde et demie au passage, avec les deux décors qui se chevauchent. Ne pas faire disparaître un grand élément d'un coup (écran, bloc noir) : il sort du cadre ou se transforme. (Livre 08, 20 à 25.)
