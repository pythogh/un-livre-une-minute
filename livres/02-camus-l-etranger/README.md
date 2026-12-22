# L’Étranger · Camus

Statut : refait en affiche, publié le 22 décembre 2026 pour relecture. **Pas encore validé par l'artiste.** 29 plans, 1040 images, 69,9 s. Texte, voix et minutage inchangés.

## Décisions

- **Palette.** Jaune #ffb612, bleu #1f6fc4, papier #f7ecd2, noir #241e21. Foncés : #c47e00, #154a86, #0c1f3a, nuit #123a70.
- **Une seule image, immense et simple.** Petite silhouette dans un grand décor. Rien d'illustré mot à mot, pas d'accumulation. Une seule chose importante bouge à la fois ; l'œil doit avoir le temps de se poser avant la transition.
- **Meursault.** Profil simple, sans traits, chemise bleue, col papier. Marie : robe claire, chignon. L'Arabe : silhouette vide, couleur papier. Raymond : sans chapeau.
- **Le soleil.** Le même disque jaune plat partout.
- **Marche.** `marche.py` pour tout personnage qui marche.
- **Écarté, ne pas y revenir.** Roue de machine à écrire (1) ; barres, page dépliée, grandes lettres, télégramme volant (3) ; cortège derrière la crête (4) ; tournevis, porte, banc, maison qui pleure (5 à 8) ; tasse géante, veillée vue du plafond (6) ; chaises et mouchoirs, lac (7) ; ombres sur le mur (12) ; pièce montée, voile, alliance posée comme une porte (13) ; lettre (15) ; cour (22) ; ombres géantes des objets (23) ; œil ou profil à la larme (29) ; gros profils bleus ; écran de cinéma qui s'agrandit jusqu'à la plage (10 → 11).

## Plans et raccords

| Plan | Image | Raccord vers le suivant |
| --- | --- | --- |
| 1 | la ville la nuit, une fenêtre s'éteint | Lumière : le soleil se lève derrière la maison |
| 2 | la place est un cadran, le soleil recule | Caméra : elle entre dans le télégramme |
| 3 | le télégramme est le premier domino, les suivants sont de plus en plus grands | Forme : le noir du dernier bloc devient la tombe |
| 4 | vu du ciel, la route blanche, lui le dernier | coupe franche |
| 5 | le cercueil haut comme une tour ; il s'éloigne | Mouvement : la caméra tourne autour pendant la chute |
| 6 | le cercueil est une falaise, il fume puis boit son café | Même scène |
| 7 | il pleut des larmes, l'eau monte | Lumière : le soleil se lève derrière le cercueil |
| 8 | il plonge | Mouvement : la caméra descend dans l'eau avec lui |
| 9 | deux sillages se rejoignent | Forme : les sillages deviennent le faisceau du cinéma |
| 10 | le petit bonhomme court après son chapeau | Forme : l'iris du film devient le soleil, la salle descend |
| 11 | elle trace un cœur autour de lui | Même cadre |
| 12 | il en sort, la vague efface le cœur | Même cadre |
| 13 | l'éclipse devient une alliance | Forme : le mur monte, l'alliance devient la fenêtre, le diamant la lampe |
| 14 | la fenêtre de Raymond, lui au balcon | coupe franche |
| 15 | la poignée de main, leurs ombres font un couteau | Élément fixe : la lampe devient le soleil ; la salle monte, la plage suit, d'un seul mouvement |
| 16, 17 | la plage, puis la rencontre | Lumière : le soleil mange tout |
| 18 | deux fils dans le jaune | Mouvement : la lame jaillit |
| 19 | le couteau | coupe sèche |
| 20, 21 | le soleil percé, puis le corps | Forme : les cinq trous deviennent cinq juges |
| 22 | l'escalier immense, le mort s'efface | Lumière : le soleil remplit tout |
| 23 | la balance penche pour des bêtises | Forme : la balance devient le procureur |
| 24 | le procureur montagne, la tombe à la place du cœur | Même image |
| 25 | le couperet noir | Forme : ce qui reste devient la lucarne |
| 26 | l'ombre qui hurle, la porte claque | Décor : les murs s'abaissent |
| 27 | le lit sous les étoiles | coupe franche |
| 28 | la silhouette vide, le soleil percé | Élément fixe : le soleil devient une flaque de lumière |
| 29 | la foule de parapluies, lui seul au soleil | fin |

