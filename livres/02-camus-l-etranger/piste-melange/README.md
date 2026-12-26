# L'Étranger, piste « mélange » · plans 4 à 9

Images fixes du 26 décembre 2026. **À valider par l'artiste.** Rien n'est animé, rien n'a changé en ligne.

Sa demande : elle n'aime pas trop la piste [calme](../pistes-calme/README.md) (le cercueil en terre aux 4 et 5, dehors au 6 ; les silhouettes de Marie et de Meursault). S'inspirer des livres 11 et 8 à la fois sans refaire la même chose, des compositions nouvelles, des silhouettes reprises des livres précédents, et **un contrôle de cohérence avant de dessiner** : [continuite.md](continuite.md).

## La direction

1. **Du livre 11** : la profondeur, le premier plan sombre qui cadre, la matière (feuilles, planches, herbe).
2. **Du livre 8** : le calme, de grandes formes, peu de couleurs, pas de faisceaux.
3. **Le grand disque**, avec un seul anneau tramé, au même endroit sur les six plans : soleil, lune, soleil.
4. **Les couleurs** : un ocre moins vif que le jaune d'avant, des bleus de nuit, un papier, un noir bleuté.
5. **Les silhouettes** : l'homme et Sonia du mélange du livre 4 (`raskolnikov.py`, `femmes.py`), rhabillés dans `personnages.py`. Pures, sans filet de lumière.

## Les plans et les raccords

| Plan | Image | Vers le suivant |
| --- | --- | --- |
| 4 | Le corbillard avance vers le soleil ; Meursault suit, seul | Lui, le cercueil et le soleil restent ; la salle se construit autour |
| 5 | Le gardien attend près du cercueil ; lui s'est détourné | Même salle : la nuit tombe, le soleil devient la lune, il se retourne |
| 6 | Il fume ; le bol de café au lait est sur la chaise | La lune reste ; la fumée retombe et devient les branches du saule |
| 7 | La terre est refermée. Le saule pleure, lui non | Le disque reste, le ciel passe du bleu à l'ocre ; l'herbe devient la mer |
| 8 | En haut du plongeoir, devant le soleil | Le soleil et la mer restent ; la caméra recule entre les cabines, le plongeoir est au loin |
| 9 | Marie et lui, de dos, sur le chemin de planches | Ils restent de dos, à leur place : la salle de cinéma remplace les cabines |

## À trancher

- La voix dit l'enterrement avant la veillée. L'image commence donc par le trajet du cercueil ; la tombe n'arrive qu'au 7.
- Plan 7 : le saule n'est pas dans le roman, c'est une image.
- Plan 6 : on voit le café, on ne le voit pas boire.

```sh
python3 livres/02-camus-l-etranger/piste-melange/planches.py out/etranger-melange
python3 livres/02-camus-l-etranger/piste-melange/feuilles.py out/etranger-melange
```
