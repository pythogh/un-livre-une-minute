---
name: un-livre-une-minute
description: Créer, reprendre, corriger ou publier en français un épisode de la série « Un livre, une minute », du script au storyboard animé.
---

# Un livre, une minute

Un livre par épisode, 60 à 70 secondes. Travailler dans le dépôt. Respecter les validations et les étapes demandées. Vérifier la branche et les modifications locales.

## Reprendre ou créer

Lire `livres/<slug>/README.md` pour le livre choisi. Conserver les numéros du storyboard, les plans validés, la voix et les coupes. Pour un nouveau livre, créer la fiche, valider le [script](references/script.md), fidèle au livre à 100 % (chaque fait vérifié dans le texte) et avec au moins une citation exacte, puis le découpage avec ses [raccords](references/raccords.md). Tenir cette fiche à jour après validation. Conserver les réglages publiés dans `livres/<slug>/montage.json`. Ne pas écraser un montage existant.

## Dessiner

Lire d'abord [les refus de tous les livres](references/refus.md) et y ajouter ceux de chaque relecture. Dans l'ordre : la planche complète en images fixes, l'épisode en images fixes dans le lecteur avec la voix et les sous-titres, les corrections de l'artiste, son accord, puis seulement l'animation ([production](references/production.md), étapes 3 bis et 3 ter).

Partir de la direction de référence, « la lumière traverse » ([style](references/style.md), `outils/bibliotheque/affiches-gary.jpg`). Regarder aussi les affiches modèles `outils/bibliotheque/affiches-kafka.jpg`, `affiches-huxley.jpg` et `affiches-la-chute.jpg`, ainsi que `raccords-kafka.jpg`, puis suivre le [style](references/style.md). C'est la même direction pour tous les livres, nouveaux ou refaits : seuls la palette, les objets et les idées changent : chaque plan est une affiche, une seule idée, de grandes masses, des personnages implicites, aucun portrait de face. Partir de la phrase entendue ; l'image doit se comprendre avec elle, sans connaître le livre. Aucun prénom dans les documents de production de la série, hors personnages du livre. Éviter les motifs de marques.

Viser au moins 90 % de coupes raccordées et tenir le tableau `livres/<slug>/raccords.md` (contrôle : `python3 outils/audit.py raccords <livre>`). Pour les bruitages, suivre [les sons](references/sons.md) : généreux plutôt que timide, de qualité, jamais coupés net (contrôle : `python3 outils/audit.py sons <livre>`). Concevoir les raccords avec les plans : l'élément qui passe la coupe garde sa place, sa taille et son angle, et se transforme lui-même. Suivre la [production](references/production.md) : d'abord les compositions et les raccords en texte, puis, après accord, tout l'épisode d'un coup, sans pilotes. L'artiste relit l'ensemble et corrige en une fois. Après un refus, changer d'idée plutôt que de retoucher.

Dessiner avec `outils/affiche.py` et `outils/scene.py` (chute, décor qui pivote).

**Un personnage qui se déplace : toujours `outils/marche.py`**, la marche validée par l'artiste (planche : `outils/bibliotheque/marche.jpg`). `en_marche` de profil ; `de_dos` pour quelqu'un qui s'éloigne et dont on voit les pieds (la même marche, projetée ; planche : `outils/bibliotheque/marche-de-dos.jpg`) ; `s_eloigne` au loin seulement. Garder le squelette, le rythme et les jambes ; n'adapter que le costume du livre, accroché aux articulations. Ne pas écrire une autre marche, ne pas déformer un contour pour faire un pas. Pour les livres en cours, remplacer la marche d'un plan quand on le reprend. Livrer les images sans grain ni gaufrage : l'artiste règle la matière dans le lecteur.

## Animer et livrer

Animer les ombres, les reflets, la lumière et la caméra selon leur cause. Animer chaque raccord en même temps que ses deux plans, calé sur les mots de la voix ; une planche dont le début et la fin sont identiques est à reprendre. Rien ne reste figé : lancer `python3 outils/scene.py out/<dossier>` avant de montrer un lot. Montrer une vidéo avec la voix, pas seulement des images. Contrôler les bords, les raccords et la lecture complète. Avant de dessiner, puis avant de publier, faire le [contrôle de fidélité des images](references/production.md#contrôle-de-fidélité-des-images) : relire la scène dans le livre, vérifier qui fait quoi, à qui et pourquoi, et signaler chaque écart à l'artiste. Ne recalculer que les plans modifiés. Suivre la [procédure de livraison](references/storyboard.md). Publier sur demande uniquement, dans le périmètre du livre. Isoler les changements communs.

### Continuité du mouvement

Pour chaque élément animé, repérer ses appuis et ses attaches. Fixer le pivot au contact, prolonger la silhouette derrière le support et masquer le débord. Ancrer l’ombre au sujet. Sur plusieurs surfaces, raccorder les segments sur une arête commune. Vérifier toute la boucle, surtout les extrêmes, à taille réelle. Pour un geste (baisser la tête, s'asseoir, plier le genou), faire pivoter des articulations (`outils/corps.py`) : ne jamais mélanger les contours de deux poses. Contrôler les vides internes même si les bords du cadre sont valides. Corriger tout jour, glissement ou dédoublement avant livraison.
