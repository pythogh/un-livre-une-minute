# Le Horla · Maupassant

Le storyboard de l’épisode 03 utilise 534 images pour 32 plans en lecture unique. Les durées de dessin totalisent 66,1 secondes avant calage audio. Le lecteur conserve les coupes, les sons et la voix existants.

Depuis la racine du dépôt, avec les dépendances du [moteur v3](../../outils/V3.md), NumPy et les polices Georgia et Arial, lancer par exemple

```sh
python3 livres/03-maupassant-le-horla/03-maupassant-le-horla.py --mode essai 9 15
python3 livres/03-maupassant-le-horla/03-maupassant-le-horla.py 24 25 26
```

Sans numéros, le script traite tous les plans. Les modes `fixe` et `essai` écrivent seulement dans `out/horla`. Le mode `final` y conserve les PNG 1080 × 1360 puis écrit les JPEG 540 × 680 avec le grain du papier dans le dossier du livre sous `img`.

Les dessins et les mouvements sont dans `dessin/`. Le point d’entrée `generer.plan` sélectionne le bon lot.

| Plans | Animation | Raccord à vérifier |
|---|---|---|
| 01–08 | anime.py | Niveau de l’eau, salut, ombre sur le visage, couverture fixe |
| 09–16 | suite_anim.py | Drap sans flèches, linge intact, tige continue avant rupture |
| 17–22 | suite22.py | Page, fauteuil, carte, cloche et retour du voilier |
| 23–32 | dernier.py | Disparition du reflet, incendie, ombre sur le chemin, encre |

La dernière image du 24 et la première du 25 sont volontairement identiques.
