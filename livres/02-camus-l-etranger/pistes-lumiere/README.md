# L'Étranger, piste « lumière » · plans 1 à 5

Images fixes du 26 décembre 2026, dans la direction du livre 11. **À valider par l'artiste.** Rien n'est animé, rien n'a changé en ligne.

## La direction, en cinq lignes

1. **La lumière et ce qu'elle traverse.** Le soleil d'Alger, bas et face à nous : il passe par des volets, une fenêtre ouverte, une balustrade, une rangée de cyprès, une verrière, et se couche au sol jusqu'à nous.
2. **Les couleurs.** Le jaune et le bleu du livre, du presque noir au très clair ; le papier pour ce qui est en plein soleil ; un brun doré pour le bois et le cercueil.
3. **La matière.** Carreaux de ciment étoilés, lames de bois, fer forgé, terrasses blanches, herbe sèche, verre.
4. **Les lieux.** La chambre, Alger et la baie, le guéridon, la route du cimetière, la salle blanche de la morgue.
5. **Ce qui revient.** Meursault, petit, chemisette bleue et col de papier, tête nue, son ombre vers nous ; le télégramme (1 à 3), le cercueil (4 et 5).

## Les plans

| Plan | Image | Idée |
| --- | --- | --- |
| 1 | Sa chambre, volets fermés ; le soleil raye le sol, le télégramme est sur le guéridon | nouvelle |
| 2 | Volets ouverts sur Alger ; le soleil au ras de la mer, lever ou coucher | gardée (le soleil qui ne dit pas l'heure), recomposée sans le cadran |
| 3 | Le télégramme sur le guéridon, l'ombre de la balustrade dessus | gardée, recomposée |
| 4 | La marche vers la tombe, vue de haut, lui le dernier | gardée, recomposée |
| 5 | La morgue sous sa verrière ; on soulève le couvercle, il s'en va | gardée (lui seul se détourne), lieu nouveau |

## Les raccords prévus

| Coupe | Raccord | Type |
| --- | --- | --- |
| 1 → 2 | Il pousse les volets et avance sur le balcon ; la caméra le suit tout droit | caméra |
| 2 → 3 | La caméra continue et se penche sur le guéridon, jusqu'au télégramme | élément commun |
| 3 → 4 | La bande « ENTERREMENT DEMAIN. » s'allonge et devient la route, les lettres deviennent le cortège, le point devient la fosse ; même hauteur dans les deux images | forme |
| 4 → 5 | La caméra descend vers le cercueil, qui reste au centre avec ses porteurs ; la salle se construit autour | élément commun |

## Écarts au livre, à trancher

- Plan 5 : dans le roman, il arrête le concierge avant que le cercueil soit ouvert. Ici, le couvercle est à peine soulevé, pour qu'on comprenne ce qu'il refuse.
- Plan 5 : la morgue vient avant l'enterrement. On suit l'ordre de la voix.

## Refaire les images

```sh
python3 livres/02-camus-l-etranger/pistes-lumiere/planches.py out/etranger-lumiere
python3 livres/02-camus-l-etranger/pistes-lumiere/feuilles.py out/etranger-lumiere
```

`base.py` : couleurs et personnages ; `feuille.py` : contrôle des silhouettes. Aucun dessin repris de `../affiche` ni du livre 11.
