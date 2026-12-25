# L’Étranger · Camus

Aussi dans ce dossier : [découpage](decoupage.md) · [refus](refus.md) · [historique](historique.md) (anciennes versions, à ne pas lire pour reprendre).

Statut : refait en affiche, relu et corrigé avec l'artiste le 23 décembre 2026 (plans 15 à 19 et 22 à 28 refaits, plan 5 corrigé). **Reste la voix du plan 17, à réenregistrer.** 29 plans, 1040 images, 69,9 s. Texte, voix et minutage inchangés.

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

Dans `affiche/`, en temps absolu de la voix, 15 images par seconde. `episode.py` rend tout ; `lot15.py` porte le plan 4 et les raccords 4 → 5 et 14 → 15 ; `lot16.py` porte les plans 19 à 21 et l'ordre de l'épisode, et s'appuie sur les lots précédents, qui se remplacent les uns les autres : ne pas en supprimer sans tester. `monter.py` pose les sons sur la vidéo de contrôle.

```sh
PYTHONPATH=outils python3 livres/02-camus-l-etranger/affiche/episode.py [début fin | instants]
python3 outils/decoupe.py camus out/camus-episode
```

## Reste à faire

- Plans 1 et 2 : l'artiste veut autre chose (25 décembre). A la chaise vide, B la chambre et C le quai sont refusées. Deux nouvelles pistes en images fixes dans `pistes/ouverture2.py` : D la galerie, E la robe sur la terrasse. Attendre son choix avant d'animer.
- Plans 3 et 5 : l'artiste veut autre chose (25 décembre) ; au plan 3, garder un texte qu'on lit. Pistes en images fixes dans `pistes/plans3et5.py` : 3A la ligne qui se met en marche, 3B le télégramme à contre-jour, 5A le cercle vu du ciel, 5B la morgue. Attendre son choix avant d'animer.
- Plan 4 : l'artiste tient à la vue très aérienne (25 décembre). Deux autres ouvertures refusées, voir [refus](refus.md). Reste à lui faire confirmer l'écart à la règle 6 : la caméra recule de la tombe, puis descend vers le cercueil.
- Plans 19 à 21 recomposés le 25 décembre en une seule scène jaune (`lot16.py`) , validés le jour même.
- Demi-tours refaits aux plans 12 et 14 (`tour.py`), validés le 25 décembre.
- Plans 11 à 13 : soleil réduit, rond de fumée qui devient l’alliance, soleil qui se couche, diamant plus grand (`lot9.py`), validés le 25 décembre.
- Raccords 4 → 5 (le cercueil de la route se dresse) et 14 → 15 (la silhouette de Raymond devient son ombre) faits le 25 décembre : à valider par l'artiste.
- Trouver un bruit pour la chute du cercueil (12,78 s). Refusés : porte claquée, choc de bois synthétique. Il tombe en silence pour l'instant.
- Plan 17 : nouvelle voix, puis recaler le plan et la suite.
- Sous-titres : relus sur les plans 15 à 19 et 24 à 26 le 23 décembre, rien d'important n'est caché. Au plan 13 ils sont en bas, loin du diamant.
