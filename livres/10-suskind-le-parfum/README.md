# 10 · Süskind, Le Parfum

Refus de l'artiste sur ce livre : [refus.md](refus.md).

<!-- sauts -->
**Sauts restants**, trouvés à l’audit du 27 décembre 2026, à corriger si l’artiste est d’accord :
- 4,60 s (2) : une torche disparaît d’un coup au milieu de la foule (presque invisible) ;
- 14,00 s (6) : le voile passe d’un coup de devant à derrière le bébé (un peu visible) ;
- 20,95 s (9) : la voûte claire du haut de l’image disparaît d’un coup (un peu visible) ;
- 34,17 s (14 → 15) : un cadre noir surgit autour de la fenêtre, et ce qui est sur le comptoir disparaît (très visible) ;
- 34,60 s (15) : toutes les stalactites apparaissent d’un coup (un peu visible) ;
- 43,69 s (19) : le voile rouge naît d’un coup dans le flacon, déjà formé (presque invisible) ;
- 52,00 s (22 → 23) : la rue et sa silhouette apparaissent en fondu ; lui est déjà en plein cadre (coupe franche au tableau) (un peu visible) ;
- 54,45 s (23 → 24) : les toits apparaissent d’un coup de chaque côté de lui, devant la lune (un peu visible) ;
- 58,00 s (24 → 25) : l’image est toute noire pendant une image (presque invisible) ;
- 62,10 s (26) : des chapeaux passent d’un coup les uns par-dessus les autres (de 61,2 à 62,3 s) (presque invisible) ;
- 62,46 s (26) : toute la foule change de dessin en une image : les chapeaux vus du ciel deviennent des gens (un peu visible) ;
- 62,76 s (26) : au fond, les pavés de chaque côté de l’allée disparaissent d’un coup (presque invisible) ;
- 68,25 s (28) : les pavés sombres apparaissent d’un coup de chaque côté de l’allée (presque invisible) ;
- 84,05 s (34 → 35) : la lueur rouge derrière les croix s’éteint en une image, les corbeaux s’effacent presque (un peu visible).

Caméra immobile plus de 0,8 s, mesurée dans les images (à l’artiste de dire si c’est voulu) : 2,4 à 6,1 s (2 et 3), 12,4 à 14,6 s (5 et 6), 15,2 à 16,1 s (7), 27,7 à 29,9 s (11 et 12), 32,8 à 34,1 s (14), 38,5 à 40,7 s (17), 43,5 à 44,7 s (19), 80,9 à 84,1 s (34), 85,2 à 86,7 s (35).
<!-- /sauts -->

## État au 24 décembre 2026

