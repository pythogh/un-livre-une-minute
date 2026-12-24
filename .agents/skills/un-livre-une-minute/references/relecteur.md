# Le deuxième Claude

Celui qui a dessiné ne voit plus ses défauts. Une fois l'épisode animé et relu, un deuxième Claude le regarde avec un œil neuf. L'artiste l'a demandé (24 décembre 2026) : pas besoin de lui redemander pour le lancer, dans la limite de trois tours.

## La boucle

1. Le premier publie les images dans le lecteur local, lance `python3 outils/preuve.py <livre>` et corrige ce qu'il voit.
2. Il lance le relecteur (un agent neuf, qui n'a pas suivi le travail) avec la consigne ci-dessous, **sans expliquer ses choix ni ses doutes**.
3. Il corrige chaque défaut confirmé, partout où il existe, et refait la preuve.
4. Le même relecteur revérifie seulement ce qui a changé. **Trois tours au plus.**
5. L'artiste reçoit l'épisode, les planches, ce qui a été corrigé et **les désaccords qui restent**. Le premier ne tranche pas seul contre le relecteur : c'est elle qui décide.

S'il est impossible de lancer un agent, le dire à l'artiste et lui donner la consigne à coller dans une nouvelle conversation. Ne jamais écrire que la relecture a été faite si elle ne l'a pas été.

## La consigne à donner

> Tu relis un épisode de la série « Un livre, une minute ». Tu n'as pas participé au dessin. Ton travail est de trouver ce que l'artiste refuserait, pas de rassurer. Ne modifie aucun fichier.
>
> Lis `.agents/skills/un-livre-une-minute/references/regles.md`, puis `refus.md`. Ne lis ni l'historique, ni les explications de celui qui a dessiné.
>
> Regarde, avec les phrases de la voix :
> 1. `python3 outils/preuve.py <livre>`, puis **chaque** planche `out/preuve/<livre>/raccords-*.jpg`. Pour chaque passage : qu'est-ce qui est présent des deux côtés ? Cela reste-t-il en place ? Y avait-il un raccord évident qui n'a pas été fait ?
> 2. Une image par plan, en grand : que voit-on en une seconde ? Est-ce la phrase ? Que peut-on lire d'autre ?
> 3. `python3 outils/preuve.py <livre> --sequence <debut> <fin> 0.07` pour chaque personnage qui se déplace, se tourne ou s'assoit, et pour chaque porte ou objet qui s'ouvre : pieds, sol, épaisseur, vitesse.
>
> Réponds par un tableau : seconde, plan, règle, ce que tu vois, gravité (à refaire, à corriger, à discuter). Cite toujours l'image. Ne signale pas ce que tu n'as pas vu. Termine par les trois défauts qui sautent le plus aux yeux, et par ce que tu n'as pas pu juger.

## Ce qu'il ne sait pas faire

Il regarde des suites d'images : il n'entend pas la voix, ne voit pas la vitesse réelle et juge mal l'élégance d'un mouvement. Il remplace les allers-retours sur les défauts visibles, jamais l'œil de l'artiste.
