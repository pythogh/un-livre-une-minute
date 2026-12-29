# Le Horla · Maupassant

Aussi dans ce dossier : [découpage](decoupage.md) · [refus](refus.md).

Statut : refait en affiche, publié le 22 décembre 2026 après les retours de l'artiste, plan par plan. 33 plans, 1197 images, 80,5 s. Texte, voix et minutage inchangés. **Bruitages posés, à écouter par l'artiste.**

**33 plans depuis le 29 décembre 2026.** Le plan 2 est coupé en deux (2 et 3) à la demande de l'artiste. Dans cette fiche, dans `refus.md` et dans les noms de fonctions, les numéros écrits avant cette date sont les anciens : à partir de 3, ajouter 1. `decoupage.md`, le lecteur, les sons et `montage.json` ont les nouveaux.

**À valider par l'artiste** : le plan 2 coupé en deux, animé d'après les planches qu'elle a retenues ; les anciens plans 7 et 8 animés, d'un seul tenant (la fenêtre, puis la lune), et la maison détaillée partout. Publié le 25 décembre.

<!-- sauts -->
**Sauts restants**, trouvés à l’audit du 27 décembre 2026, à corriger si l’artiste est d’accord :
- 2,92 s (1) : la dernière flaque d’eau disparaît du fond de la carafe (encore au 32, à 80,30 s) (presque invisible) ;
- 24,28 s (9) : le creux du drap et la tache verte apparaissent d’un coup, le bord du drap change (un peu visible) ;
- 27,24 s (9 → 10) : la chambre sombre disparaît en une image ; le trait de lumière change de hauteur (un peu visible) ;
- 54,12 s (21) : l’eau et les reflets de la carafe apparaissent d’un coup (un peu visible) ;
- 56,08 s (22 → 23) : le canotier saute de quelques pixels (presque invisible) ;
- 61,99 s (25) : le cadre du miroir saute de quelques pixels (presque invisible) ;
- 68,45 s (27 → 28) : la caméra recule devant la maison, puis repart aussitôt en avant (un peu visible) ;
- 70,50 s (29 → 30) : les deux décors se superposent en fondu pendant 0,3 s (un peu visible) ;
- 77,42 s (31 → 32) : le texte de la feuille disparaît d’un coup, avant d’être sorti du cadre (un peu visible).

Caméra immobile plus de 0,8 s, mesurée dans les images (à l’artiste de dire si c’est voulu) : 74,5 à 75,5 s (31).
<!-- /sauts -->

## Décisions

