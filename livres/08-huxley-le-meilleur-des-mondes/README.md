# 08 · Huxley, Le Meilleur des mondes

Aussi dans ce dossier : [découpage](decoupage.md) · [refus](refus.md) · [historique](historique.md) (anciennes versions, à ne pas lire pour reprendre).

<!-- sauts -->
**Sauts restants**, trouvés à l’audit du 27 décembre 2026, à corriger si l’artiste est d’accord :
- 5,70 s (3 → 4) : la haie de gens et l’allée de flacons se superposent en fondu pendant une demi-seconde (un peu visible) ;
- 6,80 s (4, 5) : les bébés des flacons proches sautent d’une pose à l’autre en tournant (par à-coups jusqu’à 10,7 s) (presque invisible) ;
- 16,22 s (8) : le socle des flacons change de dessin en une image (7 → 8 est jugé correct ; c’est juste ce détail) (presque invisible) ;
- 16,80 s (8) : la caisse bleue du berceau apparaît d’un coup sous le hublot (un peu visible) ;
- 20,94 s (9) : la couverture bleue du livre devient blanche en une image (un peu visible) ;
- 46,74 s (20 → 21) : la tache de lumière apparaît d’un coup sur la scène, devant le rideau (presque invisible) ;
- 49,70 s (21 → 22) : la cloche de verre et la fenêtre se superposent en fondu, John devient transparent (un peu visible) ;
- 57,13 s (24 → 25) : tout s’éteint au noir, sauf le comprimé, puis la fenêtre apparaît en fondu (un peu visible) ;
- 57,52 s (25) : les comprimés du tas se retournent chacun en une image, et passent devant ou derrière d’un coup (jusqu’à 58,4 s) (un peu visible) ;
- 66,20 s (28 → 29) : l’image est toute noire, puis le phare apparaît en fondu (très visible) ;
- 66,95 s (29) : le rayon de lumière sur le chemin apparaît d’un coup, déjà long (il disparaît pareil à 69,10 s ; encore à 75,50 s) (un peu visible) ;
- 78,66 s (36) : le trait gravé sur le comprimé bascule d’un côté à l’autre en une image (un peu visible).

Caméra immobile plus de 0,8 s, mesurée dans les images (à l’artiste de dire si c’est voulu) : 29,3 à 31,6 s (13), 44,5 à 45,7 s (20).
<!-- /sauts -->

## État au 29 décembre 2026

