# 11 · Gary, Les Cerfs-volants

## État au 24 décembre 2026

Fiche, miniature, hook et script (version 5) validés. Voix enregistrée et calée. Direction « la lumière traverse » validée. Troisième planche relue : « on se rapproche d'une DA qui me plaît et que je vais réutiliser pour les autres épisodes ». Refaits ensuite : 1, 2, 3, 4, 5, 21, 22, 27, 29, 31. Quatrième planche relue : 5, 10, 16, 21, 22, 26 refaits, cheveux blonds retirés partout. Images fixes validées le 24 décembre. **Étape en cours : l'artiste relit l'épisode animé dans le lecteur.** Raccords : `raccords.md`. Reprendre un plan : modifier `affiche/planches.py`, puis `python3 livres/11-gary-les-cerfs-volants/affiche/anim.py out/gary-anim début fin` (secondes de la voix), puis `python3 outils/decoupe.py cerfs out/gary-anim`. L'épisode entier se calcule en dix minutes.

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

## Découpage (32 plans, 79,2 s, voix calée) : planche fixe à valider

Planche : `planche.jpg`. Les raccords sont prévus, pas encore animés.

| Plan | Début | s | Voix | Image | Raccord vers le suivant |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.0 | 1.4 | Le jour de son mariage, | Le salon, tout en longueur, derrière le fauteuil noir. Au fond, un rideau de perles fait vitrail ; elle est derrière. | même lieu, même caméra |
| 2 | 1.4 | 3.7 | une femme entre chez le coiffeur et demande qu'on lui rase le crâne. | Le rideau de perles s'écarte : la lumière court sur le damier, son ombre vient jusqu'à nous. | la lumière monte du fauteuil au miroir |
| 3 | 5.1 | 2.9 | Ce même coiffeur l'a tondue, six semaines plus tôt. | Le miroir ovale. Dedans, la place, la foule, une chaise vide. La tondeuse et les flacons devant. | on entre dans le miroir : la chaise ne bouge pas |
| 4 | 8.0 | 2.2 | De force, devant tout le village. | La place, de loin et de haut : un grand vide de pavés, elle seule au milieu, le village tout autour. | le soleil de la place devient celui du jardin ; les lilas se referment autour |
| 5 | 10.2 | 2.4 | Elle s'appelle Lila, elle est polonaise. | Des lilas en fleurs plein l'image, le soleil au travers ; au bout du jardin, Lila, toute petite, de dos. | les lilas deviennent le feuillage du sous-bois ; même soleil, même place |
| 6 | 12.7 | 3.0 | Ludo, un petit Normand, tombe amoureux d'elle à dix ans, | Le sous-bois comme une nef, le feuillage en vitrail ; le garçon, la petite fille. | on avance dans l'allée ; un tronc entre par le bas |
| 7 | 15.7 | 1.9 | autour d'un panier de fraises des bois. | Le même sous-bois. Les deux enfants de dos sur un tronc, le panier entre eux. | l'anse du panier se tend et devient le fil |
| 8 | 17.6 | 2.6 | Et il a un don : il n'oublie rien. | Le cerf-volant en très grand, au-dessus des champs ; le garçon, minuscule, au bout du fil. | même fil, même garçon ; le ciel se couvre |
| 9 | 20.2 | 0.9 | Puis vient la guerre, | Le même ciel : les avions cachent le soleil. | les avions passent, leur ombre devient la nuit de la plaine |
| 10 | 21.1 | 2.2 | et Lila se retrouve en Pologne. | Une nef de bouleaux dans la nuit, le manoir tout au bout, elle sur le chemin. | le manoir s'éteint, la ferme s'allume à la même place |
| 11 | 23.4 | 2.6 | Chez Ludo, chacun résiste à sa façon. | La chaumière sous un arbre penché, deux petites fenêtres, leur lumière couchée dans l'herbe. | on entre par la fenêtre de l'oncle |
| 12 | 25.9 | 1.9 | Son oncle fabrique des cerfs-volants. | L'atelier : les cerfs-volants devant la lucarne, leurs couleurs au sol. | les fils du plafond se tendent dehors |
| 13 | 27.9 | 2.6 | Après la rafle du Vél' d'Hiv', il en lance sept, | L'oncle sur la colline, sept fils jaunes tendus vers le noir. | on monte le long des fils |
| 14 | 30.5 | 1.6 | en forme d'étoiles jaunes. | Sept étoiles de papier, éclairées par derrière ; les toits prennent leur lumière. | les étoiles baissent, une seule lumière reste : la fenêtre du grenier |
| 15 | 32.1 | 2.6 | Il sera déporté pour avoir caché des enfants juifs, | Le grenier : la lumière des phares passe entre les planches et raye les trois enfants. | même montagne, les phares s'éteignent, le jour se lève |
| 16 | 34.8 | 1.4 | mais il en reviendra. | Une allée d'arbres au lever du jour, feuilles vertes et rousses ; il revient, tout petit. | le soleil devient la lune, même place |
| 17 | 36.2 | 2.4 | Ludo, lui, entre dans la Résistance : | Des parachutes devant la lune ; Ludo et sa lanterne. | la lanterne grandit et devient le feu de la cheminée |
| 18 | 38.6 | 3.1 | il apprend tout par cœur, pour ne laisser aucune trace. | Une cheminée immense. Ludo, de dos, au milieu d'une tornade de papiers pliés que le feu aspire. | l'arche de la cheminée devient le contour de sa tête ; le feu, le sous-bois |
| 19 | 41.7 | 2.5 | Et surtout, il garde Lila en tête, | Dans sa tête, le sous-bois et la petite fille. | on recule : sa tête est celle de l'homme à table |
| 20 | 44.2 | 1.9 | comme si elle n'était jamais partie. | La fenêtre couchée sur le mur : deux ombres. À table, un seul homme, deux bols, une chaise vide. | la fenêtre devient le ciel ; les deux ombres s'écartent et deviennent deux silhouettes sur un pont |
| 21 | 46.1 | 2.5 | Un jour, elle revient et lui avoue tout : | Un petit pont en arc sur une rivière. Elle revient, il l'attend. Le soleil au ras de l'eau, brisé par les rides. | coupe franche : la nuit tombe, l'arche du pont devient l'ombre sur le mur |
| 22 | 48.6 | 2.7 | pour sauver sa famille, elle a cédé à des Allemands. | Une chambre dans le noir. Lila, toute petite, assise au bord du lit ; l'ombre immense d'un officier monte sur le mur, au-dessus d'elle. Au mur, la photo des siens. | coupe franche : la voix change de monde (« Mais pour Ludo ») |
| 23 | 51.3 | 3.6 | Mais pour Ludo, elle est restée la même, celle des fraises des bois. | Le sous-bois du plan 6. Lui a grandi, elle non. | même homme de dos ; l'allée devient la fenêtre |
| 24 | 54.9 | 3.1 | Alors elle lui dit : « Tu m'as gardée intacte. » | Deux dos devant la grande fenêtre ; le cerf-volant dehors, ses couleurs au sol. | on recule par la fenêtre, d'autres fenêtres s'allument |
| 25 | 58.0 | 2.2 | Le village, lui, ne pardonne pas. | Trois villageois de dos, derrière leurs rideaux, la regardent passer. | on se retourne : c'est la rue, la nuit, et une fenêtre s'allume |
| 26 | 60.2 | 1.9 | On l'a vue avec des officiers allemands. | Un café la nuit, vu de la rue. Derrière le vitrail, elle est au comptoir entre deux officiers ; dehors, un homme regarde. | la lumière sur les pavés devient celle de la place |
| 27 | 62.1 | 3.9 | À la Libération, on la tond sur la place, pour lui faire honte. | D'en haut : elle, sur sa chaise, seule dans la lumière, au centre. Autour, la foule n'est plus que des ombres. | le blanc de sa blouse devient le drap |
| 28 | 66.0 | 4.0 | Six semaines plus tard, ses cheveux repoussent. Elle pourrait faire oublier. | Le linge au soleil. Derrière un drap, son ombre ; un duvet court. | le drap se lève : le miroir du salon est derrière |
| 29 | 70.1 | 2.9 | Elle fait l'inverse : elle retourne chez le même coiffeur, | Le même miroir qu'au 3 : cette fois c'est elle qui entre, en robe de mariée. | on entre dans le miroir : le rideau devient les vitraux |
| 30 | 72.9 | 2.1 | et se marie le crâne rasé. | L'église : la rosace projette ses couleurs jusqu'à nous. | on ressort sur la place, même marche |
| 31 | 75.0 | 1.9 | Pour montrer qu'elle n'a pas honte. | Du fond de l'église, le grand arc ouvert sur le jour ; le village baisse la tête. | ils continuent jusqu'à la colline |
| 32 | 76.9 | 2.2 | Ce jour-là, qui devait baisser les yeux ? | Le grand cerf-volant devant le soleil, le couple sur la colline, les têtes baissées devant nous. | boucle : les têtes montent, le noir du premier plan devient le fauteuil du plan 1 |

