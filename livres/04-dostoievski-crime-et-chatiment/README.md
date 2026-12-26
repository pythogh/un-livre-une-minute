# Livre 04 · Crime et Châtiment

Le lecteur en ligne montre la version en affiches, animée d'un bout à l'autre : 33 plans, 1 310 images, 88 secondes, calés sur la voix. Statut : validé dans l'ensemble le 22 décembre 2026 ; l'artiste donnera quelques dernières retouches et publiera ses réglages d'image.

Aussi dans ce dossier : [raccords](raccords.md) · [refus](refus.md).

## Recomposition (21 décembre 2026)

Une image fixe par plan dans `recomposition/planches/`. Les anciens plans 26 et 27 sont dédoublés. Dans les scripts et cette fiche : 26a, 26b, 27a, 27b, 28 à 31 ; dans le lecteur : 26, 27, 28, 29, 30 à 33.

- **Règle.** De grandes masses, une idée par image, deux ou trois couleurs, presque pas de contour. Écarter tout ce qui
  fait illustration au trait ou vectoriel. Aucun portrait de face : ombre, silhouette ou trace.
- **Matière.** Réglée dans le volet « Image » du lecteur (gaufrage, grain) et « Impression » (trame, bavure, contours vivants) ; départ dans l'objet `fx` de l'entrée du livre. Seul le foulage des bords est gravé dans les images (`matiere.py`). `imprimee()` donne un tirage complet hors du lecteur.
- **Éléments récurrents.** `recomposition/personnages.py` : bicorne, étudiant de dos et de profil. Un seul dessin pour tout l'épisode.
- **Mouvement.** Aucun personnage ne glisse : au 09 il ne marche pas : il était là depuis le début, immobile ; au 29 ils marchent à pas lents, avec leurs traces dans la neige.
- **Lisible sans le roman.** L'image doit se comprendre avec la phrase entendue. Au 22, le papillon de Porphyre a été écarté pour cette raison.
- **Pas de fondu entre deux images.** L'élément du raccord est la seule matière commune ; le reste sort, est couvert ou s'ouvre à partir de lui.
- **Corps.** Au 27b, `corps.py` : squelette à longueurs fixes, genoux et coudes calculés. Ne pas déformer une silhouette en une autre.
- **Coupes.** Les images suivent les coupes automatiques du lecteur. Après une coupe déplacée ou une voix changée, relancer `storyboard.py`.
- **L'homme.** Un seul dessin dans tout l'épisode, celui du 05 et du 31 : `profil()`. Au 07 aussi ; le bicorne est centré sur son crâne, bord au-dessus du sourcil.
- **Bandeau rouge.** Du 07 au 08, il passe toujours devant lui, sur le cou, sous le chapeau ; il devient l'écharpe de la vieille.
- **Plan 12.** Un long couloir dans la pénombre (lambris, papier peint, main courante, poutres), la porte tout au bout, un fil de lumière sur son bord. Il dure jusqu'à 33,45 s, sous le début du 13 : la sonnette tinte d'abord au loin, toute petite, puis on va jusqu'à elle. Tout est à l'échelle : la porte fait neuf fois la sonnette. `escalier.py`.
- **Plan 18.** Le panier tombe jusqu'au sol, rebondit une fois et se couche ; le mur rouge glisse et découvre la ville du 19, sans fondu.
- **Plan 29.** La Sibérie, vue de très loin : une plaine blanche presque vide, le camp minuscule à l'horizon (pieux, mirador à droite), deux silhouettes de quelques millimètres et la ligne de leurs traces.
- **Plan 27a.** Tête nue : c'est le même homme qu'au 27b ; il se tourne avant de s'agenouiller.
- **Plan 03.** La même ombre qu'au 02 devient les barreaux d'une prison, couchés devant lui ; puis la grille se lève. Il porte sa prison avec lui. `ombre.py`.
- **Plan 30.** Un soleil immense, un fleuve gravé comme la Neva, eux deux tout petits ; il tombe à genoux sur « il pleure ». Sur l'autre rive, la steppe et quelques tentes de nomades, comme dans l'épilogue.
- **Plan 02.** Il tourne le dos à l'or, son ombre est une hache. Pièces : roubles frappés, en piles ; derrière, le coffre de l'usurière et des gages (perles, montre). Au loin, dans la brume, la ville du 04.
- **Plans 09 et 10.** Il est dans la rue, la nuit, en bas de chez la vieille ; une seule fenêtre est allumée, la sienne. Dans le silence, on s'approche jusqu'au noir de son manteau : la réponse est dedans. `rue.py`.
- **Plan 24.** Un travelling avant lent et continu, qui accélère vers la lune pour le raccord 24 → 25.

