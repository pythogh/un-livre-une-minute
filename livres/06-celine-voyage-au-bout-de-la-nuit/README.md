# 06 · Céline, Voyage au bout de la nuit

Aussi dans ce dossier : [découpage](decoupage.md) · [refus](refus.md).

## État

État au 26 décembre 2026 : les 30 plans sont dessinés, animés et en ligne ; dernières corrections : le 26 décembre, portail du 8 et raccords 8-9, 13-14 (troisième version), 21-22 ; le 25, bas du 9, avenue du 22, raccords 24-25 et 25-26. À valider par l'artiste. Repartie de zéro, sans les anciennes planches.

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
- **21 → 22** (`r21`) : la moustiquaire devient la grande tour, son fil la flèche ; le soleil devient la lune ; la forêt s'écarte de l'avenue, déjà là derrière.
- **Marche** : `soldat()` de `affiche/pilotes.py`, un cycle de deux pas pour 72 unités parcourues ; le pied posé ne glisse pas. En uniforme : `bardamu='uni'`.
- **Scripts** : `affiche/pilotes.py` (1, 2, 15, 30), `affiche/lot1.py` (3 à 13) et `affiche/lot2.py` (14 à 31, chaque plan en temps local, durées dans `DUREES`). L'épisode entier, avec tous les raccords, se rend par `PYTHONPATH=outils python3 livres/06-celine-voyage-au-bout-de-la-nuit/affiche/episode.py` (sortie `out/celine-voix`, en temps de voix) ; `RACC` y liste chaque raccord et ses instants.