## Scripts

Dans `affiche/`, en temps absolu de la voix, 15 images par seconde. `episode.py` rend tout ; `lot10.py` porte l'ordre de l'épisode et s'appuie sur les lots précédents, qui se remplacent les uns les autres : ne pas en supprimer sans tester. `monter.py` pose les sons sur la vidéo de contrôle.

```sh
PYTHONPATH=outils python3 livres/02-camus-l-etranger/affiche/episode.py [début fin | instants]
python3 outils/decoupe.py camus out/camus-episode
```

## Reste à faire

- Trouver un bruit pour la chute du cercueil (12,78 s). Refusés : porte claquée, choc de bois synthétique. Il tombe en silence pour l'instant.
- Sous-titres : au plan 24 ils passent sur le visage du procureur, au plan 13 sur le diamant.
- `decoupe.py` répète une image juste avant chaque coupe, ce qui fait une saccade quand le mouvement traverse la coupe. Les images publiées ici sont corrigées ; tant que l'outil ne l'est pas, prendre pour la dernière image de chaque plan le milieu du temps où le lecteur la garde : `(c[i]+joue+c[i+1])/2`.
- Après validation : retirer l'ancienne maquette.

## Ancienne maquette

Remplacée le 22 décembre 2026. Gardée jusqu'à la validation de l'épisode.

Le storyboard utilisait 576 images réparties sur 29 plans. Les animations jouent une seule fois sur la durée de chaque plan. Les fichiers de voix, les mots minutés et les coupes restent inchangés.

## Rendu

Depuis la racine du dépôt, avec Python 3.12, Pillow, numpy, shapely et resvg-py. Les polices de référence sont Arial, Courier New et Georgia sur macOS.

```sh
python livres/02-camus-l-etranger/02-camus-l-etranger.py --brouillon c17 c27
python livres/02-camus-l-etranger/02-camus-l-etranger.py c17 c27
```

Le brouillon rend toutes les images dans `out/02-camus-l-etranger`. Le rendu définitif écrit dans `img/02-camus-l-etranger`. Sans sélection, le script régénère tout le livre. Les fichiers de dessin partagent des fragments de code chargés par le script. Préserver leurs noms et tester les plans concernés après toute modification.

## Repères

- 01 à 08 · Télégramme, asile, veillée et baignade. Les bras restent immergés. Les oiseaux battent des ailes.
- 09 à 16 · Portrait découpé, cinéma, question, haussement d’épaules, alliance, palier, lettre et plage.
- 17 à 21 · Rencontre, soleil dans l’œil, couteau, premier tir puis quatre éclats.
- 22 à 25 · Tribunal, pièces à conviction, réquisitoire et verdict.
- 26 à 29 · Livre et chapelet, fenêtre étoilée, réverbère et retour du soleil noir.

Aux plans 17 et 27, les personnages débordent du cadre. La marge de 50 pixels est appliquée avant le mouvement. Le rendu vérifie les bords sur le canal alpha du personnage à chaque image.


## Repères graphiques

Encres jaune soleil #ffb612 et bleu Méditerranée #1f6fc4. Ombre des stickers `#14203a`.

Meursault toujours en silhouette sans visage ; le soleil écrase tout.

**Camus, L'Étranger** — ambiance : lumière écrasante, chaleur, indifférence, tension sourde. Décor : Alger et sa
plage dans les années 1940, mur blanc à créneaux, asile de Marengo, cyprès, tribunal, cellule. Objets : télégramme,
cercueil vissé, café au lait et cigarette, revolver, couteau, soleil. Citations : la première phrase, « la tendre
indifférence du monde ».
