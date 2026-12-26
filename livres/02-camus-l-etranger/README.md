# L’Étranger · Camus

Aussi dans ce dossier : [découpage](decoupage.md) · [refus](refus.md) · [historique](historique.md) (anciennes versions, à ne pas lire pour reprendre).

Statut : refait en affiche, relu et corrigé avec l'artiste le 23 décembre 2026 (plans 15 à 19 et 22 à 28 refaits, plan 5 corrigé). **Reste la voix du plan 17, à réenregistrer.** 29 plans, 1040 images, 69,9 s. Texte, voix et minutage inchangés.

## Demande en cours (26 décembre 2026)

L'artiste veut refaire toute la vidéo avec la direction du livre 11, en images fixes d'abord. Plans 1 à 5 corrigés et plans 6 à 10 faits le 26 décembre.

- Un seul style, celui du livre 11 : tout est redessiné de zéro, sans reprendre le code de `affiche/`, ni les images de Gary. Une bonne idée se garde et se recompose, une idée faible se remplace.
- Ne changent pas : texte, voix, minutage, sous-titres, jaune, bleu, papier et noir (avec beaucoup plus de tons), Meursault en une seule silhouette sans visage.
- Elle veut lire « Mère décédée. Enterrement demain. » et aime la marche vers la tombe vue de haut. Tout [refus](refus.md) reste valable.
- La nouvelle direction est prioritaire sur les anciennes images : on s'en inspire, on ne les refait pas.
- Rien n'est animé et la version en ligne ne bouge pas tant qu'elle n'a pas validé.

Trois pistes, un seul style à garder à la fin : [lumière](pistes-lumiere/README.md) (livre 11, plans 1 à 10) force trop sur la lumière ; [calme](pistes-calme/README.md) (livre 8, plans 4 à 9) ne lui plaît pas trop ; [mélange](piste-melange/README.md) (livres 8 et 11, silhouettes du livre 4, plans 4 à 9) est **à valider**. Avant toute nouvelle planche, écrire la [continuité](piste-melange/continuite.md) : lieu, heure, objets, costume. Ce qui suit décrit la version en ligne.

## Décisions

- **Palette.** Jaune #ffb612, bleu #1f6fc4, papier #f7ecd2, noir #241e21. Foncés : #c47e00, #154a86, #0c1f3a, nuit #123a70.
- **Une seule image, immense et simple.** Petite silhouette dans un grand décor. Rien d'illustré mot à mot, pas d'accumulation. Une seule chose importante bouge à la fois ; l'œil doit avoir le temps de se poser avant la transition.
- **Meursault.** Profil simple, sans traits, chemise bleue, col papier. Marie : robe claire, chignon. L'Arabe : silhouette vide, couleur papier. Raymond : sans chapeau.
- **Le soleil.** Le même disque jaune plat partout.
- **Marche.** `marche.py` pour tout personnage qui marche, `tour.py` pour tout personnage qui se retourne.
- **La violence.** Aucune lame géante, aucune machine : un trait, une ombre, le noir.
- **La fin (26 à 29).** Une seule nuit, une seule caméra, aucun saut : la lumière jaune qui entoure Meursault est la même du mur de la cellule à la flaque sous la pluie. Le recul ne s'arrête jamais complètement.

## Fidélité au livre

