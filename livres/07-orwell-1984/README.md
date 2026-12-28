# 07 · Orwell, 1984

Aussi dans ce dossier : [découpage](decoupage.md) · [refus](refus.md) · [historique](historique.md) (anciennes versions, à ne pas lire pour reprendre).

**Bruitages** — Télécran aux plans 3, 17 et 31, rats et cage métallique dans la chambre 101. Le fracas du tableau a été écarté.

<!-- sauts -->
**Sauts restants**, trouvés à l’audit du 27 décembre 2026, à corriger si l’artiste est d’accord :
- 30,40 s (10 → 11) : des dos géants passent devant et bouchent tout le cadre pour changer de décor (un peu visible) ;
- 33,20 s (12 → 13) : l’image est toute rouge et vide pendant un quart de seconde (un peu visible) ;
- 55,47 s (23 → 24) : le « 101 » apparaît en fondu dans le mur (un peu visible) ;
- 64,95 s (27) : le mur de carreaux change de teinte en une image, sur toute la largeur (presque invisible) ;
- 65,20 s (27 → 28) : le mur de carreaux et la place se superposent en fondu (un peu visible) ;
- 72,39 s (30) : le second trait du « = » commence avant que le doigt n’y soit (presque invisible).

Caméra immobile plus de 0,8 s, mesurée dans les images (à l’artiste de dire si c’est voulu) : 2,2 à 3,3 s (2), 13,7 à 14,8 s (5), 23,9 à 26,8 s (9), 59,3 à 60,9 s (25).
<!-- /sauts -->

## État au 24 décembre 2026

Fiche, palette, hook, miniature, script, découpage et pilotes (2, 9, 15, 20) validés. Voix enregistrée et calée. Les 33 plans sont animés avec leurs raccords et leurs bruitages, et publiés dans le lecteur ; version 9 en relecture, **épisode pas encore validé**.

- **Nouveau en ligne, à valider en mouvement** : 3, 6 → 7, 7 et 8 (`affiche/regard.py`), d'après « Regard », l'ébauche animée de l'artiste : sa composition, nos dessins.
  - 3 : Winston en pied, petit ; le plancher fuit vers la pupille ; l'écran est la seule lumière. 3 → 4 : on avance droit dans la pupille.
  - 6 → 7 : l'ombre de l'effacé couvre le pavé ; la caméra continue de descendre et trouve l'écran. Plus de passage au noir.
  - 7 : vue du ciel penchée ; la lumière balaie la chambre et le lit vide, Winston est à gauche dans le noir. 7 → 8 → 9 : une seule caméra.
