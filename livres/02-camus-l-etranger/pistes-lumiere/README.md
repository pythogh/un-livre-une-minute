# L'Étranger, piste « lumière » · plans 1 à 10

Images fixes du 26 décembre 2026, dans la direction du livre 11. Plans 1 à 5 corrigés après ses remarques, plans 6 à 10 nouveaux. Le télégramme (3) lui va. **Le reste est à valider.** Rien n'est animé, rien n'a changé en ligne.

## La direction, en cinq lignes

1. **La lumière et ce qu'elle traverse.** Le soleil d'Alger, bas et face à nous : il passe par des volets, une fenêtre ouverte, une balustrade, une rangée de cyprès, une verrière, l'eau, et se couche au sol jusqu'à nous.
2. **Les couleurs.** Le jaune et le bleu du livre, du presque noir au très clair ; le papier pour ce qui est en plein soleil ; un brun doré pour le bois et le cercueil.
3. **La matière.** Carreaux de ciment étoilés, lames de bois, fer forgé, terrasses blanches, herbe sèche, verre.
4. **Les lieux.** La chambre, Alger et la baie, le guéridon, la route du cimetière, la salle blanche de la morgue, la mer, les bains du port, le cinéma.
5. **Ce qui revient.** Meursault, petit, chemisette bleue et col de papier, tête nue, son ombre vers nous ; le télégramme (1 à 3), le cercueil (4 à 6), le rond de lumière au même endroit (flamme au 7, soleil aux 8 et 9), Marie au chignon et en clair (9 et 10).

## Les plans

| Plan | Image | Idée |
| --- | --- | --- |
| 1 | Sa chambre, volets fermés ; le soleil raye le sol, le télégramme est sur le guéridon | nouvelle |
| 2 | Volets ouverts sur Alger ; le soleil au ras de la mer, lever ou coucher | gardée (le soleil qui ne dit pas l'heure), recomposée sans le cadran |
| 3 | Le télégramme sur le guéridon, l'ombre de la balustrade dessus | gardée, recomposée |
| 4 | La marche vers la tombe, vue de haut, lui le dernier | gardée, recomposée |
| 5 | La morgue sous sa verrière de verre clair ; on soulève le couvercle, il s'en va | gardée (lui seul se détourne), lieu nouveau |
| 6 | La même salle, la nuit : assis près du cercueil, il fume ; le café au lait est sur la chaise d'à côté | gardée (fumer et boire près d'elle), recomposée à la vraie échelle |
| 7 | De grands cierges pleurent leur cire ; lui, au milieu, non | nouvelle, à la place des gouttes du ciel |
| 8 | Sous l'eau : le soleil traverse la surface, il remonte vers une bouée | nouvelle, à la place du plongeon depuis le cercueil |
| 9 | Marie et lui sur la bouée, vus de dessous les pilotis des bains | nouvelle, à la place des deux sillages ; la bouée est dans le roman |
| 10 | Le cinéma : à l'écran un chien se sauve avec le chapeau d'un petit monsieur ; eux deux dans la salle | gardée, recomposée |

## Les raccords prévus

| Coupe | Raccord | Type |
| --- | --- | --- |
| 1 → 2 | Il pousse les volets et avance sur le balcon ; la caméra le suit tout droit | caméra |
| 2 → 3 | La caméra continue et se penche sur le guéridon, jusqu'au télégramme | élément commun |
| 3 → 4 | La bande « ENTERREMENT DEMAIN. » s'allonge et devient la route, les lettres deviennent le cortège, le point devient la fosse ; même hauteur dans les deux images | forme |
| 4 → 5 | La caméra descend vers le cercueil, qui reste au centre avec ses porteurs ; la salle se construit autour | élément commun |
| 5 → 6 | Même salle : il va jusqu'à une chaise et s'assoit, la nuit tombe derrière la verrière | même lieu |
| 6 → 7 | La caméra avance vers lui, tout droit, entre les cierges | caméra |
| 7 → 8 | La flamme du milieu ne bouge pas : elle devient le soleil vu à travers l'eau | forme, lumière |
| 8 → 9 | La caméra monte avec lui et sort de l'eau à côté de la bouée ; le soleil reste en place | élément commun |
| 9 → 10 | Ils ne bougent pas, de dos, même place et même taille ; la salle remplace la mer (`DUO`, `K_DUO`) | élément commun |

## Corrigé après ses remarques

- **1 et 2 :** un seul dessin de volet (`volet`), fermé ou ouvert ; son sommet suit le cintre, il est opaque, il a la bonne largeur pour se refermer.
- **4 :** plus d'ornières ; la fosse s'écarte du chemin ; la rangée de cyprès est remplacée par un grand arbre et un cyprès seul, ailleurs.
- **5 :** la verrière est dans le roman, les vitraux non : verre clair ; plus de carreaux de lumière aux murs, plus de barres sous le toit. Le sol en couleurs reste.
- **Pour la suite :** la nouvelle direction passe avant l'ancienne image, dont on ne garde que l'idée.

## Écarts au livre, à trancher

- Plan 5 : dans le roman, il arrête le concierge avant que le cercueil soit ouvert. Ici, le couvercle est à peine soulevé, pour qu'on comprenne ce qu'il refuse.
- Plan 5 : la morgue vient avant l'enterrement. On suit l'ordre de la voix.
- Plans 5 à 7 : il n'est pas question de cierges ; dans le roman, la salle a des lampes électriques.

## Refaire les images

```sh
python3 livres/02-camus-l-etranger/pistes-lumiere/planches.py out/etranger-lumiere
python3 livres/02-camus-l-etranger/pistes-lumiere/feuilles.py out/etranger-lumiere
```

`base.py` : couleurs et personnages ; `feuille.py` : contrôle des silhouettes. Aucun dessin repris de `../affiche` ni du livre 11.
