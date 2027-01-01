---
name: un-livre-une-minute
description: Créer, reprendre, corriger ou publier en français un épisode de la série « Un livre, une minute », du script au storyboard animé.
---

# Un livre, une minute

Un livre par épisode, environ une minute. Travailler dans le dépôt, à jour (`git pull --rebase`) : la méthode change souvent, relire les règles à chaque reprise même dans une conversation déjà commencée.

## Lire, dans cet ordre

1. **[Les règles non négociables](references/regles.md)**, à chaque fois.
2. La fiche `livres/<slug>/README.md` : validations, pistes écartées, prochaine étape ; et `livres/<slug>/refus.md` s'il existe.
3. Selon le [rendez-vous](references/production.md) :

| Rendez-vous | À lire |
| --- | --- |
| 1. Le texte | [script](references/script.md) |
| 2. Le style, 3. Les croquis, 4. Les images finales | [direction artistique](references/direction.md) en entier, [refus](references/refus.md), [raccords](references/raccords.md), [production](references/production.md) ; regarder les quatre planches `outils/bibliotheque/affiches-*.jpg` |
| Un sujet précis à dessiner | sa partie dans [style](references/style.md) |
| 4. L'essai, 5. L'épisode | [raccords](references/raccords.md), [technique](references/technique.md), [style](references/style.md), l'en-tête de `outils/marche.py` |
| Avant tout envoi | [relecture](references/relecture.md) |
| Mise en ligne, miniature | [technique](references/technique.md), [storyboard](references/storyboard.md) |

## Garder

- Les numéros du storyboard, la voix, les coupes et les plans validés. Ne jamais écraser `livres/<slug>/montage.json`.
- **Les bruitages : l'artiste les pose elle-même** dans le lecteur. Ne rien ajouter, retirer ni déplacer ; signaler seulement un son qui ne correspond plus à l'image.
- **La fiche du livre courte et vraie** : l'état actuel, les choix validés, la prochaine étape. Une nouvelle version remplace l'ancienne, elle ne s'ajoute pas. Le reste dans son dossier : `decoupage.md`, `raccords.md`, `refus.md`, et `historique.md` pour les idées abandonnées (à ne pas lire pour reprendre). Aucun prénom dans les documents, hors personnages du livre.

## Corriger et publier

Après une remarque : [relecture](references/relecture.md), partie « Quand l'artiste a parlé ». Ne recalculer que les plans modifiés et leurs raccords. Publier à la fin de chaque étape contrôlée, sans attendre de demande ([procédure](references/storyboard.md#publication)). Dire franchement ce qui reste faible.