Fiche, hook parlé, miniature, script et découpage validés. Voix enregistrée et calée. **Retour à la quatrième version, demandé par l'artiste le 24 décembre 2026 au soir** : les versions « la lumière traverse » (cinq à sept) sont abandonnées ; elles restent dans l'historique (commit [a2f291fc](https://github.com/pythogh/un-livre-une-minute-archive/commit/a2f291fc) de l'archive).

**État** : épisode entier animé et dans le lecteur, en attente de relecture. Repris dans la nuit du 24 décembre : 1 à 4 (une seule caméra, foule jusqu'aux maisons), 10 (le puits), 15 à 18 (stalactites), 23 (il sursaute, vu à partir des genoux), 27 et 28 (des mains devant nos yeux, puis la nuit prend la foule, qui ne part pas), 30 à 32 (nouvelle composition, coupée aux genoux). Lecture continue (`continu` dans `index.html`) : le mouvement ne s'arrête plus aux coupes. Du 26 au 32, une seule caméra (`Vol`, `acte3.py`). Calcul : `python3 livres/10-suskind-le-parfum/affiche/episode.py [début fin]` → `out/parfum`, puis `python3 outils/decoupe.py parfum out/parfum`.

- **Bruitages validés** : bougie soufflée (30,55 s) et flacon qui se vide (72,91 s). La grotte reste sans bruitage. Les sons de feu sont désactivés.
- **Voix** : `voix/10-suskind-le-parfum.mp3`, 87,8 s. Calée mot à mot avec un modèle de reconnaissance (sherpa-onnx, Parakeet v3, téléchargé depuis GitHub).
- **Couverture** : Fayard, femme rousse allongée, drap blanc, rose. Traduction de Bernard Lortholary.
- **Palette** : carmin #a5141f, rose poudré #e0a896, papier ivoire #f7ece4, noir grenat #1e0c0e. Foncés et clairs : carmin foncé #6b0d15, carmin nuit #3a070c, rose foncé #b9705f, rose clair #f0cfc2. Pas de vieil or : rouge et or, c'est *Crime et Châtiment*.
- **Bandeau** : auteur en carmin, titre en noir comme les autres livres.

## Parti pris

- **Le rouge, c'est l'odeur.** Chaque être laisse un long ruban carmin, souple comme une chevelure. Grenouille n'en a pas : noir, sans sillage. Le ruban peut porter les raccords.
- **Jamais de rouge qui se lise comme du sang** : ruban, cheveux, tissu, pétale ; ni goutte, ni flaque, ni éclaboussure. Le parfum liquide est rose.
- **Personnages**, sans portrait de face : Grenouille, petit, voûté, boiteux, de dos ; la jeune fille rousse, une nuque et une bougie ; Baldini, grande perruque et mouchoir (image seulement) ; Laure, une chevelure à une fenêtre (image seulement) ; la foule, une seule masse de chapeaux et de bonnets.
- **Fin** : la vraie, dite en une phrase, hors champ.
- **Échafaud**, fidèle au roman : il porte déjà une seule goutte en arrivant. À l'image, il monte sur l'échafaud à pied : le carrosse a été refusé (plan 2). La foule bascule quand son odeur arrive : elle le croit innocent, puis elle l'aime. Elle ne s'agenouille pas, et il n'agite pas de mouchoir (c'est le film). Il repart libre : le montrer à l'image.
- **À éviter** : la femme allongée à la rose (couverture) ; le flacon comme forme des raccords (Huxley).
- **TikTok** : « jeunes filles » sans âge, sans nudité, sans méthode ; l'orgie devient une foule tournée vers lui ; aucun corps.

## Idées de mise en scène

1. Naissance sous un étal de poissons : des rubans partout, sauf autour du panier.
2. Paris vu par le nez : dans une ruelle noire, seuls les rubans dessinent la ville.
3. Première victime : la bougie s'éteint, le ruban retombe.
4. La grotte : il cherche son ruban et ne trouve que du noir. C'est la bascule.
5. Grasse : un champ de fleurs, une fenêtre qui s'éteint à chaque victime.
6. L'échafaud : le ruban sort du carrosse, gagne la place, les chapeaux se tournent vers lui ; la foule s'ouvre et le laisse partir.
7. Le cimetière : les ombres se referment, il ne reste que le flacon.

## Script validé (247 mots, environ 84 s ; minutage provisoire)

**Miniature** (`hook`) : « Il a tué leurs filles. Ils lui pardonnent. »

**Première image** : la foule attend, une mer de chapeaux noirs. La portière d'un carrosse s'ouvre, un ruban carmin en sort et passe entre les chapeaux, qui se tournent un à un.

| Temps | Voix |
| --- | --- |
| 0:00 | Toute une ville est venue voir mourir un assassin. Et d'un coup, plus personne n'y croit : cet homme est innocent. Pire : on l'aime. |
| 0:08 | Tout a commencé à Paris, en 1738, sous un étal de poissons. Un bébé naît : Grenouille. Mais sa nourrice le rend très vite, car il n'a pas d'odeur. Lui, en revanche, sent tout. La nuit, il traverse la ville rien qu'au nez. |
| 0:22 | Un soir, il suit un parfum plus beau que les autres : celui d'une jeune fille rousse. Pour le garder, il la tue. Mais le parfum s'efface avec elle. |
| 0:31 | Il devient donc parfumeur, puis passe sept ans seul dans une grotte. C'est là qu'il comprend : lui-même n'a aucune odeur. Comme s'il n'existait pas. |
| 0:39 | Alors, il va se fabriquer un parfum : celui qui rend fou d'amour. Son ingrédient : l'odeur des jeunes filles. À Grasse, il en tue vingt-cinq, pour la leur prendre. |
| 0:49 | On l'arrête, on le condamne. Mais ce jour-là, sur la place, il porte une goutte de son parfum. Une seule, et dix mille personnes l'adorent. On lui pardonne tout, il repart libre. Sauf que c'est son parfum qu'on aime. Pas lui. Et ça, il ne le supporte pas. |
| 1:05 | Alors il rentre à Paris, pour disparaître. Il se verse tout le flacon sur le corps. Autour de lui, des voleurs, des assassins. Ils l'aiment tellement qu'ils le dévorent. Et ils en sont fiers : « Pour la première fois, ils avaient fait quelque chose par amour. » |
| 1:20 | Au fond, qu'est-ce qui l'a tué : la haine, ou l'amour ? |

**Citation exacte** : la dernière phrase du roman, recoupée sur plusieurs extraits en ligne, à vérifier dans l'exemplaire Fayard. Le reste est reformulé. Elle n'est pas annoncée à la voix : elle s'écrit **entre guillemets dans la planche**, avec le nom de l'auteur, sans sous-titre en double.

**« Ils »** : les voleurs et les assassins du cimetière, pas les Parisiens. Le geste est une ironie du roman, pas un reproche.

**« Ils le dévorent »** : gardé dans la voix ; à l'image, seulement des ombres qui se referment. Repli si la modération bloque : « Ils l'aiment tellement qu'il n'en reste rien. »

**Ton** : 1, ouvrir comme un fait divers, un temps après « Pire » ; 2, ralentir sur « lui-même n'a aucune odeur », couper net après « Pas lui » ; 3, dire la citation avec tendresse, laisser une bonne seconde, puis poser la question finale.

## Direction artistique (23 décembre 2026)

**Palette validée** : tous les camaïeux de rouge et de rose (bordeaux, brique, vieux rose, rose poudré), avec noir grenat et ivoire. Le rouge est permis dans les décors ; le parfum reste le rouge le plus vif de l'image.

**Deux versions de quatre planches (9, 21, 24, 27) refusées.** La seconde : trop plate et géométrique, trop symbolique sans vrais décors, et Grenouille mal dessiné. Fichiers supprimés du dépôt.

**Pour la suite** :
- Kafka et *La Chute* donnent des idées, ils ne se copient pas.
- De vrais lieux, de la profondeur, une lumière et des ombres ; l'idée forte vit dans le lieu.
- Formes souples et irrégulières, rien d'aligné à la règle.
- Grenouille à redessiner : surtout une présence (ombre, contre-jour, trace), rarement le corps entier.
- Les jeunes filles : surtout des rousses, son obsession, quelques brunes, coiffures variées (tresse, chignon, cheveux lâchés, bonnet). La première et la dernière sont rousses.

**Prochaine étape** : relecture de l'épisode entier, corrections en une passe.

## Découpage (35 plans, 87,8 s, voix calée, validé)

| Plan | Début | s | Voix | Image | Raccord vers le suivant |
| --- | --- | --- | --- | --- | --- |
| 1 | 0,0 | 2,5 | Toute une ville est venue voir mourir un assassin. | Grasse, fin d'après-midi, soleil bas. On regarde entre deux volets : la place pleine de chapeaux, de longues ombres, l'échafaud au fond. | même lieu, on descend au ras des chapeaux |
| 2 | 2,5 | 2,2 | Et d'un coup, plus personne n'y croit : | La portière d'un carrosse s'ouvre. On ne voit que son ombre, voûtée, qui s'allonge sur les pavés. Un voile rouge la suit et gagne la foule ; les chapeaux se tournent. | même lieu, on suit le voile |
| 3 | 4,7 | 1,4 | cet homme est innocent. | Au pied de l'échafaud : les bottes du bourreau, sa barre de fer. Le voile passe, la barre retombe, la pointe touche le bois. | même lieu, on lève les yeux |
| 4 | 6,2 | 2,0 | Pire : on l'aime. | Les chapeaux volent dans le ciel brique. | couleur : un foulard rouge lancé couvre l'image, c'est la bâche d'un étal |
| 5 | 8,2 | 4,6 | Tout a commencé à Paris, en 1738, sous un étal de poissons. | Rue aux Fers, Paris. On glisse des toits au marché, puis sous la bâche, puis sous la table aux poissons. | même mouvement, sans coupe |
| 6 | 12,7 | 2,2 | Un bébé naît : Grenouille. | Dans l'ombre, entre les pieds de table et les jupes, un ballot de linge. Les odeurs du marché, en voiles, frôlent tout sauf lui. | élément fixe : le ballot reste, le marché s'éteint, un seuil de pierre apparaît |
| 7 | 14,9 | 3,1 | Mais sa nourrice le rend très vite, car il n'a pas d'odeur. | La porte du cloître. L'ombre de la nourrice pose le panier et s'éloigne ; la lumière de la porte se referme. Son voile part avec elle, rien ne sort du panier. | lumière : il ne reste que le noir du panier |
| 8 | 18,0 | 2,5 | Lui, en revanche, sent tout. | Vu depuis le fond du panier : les odeurs arrivent de partout, pain, cire, pierre mouillée, et plongent vers nous. | on passe dans le noir |
| 9 | 20,5 | 3,1 | La nuit, il traverse la ville rien qu'au nez. | Paris la nuit, vu par lui. Tout est noir ; le décor n'apparaît que là où passe une odeur : une marche, un mur, une arche. | même marche |
| 10 | 23,6 | 3,1 | Un soir, il suit un parfum plus beau que les autres : | Les voiles pâlissent, un seul reste vif. Il s'engage dans un passage bas. Au-dessus des toits, la lueur d'un feu d'artifice. | même marche, on se baisse sous le passage |
| 11 | 26,7 | 1,9 | celui d'une jeune fille rousse. | Une petite cour, un auvent de bois, une bougie, des mirabelles. Elle est de dos ; le voile rouge, c'était sa chevelure. | même lieu |
| 12 | 28,6 | 2,0 | Pour le garder, il la tue. | On reste sur la table. Derrière elle, une ombre monte sur le mur et couvre tout. Une mirabelle roule et tombe. | même lieu, juste après la chute |
| 13 | 30,6 | 2,0 | Mais le parfum s'efface avec elle. | La bougie est soufflée. Dans la fumée, le rouge s'effile jusqu'à un fil. | mouvement : la fumée devient la vapeur d'un alambic |
| 14 | 32,6 | 1,7 | Il devient donc parfumeur, | L'atelier de Baldini, sur le pont : l'alambic de cuivre, les rayons de flacons, la Seine à la fenêtre. | caméra : on entre dans la gueule noire de l'alambic |
| 15 | 34,3 | 2,4 | puis passe sept ans seul dans une grotte. | Le noir est une grotte. Au bout, la seule ouverture ; la lumière change, neige, herbe, neige. Un tas de couvertures, c'est lui. | même lieu |
| 16 | 36,7 | 1,5 | C'est là qu'il comprend : | Sur la roche, son ombre se redresse. | même lieu |
| 17 | 38,2 | 2,2 | lui-même n'a aucune odeur. | Les odeurs du dehors entrent et longent la paroi : herbe, pluie, renard. Arrivées à son ombre, rien. Elle n'en a pas. | même lieu, la lumière baisse |
| 18 | 40,4 | 1,7 | Comme s'il n'existait pas. | L'ombre se confond avec la roche. | noir ; l'ouverture se rallume, c'est une lucarne de Grasse |
| 19 | 42,1 | 4,3 | Alors, il va se fabriquer un parfum : celui qui rend fou d'amour. | Une soupente. Sur la table, vingt-cinq flacons vides, alignés de travers. Le soleil les traverse et peint le mur de rouge, un par un. | caméra : on passe la table et la lucarne |
| 20 | 46,4 | 3,0 | Son ingrédient : l'odeur des jeunes filles. | Les champs de fleurs sous Grasse. Des cueilleuses de dos, rousses surtout, quelques brunes, tresses, chignons, cheveux au vent. | lumière : le soir tombe sur la même colline |
| 21 | 49,4 | 1,8 | À Grasse, il en tue vingt-cinq, | La ville, la nuit. Les fenêtres s'éteignent, une à une. | la mer apparaît derrière la colline |
| 22 | 51,2 | 1,2 | pour la leur prendre. | Une auberge isolée au bord de l'eau. Une fenêtre entrouverte, une échelle contre le mur. Le voile rouge en descend. | coupe franche, sur « On » |
| 23 | 52,4 | 1,9 | On l'arrête, on le condamne. | Une rue en pente, des torches. Une ombre boiteuse court sur les façades, puis les lumières l'encerclent. | lumière : les torches deviennent le soleil bas de la place |
| 24 | 54,3 | 3,8 | Mais ce jour-là, sur la place, il porte une goutte de son parfum. | Dans le carrosse, derrière lui : une nuque sombre, un col blanc, une goutte. Par la portière, la place du plan 1. | caméra : on franchit la portière avec l'odeur |
| 25 | 58,2 | 2,8 | Une seule, et dix mille personnes l'adorent. | La place en grand. Le voile se déroule sur dix mille têtes, comme un vent dans les blés. | même lieu |
| 26 | 61,0 | 2,5 | On lui pardonne tout, il repart libre. | La barre de fer est par terre. La foule s'écarte et ouvre une allée de lumière. | même lieu, on avance dans l'allée |
| 27 | 63,4 | 3,3 | Sauf que c'est son parfum qu'on aime. Pas lui. | Le vent emporte le voile : toute la foule le suit et se vide de la place. Il reste une ombre, seule, sur les pavés. « Pas lui » tombe sur elle. | même ombre, le sol devient un mur |
| 28 | 66,7 | 2,3 | Et ça, il ne le supporte pas. | À l'aube, son ombre passe un mur de jardin. Un fil rouge y reste accroché ; il l'arrache. | on passe par-dessus le mur |
| 29 | 69,0 | 2,5 | Alors il rentre à Paris, pour disparaître. | La rue du plan 5, la nuit, vide : l'étal nu, la même bâche. Derrière, les arcades du cimetière. | même marche, sous une arcade |
| 30 | 71,5 | 2,5 | Il se verse tout le flacon sur le corps. | Le cimetière des Innocents, un petit feu. Sur le mur du charnier, son ombre lève le flacon ; le rouge coule le long de l'ombre. | même mur |
| 31 | 74,0 | 2,6 | Autour de lui, des voleurs, des assassins. | D'autres ombres sortent des arcades et entrent sur le mur : capes, chapeaux crevés, une lame à la ceinture. | même mur |
| 32 | 76,6 | 2,2 | Ils l'aiment tellement qu'ils le dévorent. | Les ombres se rejoignent. Il n'y a plus qu'une seule masse, qui bouge. Le rouge s'éteint au milieu. | même mur |
| 33 | 78,9 | 1,4 | Et ils en sont fiers : | Les ombres s'écartent. Entre elles, le mur est vide. | même mur, le feu baisse |
| 34 | 80,3 | 3,8 | « Pour la première fois, ils avaient fait quelque chose par amour. » | Sur ce mur, à la lueur du feu, la phrase entre guillemets, « Patrick Süskind » dessous. Sans sous-titre. | on descend le long du mur |
| 35 | 84,1 | 3,7 | Au fond, qu'est-ce qui l'a tué : la haine, ou l'amour ? | Au sol, le flacon couché près des braises. Une dernière goutte rouge au bord, qui grossit et ne tombe pas. | boucle : la goutte devient le soleil bas de la place |

**Éléments à dessin unique** : le voile d'odeur, l'ombre de Grenouille (voûtée, boiteuse), la foule, la place, la rue aux Fers, le flacon, la barre de fer.

**Grenouille** : la silhouette de la marche validée (`outils/marche.py`), tête nue, cheveux courts, habit au genou. Tout le monde porte un chapeau ou un bonnet, sauf lui. Pas de bosse, pas de ruban dans les cheveux.

**Troisième version (24 décembre 2026, matin)** : la deuxième, en décors perspectifs, a été refusée (« trop jeu vidéo »). Tout est redessiné à plat, de face, autour de l'axe du cadre. Restent de la version précédente : la cour, la bougie et la chevelure (11 à 13). Le tableau ci-dessus garde l'intention d'origine ; les images à jour sont décrites plan par plan dans le lecteur, les passages dans `raccords.md`.

- **Le parfum** naît toujours derrière le personnage ou d'une source visible.
- **Le disque** (soleil, lune, rond de lumière, flacon) relie tout l'épisode.
- **Le flacon est rond**, le même partout ; en verre épais, avec ses reflets.
- **Paris, c'est Notre-Dame** (plans 5 et 29).

## Quatrième version (24 décembre 2026, matin)

Relecture de la troisième version appliquée en entier. Choix de l'artiste :

- **Le parfum est un voile de soie** (`fum` dans `affiche/plat.py`, « A1 ») : des plis transparents qui se recouvrent, quelques fibres prises dedans. Ni ruban plein, ni fils seuls. Il ne se dissout pas : il s'en va.
- **Le bourreau** est à côté de la croix, cagoule ronde de cuir, bras nus, tablier, barre de fer. Jamais de chapeau, jamais de cagoule pointue.
- **La nuit de Paris (9, 10) est vue par ses yeux** : aucune lumière, on ne voit que ce que les odeurs touchent.
- **La cour (11)** : un porche, une cour avec son puits, un auvent au fond. Elle n'est pas dans une porte.
- **Il ne marche plus en pied** (« en canard », refusé) : cadré à la taille quand il avance (26), immobile quand tout le quitte (27, 28), en barque à Paris (29).
- **Les voleurs font peur** : d'abord des yeux dans le noir, puis des hommes debout, armés. La vue du ciel est refusée pour eux.

## Fabrication

- Scripts dans `affiche/` : `base.py` (palette, outils), `plat.py` (parfum, silhouette, flacon, Notre-Dame, maisons, foule), `acte1.py` (1 à 8), `cour.py` (11 à 13), `acte2.py` (9 à 23), `acte3.py` (24 à 35), `episode.py` (tout).
- Contrôle rapide : `PYTHONPATH=outils python3 livres/10-suskind-le-parfum/affiche/essai.py episode dessin out/e.jpg 12 13.5`.
- Rendu : `PYTHONPATH=outils python3 livres/10-suskind-le-parfum/affiche/episode.py [début fin]`, puis `python3 outils/decoupe.py parfum out/parfum`.
- Raccords : 33 coupes sur 34, une coupe franche (22 → 23), voir `raccords.md`.
- Miniature proposée : plan 24, sa nuque devant le soleil, le fil rouge.
- Citation tracée en EB Garamond (licence OFL, fichier dans `affiche/`).

## Fidélité au livre

**Vérifié dans le texte allemand** : naissance sous l'étal ; rendu parce qu'il n'a pas d'odeur ; cour de la rue des Marais, nuit de feu d'artifice, bougie, mirabelles, lui derrière elle, bougie soufflée après ; sept ans au Plomb du Cantal ; vingt-cinq flacons, vingt-cinq victimes ; Laure tuée à l'auberge de La Napoule, échelle contre la fenêtre entrouverte ; arrêté à Grasse, rue de la Louve, reconnu à sa boiterie ; exécution prévue à 17 h, barre de fer, arrivée en carrosse, une goutte ; environ dix mille personnes ; jugement annulé ; départ à l'aube par le jardin et le mur ; petit feu au cimetière, vingt à trente voleurs, assassins, prostituées.

| Plan | Dans le livre | À l'image | Pourquoi |
| --- | --- | --- | --- |
| 11 | Elle a 13 ou 14 ans | Une chevelure de dos, sans âge | Règle de la série et de TikTok |
| 20 à 22 | Cheveux de toutes les couleurs | Surtout des rousses | Choix de l'artiste : son obsession |
| 21, 22 | Vingt-quatre à Grasse et autour, au fil des mois ; Laure à La Napoule | Vingt-cinq fenêtres s'éteignent en une nuit, leurs odeurs entrent dans un flacon | Raccourci en 3 s : on voit le nombre et ce qu'il prend |
| 12 | Il est derrière elle, la fête au loin | La lueur de la fête projette son ombre sur le mur devant elle | Violence hors champ |
| 23 | Arrêté rue de la Louve | Une ombre rattrapée par des torches | Pour montrer la traque en 2 s |
| 28 | Il quitte Grasse par le jardin et le mur, à l'aube | Le soleil se couche, son ombre avale tout | Le mur ne faisait pas affiche |
| 4 | Le bourreau laisse tomber sa barre, la foule est prise de vertige | Il lève les bras, comme toute la foule | « On l'aime » se lit d'un coup |
| 5, 29 | Rue aux Fers, près des Innocents ; il rentre à pied, par la rue Saint-Jacques | Notre-Dame domine le marché ; il arrive en barque, sous le Pont-Neuf | On reconnaît Paris au premier regard, et il n'a pas à marcher en pied |
| 8 | Il perçoit les odeurs à travers les murs, plus tard, chez Mme Gaillard | Le nouveau-né ouvre les yeux, les odeurs passent par les fentes de la porte | Même idée, sans changer de lieu |
| 25 à 27 | La foule tourne à l'orgie | La foule tend les mains vers le voile | Règle de TikTok |
| 30 à 32 | Un petit feu, ils sont assis autour | Pas de feu : la lune éclaire, il lève le flacon devant elle | Le feu a été refusé ; le flacon se lit d'un coup |
