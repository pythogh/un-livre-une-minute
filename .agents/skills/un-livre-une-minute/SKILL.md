---
name: un-livre-une-minute
description: Créer, reprendre, corriger ou publier en français un épisode de la série « Un livre, une minute », du script au storyboard animé.
---

# Un livre, une minute

Un livre par épisode, 60 à 70 secondes. Travailler dans le dépôt, à jour (`git pull --rebase`) : la méthode change souvent, relire les règles à chaque reprise même dans une conversation déjà commencée.

## Lire, dans cet ordre

1. **[Les règles non négociables](references/regles.md)**, à chaque fois.
2. La fiche `livres/<slug>/README.md` : validations, pistes écartées, prochaine étape ; et `livres/<slug>/refus.md` s'il existe.
3. Selon l'étape :

| Étape | À lire |
| --- | --- |
| Script | [script](references/script.md) |
| Découpage et images fixes | [direction artistique](references/direction.md) en entier, [refus](references/refus.md), [raccords](references/raccords.md), [production](references/production.md) ; regarder `outils/bibliotheque/affiches-gary.jpg` |
| Un sujet précis à dessiner | sa partie dans [style](references/style.md) |
| Animation | [raccords](references/raccords.md), [direction](references/direction.md) partie 3, l'en-tête de `outils/marche.py` |
| Avant tout envoi | [relecture](references/relecture.md) |
| Lecteur, miniature, publication | [storyboard](references/storyboard.md) |

## Garder

- Les numéros du storyboard, la voix, les coupes et les plans validés. Ne jamais écraser `livres/<slug>/montage.json`.
- **Les bruitages : l'artiste les pose elle-même** dans le lecteur. Ne rien ajouter, retirer ni déplacer ; signaler seulement un son qui ne correspond plus à l'image.
- La fiche du livre à jour après chaque validation. Aucun prénom dans les documents, hors personnages du livre.
- Les images livrées sans grain ni gaufrage : l'artiste règle la matière dans le lecteur.

## Corriger

Chercher la cause, puis le même défaut dans tout l'épisode. Après un refus, changer d'idée plutôt que retoucher. Noter le refus dans `livres/<slug>/refus.md`. Ne recalculer que les plans modifiés et leurs raccords.

## Publier

À la fin de chaque étape terminée et contrôlée, sans attendre de demande : l'artiste relit dans le lecteur en ligne. Rester dans le périmètre du livre ; un changement commun va dans un commit à part. Dire franchement ce qui reste faible.
