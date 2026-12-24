# 11 · Gary, Les Cerfs-volants

## État au 24 décembre 2026

Fiche, miniature, hook et script (version 5) validés. Voix enregistrée et calée. Direction « la lumière traverse » validée. Troisième planche relue : « on se rapproche d'une DA qui me plaît et que je vais réutiliser pour les autres épisodes ». Refaits ensuite : 1, 2, 3, 4, 5, 21, 22, 27, 29, 31. Quatrième planche relue : 5, 10, 16, 21, 22, 26 refaits, cheveux blonds retirés partout. Images fixes validées le 24 décembre. Première animation refusée le même jour (faux raccords, mouvements trop simples) ; les 31 raccords refaits, mouvements plus vifs (papiers du 18, fils du 13, parachutes du 17). Deuxième animation relue le 24 décembre : 17 raccords refaits, 16 et 23 allégés, fraises visibles au 7, moins de papiers au 18, silhouettes rendues vivantes. Troisième animation relue : planches trop chargées, raccords trop complexes. Plans 6 à 13 recomposés en plus simple, à titre d'essai, sans se tenir aux planches validées. Quatrième passe : 2 à 4 en un seul travelling, 8 à 11 en un seul vol (`affiche/suite.py`), 12 à 15 et 21-22 refaits ; losange-souvenir refusé, l'oiseau de papier est gardé. **Étape en cours : l'artiste relit ces passages.** Restent à reprendre dans le même esprit : 22 à 32, et la marche de `outils/marche.py` à y mettre. Raccords : `raccords.md`. Reprendre un plan : modifier `affiche/planches.py`, puis `python3 livres/11-gary-les-cerfs-volants/affiche/anim.py out/gary-anim début fin` (secondes de la voix), puis `python3 outils/decoupe.py cerfs out/gary-anim`. L'épisode entier se calcule en dix minutes.

**Plan 22, consigne de l'artiste** : le script garde « elle a cédé à des Allemands » ; l'image doit faire comprendre le reste, par des objets et l'absence (la chambre avec l'uniforme sur la chaise a été refusée ; la fenêtre du manoir aussi ; idée actuelle : l'ombre au-dessus d'elle). Jamais de geste, de contact ni de corps dévêtu.

**Accent mauve** : réservé aux lilas du plan 5 (son prénom), comme le jaune aux étoiles.

**Écarts voulus par l'artiste** : plus aucune porte dans l'épisode ; plus de fontaine sur la place, bien que la tonte ait lieu près de la fontaine dans le livre ; Lila est blonde dans le livre, ici elle est à contre-jour, cheveux mi-courts, noirs.

- **Couverture** : Folio, femme en robe verte, gants et chapeau blancs.
- **Palette** : vert anis #8fb81f, auburn #8a4a1e, papier ivoire #f4eedd, noir chaud #171310. Foncés et clairs : vert sapin #285a11, vert nuit #11330b, vert pâle #cad76b, auburn foncé #431f14. Accent unique : jaune étoile #f5c518, réservé aux sept cerfs-volants.
- **Bandeau** : auteur en vert, titre en noir, comme la couverture.

## Parti pris

- **La ficelle, c'est la mémoire.** Un seul fil clair traverse l'épisode : ce qu'on n'oublie pas reste attaché. Il porte les raccords.
- **Le vert, c'est ce qui tient** : cerfs-volants, enfance, Lila. La guerre ne change pas la couleur, elle la mange par le noir.
- **Le jaune n'existe que dans une scène** : les sept étoiles, sur un ciel presque noir, sans aucun vert.
- **Fil du récit** : l'amour de Ludo et Lila ; Ambroise en est le cœur, au milieu.

## Personnages (sans portrait de face)

- **Ludo** : le narrateur, orphelin, mémoire prodigieuse. Silhouette mince, toujours reliée à un fil.
- **Lila** : aristocrate polonaise, blonde. Une chevelure, une robe claire, un panier de fraises.
- **Ambroise Fleury** : l'oncle, facteur rural, pacifiste depuis 14-18. Sacoche et képi, tête levée.
- **Chinot** : le coiffeur. Une ombre et une tondeuse.
- Écartés, faute de place : Hans, Tad, Bruno, von Tiele, Duprat, Julie Espinoza.

