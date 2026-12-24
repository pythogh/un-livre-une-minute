---
name: un-livre-une-minute
description: Créer, reprendre, corriger ou publier en français un épisode de la série « Un livre, une minute », du script au storyboard animé.
---

# Un livre, une minute

Un livre par épisode, 60 à 70 secondes. Travailler dans le dépôt. Respecter les validations et les étapes demandées. Vérifier la branche et les modifications locales.

## Reprendre ou créer

Lire `livres/<slug>/README.md` pour le livre choisi. Conserver les numéros du storyboard, les plans validés, la voix et les coupes. Pour un nouveau livre, créer la fiche, valider le [script](references/script.md), fidèle au livre à 100 % (chaque fait vérifié dans le texte) et avec au moins une citation exacte, puis le découpage avec ses [raccords](references/raccords.md). Tenir cette fiche à jour après validation. Conserver les réglages publiés dans `livres/<slug>/montage.json`. Ne pas écraser un montage existant.

## Dessiner

**Lire dans cet ordre, avant de dessiner quoi que ce soit :**

1. [La direction artistique](references/direction.md), en entier : « la lumière traverse ». C'est la même pour tous les livres, nouveaux ou refaits, et elle l'emporte sur toute autre règle. Regarder `outils/bibliotheque/affiches-gary.jpg`.
2. [Les refus](references/refus.md), rangés par sujet : ce qu'il ne faut pas refaire.
3. [La production](references/production.md) : les six étapes, et comment refaire un livre existant.
4. À consulter selon le besoin : [style](references/style.md) par sujet, [raccords](references/raccords.md), [sons](references/sons.md), [livraison](references/storyboard.md).

Une image fixe d'abord, l'animation ensuite : jamais d'animation avant l'accord de l'artiste sur l'épisode en images fixes, dans le lecteur, avec la voix. **Avant chaque envoi, [se relire](references/relecture.md)** : chaque image en grand, chaque raccord image par image, chaque geste de près. Ne pas laisser l'artiste trouver ce qu'on pouvait voir.

Partir de la phrase entendue ; l'image se comprend avec elle, sans connaître le livre. Seuls la palette, la matière, les lieux, les objets et les personnages changent d'un livre à l'autre : reprendre la mécanique, jamais un dessin. Aucun prénom dans les documents de production, hors personnages du livre. Éviter les motifs de marques.

Viser au moins 90 % de coupes raccordées et tenir `livres/<slug>/raccords.md` (contrôle : `python3 outils/audit.py raccords <livre>`). Bruitages généreux plutôt que timides, jamais coupés net (contrôle : `python3 outils/audit.py sons <livre>`). Après un refus, chercher la cause et changer d'idée plutôt que de retoucher ; ajouter la leçon à refus.md.

**Un personnage qui se déplace : toujours `outils/marche.py`**, la marche validée par l'artiste (planche : `outils/bibliotheque/marche.jpg`). `en_marche` de profil ; `de_dos` pour quelqu'un qui s'éloigne et dont on voit les pieds (la même marche, projetée ; planche : `outils/bibliotheque/marche-de-dos.jpg`) ; `s_eloigne` au loin seulement. Garder le squelette, le rythme et les jambes ; n'adapter que le costume du livre, accroché aux articulations. `demi_tour` et `s_asseoir` pour se tourner et s'asseoir, de trois quarts. Ne pas écrire une autre marche, ne pas déformer un contour pour faire un pas. Pour les livres en cours, remplacer la marche d'un plan quand on le reprend. Livrer les images sans grain ni gaufrage : l'artiste règle la matière dans le lecteur.

## Animer et livrer

Animer les ombres, les reflets, la lumière et la caméra selon leur cause. Animer chaque raccord en même temps que ses deux plans, calé sur les mots de la voix ; une planche dont le début et la fin sont identiques est à reprendre. Rien ne reste figé : lancer `python3 outils/scene.py out/<dossier>` avant de montrer un lot. Montrer une vidéo avec la voix, pas seulement des images. Contrôler les bords, les raccords et la lecture complète. Avant de dessiner, puis avant de publier, faire le [contrôle de fidélité des images](references/production.md#contrôle-de-fidélité-des-images) : relire la scène dans le livre, vérifier qui fait quoi, à qui et pourquoi, et signaler chaque écart à l'artiste. Ne recalculer que les plans modifiés. Suivre la [procédure de livraison](references/storyboard.md). Publier à la fin de chaque étape terminée et contrôlée, sans attendre de demande, dans le périmètre du livre. Isoler les changements communs.

### Continuité du mouvement

Pour chaque élément animé, repérer ses appuis et ses attaches. Fixer le pivot au contact, prolonger la silhouette derrière le support et masquer le débord. Ancrer l’ombre au sujet. Sur plusieurs surfaces, raccorder les segments sur une arête commune. Vérifier toute la boucle, surtout les extrêmes, à taille réelle. Pour un geste (baisser la tête, s'asseoir, plier le genou), faire pivoter des articulations (`outils/corps.py`) : ne jamais mélanger les contours de deux poses. Contrôler les vides internes même si les bords du cadre sont valides. Corriger tout jour, glissement ou dédoublement avant livraison.