| Script | Rôle |
| --- | --- |
| `affiches.py` | 02, 09, 11, 12, 16, 17 |
| `affiches2.py` | 18, 20, 23, 26a, 26b (ses 27a et 27b sont écartés) |
| `affiches3.py` | 27a, 27b |
| `harmonise.py` | 07, 25, 26a, 31 |
| `anim_1_3.py`, `piece3d.py` | plans 1 à 3 animés, raccords compris |
| `ombre.py` | l'or, la hache et la grille, 02 et 03 |
| `rue.py` | l'immeuble et la rue, 09 et 10 |
| `escalier.py` | le couloir du 12 |
| `anim_4_10.py` | plans 4 à 10 animés, raccords compris (demande aussi svgelements et shapely) |
| `anim_11_20.py` | plans 11 à 20 animés, raccords compris |
| `anim_21_31.py` | plans 21 à 31 animés, raccords compris (utilise `essais/raccords_prototypes.py`) |
| `storyboard.py` | découpe la séquence selon la voix ; met à jour les images du lecteur, l'entrée du livre et les mots alignés |
| `corps.py` | le corps articulé du 27b |
| `planches.py` | outils de dessin communs ; ses compositions sont écartées |

Depuis la racine, avec Pillow, NumPy, OpenCV et resvg-py : `PYTHONPATH=outils python3 livres/04-dostoievski-crime-et-chatiment/recomposition/affiches.py`.
Les fixes sortent sans matière dans `out/crime-affiches`.

## Direction artistique

Affiche en rouge, ocre et noir, sans liseré blanc. Préserver la silhouette, le bicorne et la hache entre les plans. Sur le 06, raccorder les deux parties de l’ombre. Sur le 08, maintenir le corps derrière le rebord.

## Reproduction

Depuis la racine, avec Pillow, NumPy, OpenCV, resvg-py, svgelements et shapely (`R=livres/04-dostoievski-crime-et-chatiment/recomposition`) :

```
for a in anim_1_3 anim_4_10 anim_11_20 anim_21_31; do PYTHONPATH=outils python3 $R/$a.py; done
python3 $R/storyboard.py
```

La voix et le texte restent inchangés. Les plans jouent une fois sur leur durée effective. Traduction de référence de 1884, Derély.

**Lecture continue.** Dans `index.html`, l'entrée `crime` porte `"continu": 1` : les images sont lues à 15 i/s en temps absolu de la voix et traversent les coupes. Sans cela, le lecteur retient la dernière image de chaque carte 0,1 s, puis saute.

**La marche** de cet épisode (`marcheur`) est validée ; elle est devenue la marche commune de la série, `outils/marche.py`.

**Bruitages.** Choisis par l'artiste : un battement de cœur dans le silence du 10, le coup du 18 (calé sur la hache, 40,75 s), le miroir qui se brise au 26, le vent du 31 (il part sous la fin du 30). Déjà là : 12, 13, 14, 16. Proposés et non retenus : serrure 3, clapotis 4 et 32, mouche 5, pion 6, pas 19, horloge 21, porte 23, cloche 29, plume 30.

## Refonte « la lumière traverse », en cours (24 décembre 2026)

Référence : le livre 11, en rouge. L'épisode en ligne reste la version actuelle ; voix, minutage et bruitages sont conservés.

- **Étape 1, à valider par l'artiste** : six scènes clés fixes, `pistes-lumiere/scenes-cles.jpg` (1, 4, 12, 25, 29, 31). **Étape 2** : les 33 planches fixes. **Étape 3** : l'animation, seulement après validation des planches.
- **Niveau de détail** : celui des planches 1 et 2 de `pistes-lumiere/`, qu'elle trouve juste : assez de détails, lisible d'un coup d'œil, ni vide ni chargé.
- **Demande de l'artiste (25 décembre)** : s'approprier le style des livres 8, 10 et 11 et l'adapter à celui-ci.
- **Demande du 25 décembre au matin** : les planches en ocre (`jaune*`) sont « pas mal », mais trop lisses et trop loin de l'épisode en ligne ; l'épisode en ligne, lui, a « un peu trop de dessin ». Elle veut un seul style, entre les deux, dans chaque planche. Tout l'épisode sera refait.
- **Le mélange, le style à suivre** : `pistes-lumiere/melange.jpg`, et `melange-comparaison.jpg` (actuel, mélange, lisse).
  - De l'épisode en ligne : les encres en aplat (rouge, ocre, ivoire, noir aubergine), le trait à l'encre, la trame de points, le contour décalé du soleil, la tapisserie fleurie, le bois veiné.
  - Des planches lisses : la composition, la profondeur, une seule lumière, les petites silhouettes bordées de lumière, des planches **sombres**.