Contrôlé le 23 décembre 2026, plan par plan, dans le texte du roman (version bilingue en ligne, extraits français pour le meurtre et l'aumônier).

**Vérifié dans le texte.** Le télégramme ; il refuse qu'on ouvre le cercueil ; café au lait et cigarette à la veillée ; il ne pleure pas ; le lendemain, bain au port avec Marie, puis un film comique ; ses réponses à Marie ; Raymond, la lettre et la poignée de main ; l'homme allongé près du rocher, le couteau montré sans se lever, la lumière sur la lame, un tir puis quatre sur le corps immobile ; au procès, on parle surtout de sa mère ; « avec un cœur de criminel » ; la tête tranchée ; il s'emporte contre l'aumônier ; les étoiles et la paix.

**Écarts à l'image, connus et assumés**

| Plan | Dans le livre | À l'image | Pourquoi |
| --- | --- | --- | --- |
| 11, 12 | Marie pose la question chez lui, en préparant le déjeuner | sur une plage, un cœur dans le sable | même sens, image plus lisible |
| 14 | il entend les coups depuis le palier | il fume au balcon d'à côté | même passivité |
| 16 à 19 | l'homme est allongé | il est assis, adossé au rocher | couché, on le prendrait déjà pour un mort |
| 4 | le cercueil est dans un corbillard ; Meursault marche devant, le vieux Pérez traîne derrière | cercueil porté, Meursault le dernier | choix de l'artiste, le 23 décembre |
| 22, 24 | trois juges, deux en noir et un en rouge ; le procureur est en rouge | trois juges et le procureur, tous en noir | le rouge a été essayé ; on garde la palette |
| 26 | les gardiens les séparent ; l'aumônier part les larmes aux yeux | ni gardiens ni larmes | illisible en deux secondes |
| 27 | il se réveille allongé, des étoiles sur le visage | debout à sa fenêtre, la prison vue du dehors | même paix, et le monde immense autour de lui ; couché, le geste était raide |
| 28 | rien de tel | le mort en constellation | image symbolique : une silhouette vide et cinq coups, comme au livre |

**À corriger avec la prochaine voix**

| Plan | Dans le livre | Ce qu'on dit |
| --- | --- | --- |
| 17 | l'homme est le frère de la maîtresse de Raymond ; ils se sont battus le jour même, Raymond a été blessé ; Meursault a gardé le revolver de Raymond | « il croise un Arabe » : on croit à une rencontre au hasard. Piste : « il retrouve le frère de cette femme. Un Arabe, dont le roman ne dira jamais le nom. » |

## Scripts

Dans `affiche/`, en temps absolu de la voix, 15 images par seconde. `episode.py` rend tout ; `lot15.py` porte le raccord 14 → 15, `lot16.py` les plans 19 à 21 ; `lot18.py` le plan 3 et le raccord 3 → 4 ; `lot19.py` porte les plans 4 et 5 et l'ordre de l'épisode, et s'appuie sur les lots précédents, qui se remplacent les uns les autres : ne pas en supprimer sans tester. `monter.py` pose les sons sur la vidéo de contrôle.

```sh
PYTHONPATH=outils python3 livres/02-camus-l-etranger/affiche/episode.py [début fin | instants]
python3 outils/decoupe.py camus out/camus-episode
```

## Reste à faire

- Plans 1 et 2 gardés tels quels (25 décembre), avec un nouveau télégramme : bandes blanches collées, « Mère décédée. Enterrement demain. », tampon illisible.
- Plan 3 et raccord 3 → 4 refaits (`lot18.py`) : le papier remplit l'image, il ondule au vent, il l'approche de ses yeux, le baisse, et le chemin est là. Aucune transparence. Animation à valider.
- Plans 4 et 5 (`lot19.py`) : la tombe est au bord du chemin, le cortège s'arrête parce qu'il est arrivé ; on ouvre le cercueil, lui seul fait demi-tour. Puis chacun s'en va, la caméra descend au cercueil et la nuit tombe. Idée validée le 25 décembre, animation à valider.
- Plan 6 : l'artiste garde l'actuel, assis sur le cercueil (25 décembre). Six autres pistes refusées, voir [refus](refus.md).
- Plan 4 : l'artiste tient à la vue très aérienne (25 décembre). La caméra ne part plus de la tombe : l'écart à la règle 6 n'existe plus.
- Plans 19 à 21 recomposés le 25 décembre en une seule scène jaune (`lot16.py`) , validés le jour même.
- Demi-tours refaits aux plans 12 et 14 (`tour.py`), validés le 25 décembre.
- Plans 11 à 13 : soleil réduit, rond de fumée qui devient l’alliance, soleil qui se couche, diamant plus grand (`lot9.py`), validés le 25 décembre.
- Raccord 14 → 15 (la silhouette de Raymond devient son ombre) fait le 25 décembre : à valider par l'artiste.
- Plan 17 : nouvelle voix, puis recaler le plan et la suite.
- Sous-titres : relus sur les plans 15 à 19 et 24 à 26 le 23 décembre, rien d'important n'est caché. Au plan 13 ils sont en bas, loin du diamant.
