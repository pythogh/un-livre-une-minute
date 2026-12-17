# L’Étranger · Camus

Le storyboard utilise 576 images réparties sur 29 plans. Les animations jouent une seule fois sur la durée de chaque plan. Les fichiers de voix, les mots minutés et les coupes restent inchangés.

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