## Idées de mise en scène

1. Une chaise vide au soleil, une tondeuse : même cadre au début et à la fin.
2. Un sous-bois, un panier de fraises, une chevelure qui passe.
3. L'atelier : au plafond, Rousseau, Montaigne, Hugo en papier, immenses au-dessus d'un homme minuscule.
4. L'Occupation : le ciel s'abaisse, les cerfs-volants volent de plus en plus bas, jusqu'à traîner au sol.
5. Le village minuscule, et sept étoiles jaunes dans un ciel noir. La bascule.
6. Le camp : une clôture, et des cerfs-volants aux couleurs gaies au-dessus. Rien d'autre.
7. La place, la fontaine, la chaise, des cheveux clairs au sol ; la foule en une seule masse d'ombre.
8. Le jour des noces : la même porte du coiffeur, ouverte cette fois par eux.

## À éviter

- Le tableau de la couverture (robe, gants, chapeau blanc) et son style.
- Deux couleurs vives à égalité comme chez Kafka : ici l'auburn reste sombre.
- Croix gammées, uniformes en gros plan, corps, détails des camps. La tonte sans violence visible.
- Les images des téléfilms (1984, 2007).

## Fidélité au livre

**Recoupé, sans le texte intégral sous les yeux** (dossier pédagogique Gallimard, articles HAL et Tsafon qui citent l'édition Folio 1983, recensions) :
rencontre à dix ans, fraises ; sept étoiles jaunes après la rafle du Vél' d'Hiv' (p. 279) ; Le Chambon-sur-Lignon, enfants juifs cachés, déportation ; Buchenwald puis Auschwitz ; refus du cerf-volant demandé par Ilse Koch ; cerfs-volants au-dessus du camp (p. 319) ; retour d'Ambroise ; Lila tondue à la Libération par Chinot, rasée de nouveau par lui le jour des noces.

**Second rasage, tranché** (extraits du roman en ligne, recoupés par des recensions) : le jour des noces, six semaines après la tonte. C'est Ludo qui parle à Chinot, mais il dit que c'est le souhait de Lila ; elle s'admire ensuite dans le miroir. Ils forcent la main au coiffeur ensemble.

**Tonte** : Lila sur une chaise près de la fontaine, robe d'été, mains sur les genoux ; Chinot, tondeuse en main ; Ludo le frappe et emmène Lila à travers la foule.

**Reste à recouper** : l'année de la rencontre (sources contradictoires : ne pas la dire), les hauteurs de vol imposées, la tenue d'Ambroise, la citation retenue.

## Script validé, version 5 (246 mots, environ 69 s)

Version 1 refusée : on ne comprenait ni de quoi Lila était coupable, ni pourquoi elle retournait chez le coiffeur.

**Miniature** (`hook`, choisie) : « Elle se marie le crâne rasé. »

**Première image** : la porte du coiffeur s'ouvre, la lumière glisse jusqu'à une chaise vide.

| Temps | Voix |
| --- | --- |
| 0:00 | Le jour de son mariage, une femme entre chez le coiffeur et demande qu'on lui rase le crâne. Ce même coiffeur l'a tondue, six semaines plus tôt. De force, devant tout le village. |
| 0:09 | Elle s'appelle Lila, elle est polonaise. Ludo, un petit Normand, tombe amoureux d'elle à dix ans, autour d'un panier de fraises des bois. Et il a un don : il n'oublie rien. |
| 0:18 | Puis vient la guerre, et Lila se retrouve en Pologne. Chez Ludo, chacun résiste à sa façon. Son oncle fabrique des cerfs-volants. Après la rafle du Vél' d'Hiv', il en lance sept, en forme d'étoiles jaunes. Il sera déporté pour avoir caché des enfants juifs, mais il en reviendra. Ludo, lui, entre dans la Résistance : il apprend tout par cœur, pour ne laisser aucune trace. Et surtout, il garde Lila en tête, comme si elle n'était jamais partie. |
| 0:40 | Un jour, elle revient et lui avoue tout : pour sauver sa famille, elle a cédé à des Allemands. Mais pour Ludo, elle est restée la même, celle des fraises des bois. Alors elle lui dit : « Tu m'as gardée intacte. » |
| 0:51 | Le village, lui, ne pardonne pas. On l'a vue avec des officiers allemands. À la Libération, on la tond sur la place, pour lui faire honte. |
| 0:58 | Six semaines plus tard, ses cheveux repoussent. Elle pourrait faire oublier. Elle fait l'inverse : elle retourne chez le même coiffeur, et se marie le crâne rasé. Pour montrer qu'elle n'a pas honte. |
| 1:07 | Ce jour-là, qui devait baisser les yeux ? |

**Citation exacte** : « Tu m'as gardée intacte », Lila à Ludo, Folio p. 267 (citée par l'article HAL). Le reste est reformulé.

