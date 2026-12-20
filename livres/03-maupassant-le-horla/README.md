# Le Horla · Maupassant

Le storyboard de l’épisode 03 utilise 534 images pour 32 plans en lecture unique. Les durées de dessin totalisent 66,1 secondes avant calage audio. Le lecteur conserve les coupes, les sons et la voix existants.

Depuis la racine du dépôt, avec les dépendances du [moteur](../../outils/moteur.md), NumPy et les polices Georgia et Arial, lancer par exemple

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


## Repères graphiques

Encres violet #7b3fe4 et vert d'eau #7fd6c2. Ombre des stickers `#000000`.

Le horla n'est jamais dessiné, seulement ses traces.

**Maupassant, Le Horla** — ambiance : angoisse croissante, nuit, fièvre, folie. Décor : maison normande à colombages
au bord de la Seine près de Rouen, peupliers, chambre, jardin, bibliothèque, armoire à glace. Objets : journal intime et
plume d'oie, trois-mâts blanc, carafe d'eau, verre de lait, rose, livre. Nuit en masses d'encre superposées (plus de
gravure inversée). Narrateur, bourgeois des années 1880 : de dos ou de profil en silhouette ; de face,
`visage(forme="long", nez="long", moustache="morse", cheveux="raie", age=("rides",), ombre=C1)` + favoris, col cassé,
lavallière violette ; cinq expressions qui suivent la peur (serein, fiévreux, inquiet au pince-nez, terreur, hagard).
Citations : « Quelle journée admirable ! », dernière ligne du journal.

Conserver les compositions des plans 04, 12 et 20 lors des reprises.
