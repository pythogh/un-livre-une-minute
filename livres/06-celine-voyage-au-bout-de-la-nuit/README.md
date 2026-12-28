# 06 · Céline, Voyage au bout de la nuit

Aussi dans ce dossier : [découpage](decoupage.md) · [refus](refus.md).

<!-- sauts -->
**Sauts restants**, trouvés à l’audit du 27 décembre 2026, à corriger si l’artiste est d’accord :
- 0,02 s (1) : de 0 à 2,4 s, les soldats avancent par petits sauts d’environ 8 pixels (un peu visible) ;
- 6,80 s (3) : Bardamu se retourne en une image, comme dans un miroir (encore à 7,32 s) (un peu visible) ;
- 8,24 s (3 → 4) : le bois de la table et l’ombre de la soucoupe surgissent autour de la lune (un peu visible) ;
- 16,77 s (6) : le drapeau rouge surgit au bord gauche, déjà à moitié entré dans l’image (un peu visible) ;
- 18,52 s (7) : Bardamu, encore visible entre les soldats, disparaît (un peu visible) ;
- 25,07 s (10) : Bardamu se retourne en une image derrière l’arbre, huit fois jusqu’à 27,15 s (très visible) ;
- 27,33 s (10 → 11) : le nouveau décor s’ouvre en bandes à bords droits : l’arbre, le ciel et la colline sont coupés net (très visible) ;
- 31,12 s (12) : le képi disparaît, puis revient en haut à 31,5 s (un peu visible) ;
- 39,10 s (15) : deux petits soldats sautent d’une place à l’autre (presque invisible) ;
- 41,41 s (17) : une bande de ciel bleu disparaît au-dessus du toit du stand (presque invisible) ;
- 48,04 s (18) : la jambe de Bardamu change de pose en une image (un peu visible) ;
- 50,33 s (19) : l’infirmière se retourne en une image (un peu visible) ;
- 55,58 s (22 → 23) : l’usine apparaît d’un coup à la place du ciel, et la lune grossit (très visible) ;
- 57,39 s (23) : une auto apparaît d’un coup sous la presse, avant le choc (un peu visible) ;
- 67,65 s (26) : la jambe de Robinson change de pose quand il s’arrête (un peu visible) ;
- 70,00 s (27 → 28) : le « PAN » s’éteint en fondu au noir, puis le quai apparaît en fondu (un peu visible) ;
- 72,21 s (28 → 29) : tout s’éteint au noir, puis les étoiles et deux lampes du pont s’allument d’un coup (un peu visible) ;
- 74,68 s (29) : la forme noire derrière le remorqueur disparaît (un peu visible).

Caméra immobile plus de 0,8 s, mesurée dans les images (à l’artiste de dire si c’est voulu) : 12,0 à 14,4 s (5), 49,6 à 50,7 s (19), 70,3 à 71,7 s (28).
<!-- /sauts -->

## État

État au 26 décembre 2026 : les 30 plans sont dessinés, animés et en ligne ; dernières corrections : le 28 décembre, raccord 19-20 ; le 26, portail du 8 et raccords 8-9, 13-14 (troisième version), 21-22 ; le 25, bas du 9, avenue du 22, raccords 24-25 et 25-26. À valider par l'artiste. Repartie de zéro, sans les anciennes planches.