**Interprétation** : le roman montre le geste (souhait de Lila, miroir) ; le refus de la honte est la lecture de plusieurs critiques, pas une phrase vérifiée du texte.

**Écarts** : les étoiles (juillet 1942) sont dites avant le retour de Lila, qui les précède dans le livre ; Buchenwald n'est pas nommé ; l'oncle revient après le mariage.

**Ajout de la version 4** : Ludo entre dans la Résistance et retient tout par cœur, sans trace écrite (dossier pédagogique Gallimard). Sa mémoire relie l'amour, la guerre et la citation.

**Description et hashtags** : déjà prêts dans `DESCS` et `TAGS` (index.html) sous la clé `cerfs` ; donner cette clé au livre dans `BOOKS` à son entrée dans le lecteur.

## Découpage (32 plans, 79,2 s, voix calée) : images validées, animées

Planche : `planche.jpg`. Détail des raccords : `raccords.md`.

| Plan | Début | s | Voix | Image | Raccord vers le suivant |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.0 | 1.4 | Le jour de son mariage, | Le salon, tout en longueur, derrière le fauteuil noir. Au fond, un rideau de perles fait vitrail ; elle est derrière. | Le rideau de perles s'écarte, elle entre    |
| 2 | 1.4 | 3.7 | une femme entre chez le coiffeur et demande qu'on lui rase le crâne. | Le rideau de perles s'écarte : la lumière court sur le damier, son ombre vient jusqu'à nous. | On avance vers un miroir du mur ; la place est dedans |
| 3 | 5.1 | 2.9 | Ce même coiffeur l'a tondue, six semaines plus tôt. | Le miroir ovale du salon, de plus en plus près. Dedans, la place, la foule, elle sur sa chaise. | Le même travelling continue et nous fait entrer dans le miroir : le plan 3 est ce passage |
| 4 | 8.0 | 2.2 | De force, devant tout le village. | La place, de loin et de haut : un grand vide de pavés, elle seule au milieu, le village tout autour. | Le soleil descend, la place s'enfonce, le jardin monte et les lilas entrent par les bords    |
| 5 | 10.2 | 2.4 | Elle s'appelle Lila, elle est polonaise. | Des lilas en fleurs plein l'image, le soleil au travers ; au bout du jardin, Lila, toute petite, un panier à ses pieds. | Les lilas s'ouvrent ; elle, le sol et le soleil n'ont pas bougé  |
| 6 | 12.7 | 3.0 | Ludo, un petit Normand, tombe amoureux d'elle à dix ans, | La clairière. Lila attend, de dos, près de son panier ; Ludo entre par la gauche, à pied, et s'arrête. | On s'approche d'eux, sans rien changer d'autre  |
| 7 | 15.7 | 1.9 | autour d'un panier de fraises des bois. | Les deux enfants, plus près ; entre eux, le panier de fraises, et le soleil. | Le cerf-volant passe devant nous et couvre l'image ; quand il s'éloigne, on vole avec lui |
| 8 | 17.6 | 2.6 | Et il a un don : il n'oublie rien. | Vu du ciel : le cerf-volant de papier au-dessus d'une marqueterie de champs ; tout en bas, Ludo tient le fil. | Le vent emporte le cerf-volant, les ombres de trois avions courent sur les champs, la nuit vient |
| 9 | 20.2 | 0.9 | Puis vient la guerre, | Les mêmes champs. Le cerf-volant est emporté, les ombres de trois avions courent au sol, la nuit tombe. | Même vol : au bout des champs, un manoir |
| 10 | 21.1 | 2.2 | et Lila se retrouve en Pologne. | Les mêmes champs, la nuit. Un manoir allumé, des bouleaux, Lila seule dans la lumière de la porte. | Même vol : on passe au-dessus du manoir, la chaumière est plus loin |
| 11 | 23.4 | 2.6 | Chez Ludo, chacun résiste à sa façon. | Les mêmes champs, la même lune. Une chaumière sous un grand arbre, deux petites fenêtres qui veillent. | On entre par sa fenêtre, ses battants s'ouvrent ; l'atelier était derrière   |
| 12 | 25.9 | 1.9 | Son oncle fabrique des cerfs-volants. | L'atelier : les cerfs-volants devant la lucarne, leurs couleurs au sol. | Ses cerfs-volants s'envolent ; la lucarne s'ouvre, on passe au travers, tout droit |
| 13 | 27.9 | 2.6 | Après la rafle du Vél' d'Hiv', il en lance sept, | L'oncle, à la même place que dans l'atelier, sous la même lune ; sept fils jaunes montent de sa main. | On recule : la lune devient une des sept étoiles, les autres étaient au bout des fils |
| 14 | 30.5 | 1.6 | en forme d'étoiles jaunes. | Sept étoiles de papier, éclairées par derrière ; les toits prennent leur lumière. | On recule dans la grange, les étoiles restent dehors ; la porte se referme à deux battants |
| 15 | 32.1 | 2.6 | Il sera déporté pour avoir caché des enfants juifs, | Le grenier : la lumière des phares passe entre les planches et raye les trois enfants. | La porte de la grange s'ouvre à deux battants, on sort   |
| 16 | 34.8 | 1.4 | mais il en reviendra. | La colline au lever du jour, un soleil immense ; il rentre, tout petit, sur la route. | Même colline : le soleil monte et devient la lune, l'oncle passe la crête, Ludo arrive   |
| 17 | 36.2 | 2.4 | Ludo, lui, entre dans la Résistance : | Des parachutes devant la lune ; Ludo et sa lanterne. | La lune descend derrière lui et devient l'âtre ; les pierres se posent une à une ; le feu prend   |
| 18 | 38.6 | 3.1 | il apprend tout par cœur, pour ne laisser aucune trace. | Une cheminée immense ; Ludo, de dos ; les papiers tournent autour de lui et filent dans le feu. | Un seul mouvement vers sa nuque ; le feu tombe, le sous-bois pousse dans sa tête   |
| 19 | 41.7 | 2.5 | Et surtout, il garde Lila en tête, | Dans sa tête, le sous-bois et la petite fille. | On recule : c'est lui, assis à table   |
| 20 | 44.2 | 1.9 | comme si elle n'était jamais partie. | La fenêtre couchée sur le mur : deux ombres. À table, un seul homme, deux bols, une chaise vide. | Les deux ombres quittent le mur : lui attend, elle est au bout de la route |
| 21 | 46.1 | 2.5 | Un jour, elle revient et lui avoue tout : | Une route dans les blés verts, un soleil énorme. Elle revient par là ; lui l'attend, de dos, tout près de nous. | On va vers elle, le soleil remplit l'image ; quand l'éblouissement retombe, c'est la lumière sur le mur d'une chambre |
| 22 | 48.6 | 2.7 | pour sauver sa famille, elle a cédé à des Allemands. | Une chambre dans le noir. Lila, toute petite, assise au bord du lit ; l'ombre immense d'un officier monte sur le mur, au-dessus d'elle. Au mur, la photo des siens. | L'ombre se retire, le lit s'enfonce, les arbres reviennent    |
| 23 | 51.3 | 3.6 | Mais pour Ludo, elle est restée la même, celle des fraises des bois. | Le sous-bois du plan 6. Lui a grandi, elle non. | Elle marche jusqu'à lui et grandit en chemin ; le sous-bois rentre sous terre, on est derrière une fenêtre   |
| 24 | 54.9 | 3.1 | Alors elle lui dit : « Tu m'as gardée intacte. » | Deux dos devant la grande fenêtre ; le cerf-volant dehors, ses couleurs au sol. | La fenêtre s'ouvre et s'élargit ; Lila sort dans la rue à pied, Ludo s'en va, le village s'installe   |
| 25 | 58.0 | 2.2 | Le village, lui, ne pardonne pas. | Trois villageois de dos, derrière leurs rideaux, la regardent passer. | On passe entre les voisins, on la suit dans la rue ; la lumière au bout est un café   |
| 26 | 60.2 | 1.9 | On l'a vue avec des officiers allemands. | Un café la nuit, vu de la rue. Derrière le vitrail, elle est au comptoir entre deux officiers ; dehors, un homme regarde. | On baisse les yeux, des pavés du café à ceux de la place    |
| 27 | 62.1 | 3.9 | À la Libération, on la tond sur la place, pour lui faire honte. | D'en haut : elle, sur sa chaise, seule dans la lumière, au centre. Autour, la foule n'est plus que des ombres. | Un drap passe dans le vent et couvre l'image ; il retombe sur sa corde   |
| 28 | 66.0 | 4.0 | Six semaines plus tard, ses cheveux repoussent. Elle pourrait faire oublier. | Le linge au soleil. Derrière un drap, son ombre ; un duvet court. | Le drap s'arrondit et devient le miroir, son ombre devient son reflet ; les lattes du mur descendent    |
| 29 | 70.1 | 2.9 | Elle fait l'inverse : elle retourne chez le même coiffeur, | Le même miroir qu'au 3 : cette fois c'est elle qui entre, en robe de mariée. | On entre dans le miroir avec elle ; Ludo la rejoint    |
| 30 | 72.9 | 2.1 | et se marie le crâne rasé. | L'église : la rosace projette ses couleurs jusqu'à nous. | La nef passe derrière nous, la rosace descend et s'ouvre en arche    |
| 31 | 75.0 | 1.9 | Pour montrer qu'elle n'a pas honte. | Du fond de l'église, le grand arc ouvert sur le jour ; le village baisse la tête. | L'arche passe derrière nous, la colline et le village se lèvent    |
| 32 | 76.9 | 2.2 | Ce jour-là, qui devait baisser les yeux ? | Le grand cerf-volant devant le soleil, le couple sur la colline, les têtes baissées devant nous. | boucle : les têtes montent, le noir du premier plan devient le fauteuil du plan 1    |

