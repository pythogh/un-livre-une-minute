# Les raccords entre plans

Un épisode n'est pas une suite d'affiches : la fin d'un plan prépare le début du suivant. Les règles 4 à 8 de [regles.md](regles.md) passent avant tout ; ici, comment les appliquer.

Modèles de code pour « il reste, le monde change » : `elle`, `cafe`, `r26`, `r27` (`livres/11-gary-les-cerfs-volants/affiche/anim.py`).

Regarder l'épisode 11 dans le lecteur, puis `outils/bibliotheque/raccords-kafka.jpg` : les raccords du livre 01, image par image. Exemple d'élément qui reste en place : `livres/10-suskind-le-parfum/affiche/passages.py`.

## Trouver le raccord

Pour chaque coupe, écrire **ce qui est présent des deux côtés** : le même personnage, le même objet, un rond (soleil, lune, lanterne, flacon), une flamme, une porte. Si rien ne traverse, recomposer un des deux plans pour que quelque chose traverse. Choisir dans cet ordre :

| Famille | Principe | Exemple |
| --- | --- | --- |
| **1. Il reste, le monde change** | l'élément commun garde sa place, sa taille, son dessin et sa lumière ; le décor change autour | le bébé, d'une porte à l'autre (10, 6 → 7) ; le personnage, du soleil à l'orage (08, 15 à 19) ; Lila (11, 19 à 26) |
| **2. Un seul voyage** | même lieu ou lieux qui se suivent, une seule caméra qui avance | 11, 2 à 4 et 8 à 11 |
| **3. On traverse une ouverture** déjà dans l'image | porte, lucarne, serrure, flacon ; on ressort de l'autre côté | la lucarne (11, 12 → 13) ; la serrure (01, 21 → 22) |
| **4. Une forme devient une autre** | même endroit, même taille, et en entier : jamais un morceau ajouté après | la lune et l'étoile (11, 13 → 14) ; la grotte et le flacon (10, 18 → 19) |
| **5. Un objet ou un geste passe d'un plan à l'autre** | il continue sa course dans le même sens, puis sort ou trouve sa place | la pièce qui roule (04, 2 → 3) ; le cerf-volant (11, 7 → 8) |
| **6. L'ombre, la lumière** | l'objet devient son ombre, ou l'inverse ; la même lumière passe d'un lieu à l'autre | la hache et son ombre (04) |

La caméra peut monter ou descendre si elle ne va que **dans un sens** et si le lieu suivant est vraiment là (des étoiles à la grange, 11, 14 → 15). Comme on privilégie les autres raccords, cela reste rare. Un son peut aider un raccord, il ne le remplace pas.

**Coupe de choc** (un « tchak », une porte qui claque, une révélation) : possible, rare, et seulement avec l'accord de l'artiste.

Avant de refaire un épisode dans une autre direction, relever les raccords de l'ancienne version qui marchaient et les garder.

## Au découpage

Une colonne **Raccord** pour chaque coupe : la famille, la fin du plan N, le début du plan N+1, le mot de la voix qui le déclenche. Noter ce que cela impose aux deux planches. Concevoir tous les raccords d'un épisode en une fois et les présenter coupe par coupe. Une idée qui demande une explication est ratée : en changer.

Aux images fixes, montrer chaque raccord en posant les deux planches côte à côte.

## Fabriquer

**La forme commune**
- Même contour, même épaisseur, mêmes couleurs, même filet de lumière des deux côtés. Elle n'existe qu'une fois : dessinée là où elle se trouve à cet instant, pas déjà à son arrivée.
- Elle reste à sa place dans la profondeur : ce qui est au fond ne repasse jamais devant.
- Elle est lisible sur un téléphone : au moins 6 % de la largeur.
- Un élément qui revient (chapeau, hache, silhouette) n'a qu'un seul dessin dans l'épisode.
- Si elle n'a pas de rôle dans le plan suivant, elle va au bout de son trajet et sort par le décor. Elle ne s'arrête pas au milieu.

**Le reste de l'image**
- L'ancien décor part et le nouveau arrive en même temps. L'image n'est jamais vide, noire, ni faite de deux décors superposés.
- Les choses arrivent comme dans la vie : un arbre pousse, une porte tourne, un feu prend, on marche. Ni calques qui glissent en bloc, ni tronc, rideau ou nuage qui bouche le cadre.
- On arrive dans un plan déjà vivant, et rien ne s'arrête net avant le passage.
- Un cadre, une porte, un astre garde sa taille et son épaisseur juste avant et juste après.
- Une ombre reste au pied de son objet ; d'une surface à l'autre, elle se raccorde sur l'arête commune.

**La vitesse**
- Un seul mouvement, lent, à vitesse égale. Au moins une seconde et demie pour un passage ; s'il faut aller plus vite, commencer plus tôt.
- Un zoom ne dépasse pas 10 à 15 % par image. Pas de zoom par défaut, ni le même procédé deux fois de suite.
- Le sens suit le mouvement déjà présent. Si un personnage est au milieu, la caméra avance ou recule droit, sans dérive.

**La technique**
- Une seule fonction `dessin(t)` en temps de voix, calée sur `voix/<slug>.timings.json`. Un plan avec raccord se joue une seule fois (`once`).
- Transformer un contour point par point, les deux tracés dans le même sens et partant du même endroit.
- Une traversée de porte garde une seule caméra : le lointain grandit avec la porte, sans changement de vitesse. Quand l'image devient un tableau ou un écran, reculer droit et faire entrer son bord par les bords du cadre.
- Deux dessins identiques à l'instant du changement : même position, même échelle, mêmes ombres.
- Un sol ou un faisceau qui passe sous la caméra se coupe au plan de l'objectif. Un cadre fixe se dessine par-dessus l'image découpée, sinon il tremble.
- Une planche retouchée oblige à refaire ses deux raccords. Un décor ou une caméra modifiés obligent à recalculer tous les plans qui s'en servent.

## Vérifier

1. `python3 outils/preuve.py <livre>` : les coupes nettes vues dans les images, et une planche par passage. **Regarder toutes les planches** ; le contrôle ne voit pas un fondu ni un raccord laid.
2. `python3 outils/audit.py raccords <livre>` : compare le tableau aux images et signale toute coupe nette non déclarée.
3. `ruptures.py` avant un calcul complet, `bords.py`, `saccades.py` et `scene.py` ensuite, sur l'épisode entier.
4. La vidéo avec la voix, des plans N-1 à N+2.

## Le tableau

**Objectif : au moins 90 % de vrais raccords.** Chaque livre tient `livres/<slug>/raccords.md`, une ligne par coupe :

| Coupe | Raccord | Type |
| --- | --- | --- |
| 1 → 2 | Le bébé ne bouge pas, le porche devient celui du cloître | élément fixe |
| 2 → 3 | Sur « tchak » ; accord de l'artiste le 24 décembre | coupe franche |

Types : `élément fixe`, `continuité`, `caméra`, `traversée`, `transformation`, `objet suivi`, `coupe franche`. **Tout saut d'une image à l'autre s'appelle `coupe franche`**, même si la forme reste en place, et porte la date de l'accord de l'artiste.