Épisode entier, 36 plans, dans le lecteur. **Version 29, en attente de relecture** : le bébé pivote en volume (1, et l'allée du 5), la caméra avance entre les berceaux posés au sol (8), le crâne arrive et repart sans fondu (17 à 19), l'herbe du phare est détaillée (29 à 34). Aimés : l'architecture, la verrière et le sol du 26, la foule vue du ciel (31). Refaits et animés, images fixes acceptées : 9 à 11, vus du ciel, avec leurs raccords 8 → 9 et 11 → 12. Pas encore commentés : les lits dans le sens de l'allée (12), la mère qui arrive en marchant (19). 7 → 8 : jugé correct, ne pas y toucher. 14 → 15 : la pilule devient le soleil d'un mouvement continu, sans fondu ; ses deux cercles naissent à zéro et s'élargissent lentement. 15 à 20 : le sol de la réserve est détaillé (`reserve.py` : terre, ornières, ses pas, cailloux, herbe sèche, agaves, village au loin) ; tout est posé une fois et suit la même caméra jusqu'au film du 20. 26 à 29 : un seul axe, un seul élan (`avance` et `cam26` dans `scenes.py`) ; le disque de la verrière ne bouge pas dans l'image et devient le soleil, derrière le phare à contre-jour (`traverse` dans `suite.py`). Du 31 au 36, le disque reste au milieu : rond de lumière, soleil du lendemain derrière le phare, comprimé ; la caméra monte et descend tout droit, sans jamais tourner. 23 → 24 : même hôpital, on recule, la foule engloutit John.

- **Voix** : `voix/08-huxley-le-meilleur-des-mondes.mp3`, 81,0 s ; la phrase « Et à détester tout le reste. », enregistrée après coup, y est collée à 18,3 s. Minutage fait par comparaison avec une voix de synthèse (Whisper n'était pas accessible) : débuts et fins de plans calés sur les silences, mots intérieurs à la phrase approchés.
- **Silence avant la question finale** : 0,7 s seulement dans l'enregistrement (plan 35). Allonger d'environ 0,7 s si l'artiste est d'accord.

- **Couverture** : Pocket, flacons vert d'eau et bleus, vannes rouges. Traduction de Jules Castier.
- **Palette** : vert d'eau #80bcb0, bleu flacon #2667aa, papier #eee0c6, noir bleu nuit #16203a. Accent rare : rouge vanne #c3593b. Tons foncés et clairs dans `affiche/commun.py`.
- **Rouge réservé à la vanne**, trois plans au plus, pour ne pas ressembler à *1984*.

## Parti pris

- **Un monde sans ombre.** Dans le Centre et à Londres, lumière égale, formes rondes, rien ne porte d'ombre. L'horreur vient du confort. À l'inverse d'Orwell, nocturne et anguleux.
- **John est le seul à avoir une ombre.** Elle arrive avec lui, grandit avec sa révolte, disparaît à la fin.
- **Le flacon est la forme mère** des raccords : flacon, ascenseur, cloche de verre, phare.
- **Personnages**, sans portrait de face : John, mince, cheveux au vent, seule silhouette irrégulière ; sa mère, une silhouette au chignon ; l'Administrateur, une silhouette noire contre une baie ; les jumeaux, une même silhouette répétée. Bernard et Lenina ne sont pas dans le script.
- **Castes** distinguées par la taille, pas par les couleurs du roman (les Epsilons y sont en noir, réservé ici à John).
- **Couverture** : ne pas reproduire son fœtus ni sa composition ; dessiner nos propres flacons.

## La fin

La voix dit la mort, l'image la confirme, sans montrer ni nommer le geste. La veille, John est sur le seuil éclairé (29), puis son ombre se dresse sur le phare (31). Le lendemain, même cadre : fenêtre éteinte, porte ouverte et noire, plus personne (32). La foule se fige, la porte s'ouvre sur personne (33), puis la lumière s'éteint (34).

## Script validé (232 mots, 81,0 s à la voix ; minutage du tableau provisoire)

**Miniature** (`hook`) : « Ici, « maman » est un gros mot. »

| Temps | Voix |
| --- | --- |
| 0:00 – 0:05 | Dans ce monde, tout le monde est heureux. C'est obligatoire. Et un homme va en mourir. |
| 0:05 – 0:12 | Ici, plus personne ne naît : on fabrique les enfants en flacon, par dizaines, tous identiques. Avant leur premier souffle, on a déjà décidé qui commandera et qui obéira. |
| 0:12 – 0:26 | Puis on leur apprend à aimer leur place. Et à détester tout le reste. Des bébés rampent vers des livres et des roses. Une sirène hurle : ils n'y toucheront plus jamais. La nuit, une voix leur répète qu'ils sont heureux. Et si un chagrin leur échappe, il y a une pilule : le soma. |
| 0:26 – 0:36 | Pourtant, loin de là, dans une réserve, un garçon a grandi autrement. Il s'appelle John. Il connaît l'orage, la solitude, Shakespeare. Et surtout, il a une mère. Dans l'autre monde, « maman » est un gros mot. |
| 0:36 – 0:46 | Un jour, on le ramène à Londres, comme une curiosité. Mais quand sa mère meurt, endormie par le soma, personne ne comprend ses larmes. Alors, devant la foule qui réclame ses pilules, John les jette par la fenêtre. |
| 0:46 – 0:52 | On le conduit devant l'Administrateur, qui lui vante un monde sans douleur. John répond : « Je réclame le droit d'être malheureux. » |
| 0:52 – 1:01 | Il part vivre seul, dans un vieux phare. Mais un soir, la foule accourt, et sa douleur devient un spectacle. Le lendemain soir, elle revient. Trop tard. John s'est donné la mort. |
| 1:01 – 1:04 | Et toi, si on t'offrait la pilule, tu la prendrais ? |

**Enregistrement** : 1, ouverture douce, presque publicitaire, plus grave sur « Et un homme va en mourir » ; 2, couper net après « Une sirène hurle », ralentir sur « il a une mère » ; 3, aucune emphase sur « John s'est donné la mort », une bonne seconde de silence, puis la question tout bas.

**Si la voix est trop longue** : couper « Puis on leur apprend à aimer leur place ».

## Fabrication

**Rendu.** Aplats, aucune 3D. Fonds bleu nuit avec une matière à peine plus claire (rayures, planches, traits de gravure), une seule lumière franche en faisceau transparent, l'ombre qui mange un ou deux coins, de la poussière dans la lumière.

**John.** Une masse noire, un filet de lumière, une écharpe bleue. Aucun pli, aucune couture, aucune mèche : refusés. `john(h, vent, pas)` donne le contour, `pas` la phase de la marche (un pied se lève, l'autre porte) ; `john_fig()` la figure entière. Ne pas en dessiner un autre.

**Le petit être.** `etre(tour)` : entre 0 et 1 il tourne en volume (tranches ovales), la tête d'abord ; ne jamais l'écraser en largeur. **Herbe du phare** : `prairie()` dans `suite.py`, pieds fixes, seules les pointes bougent.

**Architecture commune** : `travee()` (ogive), `dalles()` (sol) et `vitrail()` dans `scenes.py`, pour le Centre comme pour le bureau.

**Sources** (`affiche/`) : `commun.py` (palette, objets, silhouettes), `usine.py` (1 à 8), `ciel.py` (9 à 11 et les raccords 8 → 9, 11 → 12, en temps de voix), `scenes.py` (3, la caméra du 8, 18 à 23, 25 à 28, 36), `enfance.py` (12), `plaine.py` (15 à 19), `pilotes.py` (comprimés du 25), `suite.py` (13 à 36), `episode.py`. `PYTHONPATH=outils python3 livres/08-huxley-le-meilleur-des-mondes/affiche/episode.py [début fin]` (environ 3 minutes pour tout), puis `python3 outils/decoupe.py huxley out/huxley8`. Dépendances : `resvg_py`, `shapely`, `fonttools`, `opencv`.

## Fidélité au livre

Contrôle du 23 décembre 2026, d'après le roman et ses chapitres 16 à 18 consultés en anglais ; pas encore relu plan par plan dans le Pocket.

**Écarts à l'image, à valider**

| Plan | Dans le livre | À l'image | Pourquoi |
| --- | --- | --- | --- |
| 8, 12 | des salles et un dortoir ordinaires du Centre | une nef d'ogives | une seule architecture du pouvoir |
| 9 à 11 | chapitre 2 : des bébés de huit mois, des livres et des roses, une sirène, puis des décharges électriques par le sol | une salle ronde vue du ciel ; la sirène et l'éclat, sans les décharges | la douleur d'un enfant reste hors champ ; la rosace du sol devient celle du dortoir |
| 19 | Linda est usée, abîmée, une mère inégale | une silhouette droite et tendre | Même image, même travelling, droit sur John : le crâne s'efface, le soleil revient. Sa mère arrive le long de la crête, en marchant, s'arrête près de lui et lui pose la main sur l'épaule. |
| 26 à 28 | un bureau, avec Bernard et Helmholtz | une nef, John entre deux gardes | un seul face-à-face |
| 29 à 35 | le phare est sur une colline du Surrey, dans les terres | on voit la mer | un phare se reconnaît mieux au bord de l'eau |
| 30 | les hélicoptères se posent en nombre, avec les curieux | leurs faisceaux cherchent dans la nuit | on comprend la traque sans un mot |
| 31 | John se fouette, la foule l'encercle | il est seul au centre, la foule se resserre | Le phare de l'hélicoptère est devenu un rond blanc, vu du ciel : John seul au milieu. La foule, en anneaux, se resserre sur lui, les flashs partent, puis elle s'écarte. |
| 33, 34 | on découvre son corps | la porte s'ouvre sur personne | ni geste ni moyen |

## TikTok

- Suicide : ni geste ni moyen, à l'image comme à la voix. Repli si la diffusion est freinée : « Trop tard. John n'a pas survécu à leur bonheur. »
- Soma : « une pilule », jamais « drogue ». Sexualité, flagellation et décharges électriques hors script.

## À vérifier dans le Pocket avant d'enregistrer

- « Je réclame le droit d'être malheureux. » (chapitre 17 ; concordant sur plusieurs sites). Dans le livre, la phrase suit « Eh bien, soit », d'où notre majuscule.
- « maman » est une reformulation : dans le roman, c'est « mère » qui est obscène.