- **La chambre de Winston** (demande de l'artiste) : un seul plan pour 3, 4 et 7 (`affiche/meubles.py`). Face à l'écran : bureau à gauche dans le noir, lit à droite, tête vers l'écran ; la fenêtre est en face de l'écran. Au 4, c'est l'écran qui regarde, donc tout est inversé. Le cahier rouge n'apparaît qu'au 7.
- **L'écran** (demande de l'artiste) : partout le même vieux poste à tube cathodique avec le même œil (`poste`, dans `regard.py`) : verre bombé, lignes, image qui saute, neige, boutons. Plans 1 (si près qu'il déborde, choisi par l'artiste), 2, 3, 7, 11, 17 à 19 (au 18, un mur de postes), 28 à 33. Tout nouvel écran passe par `poste`.
- **L'œil** (demande de l'artiste) : la pupille bouge naturellement avec la caméra (`regard3`, `regard7`) : elle se pose, saute, suit ; elle ne tombe jamais sur Winston au 7.
- **Winston vu d'en haut** (7 et 8, `cahier.py`) : même échelle pour tout (`KB`, `KS`) : le cahier fait un peu plus que la largeur de sa tête, le stylo la longueur de sa main. Il ne bouge pas tant que la lumière passe ; puis il tourne la tête vers le stylo, le prend, ouvre le cahier de la main gauche, suit la couverture des yeux et pose la plume sur la page (`DROITE`, `main_gauche`, `TETE`). Bras de longueur fixe, le coude suit (`membre2`).
- **Winston, un seul dessin** (choix de l'artiste) : cheveux très clairs avec des mèches dessinées, oreilles et nuque, silhouette noire. `tete_dos` dans `commun.py` pour tous les plans de dos ; plans 5 (`_dos`), 4 et 29 (`face`), 7 et 8 (`cahier.py`) accordés.
- **16 à 19** (`affiche/ecrans.py`, choix de l'artiste) : la chambre entière vue de loin, puis le mur d'écrans. 15 → 16 : fenêtre, lampe et lit restent en place, on recule. 18 → 20 : on entre dans le grand écran. Les petits écrans lisent les images de `img/` : recalculer ces plans en dernier.
- **Rebord des fenêtres** (2 et 33) : corrigé, pris dans le mur.
- **L'enseigne du café** : lettrage Limelight (`affiche/limelight.woff`, licence à côté), fonction `enseigne`.
- **La chambre 101** (24 à 28, `affiche/salle101.py`) : carrelage, quelques tuyaux, une table couverte d'un tapis de feutre comme dans le roman, la cage ; rien d'autre. Une seule lampe, fixe, qui grésille à peine. L'ombre est une araignée dès le début, puis un serpent, puis un rat ; entre deux, elle se ramasse en boule.
- **27 → 28** (`releve`, `profil`) : la silhouette reste debout ; Julia devient Winston ligne par ligne, sans marcher. La caméra recule : il est tout petit sur une place.
- **28** (`place`) : une place la nuit, le café au rez-de-chaussée d'un immeuble, le ministère au loin. Proportions en mètres : lui 1,75 m, porte 2,6 m, vitrine 2,3 m. La vitrine éclaire le pavé et couche son ombre vers nous.
- **28 → 29 → 30** (`vers_oeil`, `cafe_face`, `descente`), piste « l'œil » choisie par l'artiste : le projecteur passe sur lui et s'en va ; comme du 3 au 4, on passe au-dessus de lui et on entre dans la pupille de l'écran, qui le voit assis au café, de face ; puis on descend sur sa table. Petite tricherie : l'ombre de sa manche vient du bas de l'image.
- **Tube cathodique** (demande de l'artiste) : tout le livre est vu à travers un vieil écran. Réglage `tube` du lecteur (55 %), papier, grain et trame à zéro. L'image ne saute plus par tranches : cela coupait la tête de Winston au 7. Les images restent livrées sans l'effet.
- **Prochaine étape** : 28 → 29 par l'œil accepté par l'artiste le 25 décembre (« c'est mieux »). Reste son avis sur l'épisode entier, en mouvement, et sur le dosage du tube.
- **Voix** : `voix/07-orwell-1984.mp3`, 79,6 s, minutage dans `voix/07-orwell-1984.timings.json`. Deux silences de 0,5 s ajoutés à l'original, avec l'accord de l'artiste : chute du tableau (17) et après « Et il l'aime » (32).
- **Couverture** : Folio, « Nouvelle traduction » (Josée Kamoun).
- **Palette** : turquoise #35b3b5, vermillon #d8371f, papier #eef0ea, noir froid #14171f ; turquoises #1f7f84, #10474d, clair #a9dcda ; vermillon foncé #96230f.

## Parti pris

- **La lumière de l'écran est le regard.** Turquoise : ce qui est vu, le Parti. Rouge : ce qui est encore à Winston (dos du carnet, ceinture de Julia, corail). Noir : l'angle mort. Le rouge rétrécit jusqu'à disparaître.
- **L'œil** : au 1, puis dans tous les écrans. Il regarde quelqu'un : Winston au 3, le vide au 7, les amants au 18, Winston au café ; sur « il l'aime », sa pupille s'ouvre.
- **Personnages**, sans portrait de face : Winston, 39 ans, frêle, voûté, combinaison, sans chapeau ; Julia, vive, ceinture rouge ; O'Brien, massif, cou épais, deux verres turquoise ; Charrington, antiquaire courbé qui se redresse quand il trahit ; Big Brother, jamais son visage.
- **Vocabulaire** : ni « police de la pensée » ni « novlangue » dans le script. O'Brien y est « un homme du Parti » ; Charrington n'est qu'à l'image. Citations dans la nouvelle traduction.
- **Fin** : la vraie, Winston aime Big Brother.
- **TikTok** : torture et rats hors champ.

## Script validé (230 mots, environ 65 s, minutage provisoire)

**Miniature** (`hook`) : « Et si ton écran te surveillait ? »

| Temps | Voix |
| --- | --- |
| 0:00 – 0:05 | Combien font deux et deux ? À la fin de cette histoire, cet homme répondra cinq. Et il sera sincère. |
| 0:05 – 0:14 | Il s'appelle Winston. Chez lui, un écran le regarde jour et nuit, impossible de l'éteindre. Son métier : corriger les vieux journaux. Car quand le Parti se trompe, c'est le passé qu'on change. |
| 0:14 – 0:25 | Pourtant, l'écran ne voit pas tout. Caché dans un coin, Winston ouvre un cahier et écrit : « La liberté, c'est la liberté de dire que deux et deux font quatre. » Rien que pour ça, il risque la mort. |
| 0:25 – 0:31 | Puis une femme lui glisse un mot : « Je t'aime. » Elle s'appelle Julia. Ils louent une chambre, au-dessus d'une boutique. Pas d'écran. Enfin seuls. |
| 0:31 – 0:36 | Jusqu'au jour où, derrière le tableau, une voix leur répond. L'écran était là depuis le début. |
| 0:36 – 0:44 | On les sépare. Devant Winston, un homme du Parti lève quatre doigts. Combien ? Quatre. Mauvaise réponse. Et on recommence. Winston finit par céder sur tout. Sauf sur Julia. |
| 0:44 – 0:52 | Alors, on l'emmène dans la chambre 101. Chacun y trouve sa pire peur. Lui, ce sont les rats. Et quand la cage s'approche, il supplie qu'on prenne Julia à sa place. |
| 0:52 – 1:02 | Après ça, on le relâche. Plus besoin de le surveiller. Seul au café, il écrit du doigt, dans la poussière : deux et deux font cinq. Puis il lève les yeux vers Big Brother. Et il l'aime. |
| 1:02 – 1:05 | Et toi, combien de temps aurais-tu répondu quatre ? |

**Enregistrement** : 1, poser la question comme à un ami, silence avant « Et il sera sincère » ; 2, couper net entre « Combien ? », « Quatre » et « Mauvaise réponse », sans hausser la voix ; 3, ralentir sur « Et il l'aime », sans ironie, une seconde de silence, puis la question plus bas.

## Fabrication

**Niveau attendu** (demande de l'artiste) : pas d'aplats « PowerPoint ». Vraie perspective, épaisseur des objets, une source de lumière, trames et hachures, trois à cinq détails justes par décor. O'Brien n'est jamais montré : seulement son ombre. Au 15, les deux silhouettes sont front contre front, pour ne pas répéter le 14 de Céline. Winston : cheveux très clairs, combinaison noire.

**Scripts** (`affiche/`) : `commun.py` (palette, trames, Winston, `virer` qui passe un dessin rouge sous la lumière turquoise), `facade.py` (2, 33), `pilotes.py` (9, 15, 20), `lot1.py` (1 à 6), `lot2.py` (7 à 15), `lot3.py` (16 à 27), `lot4.py` (28 à 33), `episode.py` (tout, environ 30 minutes de calcul). Lancer `PYTHONPATH=outils python3 livres/07-orwell-1984/affiche/episode.py [début fin]`, puis `python3 outils/decoupe.py orwell out/orwell-1984`.

Scripts ajoutés ensuite : `regard.py` (3, 6 → 7, 7, 8), `cahier.py` (le cahier et lui, vus d'en haut), `papier.py` (11, 12), `presse.py` (4 à 6), `zero.py` (24), `cage.py` (25 à 28), `volume.py` (caméra et objets).

## À vérifier dans le Folio avant d'enregistrer

- « La liberté, c'est la liberté de dire que deux et deux font quatre. » (I, 7 ; relevé en ligne, traducteur à confirmer).
- « Je t'aime. », le mot de Julia (début de la deuxième partie ; traduit de l'anglais).
- « Deux et deux font cinq » dans la poussière du café (dernier chapitre ; présent dans le texte anglais consulté).
