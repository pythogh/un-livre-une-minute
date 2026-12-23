# Les bruitages

La voix porte l'épisode. Un bruitage ajoute de la texture ou ponctue un moment ; il ne commente pas chaque image.

## Principes

- **Peu, mais justes.** Un bruitage seulement quand il donne de la matière à la scène (une porte, une horloge, la mer, une
  foule) ou souligne un tournant du récit. Jamais un son par plan, jamais un son parce qu'un objet est dessiné.
  Repère : 3 à 6 moments sonores par minute, 8 au grand maximum. Un moment, c'est une action sonore : une fusillade,
  une suite de pas ou un orage comptent pour un seul moment, même s'ils demandent vingt fichiers. Le nombre de fichiers
  n'est pas un indicateur ; ce qui compte, c'est que chaque moment serve le récit.
- **Qualité d'abord.** Uniquement des prises réelles, propres, sans souffle ni compression audible, choisies dans la banque
  `sons/` (CC0, sources dans `sons/SOURCES.md`). Pas d'effets de dessin animé ni de sons synthétiques. Un son qui fait
  « cheap » est retiré, même s'il colle au plan. Un nouveau son se cherche sur Freesound (CC0 seulement), se recadre,
  se normalise et s'ajoute à `SOURCES.md`.
- **Sous la voix.** Le bruitage ne couvre jamais un mot : le placer dans une respiration, ou assez bas pour rester derrière.
  Les sons d'ambiance (mer, feu, ville) restent très bas et longs ; les sons ponctuels (porte, clé) peuvent être plus
  présents mais courts.
- **Une entrée et une sortie.** Chaque bruitage commence et finit proprement : début calé sur l'action ou le mot, fin avant
  que le son ne traîne sur le plan suivant (sauf s'il porte le raccord). Aucun son ne coupe net : un fondu de sortie,
  de 0,1 à 0,4 s pour un son court, jusqu'à 1 s pour une ambiance.
- **Pas de doublon.** Deux bruitages ne se marchent pas dessus. Le même son ne revient pas deux fois de suite sans raison
  de récit.

## Où et comment

Les placements de départ sont dans `sons/placements.json`, sous la clé du livre :

```json
{"plan": 12, "son": "porte-claquee", "debut_s": 0.4, "gain_db": -9,
 "duree_s": 1.2, "fondu_entree_s": 0.02, "fondu_sortie_s": 0.3}
```

`debut_s` : départ dans le plan ; `gain_db` : niveau (−16 par défaut) ; `duree_s` : longueur gardée (le son est coupé
au-delà) ; `fondu_entree_s` et `fondu_sortie_s` : fondus. Sans réglage, la page met une attaque de 20 ms et une sortie
d'environ un quart de la durée (0,08 à 0,35 s). Les retouches faites par l'artiste dans la page (déplacer, rogner,
fondus, retirer, ajouter) sont publiées dans `livres/<slug>/montage.json` et passent devant les placements.

## Contrôle

`python3 outils/audit.py sons <livre>` liste les bruitages tels que la page les joue (placements et retouches publiées),
avec leur durée et leur fondu, regroupe en moments sonores les bruitages qui se suivent à moins de 1,5 s (rafales), puis signale : plus de 8 moments par minute, une sortie sans fondu, un fichier qui finit fort,
deux sons à moins d'une seconde. Le lancer avant de proposer des changements, puis après les avoir appliqués.

## Passe de contrôle d'un livre

1. Lancer le contrôle et écouter l'épisode en entier avec la voix.
2. Proposer en texte, plan par plan : garder, retirer, ajouter, déplacer, avec début, durée, fondu et niveau ; pour chaque
   ajout, dire ce qu'il apporte. Attendre l'accord de l'artiste.
3. Appliquer dans `sons/placements.json` ; ne pas écraser les retouches de l'artiste dans `montage.json` (si un placement
   change, sa retouche ne s'applique plus : le signaler).
4. Relancer le contrôle, réécouter, publier.