- **Palette.** Violet #7b3fe4, vert d'eau #7fd6c2, papier #f6efdf, noir #1d1822. Foncés : #4a2499, #21123f, #2f8f80, #133f40. Clair : #cdb9f3.
- **Le vert d'eau, c'est le Horla.** Eau, sillage, creux du lit, nuit verte, ondes. Ses pas sont des ronds qui s'ouvrent au sol, comme sur l'eau (`onde`, plans 6 et 26) ; empreintes de pieds et ruban vert refusés. Il n'est jamais dessiné. Le violet, c'est la nuit et la fièvre.
- **Sa main** (choix de l'artiste, 24 décembre) : silhouette noire, quatre doigts serrés, un vrai pouce, poignet qui s'affine, manchette, manche à deux plis ; une pose par geste (`main_prise`, `bras_bougie`, `effile` dans `pilotes.py`). Plans 9, 10, 11, 19, 24 à 26. Refusée : la moufle à trois traits.
- **Le canotier** : l'ombre du 23 et le reflet des 24, 25 le gardent ; il ne saute plus.
- **La feuille du 31** : elle porte « Non… non… il n'est pas mort… », début de la dernière phrase du livre. La suite, « il va donc falloir que je me tue, moi », est exacte mais reste à la voix : pas de mot d'adieu lisible à l'image. Aucun moyen de mourir montré.
- **La nature** : un seul vocabulaire dans `pilotes.py` (`eau`, `cypres`, `tilleul`, `gazon`, `roseaux`, `lisiere`) pour la vue, le jardin et la nuit ; rides en amande, bandes de pré, reflets près des rives. Rester sobre, sans contour.
- **Sa tête** : un profil neutre (`TETE`), sans moustache, barbe ni mèche ; une ligne de cheveux et l'oreille, c'est tout. Plans 1, 5, 9. Refusé : l'ancien profil au menton en croissant.
- **Raccords 1 → 2 et 14 → 15** : le jour monte avec l'eau de la carafe, sans fondu ; la table et les linges descendent, le soleil reste et la rose vient devant.
- **Raccords** (choix de l'artiste, 25 décembre) : le travelling le long de la Seine est écarté pour 5 → 6. Gardés : 20 → 21 (`plan2021`), 26 → 27 (`plan2627`). Au 26, il jette la bougie, il ne la lâche plus. Au 27, la bougie touche le sol à 65,98 s, les volets claquent à 66,2 et 66,36 s, le feu prend à 66,42 s.
- **Plans 2 et 3** (29 décembre) : un rai de soleil glisse du parquet au journal, on s'en approche à cheval sur la coupe (6,46 s), trois lignes s'écrivent sur la page de droite (de 6,9 à 8,3 s), puis le vent ouvre les rideaux et tourne la page d'un seul geste. Refusé : la page soulevée qui se fige. Un seul dessin pour le guéridon, la carafe, le journal et l'encrier, de loin et de près (`devant`, `journal2`, `soleil` dans `lot4.py`, `approche` dans `lot1.py`). Le journal porte des lignes calmes, pas d'écriture lisible.
- **Raccord 5 → 6** (demandé par l'artiste le 28 décembre, à valider) : plus de coupe franche. On recule, sans glisser de côté : la silhouette de Rouen devient le toit de la maison, deux clochers ses cheminées ; le trois-mâts et les deux cyprès restent, plus loin ; lui descend avec sa rive (`plan56`, `silhouette` dans `lot1.py`, de 16,42 à 18,10 s). Au 6, la nuit et les ondes commencent 0,5 s plus tard, une fois la maison en place.
- **Raccord 13 → 14** (corrigé le 28 décembre, à valider par l'artiste) : un seul astre. La lune entre à gauche, s'arrête au milieu et grandit sur place jusqu'à devenir le soleil du 14, le même que derrière la rose ; les linges se teintent avant qu'il passe derrière. Remplacé : la lune sortait à droite, puis un soleil montait. Au 12, chaque linge entre par le haut du cadre.
- **Plans 17 et 18, nouveaux numéros** (29 décembre) : la caméra monte avec la rose sans s'arrêter net, le zoom continue pendant le passage du mur (`passage` dans `lot2.py`), la rose plie puis se balance (`plie`) ; au 18, le recul part exactement du cadre où l'on est.
- **Raccord 18 → 19** (corrigé le 27 décembre, à valider par l'artiste) : la bibliothèque du 18 reste en place, avec la même caméra ; il lève le journal devant, du bas du cadre (`LEVE` dans `lot3.py`), et la pièce s'éclaire un peu. Remplacé : le noir, puis un mur de papier peint. Au 19, chaque goutte part de derrière l'eau ; au 20, l'eau descend du haut du cadre.
- **La porte** s'ouvre vers l'intérieur, avec panneaux et tranche (`battant`) ; elle ne dépasse jamais de son cadre.
- **Le lit** (choix de l'artiste, 24 décembre) : lit bateau en bois violet, bouts enroulés, literie épaisse (`lit` dans `pilotes.py`) ; plans 1, 9, 24 à 26. L'ancien lit de fer est refusé.
- **Les rideaux** (choix de l'artiste, 25 décembre) : en lin blanc, unis, à grands plis inégaux ; crème le jour, lilas la nuit. Un seul dessin (`rideau`, tons `LIN`, `LINN`, `LINF` dans `pilotes.py`), plans 2, 3, 9 et 27, et à la fenêtre du 7.
- **La propriété** : même pelouse, même allée, même Seine à gauche et même lisière aux plans 6, 15, 27 et 30 ; au 30, les arbres proches de la maison ont brûlé (`restes`, `brule` dans `lot4.py`), l'autre rive est restée verte.
- **La maison** : « ma demeure blanche », bourgeoise, longue et calme, sans contour ; l'ombre et la lumière font le volume. Pierre, ardoise, corniche, persiennes, porte à deux battants, balcon de fer et glycine jusqu'à sa fenêtre. Un seul dessin (`demeure.py`) pour 6, 7, 15, 16, 27, 28, en trois lumières : jour, nuit claire (`nuit`), nuit noire (`soir`). Refusées : la façade plate de face, la normande à colombages, la façade nue. Le bonnet qui flottait dans le noir (29) est refusé.
- **La fièvre (7 et 8)** : une seule image pour les deux phrases, à la demande de l'artiste ; la bougie en gros plan du 8 est supprimée. La maison ne bouge pas, tout s'éteint sauf sa fenêtre, on avance vers lui (`plan67` et `camera67` dans `lot1.py`). Il est renversé dans un fauteuil, en chemise de nuit, tête nue, sans main visible (`chambre`). La bougie s'use et s'éteint ; son rond de lumière sur le mur devient la lune du 9, au pixel près (`LUNE` dans `pilotes.py`) ; on entre alors par sa fenêtre, la façade et le balcon s'écartent autour de la lune, qui ne bouge pas. Il respire (`re` dans `chambre`). Remplacé : le rond qui s'ouvrait autour de la lune.
- **Pas de silhouette entière.** L'homme est une manche, une main, un buste coupé par les herbes, une ombre ou un reflet.
- **Compositions aérées.** Grand décor, sujet petit.
- **Un seul dessin par élément** : carafe, trois-mâts, maison, lit, rideau, canotier, papier peint à gouttes.
- **Même silhouette** pour l'ombre du 23, le reflet du 24 et l'ombre du 32 (choix de l'artiste, 23 décembre). Au 32, écarté : l'ombre de profil qui boit un verre.

## Scripts

Dans `affiche/`, en temps absolu de la voix, 15 images par seconde. `episode.py` rend tout (environ 12 min) et s'appuie sur `pilotes.py`, `demeure.py` et `lot1.py` à `lot4.py`, à garder ensemble. `ecriture.py` contient l'écriture du narrateur (Pinyon Script, licence OFL) en tracés. Dépendances : resvg_py, shapely, scipy, opencv.

```sh
PYTHONPATH=outils python3 livres/03-maupassant-le-horla/affiche/episode.py [début fin]
python3 outils/decoupe.py horla out/horla-episode
```

Après des rendus partiels, relancer l'épisode entier avant de découper : une image oubliée se voit.

## Sons

1 et 33 eau, 4 clapotis, 7 porte, 9 horloge, 12 carafe posée, 18 page, 22 cloche du bord, 28 bougie qui tombe, deux volets, incendie, 30 cri, 31-32 papier. Placements dans `sons/placements.json`.
