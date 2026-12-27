# Technique

Pour celui qui code. L'artiste n'a pas à lire cette page.

## Mettre en ligne

- **Images fixes** : ajouter l'entrée du livre à `index.html`, puis `python3 outils/decoupe.py <id> out/<dossier> --fixe` (`p01.jpg`, `p02.jpg`…). Sous-titre en haut s'il cache un personnage.
- **Animation** : la même commande sans `--fixe`, puis les descriptions, les positions `st` et la miniature (`cover`). Images et entrée changent ensemble.
- **Nombre de plans** : le garder. Sinon, modifier ensemble l'entrée, la voix, le minutage, les sons et les coupes, puis passer `--cle`.
- Mettre à jour la fiche : décisions, raccords, commandes. Le reste : [storyboard](storyboard.md).

## Animer

- `livres/<slug>/affiche/` : un script par lot d'une dizaine de plans, une fonction par plan, un seul `dessin(t)` calé sur `voix/<slug>.timings.json`.
- Avant un rendu complet (une dizaine de minutes), regarder quelques instants (`instants=[…]`) ou un passage (`outils/regarder.py`). Ne recalculer que ce qui change, avec ses raccords ; si un décor ou une caméra change, tous les plans qui s'en servent.
- **Décors en couches** (livre 11, `affiche/anim.py`) : `COU('nom')` marque les couches, `Pile` les empile, la caméra avance dedans. Sans horloge, la planche redonne l'image validée. Aides : `vivre`, `pousse`, `eclore`, `assembler`.
- **Contrôle des apparitions** : dès le premier rendu, le module donne `dessin(t)`, ou `vue(t)` (l'image en 405 × 510 ; modèle : livre 04, `pistes-lumiere/tout.py`). Sans lui, `ruptures.py` ne peut pas tourner.
- **Faire entrer un objet** : le placer d'abord entièrement caché (hors du cadre, ou derrière quelque chose déjà en place), puis le faire venir. Vérifier que ce qui le cache est arrivé avant lui.
- Plus de deux groupes de calques à animer : changer d'idée. Un plan de moins d'une seconde et demie : le réunir au voisin si cela simplifie. Un plan dont la première et la dernière image sont identiques : à reprendre.

## Fabriquer un raccord

- Les deux plans dans la même fonction ; ils se jouent une seule fois (`once`).
- La forme commune est dessinée une seule fois, là où elle se trouve à cet instant, et garde sa place dans la profondeur.
- Un contour se transforme point par point, les deux tracés dans le même sens et partant du même endroit.
- Un zoom ne dépasse pas 10 à 15 % par image (`saccades.py`). Ce qui passe sous la caméra se coupe au plan de l'objectif ; un cadre fixe se dessine par-dessus l'image découpée.
- Modèles pour l'élément qui reste : `elle`, `cafe`, `r26`, `r27` (livre 11, `affiche/anim.py`).
