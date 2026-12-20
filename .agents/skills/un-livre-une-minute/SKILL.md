---
name: un-livre-une-minute
description: Utiliser pour toute création, reprise, correction de plans ou publication d’un épisode de la série « Un livre, une minute » en français, de la fiche du livre au storyboard animé en riso avec le moteur v4.
---

# Un livre, une minute

Un livre par épisode de 60 à 70 s. Voix off et planches riso animées sous un bandeau inspiré des couvertures Folio. Répondre en français. Dans les documents de la série, ne pas utiliser de prénom.

Réutiliser le dépôt `pythogh/un-livre-une-minute` ou le cloner s’il manque. Vérifier la branche et les changements locaux. Synchroniser une copie propre avant de modifier les fichiers partagés. Préserver les travaux en cours.

## Reprendre

Identifier le livre, la demande et les validations. Chercher ses consignes de reprise dans le dossier du livre. Pour le livre 4, lire `livres/04-dostoievski-crime-et-chatiment/README.md` depuis la racine du dépôt. Préserver la voix, les coupes, les visuels verrouillés et le travail en cours. Ne relire que les passages utiles. Respecter les étapes demandées et reprendre au dernier accord.

- Nouveau livre — Valider la fiche (titre, auteur, époque, lieux, personnages, palette, couverture, voix, identifiant), puis le [script](references/script.md) avec une citation exacte, puis le découpage. Vérifier les durées avec `outils/book.py` et caler les sous-titres.
- Régénération — Lire la fiche et le tableau de [livres](references/livres.md). Distinguer composition à conserver et image verrouillée. Garder la DA [affiche v2](references/style.md).

## Référence visuelle obligatoire

Avant les essais, ouvrir uniquement `outils/bibliotheque/direction.jpg`. Choisir deux références numérotées adaptées au récit. Vérifier la lisibilité à petite taille et le dessin en grand. Conserver les expressions, le détourage papier, les proportions et la richesse du décor. Écarter les poses géométriques ou les formes sans articulation claire. La fiche du livre prime sur les anciennes recettes. Ne jamais présenter le rendu par défaut du moteur comme une proposition aboutie.

## Produire avec la v4

Pour une nouvelle production, lire seulement [la fiche v4](references/v4.md). Utiliser outils/atelier_v4.py et le catalogue du dépôt. Garder les sources des livres existants. La v3 assure le rendu de la v4. Réserver les anciennes recettes à la maintenance des épisodes historiques.

Sauf demande différente, valider quatre pilotes fixes, puis toutes les fixes sur une planche. Regrouper les corrections. Après accord, animer le livre en une passe, vérifier la lecture complète et ne reprendre que les plans signalés. Après deux refus, choisir un modèle éprouvé compatible avec la scène.

Préserver le sticker dessiné, le grain fin et le décalage d’encre du Horla 05. Varier les cadrages. Écarter les poses raides, les personnages géométriques et les proportions peu crédibles avant présentation.

En animation, faire vivre la lumière et les ombres avec une cause lisible. Varier les effets sans imposer de silhouette ou d’ombre portée aux images fixes.

## Livrer

Consulter le [storyboard](references/storyboard.md) pour le montage, les sons et la publication. Publier sur demande uniquement, avec les sources, en limitant le diff au livre. Isoler les changements communs. Vérifier le commit distant et distinguer le déploiement.

## Limites de la série

Aucun sang ni description sanglante. Suggérer la violence hors champ. Éviter toute forme évoquant une marque ou un personnage connu. Ne pas reproduire de couverture, de personnage existant ni de visage réel contemporain. Une figure historique citée peut être stylisée.
