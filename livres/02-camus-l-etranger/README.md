# L’Étranger · Camus

Aussi dans ce dossier : [découpage](decoupage.md) · [refus](refus.md) · [historique](historique.md) (anciennes versions, à ne pas lire pour reprendre).

Statut : refait en affiche, relu et corrigé avec l'artiste le 23 décembre 2026 (plans 15 à 19 et 22 à 28 refaits, plan 5 corrigé). **Reste la voix du plan 17, à réenregistrer.** 29 plans, 1040 images, 69,9 s. Texte, voix et minutage inchangés.

<!-- sauts -->
**Sauts restants**, trouvés à l’audit du 27 décembre 2026, à corriger si l’artiste est d’accord :
- 12,19 s (5) : une bande claire (le haut du mur) apparaît d’un coup en bas, sur toute la largeur (un peu visible) ;
- 14,08 s (6) : la tasse passe d’un coup du dos de Meursault à devant lui (presque invisible) ;
- 18,50 s (8 → 9) : un gros nuage de bulles surgit et cache le nageur, puis s’éteint en 0,3 s (un peu visible) ;
- 20,95 s (10) : le chapeau du film change de place et d’angle (presque invisible) ;
- 24,59 s (12) : le bord de la vague saute de quelques pixels (encore à 26,20 s) (presque invisible) ;
- 30,40 s (14) : le bras de Raymond change de forme (encore à 30,58 s) (presque invisible) ;
- 42,78 s (18 → 19) : le manche du couteau apparaît d’un coup (presque invisible) ;
- 48,27 s (22) : le public et Meursault surgissent dans la bande noire du bas (très visible) ;
- 50,02 s (22 → 23) : le soleil et les juges, posés en haut des marches, passent d’un coup devant l’escalier (très visible) ;
- 50,23 s (23) : les juges sont encore là, collés sur le pied de la balance, puis disparaissent en une image (très visible) ;
- 54,12 s (23 → 24) : la balance change de forme en une image : l’axe et le socle fondent d’un coup (un peu visible) ;
- 68,33 s (28 → 29) : toute la pluie apparaît ensemble ; ensuite, des gouttes naissent en plein milieu de l’image (un peu visible).

Caméra immobile plus de 0,8 s, mesurée dans les images (à l’artiste de dire si c’est voulu) : 13,5 à 14,7 s (6), 16,5 à 17,4 s (7), 27,2 à 28,3 s (13), 61,5 à 62,4 s (26).
<!-- /sauts -->

## Où on en est (26 décembre 2026)

**En ligne depuis le 26 décembre 2026, validé par l'artiste** (style en ligne gardé). `affiche/lot20.py` : plans 1, 2, 4, 5 enrichis, zoom continu 18 → 19. `affiche/lot21.py` : 5 → 8 refaits. Un deuxième chemin part vers la droite : Meursault le prend au même pas, sans demi-tour, jusqu'au bord d'un mur qui entre par le bas de l'image pendant que la caméra descend ; il s'assoit, dos à l'enterrement, fume et boit ; la nuit, les larmes, l'eau monte ; le lendemain il plonge du même mur. Gestes en poses clés (`S_ASSEOIR`, `SE_LEVER`). `affiche/plan6.py` : les deux idées fixes du 6 ; `lot21` y prend la tombe refermée. `affiche/lot22.py` : 9 à 15 enrichis, raccord 9 → 10 (la mer s'en va vers le haut, la salle est dessous, leurs têtes restent en place), oiseaux animés avec `oiseaux` (`outils/affiche.py`). `affiche/lot23.py` : 3, 16 à 25 et 27 à 29 enrichis ; la robe du procureur reste noire et nue, le 26 n'a pas changé, pas de rampes au 22. Tout est validé en images par l'artiste et en ligne. Plage 11 à 13 recentrée et vue de plus loin (`Z9`, `CAM9` dans `lot9.py`), en ligne. `affiche/lot24.py` : raccord 28 → 29 refait sans transparence, en ligne. `affiche/lot26.py` : le télégramme (3) presque vide, le ruban du télégraphe porte les deux phrases ; l'œil doit aller droit au message (autres idées, non retenues : `plan3.py`, `plan3b.py`), en ligne. `affiche/lot25.py` : 16 → 22 refaits, on ne voit plus Meursault tirer (idée B de `affiche/plan20.py`, choisie par l'artiste) : l'éclat du couteau l'avale, les balles trouent cette lumière, elle se resserre en soleil, les trous deviennent les juges, la lumière recouvre aussi le corps, qu'on ne revoit plus ; de 16 à 19, Meursault marche d'un seul pas, sans s'arrêter ; plus de soleil troué au-dessus de la plage. En ligne. `episode.py` part de `lot26`. Plans 1 et 2 recentrés à sa demande (`lot20`, `lot3`, `lot18`) : lui, le cercle, la fontaine et la caméra sur l'axe 540 ; le cercle n'est plus coupé sur les côtés ; validé, en ligne. Vue aérienne (4 à 8) allégée à sa demande (`lot20`, `lot21`, `plan6`) : plus de couronne près de la tombe, de meules ni de champ clair au milieu ; la corde reste ; validé, en ligne. Plan 7 : une pluie fine à la place des grosses gouttes (`affiche/lot27.py` ; autres idées, non retenues : `plan7.py`). Plan 6 : il fume au moment où la voix le dit (13,0 s) : cigarette en main en marchant, à la bouche en arrivant, puis il s'assoit avec (`FUME` dans `lot21.py`) ; le café vient un peu plus tôt. En ligne ; `episode.py` part de `lot27`. Éclaboussures du plongeon (8) en petits traits, comme la pluie, au lieu de gouttes (`lot21.py`), en ligne. Sol des plans 1 et 2 vidé à sa demande (`lot20.py`) : un seul cercle et les douze heures sur un sol uni ; à valider. **Prochaine étape : son accord, puis relancer `episode.py` et mettre en ligne.**

