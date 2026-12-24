# La direction artistique : la lumière traverse

**À lire en premier, en entier, avant tout dessin.** Direction de toute la série, livres nouveaux et livres refaits. Elle a été trouvée et validée sur le livre 11 (*Les Cerfs-volants*, 24 décembre 2026). Si une autre règle du dépôt la contredit, c'est elle qui l'emporte.

Regarder d'abord `outils/bibliotheque/affiches-gary.jpg`, puis l'épisode en mouvement dans le [lecteur](https://pythogh.github.io/un-livre-une-minute/#cerfs).

## En une phrase

Un théâtre de papier découpé, sombre au bord, où **une seule lumière traverse quelque chose** et tombe jusqu'à nous ; au milieu, une petite silhouette ; et d'un bout à l'autre, un mouvement lent qui ne s'interrompt jamais.

## 1. L'image

1. **Une lumière, et ce qu'elle traverse.** Vitrail, rideau de perles, papier tendu, feuillage, planches, rideau de fenêtre. Elle dessine l'image et se couche au sol, en carreaux, en taches ou en ombres longues. (30, 1, 14, 20, 15)
2. **De face, centré, symétrique.** Le chemin, la nef ou la rue file droit vers la lumière. On varie par le lieu, l'échelle et la distance, pas en mettant la caméra de travers.
3. **Sombre au bord, clair au fond.** Murs, troncs, foule ou nuques en masses presque noires, au premier plan. Le noir reste habité : planches, herbe, briques, à peine plus claires que lui.
4. **Petit dans grand.** Une silhouette minuscule dans un lieu immense, sa longue ombre vers nous. Pas de grand corps noir au premier plan.
5. **Deux couleurs du livre, un noir chaud, un papier.** Chaque couleur a trois ou quatre tons, du presque noir au très clair. Une couleur étrangère n'entre qu'une fois, pour un sens précis (le jaune des étoiles, le mauve des lilas).
6. **Aplats découpés.** Pas de dégradé, pas de contour, pas de 3D visible. Une lueur est faite d'anneaux superposés.
7. **De la matière partout où l'œil se pose.** Un pré, c'est des centaines de touffes de plusieurs verts, des fleurs, des feuilles tombées. Une forêt, plusieurs espèces sur plusieurs rangs. Un aplat vide fait PowerPoint.
8. **Rien n'est posé : tout est planté.** Une maison a des pierres et de l'herbe à son pied, un objet a un support, une foule descend jusqu'au bas du cadre.

## 2. La juste dose

**Ne pas se brider sur le détail.** Une image peut être très pleine : une exécution a des centaines de têtes, un marché déborde, une ville a mille toits. La quantité n'est jamais un défaut en soi. « Trop chargé » ne suffit pas pour écarter un plan : dire ce qu'on ne lit pas, et le régler par la composition ou la lumière avant d'enlever quoi que ce soit.

La seule question : **sait-on où regarder ?** Mille têtes dans l'ombre et un échafaud dans la lumière, oui. Le trop peu est refusé aussi souvent que le trop.

| Trop peu | Trop | Juste |
| --- | --- | --- |
| une silhouette, un arbre, un fond uni | dix choses différentes qui attirent l'œil autant l'une que l'autre | un sujet qu'on trouve tout de suite, dans un décor aussi riche que la scène le demande |
| trois anneaux plats autour du miroir | torsade, perles et feuilles sculptées | une moulure fine, un reflet, un filet clair |
| quatre arbres de chaque côté | des troncs qui bouchent la lumière | une vraie forêt sur les côtés, le centre dégagé |
| une image sans rapport avec la phrase | une métaphore à expliquer | la scène du livre, ou un objet que tout le monde nomme |

**Le détail va dans la matière** (herbe, feuilles, pavés, toits), **dans le nombre** (foule, toits, étals) ; **la sobriété dans le dessin de chaque forme et dans les mouvements.**

## 3. Le mouvement

**Avant tout : un lieu, un sol, une caméra.** On n'anime jamais les calques d'une planche chacun de son côté : c'est ce qui fait léviter les bâtiments et glisser le sol (livre 10, cinquième version, refusée en entier). La planche validée sert de modèle ; chaque objet est planté au sol, à sa distance, et seule la caméra bouge. Outil : `livres/10-suskind-le-parfum/affiche/monde.py` (`Cam`, `Lieu`, `ref`, `paves`). Quand aucun trajet réel ne relie deux lieux, une coupe franche sur la même forme, à la même place, vaut mieux qu'une transformation bricolée.

1. **Une caméra lente, à vitesse égale**, qui ne s'arrête pas. Jamais « accélérer puis ralentir » à chaque passage (`pano`).
2. **Un seul mouvement à la fois.** S'il faut animer plus de deux groupes de calques, l'idée est trop compliquée. Cela limite ce qui se déplace, pas ce qu'on montre : une foule entière qui frémit compte pour un seul mouvement.
3. **Tout vit un peu** : on respire, les feuilles tombent, le rideau bouge. Personne n'est une statue.
4. **L'action part sur le mot qui l'explique**, d'après le minutage. Le feu prend sur « pour ne laisser aucune trace », pas avant.
5. **Ce qui entre reste.** Une ombre ou un personnage qui arrive puis repart aussitôt fait élastique.
6. **Un objet peut filer vite** si la phrase dit une action ; la caméra, elle, reste calme.

## 4. Les raccords

Avant de dessiner, écrire pour chaque coupe **ce qui la traverse**. Si rien ne la traverse, changer d'idée. Choisir dans cet ordre :

1. **Elle reste, le monde change.** Le personnage garde sa place et son pas ; autour, les arbres rentrent en terre, le soleil devient un mur éclairé, le chemin devient la lumière au sol. (19 à 26)
2. **Un seul voyage.** Plusieurs plans dans un même mouvement : on avance, on survole, on entre dans le miroir. (2 à 4, 8 à 11)
3. **On lève ou on baisse les yeux** : un panoramique vertical vers le lieu suivant. (14 → 15, 26 → 27, 27 → 28)
4. **Une forme devient une autre** au même endroit, à la même taille : la lune et l'étoile, le drap et le miroir. (13 → 14, 28 → 29)
5. **On traverse une ouverture** déjà présente dans l'image. (11 → 12, 15 → 16)

**Jamais** : un noir, même d'une demi-seconde, sauf s'il est le sens de la phrase (livre 10 : la bougie soufflée) ; deux images en fondu, surtout deux silhouettes ; un voile, un nuage ou un tronc qui cache le changement ; un zoom de côté ; des calques qui glissent en bloc ; un cadre qui change de taille ou d'épaisseur ; un personnage qui surgit.

Une planche validée n'est pas une prison : si le raccord est meilleur en la recomposant, la recomposer et le dire.

## 5. Les personnages

1. **Une silhouette noire, un filet de lumière d'un seul côté.** Pas de visage, pas de plis dessinés, presque jamais de mains. Un signe la nomme : robe, képi, casquette.
2. **Un seul dessin pour tout l'épisode**, construit une fois, sur un squelette, avant d'animer : debout, marchant, se tournant, assis. L'essayer sur une feuille de contrôle, puis seulement dans le décor.
3. **La marche, le demi-tour, s'asseoir : toujours `outils/marche.py`.** Le corps ne se déforme pas, il s'articule.
4. **Suivie sur plusieurs plans, elle ne marche qu'une fois** : une seule fonction du temps pour sa place, sa taille et son pas.
5. **Ses pieds et le sol sont dans la même perspective.** Elle avance de la longueur de ses pas, ni plus ni moins, et tout décor qui change d'échelle change autour de ses pieds. Sinon elle glisse.
6. **À l'échelle** : la mesurer à la porte, au lit, à l'arbre voisin.
7. **Le narrateur n'a pas besoin d'être vu** : on regarde par ses yeux. Un second rôle est déjà là quand on arrive.

## 6. Ce qui change d'un livre à l'autre

| Toujours pareil | Propre à chaque livre |
| --- | --- |
| la lumière qui traverse, le cadre sombre, le centre | ce qu'elle traverse, et ses lieux |
| les aplats, la richesse de la matière | les deux couleurs, la matière dominante (herbe, neige, eau, pierre, tôle) |
| le mouvement lent et continu, les cinq raccords | l'objet ou l'être qui traverse l'épisode |
| la silhouette au filet de lumière, la marche | le costume, l'époque, le pays |

**Reprendre la mécanique, jamais le dessin.** Ni la forêt, ni l'église, ni la robe de Gary dans un autre livre. À la fin, onze miniatures côte à côte doivent se ressembler comme une collection, pas comme des copies.

Avant le découpage, écrire dans la fiche du livre, en cinq lignes, sa **transposition** : la lumière et ce qu'elle traverse ; les deux couleurs et l'accent ; la matière dominante ; cinq ou six lieux ; ce qui traverse l'épisode. La faire valider : c'est la décision qui évite le plus de corrections.

## 7. Où reprendre la mécanique

Dans `livres/11-gary-les-cerfs-volants/affiche/`, sauf mention.

| Besoin | Fonction |
| --- | --- |
| couches et caméra | `COU`, `Pile`, `pano` (`anim.py`) |
| marcher, se tourner, s'asseoir | `en_marche`, `de_dos`, `demi_tour`, `s_asseoir` (`outils/marche.py`) |
| une silhouette qui respire, change d'âge ou s'assoit | `vivre`, `lila_age` (`commun.py`) |
| un chemin sans fin, à la vitesse du pas | `foret`, `rangee`, `chemin_fait`, `cam` (`anim.py`) |
| survoler un paysage posé à ses vraies distances | `pose8`, `plante`, `champs8` (`suite.py`) |
| herbe, feuillages, pied des maisons | `prairie` (`planches.py`), `touffu`, `buisson`, `pied8` (`suite.py`) |
| faire pousser, éclore, assembler | `pousse`, `eclore`, `grossir`, `assembler` (`planches.py`) |
| un décor calé sous les pieds | `au_sol`, dans `rue` (`anim.py`) |
