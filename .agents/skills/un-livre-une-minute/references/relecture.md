# Se relire avant de montrer

Presque tout ce que l'artiste a refusé se voyait en regardant. **Ne rien envoyer sans l'avoir regardé en grand**, en se demandant ce qu'elle dirait. Corriger, regarder de nouveau, et dire franchement ce qui reste faible.

## Les images fixes

La feuille entière, puis chaque image en grand, avec les [refus](refus.md) communs et ceux du livre :

1. **Je vois quoi**, en une seconde, sans le texte ? Peut-on y lire autre chose (cactus, fantôme, chenille) ?
2. **Est-ce la phrase**, et est-ce vrai dans le livre ?
3. **Où va l'œil ?** Une lumière, un vrai noir, un sujet ni caché, ni sous le sous-titre. Tout éclairé pareil ou un grand vide : recomposer.
4. **Est-ce crédible ?** Les choses tiennent au sol, à la bonne échelle : le personnage passe-t-il par la porte ?
5. **Et ses voisines ?** Même niveau de détail, un raccord évident, rien qui ressemble à un autre livre.

**Le regard neuf** : avant l'envoi, un second Claude, qui n'a rien dessiné, regarde les images et les compare à la liste des refus. Corriger ce qu'il trouve.

## Les raccords et les mouvements

**Trois contrôles, obligatoires avant chaque envoi**, sur chaque raccord et chaque plan touché ; sur tout l'épisode avant la mise en ligne.

1. **Les apparitions** : `python3 outils/ruptures.py livres/<slug>/<dossier> <module> <debut> <fin>`. Il trouve ce qui surgit ou saute, même un petit objet au milieu d'un plan. Chaque ligne « À REGARDER » est corrigée, ou expliquée à l'artiste (le choc d'une hache).
2. **La superposition** : l'image juste avant et l'image juste après chaque raccord, l'une sur l'autre (`outils/bords.py` si le livre a un tableau `TR`, sinon la différence des deux images). L'élément commun et le sol n'ont pas bougé d'un pixel, hors mouvement continu de la caméra.
3. **Le regard** : toutes les images, une par une, d'une demi-seconde avant à une demi-seconde après le raccord, en grand (`outils/preuve.py <livre> --sequence <debut> <fin> 0.07`, ou `outils/regarder.py` avant la mise en ligne). Pour un objet qui entre : sa première image, sa dernière, et ce qui le cache.

`python3 outils/preuve.py <livre>` fait la planche des raccords. **« 0 coupe nette » ne veut pas dire que tout est bon** : il mesure l'image entière et ne voit ni un objet qui surgit, ni un décalage de quelques pixels.

À vérifier dans les images :

1. **L'élément commun** reste-t-il exactement en place, avec sa lumière ?
2. **Un saut ?** Quelque chose surgit, s'éteint ou change de taille ; une image vide ; deux décors superposés ; un objet coupé net.
3. **Dans le plan** : le sol et ce qui est posé dessus avancent-ils ensemble ? La foule bouge-t-elle personne par personne ?
4. **La marche** : le pied posé reste-t-il sur la même dalle ? Le geste, on le ferait comme ça ? Le mimer.
5. **La porte, l'objet** : une épaisseur, une vitesse crédible ?

## L'épisode entier

Une fois avec la voix : l'image arrive-t-elle avec son mot ? Une fois sans le son : un inconnu comprend-il ? Puis les contrôles sur tout l'épisode : `ruptures.py`, `bords.py`, `saccades.py`, `audit.py raccords`.

## La preuve, à chaque envoi

1. Les planches des raccords, avec ce qui relie les deux plans ; après une correction, seulement les passages touchés.
2. Chaque porte et chaque marche nouvelle ou modifiée : `python3 outils/preuve.py <livre> --sequence <debut> <fin> 0.07`.
3. En tête du message, ce qui reste (coupe nette, apparition, doute), avec la question à l'artiste, et les contrôles passés.

## Quand l'artiste a parlé

- Lui demander, plan par plan : **garde**, **change** ou **refais**.
- **Chercher la cause**, pas le symptôme, puis le même défaut dans tout l'épisode.
- **Un plan refusé ne se retouche pas** : proposer deux idées, l'une nouvelle, l'autre plus proche d'une image qu'elle aime. Après deux refus du même plan, pas de troisième idée : lui demander une image qu'elle aime, ou fondre le plan avec son voisin. Cet arrêt ne vaut pas pour l'atelier de style.
- **« Cheap » ne veut pas dire « pas assez décoré ».**
- **Noter le refus** dans `livres/<slug>/refus.md` ; dans la liste commune seulement s'il est déjà arrivé dans un autre livre.
