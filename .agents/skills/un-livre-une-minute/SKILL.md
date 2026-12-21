---
name: un-livre-une-minute
description: Créer, reprendre, corriger ou publier en français un épisode de la série « Un livre, une minute », du script au storyboard animé.
---

# Un livre, une minute

Un livre par épisode, 60 à 70 secondes. Travailler dans le dépôt. Respecter les validations et les étapes demandées. Vérifier la branche et les modifications locales.

## Reprendre ou créer

Lire `livres/<slug>/README.md` pour le livre choisi. Conserver les numéros du storyboard, les plans validés, la voix et les coupes. Pour un nouveau livre, créer la fiche, valider le [script](references/script.md) avec au moins une citation exacte, puis le découpage avec ses [raccords](references/raccords.md). Tenir cette fiche à jour après validation. Conserver les réglages publiés dans `livres/<slug>/montage.json`. Ne pas écraser un montage existant.

## Dessiner

Avant les essais, ouvrir `outils/bibliotheque/references.jpg` et choisir deux repères adaptés. Suivre le [style](references/style.md). Varier les cadrages. Contrôler les proportions, les expressions, les attaches et la perspective. Écarter les poses géométriques avant présentation. Éviter les motifs de marques et les personnages reconnaissables. Suggérer la violence hors champ, sans sang. Aucun prénom dans les documents de production de la série.

Partir du sous-titre de chaque plan et des raccords prévus : l'élément qui passe la coupe garde sa place, sa taille et son angle d'une planche à l'autre. Privilégier les décors en profondeur et les silhouettes intégrées. Garder les portraits pour les moments décisifs. Séparer les calques sans bordure blanche, y compris dans le SVG. Vérifier le contraste en vignette et les raccords des accessoires.

Utiliser `outils/atelier.py` et les passages utiles de `outils/moteur.md`. Pour un nouvel épisode, copier `outils/modele.json` dans son dossier. Pour un lot partiel, renseigner le vrai champ numero et le titre de chaque plan. Les modèles demandent une adaptation au livre.

Sauf demande différente, proposer quatre pilotes fixes, puis une planche d’ensemble. Regrouper les corrections. Après deux refus, choisir une autre composition éprouvée. Attendre la validation des fixes avant de lancer les animations.

## Animer et livrer

Animer les expressions, les ombres, les reflets et la lumière selon leur cause. Animer chaque raccord en même temps que ses deux plans, calé sur les mots de la voix ; une planche dont le début et la fin sont identiques est à reprendre. Contrôler les bords, les raccords et la lecture complète. Ne recalculer que les plans modifiés. Suivre la [procédure de livraison](references/storyboard.md). Publier sur demande uniquement, dans le périmètre du livre. Isoler les changements communs.

### Continuité du mouvement

Pour chaque élément animé, repérer ses appuis et ses attaches. Fixer le pivot au contact, prolonger la silhouette derrière le support et masquer le débord. Ancrer l’ombre au sujet. Sur plusieurs surfaces, raccorder les segments sur une arête commune. Vérifier toute la boucle, surtout les extrêmes, à taille réelle. Contrôler les vides internes même si les bords du cadre sont valides. Corriger tout jour, glissement ou dédoublement avant livraison.