Refaire toute la vidéo dans un autre style a été essayé trois fois, en images fixes : [lumière](pistes-lumiere/README.md) (livre 11), [calme](pistes-calme/README.md) (livre 8), [mélange](piste-melange/README.md) (les deux). **Aucune ne plaît à l'artiste ; ne pas les reprendre.**

**La manière du livre 1 (piste Kafka) est refusée le 29 décembre 2026** : on garde le style en ligne. Plan 1 : trois idées nouvelles au sol uni, sans cercle ni quadrillage (`affiche/plan1.py` : minaret, vue du ciel, arcades ; puis `affiche/plan1b.py` : fils du télégraphe, facteur, table de café). Les fils du télégraphe, animés (`affiche/lot28.py`), sont refusés le 29 décembre 2026 : manque de symétrie. Trois idées calmes et centrées dans `affiche/plan1c.py` (robe noire sur un fil, rue vers la mer, barque vide) : refusées aussi. Le télégraphe refait en symétrie (`affiche/plan1d.py`) est validé, animé (`affiche/lot29.py`) et **en ligne depuis le 29 décembre 2026** ; `episode.py` part de `lot29`.

**Essai à juger (31 décembre 2026)** : la DA lui paraît trop loin de Kafka et de La Chute. `affiche/dose.py` recolore les plans actuels sans rien redessiner : le noir prend la place du bleu, sauf sur la chemise de Meursault. Images fixes seulement, rien en ligne. **Écarté : ce n'est pas la couleur, c'est le style de dessin.** Trois nouveaux Meursault en grand (`affiche/meursault.py`) : refusés. **Elle aime le côté minimaliste : le personnage tout petit dans un beau et large paysage.** En cours : les paysages redessinés avec de la profondeur et une lumière basse (`affiche/paysages.py`, plans 4 et 16) : « y'a de l'idée ». Suite dans `affiche/paysages2.py` : la mer redessinée, plans 1, 2, 12 et 16 : **le 2 est mieux, elle le garde** ; 12 et 16, composition à revoir. 12 : la plage vue du ciel (« y'a de l'idée »), vagues animées en essai dans `affiche/paysages4.py`, Marie redessinée (chapeau, robe large). Meursault y marche droit sur le côté, jamais en biais. 16 : vue du ciel refusée ; longue plage (`affiche/paysages5.py`) refusée aussi. Elle garde le 16 en ligne (soleil, rocher, deux hommes) : `affiche/lot30.py` ne change que la mer et retire cailloux, algues et bois flotté, animé avec la voix. Du 16 au 21, l'homme a un corps redessiné (adossé, un genou levé, l'avant-bras dessus, l'autre jambe allongée ; puis couché) et les deux hommes sont plus loin l'un de l'autre. **Validé et en ligne depuis le 31 décembre 2026**, `episode.py` part de `lot30`. Coups de feu (20, 21) : quatre idées dans `affiche/tirs.py`, elle préfère les oiseaux, avec les deux hommes à l'image ; le cadre du plan 19 (`affiche/tirs2.py`) est refusé, elle veut une autre composition : trois dans `affiche/tirs3.py`, non retenues (elle demande une autre idée). Trois idées sans oiseaux dans `affiche/tirs4.py` (cinq soleils, l'ombre qui s'allonge, le ciel qui se fend). Elle veut sentir **le choc, la violence, la surprise** : essai animé dans `affiche/choc.py`, l'image se brise comme une vitre à chaque balle et tombe en morceaux devant le soleil du tribunal : refusé. Deux idées où un seul geste fait le choc dans `affiche/tirs5.py` (le soleil abattu, le recul), à juger en images fixes. **Mettre toutes les planches dans la même DA que la plage** (mer en longues vagues, sol nu, soleil et rocher simples), liste proposée : 1 et 2 (`paysages2.py`), 4 et 5, 6 à 8, 9, 11 à 13 (`paysages4.py` pour le 12), 24 et 25, 27 et 28.

Elle a gardé le style en ligne : soigner les raccords et enrichir les plans en détail.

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
