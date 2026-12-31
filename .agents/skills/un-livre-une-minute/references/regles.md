# Les règles non négociables

**À lire en premier, à chaque livre et à chaque reprise.** Tout le reste du dépôt sert à les appliquer. Si un autre document dit le contraire, c'est cette page qui l'emporte.

1. **L'histoire est celle du livre**, et l'image dit la phrase qu'on entend. On la comprend sans avoir lu le livre.
2. **Une affiche à chaque plan** : une idée, peu de couleurs, une lumière franche, un sujet qu'on trouve tout de suite.
3. **Riche, jamais vide.** Une foule, un marché, une ville peuvent remplir l'image. Ni « PowerPoint » (formes propres sur un fond uni), ni « jeu vidéo » (3D lisse).
4. **Dès qu'un raccord facile existe, on le fait. Sinon, on en cherche un.** Un bébé au plan 1 et un bébé au plan 2 : c'est lui, le raccord.
5. **L'élément commun reste en place, le monde change autour.** Même place, même taille, même dessin, **au pixel près** : posées l'une sur l'autre, l'image d'avant et l'image d'après le raccord se superposent. Il ne voyage d'un plan à l'autre que si l'histoire le demande (la pièce qui roule, livre 04).
6. **Pas de fondu, pas de voile, pas de noir, pas de caméra qui monte puis redescend** pour changer de lieu. Une exception n'existe que si la phrase la demande et que l'artiste l'accepte.
7. **Rien ne surgit, rien ne disparaît, rien ne saute.** Même un détail, même une ombre ou un reflet, même au milieu d'un plan. Tout arrive en douceur : par le bord du cadre, de derrière quelque chose, ou en se transformant. Au départ, l'objet est entièrement caché.
8. **Un lieu, un sol, une caméra.** Rien ne flotte, rien ne glisse : le sol et ce qui est posé dessus bougent ensemble.
9. **Personne n'est une statue, et personne ne patine.** Marcher, se tourner, s'asseoir : `outils/marche.py`. Silhouettes, sans plis dessinés, sans mains ni doigts quand on peut l'éviter.
10. **Une porte, un objet a une épaisseur, un support, la bonne échelle.** **Tout ce qui tourne ou s'ouvre tourne en volume** (personnage, porte, couvercle, pièce) et montre sa tranche ou son profil : rien ne s'écrase « comme une feuille de papier ». Une porte tourne sur ses gonds.
11. **Aucun dessin repris d'un autre livre**, même du même auteur : on reprend la mécanique (comment une porte s'ouvre, comment on marche), jamais la porte ni le personnage. Pas de sang.
12. **Les images fixes d'abord, l'animation après l'accord de l'artiste.** Les raccords se montrent déjà à cette étape, deux planches côte à côte.
13. **Un personnage en marche ne s'arrête pas et ne fait pas demi-tour sans raison.** Il garde le même pas d'un plan à l'autre.
14. **La caméra fait un seul élan** : elle ne s'arrête pas pour repartir.
15. **Pas de mouvements contraires** entre la caméra et le personnage.
16. **Le même élément garde le même dessin dans tout l'épisode** : un personnage, un objet, un décor qui revient ne change ni de forme, ni de proportions, ni de style d'un plan à l'autre.
17. **Une ombre se distingue de son personnage** : plus claire que lui, et d'une autre taille. On ne doit jamais croire voir deux silhouettes.
18. **Tout le décor vit** : l'eau, la fumée, les feuilles ne sont jamais figées, et un personnage immobile respire, sans trembler.

## Comment on les tient

- **Une exception se demande, elle ne s'écrit pas.** Ne jamais ajouter à la méthode une permission que l'artiste n'a pas donnée.
- **« C'est noté » ne suffit pas.** Une remarque est traitée quand le défaut a disparu des images, partout où il existait, et qu'on le montre.
- **C'est à nous de trouver les défauts, pas à l'artiste.** Avant chaque envoi, tous les raccords et tous les plans touchés passent les trois contrôles de [relecture](relecture.md) : les apparitions, la superposition, le regard image par image. Un seul défaut, et on n'envoie pas : on corrige.
- **Une preuve à chaque envoi** : la planche des raccords, une suite d'images pour chaque porte et chaque marche, et le résultat des contrôles. Un contrôle qui n'a pas été fait se dit.
- **Une règle n'existe qu'à un seul endroit.** Pour en changer une, corriger la ligne, sans en ajouter une seconde ailleurs. Un nouveau refus va dans `livres/<slug>/refus.md` ; dans la liste commune seulement s'il est arrivé dans deux livres ([refus.md](refus.md)).