**Éléments à dessin unique** (`affiche/commun.py`) : Lila (chevelure, puis nuque), Ludo, l'oncle, la foule, la chaise, le fauteuil, le cerf-volant oiseau, l'étoile, la place, le sous-bois.

**Images inventées, à accepter ou refuser** : l'escadrille (9), les lilas (5), la cheminée (18), le pont (21), la chambre et l'ombre (22), le café (26), le linge (28), la foule tête basse à la sortie (31), le couple au cerf-volant (32). Elles disent la même chose que le livre, mais ne sont pas des scènes vérifiées. Le grenier du 15 résume Le Chambon-sur-Lignon.

**Fabrication** : `python3 livres/11-gary-les-cerfs-volants/affiche/planches.py sortie.jpg [numéros] [colonnes] [largeur]`.

## Seconde direction : la lumière traverse (validée le 24 décembre 2026)

- Dans chaque plan, une seule lumière **traverse** quelque chose : une porte, un vitrail, du papier tendu, un feuillage, des volets. Elle dessine l'image et tombe jusqu'à nous.
- Cadre sombre, fuite vers le clair, personnage minuscule, masse noire au premier plan.
- Le cerf-volant est un vitrail : papier en facettes, armature noire.
- Le détail est dans ce que la lumière touche : carreaux, pavés, flacons, toits ; le reste s'enfonce dans le noir.
- À éviter ici : le grand ciel vert uni, le village vu de face, le personnage en pied au milieu.
