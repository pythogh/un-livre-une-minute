# Les raccords entre plans

**Dès qu'un raccord facile existe, on le fait. Sinon, on en cherche un.**

Pour chaque coupe, écrire **ce qui relie les deux plans**. S'il n'y a rien, recomposer l'un des deux pour qu'il y ait quelque chose.

## Par quoi relier

| Par | Comment | Exemple |
| --- | --- | --- |
| **L'élément commun** | il reste en place, le monde change autour. À chercher en premier | le bébé ne bouge pas, le décor change (10) |
| **La forme** | une forme devient une autre, au même endroit, à la même taille | l'entrée de la grotte devient le flacon (10) |
| **La couleur, la lumière** | la même couleur, la même ombre ou la même lumière passe d'un lieu à l'autre | le soleil reste et rougit, la ville devient les toits (4) |
| **Le mouvement** | un geste ou un objet continue sa course dans le plan suivant | la pièce qui roule (4) |
| **La caméra** | elle continue dans un seul sens : elle avance, passe une porte, une fenêtre | la lucarne (11) |

On peut en combiner deux. Varier d'une coupe à l'autre, sauf l'élément commun, toujours bienvenu.

## Pour que ce soit beau

- Ce qui relie garde le même dessin, la même taille et la même lumière des deux côtés.
- Un seul mouvement, lent et régulier, d'au moins une seconde et demie. Il commence avant la coupe et finit après.
- L'ancien décor part pendant que le nouveau arrive : jamais d'image vide, jamais deux décors l'un sur l'autre.
- Ce qui n'a plus de rôle sort du cadre ; rien ne s'arrête au milieu.
- Si un raccord demande une explication, changer d'idée.

**Seulement avec l'accord de l'artiste** : coupe nette, fondu, noir, voile, caméra qui monte puis redescend.

## Quand

1. **Au découpage**, en texte, pour toutes les coupes d'un coup, avec le mot de la voix qui déclenche le passage.
2. **Aux images fixes**, les deux planches côte à côte.
3. **À l'animation**, chaque raccord avec ses deux plans. Une planche modifiée oblige à revoir ses deux raccords.

Objectif : au moins 90 % de vrais raccords. Modèles en images : `outils/bibliotheque/raccords-kafka.jpg`.

## Le tableau du livre

`livres/<slug>/raccords.md`, une ligne par coupe, vérifié par `python3 outils/audit.py raccords <livre>` :

| Coupe | Raccord | Type |
| --- | --- | --- |
| 1 → 2 | Le bébé ne bouge pas, le porche devient celui du cloître | élément commun |
| 2 → 3 | Sur « tchak » ; accord de l'artiste le 24 décembre | coupe franche |

Tout saut d'une image à l'autre s'appelle `coupe franche`, même si la forme reste en place.