- **Une seule silhouette pour Raskolnikov, tout l'épisode** : modèle **validé le 25 décembre**, `pistes-lumiere/modele-raskolnikov.jpg`. `raskolnikov.py` : un seul corps en volume, rendu en aplats sous n'importe quel angle ; chaque planche appelle `homme()` et `ombre()`, aucune ne le redessine. Il est dans les planches 1 à 7.
- **Planches 5 à 7, validées dans l’ensemble le 25 décembre** : `pistes-lumiere/suite-5-7.jpg`. Le rond de lumière garde sa place et sa taille du 4 au 7. 5 : la lucarne vue du toit, avec du recul, son buste à l'échelle de la fenêtre. 6 : la nuit, penché sur sa page ; la lampe est posée sur une tour de livres. 7 : il se voit en Napoléon au-dessus de son armée, une ville brûle.
- **Planches 8 à 11, validées dans l’ensemble le 25 décembre** : `pistes-lumiere/suite-8-11.jpg`. 8 : l'usurière en buste (chignon et châle rouge du 1), les gages sur les étagères, ses piles de pièces rangées comme l'armée du 7. 9 : en buste derrière le quai, la nuit, son reflet dans l'eau rouge ; la seule fenêtre allumée est celle de la vieille. 10 : le manteau fermé, de près, les mains dans les poches, un fil d'ocre. 11 : le manteau s'ouvre, la hache du 1 pend à son nœud coulant. Raccords : 7 → 8, les rangs de soldats deviennent les piles de pièces ; 8 → 9, on recule par sa fenêtre ; 9 → 10, on s'approche de lui ; 10 → 11, le fil d'ocre s'ouvre.
- **Planches 12 à 16, validées dans l’ensemble le 25 décembre** : `pistes-lumiere/suite-12-16.jpg`. **Tout le meurtre est en vue subjective** (demande de l'artiste, 25 décembre) : on est à la place de Raskolnikov, on ne le voit plus, son ombre nous précède. 12 : l'escalier du plan en ligne, son point de fuite, la porte et son fil de lumière au bout, notre ombre et la hache sur les marches. 13 : la sonnette et la porte, notre ombre dessus. 14 : la porte entrouverte, la chaîne, le profil de l'usurière dans la fente. 15 : le coup, sans victime : au comptoir du 8, le fer s'abat, la lampe se balance, les pièces volent, son foulard rouge est tombé. 16 : on baisse les yeux, le fer est planté dans le plancher qui se fend. Raccords : 11 → 12, le tranchant devient le fil de lumière ; 12 → 13, on avance ; 13 → 14, la porte s'ouvre ; 14 → 15, la porte cède, on est au comptoir ; 15 → 16, on baisse les yeux.
- **Une seule hache** : `hache()` dans `melange.py` (contour fin, manche courbe, un vrai tranchant ; demande de l'artiste, 25 décembre). Écart avec le livre à signaler : l'usurière y est frappée avec le dos du fer.
- **Proportions** (remarque de l'artiste, 25 décembre) : un personnage reste à l'échelle de sa fenêtre, de sa porte ; en cas de doute, reculer le cadre.
- **Planches 21 à 25, validées dans l’ensemble le 25 décembre** : `pistes-lumiere/suite-21-25.jpg`. 21 : la fièvre, dans ses yeux : ses paupières, un soleil et une tapisserie qui ondulent et se dédoublent. 22 : le juge et lui face à face, coupés par le bureau ; entre eux, la porte reste grande ouverte. 23 : le juge fume, sa fumée s'enroule autour de lui comme une corde, le cendrier est plein. 24 : d'après le plan en ligne, la fenêtre, la lune, la bougie entre Sonia et lui ; sur la table, le pain et les trois pièces qu'elle gagne pour les siens. 25 : lui, tête nue, devant la glace, qui lui montre Napoléon. Raccords : 20 → 21, le soleil du porche devient celui de la fièvre ; 21 → 22, ses yeux se ferment ; 22 → 23, on s'approche ; 23 → 24, un rond de fumée devient la lune ; 24 → 25, la lune s'étire en miroir. Sonia (châle clair) et Porphyre (rond, chauve, cigarette) sont dans `femmes.py`.
- **Planches 26 à 33, validées dans l’ensemble le 25 décembre** : `pistes-lumiere/suite-26-29.jpg` et `suite-30-33.jpg`. 26 : la glace du 25 se brise, Napoléon tombe en morceaux ; lui, tête baissée. 27 : le plancher rouge du 16 et sa fente ; dans l’éclat, c’est lui, et la fente lui passe sur le cou ; dans un autre éclat, le bicorne. 28 (refait, à revoir) : la composition en ligne, le soleil derrière, la foule comme un mur, lui seul dans l’allée vide. 29 : la place, le soleil immense, le front contre terre ; c’est la dernière image du geste, `geste.py` (poses et temps de la vidéo en ligne, tête du modèle), en huit instants dans `agenouille-mouvement.jpg`. 30 : la feuille signée, le cachet rouge, son ombre penchée dessus. 31 : la nuit de Sibérie, le camp, lui devant, Sonia qui le suit. 32 : le matin rouge au bord du fleuve, le même corps qu’au 29, aux pieds de Sonia. 33 : la cellule ; la lumière des barreaux tombe sur le bicorne. Raccords : 26 → 27, un éclat tombe ; 27 → 28, la fente devient le chemin ; 28 → 29, le soleil reste ; 29 → 30, le soleil devient la feuille ; 30 → 31, la feuille devient la neige ; 31 → 32, le soleil reste, la neige devient le fleuve ; 32 → 33, le soleil passe derrière les barreaux.
- **Beaucoup de noir** (demande de l'artiste, 25 décembre), dans toutes les planches : une ambiance où il y a peu de lumière, qui cache aussi les défauts. Une seule source par image ; autour, la pénombre ; partout ailleurs, la nuit. `rend_nuit()` dans `melange.py` encre le même dessin trois fois ; `LUM[n]` dit où tombe la lumière. Le bord d'une zone suit une vraie forme (porte, cône de lampe, lame), jamais un rectangle posé.
- **Planches 17 à 20, validées dans l’ensemble le 25 décembre** : `pistes-lumiere/suite-17-20.jpg`. 17 : toujours dans ses yeux, Lizaveta de profil dans la porte, fichu et panier, la hache encore devant nous. 18 : la même porte, vide et rouge, le fer retombe, le panier renversé, tout noir. 19 : la fuite de l'épisode en ligne, dans ses yeux : on court le long du quai, les réverbères allumés défilent, l'image monte et descend à chaque foulée ; `fuite(u)` donne chaque instant, `fuite-mouvement.jpg` en montre cinq. 20 : on ressort de sa tête ; la pierre au premier plan, la bourse dessous, lui déjà loin sous le porche. Raccords : 16 → 17, on relève les yeux ; 17 → 18, la porte passe au rouge ; 18 → 19, on sort par la porte, on court ; 19 → 20, un mur noir passe, le porche s'ouvre.
- **Silhouettes toutes noires, sans contour** (demande de l'artiste, 25 décembre) : ni filet de lumière sur le côté, ni traits dans le noir (`CONTOUR = False` dans `raskolnikov.py`), ni grains de poussière. Pour lire une silhouette, la placer devant une zone éclairée. Un seul signe chacun. `femmes.py` : l'usurière (voûtée, chignon, foulard rouge noué) et Lizaveta (grande, fichu, panier), construites en volume comme Raskolnikov, avec une robe d'époque ; aucune planche ne les redessine.
- **Jamais de mains ni de bras libres** (demande de l'artiste, 25 décembre). Lui : **les mains dans les poches** (son idée), des manches et des coudes, un petit jour entre le bras et la taille ; c'est la pose par défaut de `homme()`. Un geste se dit par l'objet posé (la hache dans la martingale au 1, la plume dans l'encrier au 6). Un buste : `homme(yaw=90, torse=45)`, la tête de profil, les épaules tournées vers nous.
- **Montrer le moins possible la silhouette entière** (demande de l'artiste, 25 décembre) : un buste, ou le corps coupé par une fenêtre, une table, le bord du cadre. Pas de meubles qui n'apportent rien.
- **Ordre de travail proposé** : la planche modèle, toutes les planches fixes par groupes de 4 ou 5 avec leurs raccords, puis l'animation, par groupes aussi.
- **Style** : de vraies scènes, un cadre différent à chaque planche, la lumière couchée au sol.
- **Ouverture 1 et 2, idées acceptées le 25 décembre** ; version validée dans l’ensemble : `pistes-lumiere/melange.jpg`. 1 : l'escalier, elle ouvre, il cache la hache dans son dos (petite hache, glissée dans la martingale). 2 : la chambre vue du plafond, l'or et le châle restent, il est à la porte.
- **Ouverture 3 et 4, validées dans l’ensemble le 25 décembre** : 3, la prison au bord du fleuve, grille ouverte, guérite vide, il y va seul. 4, d'après le plan en ligne : la Neva, la coupole, un soleil énorme, la rive noire, lui de dos, une barque à voile.
- **Animation, par morceaux** (choix de l'artiste, 25 décembre) : 1 à 4, 5 à 11, 12 à 20, 21 à 27, 28 à 33 ; chaque morceau est montré avec la voix et validé avant le suivant. La version en ligne ne change pas avant la fin.
- **Morceau 1, plans 1 à 4, douzième version (seul le décor du 1 change), à valider** : `pistes-lumiere/ouverture.py` (`planche`, puis `rendre` ; aperçu avec la voix : `outils/scene.py out/crime-ouverture 0 11.1 voix/04-dostoievski-crime-et-chatiment.mp3 <sortie>.mp4`), suite d'images `ouverture-suite.jpg`. Une seule caméra : elle recule en ligne droite, avec un seul point de fuite, et sa vitesse ne fait que diminuer après le départ ; la montre, la fenêtre et la porte de la prison sont sur le même axe. 1 : il monte doucement vers elle, un pied posé sur chaque marche ; elle ouvre. 1 → 2 : la scène se reflétait dans une montre du coffre. 2 → 3 : la chambre était derrière une fenêtre à barreaux de la prison. 3 → 4 : la prison est un bâtiment du quai, avec ses maisons collées de chaque côté ; on recule au-dessus du fleuve et toute la rive, prison, maisons, coupole, s'éloigne dans la même perspective ; seul le soleil garde sa place. Il n'est jamais à deux endroits : il entre dans la prison et disparaît, puis il arrive à pied sur la rive, par la gauche. La prison du 3 est donc un bâtiment entier, avec son toit devant le soleil du 4. Quand il marche, il est projeté par la même caméra que le sol : le pied posé ne glisse pas. La prison, ses voisines, la coupole et les toits sont un seul bloc : même distance, même échelle.
- **Plans 1 à 4, « le couchant » : compositions validées le 26 décembre (plan 3 : les troncs), animation à valider.** Images fixes : `pistes-lumiere/couchant.py`, feuille `couchant-a.jpg`. Animation : `pistes-lumiere/passages.py` (`planche`, `rendre` ; images dans `out/crime-passages`), suite `passages-raccords.jpg` ; elle reprend des outils de `ouverture.py` et de `glissade.py` (première animation, refusée).
  - **Caméra fixe. L'élément commun reste en place, le décor se transforme autour** : le soleil et la ligne d'eau ne bougent jamais. 1 → 2 : les rideaux s'ouvrent, la chambre s'enfonce avec eux deux, le même fleuve était derrière la fenêtre. 2 : les pièces sortent de l'eau une par une, du fond au premier plan ; il arrive sur une langue de terre, son reflet a le bicorne. 2 → 3 : la terre gagne sur l'eau, les arbres poussent, le premier le cache ; les pièces deviennent des feuilles. 3 → 4 : les arbres rentrent en terre, l'eau revient, la ville se lève ; il marche jusqu'à la rive, sans quitter l'image. 4 → 5 : `theorie.py` part de cette même image (la prison n'est plus dans la ville).
- **Morceau 2, plans 5 à 11, huitième version, à valider** : `pistes-lumiere/theorie.py` (mêmes commandes que `ouverture.py`), images dans `out/crime-theorie`, suite `theorie-suite.jpg`. 4 → 5 : le soleil ne bouge pas, on glisse sur le côté, la rive sort à gauche, son toit entre à droite. 5 → 7 : on entre par sa lucarne, il écrit, penché ; derrière lui, son ombre, pâle et transparente comme une vraie ombre, se redresse toute seule, et le bicorne tombe droit, centré sur sa tête, sur le mot « Napoléon ». 7 → 8 : on plonge dans la cocarde rouge plissée, elle devient l'abat-jour plissé de l'usurière (`pret.py`, elle s'avance vers son or : coffret plein, piles de pièces comptées, billets, perles, bague, sur un tapis rouge). 8 → 9 : on recule tout droit par sa fenêtre ; les autres fenêtres s'éteignent à mesure qu'on recule, il ne reste que la sienne, dans un halo rond ; il est dans la rue, de dos, dans la lumière tombée de la fenêtre, et il la surveille (composition de la vidéo en ligne ; elle remplace le canal de la planche 9). 10 : il se retourne en une demi-seconde, on plonge vite sur lui, il ne reste que la rainure et les boutons du manteau. 11 : le manteau s'entrouvre, puis s'ouvre ; la hache noire devant le rond rouge du 7, les tulipes du papier peint sur la doublure (ce dessin remplace la planche 11). 9 → 11 : on avance vers lui, il se retourne, le fil d'ocre s'ouvre sur la hache. La gravure du 6 est passée du mur de droite à devant ses yeux.
- **Morceau 3, plans 12 à 19, à valider** (12 à 15 : cinquième version ; 16 à 19 : deuxième) : `pistes-lumiere/meurtre.py` (mêmes commandes ; images dans `out/crime-meurtre`, suite `meurtre-suite.jpg`). 11 → 12 : le tranchant devient la flamme d'une lanterne. 12 : l'escalier penché, tout en pierre, sous des arches, dans le noir ; la lanterne près de la porte est la seule lumière (ambiance de la ruelle du *Parfum*). 13, 14 : la porte cintrée en planches, la cloche de bronze, la chaîne en vrais maillons ; le même décor sert au plan 1 (`cage.py`). 15 : l'ombre du bras abat la hache. 16 : la caméra suit le coup jusqu'au plancher, qui se fend. 17 : une porte de lumière s'ouvre sur le plancher, l'ombre de Lizaveta et de son panier y entre, au milieu. 18 : la hache s'arrache et repasse, la lumière devient rouge, le panier roule. 18 → 19 : ce rouge devient l'eau du fleuve ; il court le long du quai (`fuite`). Remplace les planches 12 à 18.
- **Deux décors neufs, dessinés d'un bloc** : `cage.py` (l'escalier, la porte, la sonnette et la pièce de l'usurière, en vraie perspective ; il sert au plan 1 et aux plans 12 à 15, à reprendre pour 16 à 18) et `mansarde.py` (sa chambre et sa lucarne ouverte, plans 5 et 6 ; remplace la planche 6). La lumière y est dans les couleurs (`T`), sans masque.
- **Aperçus** : le numéro d'image est écrit en haut à gauche (demande de l'artiste) ; à retirer pour la publication.
- **Le soleil** n'existe que dehors, plans 3 à 5. Au 1, la porte rouge de l'usurière et sa pièce à tulipes ; au 6, une petite lampe à huile sur la table ; au 7, un ciel d'incendie ; au 11, une doublure à plis.
- **Une seule hache** : `hache()` dans `melange.py`, noire, le tranchant ivoire ; planches 1, 15, 16, 17 et 18 refaites avec elle. Au 1, elle dépasse sur le tapis rouge.
- **Essais écartés** : tous les `ouverture*`. Elle aimait dans la serrure (`planche-2-lumiere.jpg`) la forme géante, la lumière au sol, les couleurs.
- **Refusé** : la balance dont la hache est le pied. L'ombre du 2 en forme de hache ne la convainc pas.
- **À prévoir** : si l'œil du 1 disparaît, l'éclat du 27 est à repenser.
- **Fabrication** : `melange.py [1 2 3 4]` (le style à suivre), `suite.py [5 … 33]` (la suite, et les feuilles `melange.jpg`, `suite-5-7.jpg`, `suite-8-11.jpg`, `suite-12-16.jpg`, `suite-17-20.jpg`, `suite-21-25.jpg`, `suite-26-29.jpg`, `suite-30-33.jpg`), `modele_raskolnikov.py` (la planche modèle), `jaune.py` (la version lisse), `planches.py` (outils communs et anciennes 1, 2), `scenes.py [numéros]` (4, 12, 25, 29, 31).
