# 07 · Orwell, 1984

Aussi dans ce dossier : [découpage](decoupage.md) · [refus](refus.md) · [historique](historique.md) (anciennes versions, à ne pas lire pour reprendre).

## État au 24 décembre 2026

Fiche, palette, hook, miniature, script, découpage et pilotes (2, 9, 15, 20) validés. Voix enregistrée et calée. Les 33 plans sont animés avec leurs raccords et leurs bruitages, et publiés dans le lecteur ; version 8 en relecture, **épisode pas encore validé**.

- **Corrigé en ligne** : le rebord des fenêtres de la tour (2 et 33) ; son bout était dessiné du mauvais côté, il est maintenant pris dans le mur.
- **À valider en images fixes** : 3, 7 et 8 recomposés d'après « Regard », l'ébauche animée de l'artiste (sa composition, nos dessins). Script `affiche/regard.py`, images dans `out/orwell-regard/`. Rien n'est animé ni en ligne.
  - 3 : Winston en pied, petit ; le plancher fuit vers la pupille ; l'écran, large, est la seule lumière. 3 → 4 : on avance droit dans la pupille.
  - 6 → 7 : le regard descend au sol, le bord de l'ombre de l'effacé devient le bord de la lumière de l'écran (remplace le passage au noir).
  - 7 : vue du ciel penchée ; l'écran balaie la chambre et le lit vide, Winston est à gauche dans le noir. 7 → 8 : une seule caméra.
- **Prochaine étape** : après son accord, animer 3, 6 → 7, 7 et 8, et recalculer la fin du 1 et du 2, où l'on voit la chambre par la fenêtre.
- **Voix** : `voix/07-orwell-1984.mp3`, 79,6 s, minutage dans `voix/07-orwell-1984.timings.json`. Deux silences de 0,5 s ajoutés à l'original, avec l'accord de l'artiste : chute du tableau (17) et après « Et il l'aime » (32).
- **Couverture** : Folio, « Nouvelle traduction » (Josée Kamoun).
- **Palette** : turquoise #35b3b5, vermillon #d8371f, papier #eef0ea, noir froid #14171f ; turquoises #1f7f84, #10474d, clair #a9dcda ; vermillon foncé #96230f.

## Parti pris

- **La lumière de l'écran est le regard.** Turquoise : ce qui est vu, le Parti. Rouge : ce qui est encore à Winston (dos du carnet, ceinture de Julia, corail). Noir : l'angle mort. Le rouge rétrécit jusqu'à disparaître.
- **L'œil** : au 1, puis dans l'écran aux 3 et 4. Ailleurs, le regard se montre par la lumière.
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

Scripts ajoutés ensuite : `angle_mort.py`, `cahier.py` (7, 8), `papier.py` (11, 12), `presse.py` (4 à 6), `zero.py` (24), `cage.py` (25 à 28), `volume.py` (caméra et objets).

## À vérifier dans le Folio avant d'enregistrer

- « La liberté, c'est la liberté de dire que deux et deux font quatre. » (I, 7 ; relevé en ligne, traducteur à confirmer).
- « Je t'aime. », le mot de Julia (début de la deuxième partie ; traduit de l'anglais).
- « Deux et deux font cinq » dans la poussière du café (dernier chapitre ; présent dans le texte anglais consulté).