**Éléments à dessin unique** (`affiche/commun.py`) : Lila (chevelure, puis nuque), Ludo, l'oncle, la foule, la chaise, le fauteuil, le cerf-volant oiseau, l'étoile, la place, le sous-bois.

**Images inventées, à accepter ou refuser** : les ombres des trois avions sur les champs (9), la lune qui devient étoile (13-14), la route et les blés (21), les lilas (5), la cheminée (18), la chambre et l'ombre (22), le café (26), le linge (28), la foule tête basse à la sortie (31), le couple au cerf-volant (32). Elles disent la même chose que le livre, mais ne sont pas des scènes vérifiées. Le grenier du 15 résume Le Chambon-sur-Lignon.

**Fabrication** : `python3 livres/11-gary-les-cerfs-volants/affiche/planches.py sortie.jpg [numéros] [colonnes] [largeur]`.

## Seconde direction : la lumière traverse (validée le 24 décembre 2026)

- Dans chaque plan, une seule lumière **traverse** quelque chose : une porte, un vitrail, du papier tendu, un feuillage, des volets. Elle dessine l'image et tombe jusqu'à nous.
- Cadre sombre, fuite vers le clair, personnage minuscule, masse noire au premier plan.
- Le cerf-volant est un vitrail : papier en facettes, armature noire.
- Le détail est dans ce que la lumière touche : carreaux, pavés, flacons, toits ; le reste s'enfonce dans le noir.
- À éviter ici : le grand ciel vert uni, le village vu de face, le personnage en pied au milieu.
