---
name: un-livre-une-minute
description: Créer, reprendre, corriger ou publier en français un épisode de la série « Un livre, une minute », du script au storyboard animé.
---

# Un livre, une minute

Un livre par épisode, 60 à 70 secondes. Travailler dans le dépôt. Respecter les validations et les étapes demandées. Vérifier la branche et les modifications locales.

## Reprendre ou créer

Lire `livres/<slug>/README.md` pour le livre choisi. Conserver les numéros du storyboard, les plans validés, la voix et les coupes. Pour un nouveau livre, créer la fiche, valider le [script](references/script.md) avec au moins une citation exacte, puis le découpage avec ses [raccords](references/raccords.md). Tenir cette fiche à jour après validation. Conserver les réglages publiés dans `livres/<slug>/montage.json`. Ne pas écraser un montage existant.

## Refaire un ancien livre

Les livres 01 à 06 sont tous refaits en affiche (01 et 04 validés, les autres en relecture). L'état de chaque livre est dans son README. Suivre la [refonte](references/refonte.md) : le texte et la voix restent, toute l'image change. **Ne pas partir des anciennes planches** : repartir de la phrase, et ne les ouvrir que si l'on bloque.

## Dessiner

Regarder `outils/bibliotheque/affiches-kafka.jpg`, `raccords-kafka.jpg` et `affiches-dostoievski.jpg`, puis suivre le [style](references/style.md). C'est la même direction pour tous les livres, nouveaux ou refaits : seuls la palette, les objets et les idées changent : chaque plan est une affiche, une seule idée, de grandes masses, des personnages implicites, aucun portrait de face. Partir de la phrase entendue ; l'image doit se comprendre avec elle, sans connaître le livre. Aucun prénom dans les documents de production de la série, hors personnages du livre. Éviter les motifs de marques.

Concevoir les raccords avec les plans : l'élément qui passe la coupe garde sa place, sa taille et son angle, et se transforme lui-même. Proposer d'abord les compositions et les raccords en texte, puis quatre pilotes, puis le reste. Attendre l'accord à chaque étape. Après un refus, changer d'idée plutôt que de retoucher.

Dessiner avec `outils/affiche.py` et `outils/scene.py` (corps qui marche, chute, décor qui pivote). Livrer les images sans grain ni gaufrage : l'artiste règle la matière dans le lecteur.

## Animer et livrer

Animer les ombres, les reflets, la lumière et la caméra selon leur cause. Animer chaque raccord en même temps que ses deux plans, calé sur les mots de la voix ; une planche dont le début et la fin sont identiques est à reprendre. Rien ne reste figé : lancer `python3 outils/scene.py out/<dossier>` avant de montrer un lot. Montrer une vidéo avec la voix, pas seulement des images. Contrôler les bords, les raccords et la lecture complète. Ne recalculer que les plans modifiés. Suivre la [procédure de livraison](references/storyboard.md). Publier sur demande uniquement, dans le périmètre du livre. Isoler les changements communs.

### Continuité du mouvement

Pour chaque élément animé, repérer ses appuis et ses attaches. Fixer le pivot au contact, prolonger la silhouette derrière le support et masquer le débord. Ancrer l’ombre au sujet. Sur plusieurs surfaces, raccorder les segments sur une arête commune. Vérifier toute la boucle, surtout les extrêmes, à taille réelle. Contrôler les vides internes même si les bords du cadre sont valides. Corriger tout jour, glissement ou dédoublement avant livraison.