- **Voix** : calée le 22 décembre (`voix/06-celine-voyage-au-bout-de-la-nuit.mp3`, 80,8 s, conforme au script ; minutage mot à mot dans `.timings.json`). Les plans restent écrits en temps de script ; la fonction `script(v)` d'`episode.py` fait le passage voix → script, à vitesse continue. Si la voix ou le minutage change, relancer `episode.py` puis refaire les images : rien d'autre à toucher.
- **Parti pris** : la nuit est le café noir d'une tasse ; l'histoire en sort (1) et y revient (30). Rouge : la guerre. Bleu : Bardamu. Aucun portrait de face.
- **Palette** : bleu #3a7cb8, rouge #c8373a, papier #f5ecd9, noir #1d1a1f ; bleus foncés #275d90, #1b426b, #10263f ; rouge foncé #8a2230.
- **Raccords forts** : 1 → 2, le lac devient la tasse ; 7 → 9, la grosse caisse devient la lune ; 11 → 13, le képi saute et retombe.
- **30 plans** depuis le 22 décembre : l'ancien 24 (TAGADAC) est supprimé. Dans la page, les plans suivants reculent d'un numéro (Robinson = 24 … la tasse finale = 30) ; **les scripts gardent l'ancienne numérotation** (`plan25` = plan 24 de la page). Raccord usine → rue : l'usine glisse, son mur de brique passe, Bardamu en sort en marchant (les pistons sont refusés).
- **Plan 14** : les deux personnages de dos, gardés par l'artiste le 23 décembre. Raccord 14-15 : c'est le même drap ; il se soulève devant eux, les cache et devient les collines, puis la colonne surgit derrière la crête (`OPT['drap']`, 0 à 1). Refusé : un second lit qui monte pendant qu'eux descendent.
- **Plans 24, 25 et 26 de la page** : un seul lieu, une seule caméra, dessinés par `banlieue(t)` dans `lot2.py` (vraie perspective, en mètres ; trajet dans `camera(t)`). La caméra dépasse les deux hommes, tourne au coin dans la ruelle (24 → 25), longe la file, puis s'approche du réverbère de la même ruelle (25 → 26). Aucun fondu. Bardamu sort de chez lui, accueille le premier malade, puis se retourne en volume (`lui3`, angle de 0 à 180) quand Robinson arrive par la rue de traverse. Il porte sa sacoche dès le 24, et il neige dès le 24.
- **Refusés pour ces plans** : voir [refus](refus.md).
- **Plan 9** : le bas est dessiné par `devant9` (chemin à ornières, flaque, borne, clôture, corbeau).
- **Échelle** : Bardamu a toujours la même taille que les gens autour de lui, jamais un géant. Éviter les visages, préférer silhouettes, ombres et sous-entendu.
- **Bruitages** : `PYTHONPATH=outils python3 livres/06-celine-voyage-au-bout-de-la-nuit/bruitages.py` fabrique les sons et réécrit les placements du livre, calés sur les gestes. Attention : il écrase des placements modifiés à la main dans la page.
- **Tambour et portail (7 à 9)** : le tambour est à plat, sans épaisseur. Les deux vantaux (`vantaux`) sont là dès le début, rabattus contre les murs du passage ; ils tournent sur leurs gonds et claquent. 8 → 9 (`r8`) : la caméra avance vers la porte fermée, qui emplit l'image et devient la nuit ; ses clous sont les étoiles, le tambour est la lune. Aucun noir.
- **13 → 14** (`r13`) : le même principe que la grosse caisse (7 → 8). Une secousse fait sauter le képi du colonel ; la caméra le suit vers la droite, le trou sort avec Bardamu, le rideau blanc de l'hôpital passe, la chambre entre, le képi retombe sur le lit. Le corps de Bardamu ne se transforme pas ; les planches 13 et 14 sont inchangées.
- **19 → 20** (`r19`) : le stand était sur un quai. Il sort par la gauche avec Lola et Bardamu ; la mer monte du bas de l'image, son écume déjà formée ; le paquebot passe devant, Bardamu sur le pont. Ni noir, ni fondu, ni ligne blanche.
- **21 → 22** (`r21`) : la moustiquaire devient la grande tour, son fil la flèche ; le soleil devient la lune ; la forêt s'écarte de l'avenue, déjà là derrière.
- **Marche** : `soldat()` de `affiche/pilotes.py`, un cycle de deux pas pour 72 unités parcourues ; le pied posé ne glisse pas. En uniforme : `bardamu='uni'`.
- **Scripts** : `affiche/pilotes.py` (1, 2, 15, 30), `affiche/lot1.py` (3 à 13) et `affiche/lot2.py` (14 à 31, chaque plan en temps local, durées dans `DUREES`). L'épisode entier, avec tous les raccords, se rend par `PYTHONPATH=outils python3 livres/06-celine-voyage-au-bout-de-la-nuit/affiche/episode.py` (sortie `out/celine-voix`, en temps de voix) ; `RACC` y liste chaque raccord et ses instants.
