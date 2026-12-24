# Se relire avant de montrer

Le livre 11 a demandé une dizaine d'allers-retours sur les images fixes, puis dix sur l'animation. Presque toutes les remarques portaient sur des défauts **visibles en regardant**, que les contrôles automatiques ne voient pas. Cette relecture se fait avant chaque envoi. Elle prend quelques minutes ; un aller-retour prend une demi-heure à l'artiste.

**Règle** : ne rien envoyer que l'on n'a pas regardé en grand, image par image aux raccords, en se demandant ce que l'artiste dirait. Corriger, puis regarder de nouveau. Signaler franchement ce qui reste faible.

## A. Les images fixes

Regarder la planche entière, puis chaque image en grand, avec la liste des [refus](refus.md) et celle du livre si elle existe. Les huit questions :

1. En une seconde, sans le texte, qu'est-ce que je vois ? Un inconnu nommerait-il chaque forme ?
2. Est-ce que ça peut se lire autrement (cactus, fantôme, mouton, chenille) ?
3. L'image dit-elle la phrase entendue à ce moment ?
4. Est-ce vrai dans le livre : qui, où, quand, dans quel état (cheveux, costume, saison) ?
5. Le sujet est-il visible, ni caché ni sous les sous-titres ?
6. Une seule lumière, un vrai noir, un écart d'échelle ? Si le décor est vu de face et tout éclairé pareil, recomposer, sans retoucher.
7. Ressemble-t-elle à la planche d'un autre livre ?
8. Posée entre ses deux voisines, a-t-elle le même niveau de détail et un raccord évident ?

En plus :

1. **La lumière** : qu'est-ce qu'elle traverse ? Si la réponse est « rien », recomposer.
2. **La matière** : reste-t-il un grand aplat vide (herbe, dune, mur, ciel) ?
3. **Le pied des choses** : maison, arbre, meuble, personnage sont-ils plantés ou posés ?
4. **Les taches** : une petite forme claire et isolée peut-elle passer pour un animal, un visage, un objet ?
5. **L'échelle** : le personnage passerait-il par la porte, tiendrait-il sur le lit ?
6. **La dose** : retirer un élément améliore-t-il l'image ? En ajouter un ?

## B. Les raccords

**Pour chaque coupe : qu'est-ce qui est présent des deux côtés, et est-ce que cela reste exactement en place ?** Regarder aussi les filets de lumière sur les contours (ils ne s'éteignent pas d'un coup), l'épaisseur des portes, et les objets coupés net par le bord d'un calque (un toit, une table, un puits). Livre 10.

**D'abord, à l'intérieur de chaque plan** : le sol et ce qui est posé dessus avancent-ils ensemble ? Un bâtiment, un personnage quitte-t-il le sol ? Le soleil change-t-il de taille pendant que la caméra avance ? La foule bouge-t-elle personne par personne, ou en bloc ? Ce sont les défauts qui ont fait refuser le livre 10 en entier.

Pour **chaque** coupe, une planche temporelle. Avant le rendu, d'après le code : `python3 outils/regarder.py livres/<slug>/affiche sortie.jpg <debut> <fin> 0.13`. Après `decoupe.py`, tout l'épisode d'un coup : `python3 outils/preuve.py <livre>`. Ne pas élargir le pas pour aller plus vite : à 0,3 s, une coupe nette ou un pied qui glisse ne se voit plus.

1. Qu'est-ce qui traverse la coupe ? Le suivre du doigt, d'une image à l'autre.
2. Y a-t-il une image noire, presque vide, ou deux décors superposés ?
3. Un cadre, une porte, un astre change-t-il de taille ou d'épaisseur juste avant ou juste après ?
4. Quelque chose surgit-il ou s'éteint-il d'un coup (un trait, une herbe, un personnage) ?
5. La vitesse est-elle égale, avant, pendant et après ?

## C. Les personnages qui bougent

De près, une image sur une ou sur deux :

`python3 outils/regarder.py livres/<slug>/affiche sortie.jpg <debut> <fin> 0.07 --zoom <x> <y> <largeur>`

1. **Les pieds** : le pied posé reste-t-il sur la même dalle, la même tache ? Les pointes sont-elles dans l'axe ?
2. **La continuité** : une seule silhouette, à une seule place, sans saut de pose, de taille ni d'âge ?
3. **Le geste** : le ferait-on comme ça ? Dans quel ordre bougent le bassin, le buste, les genoux ? Le mimer.
4. **La forme** : à chaque instant, la silhouette seule, en noir, peut-elle se lire autrement ?
5. **Le sol** : quand elle grandit ou rapetisse, le sol fait-il exactement pareil ?

## D. L'épisode entier

1. Une fois avec la voix, sans s'arrêter : l'image arrive-t-elle avec son mot ?
2. Une fois sans le son : un inconnu comprend-il qui, où, quoi ?
3. Contrôles automatiques : `preuve.py`, `audit.py raccords`, `bords.py`, `scene.py`, `saccades.py`, `ruptures.py`.
4. Le lecteur : les sous-titres cachent-ils un personnage ?

## E. La preuve, à chaque envoi

Joindre au message, en images :

1. **Les raccords** : les planches de `python3 outils/preuve.py <livre>`, et pour chaque passage ce qui va de l'un à l'autre. Après une correction, seulement les passages touchés.
2. **Chaque porte et chaque marche** nouvelle ou modifiée : `python3 outils/preuve.py <livre> --sequence <debut> <fin> 0.07`.
3. **Les coupes nettes qui restent**, annoncées en tête, avec la question à l'artiste. Une coupe nette sans son accord est un défaut, même si le tableau l'explique.

## Quand l'artiste a parlé

- **Chercher la cause, pas le symptôme.** « Elle marche comme un canard » : ce n'était pas l'angle des pieds, c'était la mauvaise marche. « Elle glisse » : le sol et elle n'avaient pas la même perspective.
- **Chercher le même défaut ailleurs** dans l'épisode, et le corriger partout. Le trait vert de la colline existait aussi au plan suivant et sur la dernière dune.
- **Une remarque sur un objet n'est pas une invitation à en faire plus.** « Cheap » ne veut pas dire « pas assez décoré ».
- **Après deux refus sur le même point, changer d'idée**, ne plus retoucher.
- **Écrire la leçon** dans `livres/<slug>/refus.md`. Dans la liste commune, [refus.md](refus.md), seulement si l'erreur est déjà arrivée dans un autre livre : corriger alors la ligne existante. Changer [regles.md](regles.md) ou [direction.md](direction.md) seulement si l'artiste le demande, en corrigeant la ligne existante.
