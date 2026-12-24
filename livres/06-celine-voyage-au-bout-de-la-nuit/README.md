# 06 · Céline, Voyage au bout de la nuit

## Refonte en affiche (en cours)

État au 22 décembre 2026 : les 31 plans sont dessinés et animés, retours de l'artiste attendus. Repartie de zéro, sans les anciennes planches.

- **Voix** : calée le 22 décembre (`voix/06-celine-voyage-au-bout-de-la-nuit.mp3`, 80,8 s, conforme au script ; minutage mot à mot dans `.timings.json`). Les plans restent écrits en temps de script ; la fonction `script(v)` d'`episode.py` fait le passage voix → script, à vitesse continue. Si la voix ou le minutage change, relancer `episode.py` puis refaire les images : rien d'autre à toucher.
- **Parti pris** : la nuit est le café noir d'une tasse ; l'histoire en sort (1) et y revient (31). Rouge : la guerre. Bleu : Bardamu. Aucun portrait de face.
- **Palette** : bleu #3a7cb8, rouge #c8373a, papier #f5ecd9, noir #1d1a1f ; bleus foncés #275d90, #1b426b, #10263f ; rouge foncé #8a2230.
- **Raccords forts** : 1 → 2, le lac devient la tasse ; 7 → 9, la grosse caisse devient la lune ; 11 → 13, le képi saute et retombe.
- **30 plans** depuis le 22 décembre : l'ancien 24 (TAGADAC) est supprimé. Dans la page, les plans suivants reculent d'un numéro (Robinson = 24 … la tasse finale = 30) ; **les scripts gardent l'ancienne numérotation** (`plan25` = plan 24 de la page). Raccord usine → rue : l'usine glisse, son mur de brique passe, Bardamu en sort en marchant (les pistons sont refusés).
- **Plan 14** : les deux personnages de dos, gardés par l'artiste le 23 décembre. Raccord 14-15 : c'est le même drap ; il se soulève devant eux, les cache et devient les collines, puis la colonne surgit derrière la crête (`OPT['drap']`, 0 à 1). Refusé : un second lit qui monte pendant qu'eux descendent.
- **Plan 25 de la page (`plan26`)** : la ruelle, choisie par l'artiste le 24 décembre. Raccords par la lumière : la lampe du réverbère (24) grandit et devient l'enseigne ; la lune descend et devient le réverbère du 26, Bardamu se retourne et reste à l'image. Refusés : sacoche géante, cabinet avec ombres derrière la vitre, tournée dans la neige, escalier vu d'en haut, ombres vues du ciel, POV stéthoscope, POV du patient (chaussettes), radio, grande porte avec Bardamu qui ausculte.
- **Échelle** : Bardamu a toujours la même taille que les gens autour de lui, jamais un géant. Éviter les visages, préférer silhouettes, ombres et sous-entendu.
- **Bruitages** : `PYTHONPATH=outils python3 livres/06-celine-voyage-au-bout-de-la-nuit/bruitages.py` fabrique les sons et réécrit les placements du livre, calés sur les gestes. Attention : il écrase des placements modifiés à la main dans la page.
- **Tambour (7 à 9)** : à plat, sans épaisseur ; le portail se ferme derrière lui, le rond reste seul dans le noir et devient la lune.
- **Refusés, ne pas y revenir** : TAGADAC, tambour en épaisseur, silhouettes sur le paravent (14), paravent qui se replie (16), grosse pièce qui roule (22), immeuble en coupe (26), allumette dans le noir (29), cible qui s'écrase (18), piles de pièces (22, 23), route en stéthoscope (26), taxi vu de dos (27), stand aux soldats couchés (29), mansarde (26), tour Eiffel bandée puis chambre vue de profil (14), réverbère avec casquette et bouquet (29).
- **Règle** : rien ne surgit d'un coup ; un élément est là depuis le début, il descend, entre dans le champ ou se transforme.
- **Marche** : `soldat()` de `affiche/pilotes.py`, un cycle de deux pas pour 72 unités parcourues ; le pied posé ne glisse pas. En uniforme : `bardamu='uni'`.
- **Scripts** : `affiche/pilotes.py` (1, 2, 15, 30), `affiche/lot1.py` (3 à 13) et `affiche/lot2.py` (14 à 31, chaque plan en temps local, durées dans `DUREES`). L'épisode entier, avec tous les raccords, se rend par `PYTHONPATH=outils python3 livres/06-celine-voyage-au-bout-de-la-nuit/affiche/episode.py` (sortie `out/celine-voix`, en temps de voix) ; `RACC` y liste chaque raccord et ses instants.
