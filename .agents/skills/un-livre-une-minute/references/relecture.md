# Se relire avant de montrer

Presque tout ce que l'artiste a refusé se voyait en regardant. **Ne rien envoyer sans l'avoir regardé en grand**, en se demandant ce qu'elle dirait. Corriger, regarder de nouveau, et dire franchement ce qui reste faible.

## Les images fixes

La feuille entière, puis chaque image en grand, avec les [refus](refus.md) communs et ceux du livre :

1. **Je vois quoi**, en une seconde, sans le texte ? Peut-on y lire autre chose (cactus, fantôme, chenille) ?
2. **Est-ce la phrase**, et est-ce vrai dans le livre ?
3. **Où va l'œil ?** Une lumière, un vrai noir, un sujet ni caché, ni sous le sous-titre. Tout éclairé pareil ou un grand vide : recomposer.
4. **Est-ce crédible ?** Les choses tiennent au sol, à la bonne échelle : le personnage passe-t-il par la porte ?
5. **Et ses voisines ?** Même niveau de détail, un raccord évident, rien qui ressemble à un autre livre.

## Les raccords et les mouvements

`python3 outils/preuve.py <livre>` montre chaque passage. Avant la mise en ligne, `outils/regarder.py` fait la même chose sur un passage. Garder un pas fin (0,13 s, et 0,07 s pour un geste) : à 0,3 s, on ne voit plus rien.

1. **L'élément commun** reste-t-il exactement en place, avec sa lumière ?
2. **Un saut ?** Quelque chose surgit, s'éteint ou change de taille ; une image vide ; deux décors superposés ; un objet coupé net.
3. **Dans le plan** : le sol et ce qui est posé dessus avancent-ils ensemble ? La foule bouge-t-elle personne par personne ?
4. **La marche** : le pied posé reste-t-il sur la même dalle ? Le geste, on le ferait comme ça ? Le mimer.
5. **La porte, l'objet** : une épaisseur, une vitesse crédible ?

## L'épisode entier

Une fois avec la voix : l'image arrive-t-elle avec son mot ? Une fois sans le son : un inconnu comprend-il ? Puis les contrôles : `audit.py raccords`, `bords.py`, `scene.py`, `saccades.py`, `ruptures.py`.

## La preuve, à chaque envoi

1. Les planches des raccords, avec ce qui relie les deux plans ; après une correction, seulement les passages touchés.
2. Chaque porte et chaque marche nouvelle ou modifiée : `python3 outils/preuve.py <livre> --sequence <debut> <fin> 0.07`.
3. En tête du message, les coupes nettes qui restent, avec la question à l'artiste.

## Quand l'artiste a parlé

- **Chercher la cause**, pas le symptôme, puis le même défaut dans tout l'épisode.
- **Un plan refusé ne se retouche pas** : proposer deux idées, l'une nouvelle, l'autre plus proche d'une image qu'elle aime.
- **« Cheap » ne veut pas dire « pas assez décoré ».**
- **Noter le refus** dans `livres/<slug>/refus.md` ; dans la liste commune seulement s'il est déjà arrivé dans un autre livre.
