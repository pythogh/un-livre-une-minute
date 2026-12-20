# Crime et Châtiment · Reprise du livre 4

**Les 19 propositions ont été écartées.** La prochaine étape est de choisir une nouvelle direction artistique avant de produire d’autres animations. Le lecteur a évolué séparément, notamment pour les plans 20 à 24 dans [cca8edd](https://github.com/pythogh/un-livre-une-minute/commit/cca8edd). Comparer avec le lecteur actuel avant de reprendre ces plans.

- [Planche des 31 fixes avant la dernière passe](ensemble-avant.jpg) — repère pour les validations ci-dessous.
- [Dernière passe de 19 essais non validés](propositions.jpg) — archive de travail.

## Décisions à conserver

- Conserver les 01 à 04, 07, 08, 12 à 15 et 19 de la planche d’ensemble. Le 04 fait référence pour les décors et le 12 pour la lumière.
- 05, 06, 09, 10, 11 et 17 à repenser. Le dessin du visage du 05 avait été retenu. La doublure du manteau doit se comprendre. Garder les proportions de la hache des 15 et 16.
- Le 16 reste à confirmer. Conserver la composition du 18 avec le panier et les pommes. La suite du retour sur ce plan est restée en suspens.
- 20 à 31 à réévaluer en tenant compte des mises à jour du lecteur. Les essais de cette archive ne constituent pas une validation.

## Méthode

Garder le sticker dessiné et la texture riso, des proportions crédibles et des premiers plans moins envahissants. Réserver les jeux de lumière surtout à l’animation. Éviter les silhouettes géométriques et les poses raides. Pour limiter les allers-retours, tester quelques images fixes sur une seule planche avant de relancer une série.

Le script reproduit les 19 essais avec la bibliothèque v4. Depuis la racine du dépôt, avec les dépendances du moteur et les polices Arial et Georgia sur macOS, lancer

```sh
PYTHONPATH=outils python3 livres/04-dostoievski-crime-et-chatiment/essais-v4/affiches.py
```

Le rendu va dans `out/crime-essais-v4/`. Il ne modifie ni les images du lecteur ni le montage.
