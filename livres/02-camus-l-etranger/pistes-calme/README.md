# L'Étranger, piste « calme » · plans 4 à 9

Images fixes du 26 décembre 2026, dans la manière du livre 8. **À valider par l'artiste.** Rien n'est animé, rien n'a changé en ligne.

Sa demande : la piste [lumière](../pistes-lumiere/README.md) force peut-être trop sur la lumière ; essayer plutôt le livre 8, sur les plans 4 à 9. Partir de zéro : du script, d'une composition, du raccord possible entre deux planches, sans refaire ce qui existe.

## La direction, en cinq lignes

1. **La lumière.** Une seule forme claire par image : un sol, une ouverture, une lune, un soleil. Ni faisceau, ni halo en série, ni poussière.
2. **Les couleurs.** Beaucoup de bleu nuit, un bleu franc, un jaune, un papier ; du brun pour le bois et la terre.
3. **La matière.** De grands aplats, et de courts traits gravés, à peine plus clairs que le fond.
4. **Le dessin.** Peu de choses, très grandes ou répétées, vues franchement : droit d'en haut, d'en bas, de face, en coupe.
5. **Ce qui revient.** Un rectangle (télégramme, fosse, ciel), un cercle (soleil, lune), et Meursault en bleu, à part des autres.

## Les plans et les raccords

| Plan | Image | Vers le suivant |
| --- | --- | --- |
| 3 → 4 | | Le télégramme, vu d'en haut, garde sa place et son inclinaison, rapetisse et devient la fosse |
| 4 | La tombe, droit d'en haut : les chapeaux d'un côté, lui seul, tête nue, de l'autre | On descend dans la fosse et on regarde en l'air : le rectangle, son inclinaison et chacun autour restent à leur place |
| 5 | Du fond de la fosse, par les yeux de la mère : tous se penchent, lui a tourné le dos | Le soleil derrière lui reste et devient la lune |
| 6 | La veillée : il fume, le bol sur le genou ; la fumée tourne dans la lune comme le lait dans le café | La caméra recule, tout droit |
| 7 | Il était au milieu des autres : tous pleurent, lui non ; les larmes font une eau au sol | L'eau monte et devient la mer, la lune devient le soleil |
| 8 | Il flotte ; les chaises et le cercueil de la veillée sont au fond | On s'approche du soleil, lui se redresse dans l'eau |
| 9 | Deux têtes à fleur d'eau devant le soleil : Marie | |

## À trancher

- Plan 5 : personne ne se penche ainsi dans le roman. C'est une image : la mère regarde, et il ne la regarde pas.
- Plan 7 : « chaises et mouchoirs » a été refusé pour ce plan. Ici il y a des chaises, sans mouchoirs, et une autre composition.
- Plan 8 : le cercueil au fond de l'eau est symbolique ; il a bien été enterré.
- Si cette piste est retenue, refaire les plans 1 à 3 et 10 dans la même manière : un seul style pour tout l'épisode.

```sh
python3 livres/02-camus-l-etranger/pistes-calme/planches.py out/etranger-calme
python3 livres/02-camus-l-etranger/pistes-calme/feuilles.py out/etranger-calme
```

Les personnages et les outils viennent de `../pistes-lumiere/base.py`.
