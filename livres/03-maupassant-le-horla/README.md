# Le Horla · Maupassant

Aussi dans ce dossier : [découpage](decoupage.md) · [refus](refus.md).

Statut : refait en affiche, publié le 22 décembre 2026 après les retours de l'artiste, plan par plan. 32 plans, 1198 images, 80,5 s. Texte, voix et minutage inchangés. **Bruitages posés, à écouter par l'artiste.**

**À valider par l'artiste** : les plans 7 et 8 animés, d'un seul tenant (la fenêtre, puis la lune), et la maison détaillée partout. Publié le 25 décembre.

## Décisions

- **Palette.** Violet #7b3fe4, vert d'eau #7fd6c2, papier #f6efdf, noir #1d1822. Foncés : #4a2499, #21123f, #2f8f80, #133f40. Clair : #cdb9f3.
- **Le vert d'eau, c'est le Horla.** Eau, sillage, creux du lit, nuit verte, ondes. Ses pas sont des ronds qui s'ouvrent au sol, comme sur l'eau (`onde`, plans 6 et 26) ; empreintes de pieds et ruban vert refusés. Il n'est jamais dessiné. Le violet, c'est la nuit et la fièvre.
- **Sa main** (choix de l'artiste, 24 décembre) : silhouette noire, quatre doigts serrés, un vrai pouce, poignet qui s'affine, manchette, manche à deux plis ; une pose par geste (`main_prise`, `bras_bougie`, `effile` dans `pilotes.py`). Plans 9, 10, 11, 19, 24 à 26. Refusée : la moufle à trois traits.
- **Le canotier** : l'ombre du 23 et le reflet des 24, 25 le gardent ; il ne saute plus.
- **La feuille du 31** : elle porte « Non… non… il n'est pas mort… », début de la dernière phrase du livre. La suite, « il va donc falloir que je me tue, moi », est exacte mais reste à la voix : pas de mot d'adieu lisible à l'image. Aucun moyen de mourir montré.
- **La nature** : un seul vocabulaire dans `pilotes.py` (`eau`, `cypres`, `tilleul`, `gazon`, `roseaux`, `lisiere`) pour la vue, le jardin et la nuit ; rides en amande, bandes de pré, reflets près des rives. Rester sobre, sans contour.
- **Sa tête** : un profil neutre (`TETE`), sans moustache, barbe ni mèche ; une ligne de cheveux et l'oreille, c'est tout. Plans 1, 5, 9. Refusé : l'ancien profil au menton en croissant.
- **Raccords 1 → 2 et 14 → 15** : le jour monte avec l'eau de la carafe, sans fondu ; la table et les linges descendent, le soleil reste et la rose vient devant.
- **Raccords** (choix de l'artiste, 25 décembre) : 5 → 6 reste une coupe franche, la seule de l'épisode ; le travelling le long de la Seine est écarté. Gardés : 20 → 21 (`plan2021`), 26 → 27 (`plan2627`). Au 26, il jette la bougie, il ne la lâche plus. Au 27, la bougie touche le sol à 65,98 s, les volets claquent à 66,2 et 66,36 s, le feu prend à 66,42 s.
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

1 et 32 eau, 3 clapotis, 6 porte, 8 horloge, 11 carafe posée, 17 page, 21 cloche du bord, 27 bougie qui tombe, deux volets, incendie, 29 cri, 30-31 papier. Placements dans `sons/placements.json`.
