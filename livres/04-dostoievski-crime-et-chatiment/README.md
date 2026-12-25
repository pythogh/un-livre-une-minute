# Livre 04 · Crime et Châtiment

Le lecteur en ligne montre la version en affiches, animée d'un bout à l'autre : 33 plans, 1 310 images, 88 secondes, calés sur la voix. Statut : validé dans l'ensemble le 22 décembre 2026 ; l'artiste donnera quelques dernières retouches et publiera ses réglages d'image.

Aussi dans ce dossier : [raccords](raccords.md) · [refus](refus.md).

## Recomposition (21 décembre 2026)

Une image fixe par plan dans `recomposition/planches/`. Les anciens plans 26 et 27 sont dédoublés. Dans les scripts et cette fiche : 26a, 26b, 27a, 27b, 28 à 31 ; dans le lecteur : 26, 27, 28, 29, 30 à 33.

- **Règle.** De grandes masses, une idée par image, deux ou trois couleurs, presque pas de contour. Écarter tout ce qui
  fait illustration au trait ou vectoriel. Aucun portrait de face : ombre, silhouette ou trace.
- **Matière.** Réglée dans le volet « Image » du lecteur (gaufrage, grain) et « Impression » (trame, bavure, contours vivants) ; départ dans l'objet `fx` de l'entrée du livre. Seul le foulage des bords est gravé dans les images (`matiere.py`). `imprimee()` donne un tirage complet hors du lecteur.
- **Éléments récurrents.** `recomposition/personnages.py` : bicorne, étudiant de dos et de profil. Un seul dessin pour tout l'épisode.
- **Mouvement.** Aucun personnage ne glisse : au 09 il ne marche pas : il était là depuis le début, immobile ; au 29 ils marchent à pas lents, avec leurs traces dans la neige.
- **Lisible sans le roman.** L'image doit se comprendre avec la phrase entendue. Au 22, le papillon de Porphyre a été écarté pour cette raison.
- **Pas de fondu entre deux images.** L'élément du raccord est la seule matière commune ; le reste sort, est couvert ou s'ouvre à partir de lui.
- **Corps.** Au 27b, `corps.py` : squelette à longueurs fixes, genoux et coudes calculés. Ne pas déformer une silhouette en une autre.
- **Coupes.** Les images suivent les coupes automatiques du lecteur. Après une coupe déplacée ou une voix changée, relancer `storyboard.py`.
- **L'homme.** Un seul dessin dans tout l'épisode, celui du 05 et du 31 : `profil()`. Au 07 aussi ; le bicorne est centré sur son crâne, bord au-dessus du sourcil.
- **Bandeau rouge.** Du 07 au 08, il passe toujours devant lui, sur le cou, sous le chapeau ; il devient l'écharpe de la vieille.
- **Plan 12.** Un long couloir dans la pénombre (lambris, papier peint, main courante, poutres), la porte tout au bout, un fil de lumière sur son bord. Il dure jusqu'à 33,45 s, sous le début du 13 : la sonnette tinte d'abord au loin, toute petite, puis on va jusqu'à elle. Tout est à l'échelle : la porte fait neuf fois la sonnette. `escalier.py`.
- **Plan 18.** Le panier tombe jusqu'au sol, rebondit une fois et se couche ; le mur rouge glisse et découvre la ville du 19, sans fondu.
- **Plan 29.** La Sibérie, vue de très loin : une plaine blanche presque vide, le camp minuscule à l'horizon (pieux, mirador à droite), deux silhouettes de quelques millimètres et la ligne de leurs traces.
- **Plan 27a.** Tête nue : c'est le même homme qu'au 27b ; il se tourne avant de s'agenouiller.
- **Plan 03.** La même ombre qu'au 02 devient les barreaux d'une prison, couchés devant lui ; puis la grille se lève. Il porte sa prison avec lui. `ombre.py`.
- **Plan 30.** Un soleil immense, un fleuve gravé comme la Neva, eux deux tout petits ; il tombe à genoux sur « il pleure ». Sur l'autre rive, la steppe et quelques tentes de nomades, comme dans l'épilogue.
- **Plan 02.** Il tourne le dos à l'or, son ombre est une hache. Pièces : roubles frappés, en piles ; derrière, le coffre de l'usurière et des gages (perles, montre). Au loin, dans la brume, la ville du 04.
- **Plans 09 et 10.** Il est dans la rue, la nuit, en bas de chez la vieille ; une seule fenêtre est allumée, la sienne. Dans le silence, on s'approche jusqu'au noir de son manteau : la réponse est dedans. `rue.py`.
- **Plan 24.** Un travelling avant lent et continu, qui accélère vers la lune pour le raccord 24 → 25.

| Script | Rôle |
| --- | --- |
| `affiches.py` | 02, 09, 11, 12, 16, 17 |
| `affiches2.py` | 18, 20, 23, 26a, 26b (ses 27a et 27b sont écartés) |
| `affiches3.py` | 27a, 27b |
| `harmonise.py` | 07, 25, 26a, 31 |
| `anim_1_3.py`, `piece3d.py` | plans 1 à 3 animés, raccords compris |
| `ombre.py` | l'or, la hache et la grille, 02 et 03 |
| `rue.py` | l'immeuble et la rue, 09 et 10 |
| `escalier.py` | le couloir du 12 |
| `anim_4_10.py` | plans 4 à 10 animés, raccords compris (demande aussi svgelements et shapely) |
| `anim_11_20.py` | plans 11 à 20 animés, raccords compris |
| `anim_21_31.py` | plans 21 à 31 animés, raccords compris (utilise `essais/raccords_prototypes.py`) |
| `storyboard.py` | découpe la séquence selon la voix ; met à jour les images du lecteur, l'entrée du livre et les mots alignés |
| `corps.py` | le corps articulé du 27b |
| `planches.py` | outils de dessin communs ; ses compositions sont écartées |

Depuis la racine, avec Pillow, NumPy, OpenCV et resvg-py : `PYTHONPATH=outils python3 livres/04-dostoievski-crime-et-chatiment/recomposition/affiches.py`.
Les fixes sortent sans matière dans `out/crime-affiches`.

## Direction artistique

Affiche en rouge, ocre et noir, sans liseré blanc. Préserver la silhouette, le bicorne et la hache entre les plans. Sur le 06, raccorder les deux parties de l’ombre. Sur le 08, maintenir le corps derrière le rebord.

## Reproduction

Depuis la racine, avec Pillow, NumPy, OpenCV, resvg-py, svgelements et shapely (`R=livres/04-dostoievski-crime-et-chatiment/recomposition`) :

```
for a in anim_1_3 anim_4_10 anim_11_20 anim_21_31; do PYTHONPATH=outils python3 $R/$a.py; done
python3 $R/storyboard.py
```

La voix et le texte restent inchangés. Les plans jouent une fois sur leur durée effective. Traduction de référence de 1884, Derély.

**Lecture continue.** Dans `index.html`, l'entrée `crime` porte `"continu": 1` : les images sont lues à 15 i/s en temps absolu de la voix et traversent les coupes. Sans cela, le lecteur retient la dernière image de chaque carte 0,1 s, puis saute.

**La marche** de cet épisode (`marcheur`) est validée ; elle est devenue la marche commune de la série, `outils/marche.py`.

**Bruitages.** Choisis par l'artiste : un battement de cœur dans le silence du 10, le coup du 18 (calé sur la hache, 40,75 s), le miroir qui se brise au 26, le vent du 31 (il part sous la fin du 30). Déjà là : 12, 13, 14, 16. Proposés et non retenus : serrure 3, clapotis 4 et 32, mouche 5, pion 6, pas 19, horloge 21, porte 23, cloche 29, plume 30.

## Refonte « la lumière traverse », en cours (24 décembre 2026)

Référence : le livre 11, en rouge. L'épisode en ligne reste la version actuelle ; voix, minutage et bruitages sont conservés.

- **Étape 1, à valider par l'artiste** : six scènes clés fixes, `pistes-lumiere/scenes-cles.jpg` (1, 4, 12, 25, 29, 31). **Étape 2** : les 33 planches fixes. **Étape 3** : l'animation, seulement après validation des planches.
- **Niveau de détail** : celui des planches 1 et 2 de `pistes-lumiere/`, qu'elle trouve juste : assez de détails, lisible d'un coup d'œil, ni vide ni chargé.
- **Palette** : rouge dominant, noir chaud, ocre et ivoire pour la lumière ; la Sibérie presque blanche, un seul soleil rouge.
- **Ouverture, plan 1** : l'idée plaît (25 décembre) : une seule fenêtre allumée, vue d'en face, les deux silhouettes derrière le rideau. `pistes-lumiere/ouverture-1b.jpg`.
- **Ouverture, plan 2** : « pourquoi pas », à retravailler légèrement (25 décembre) : il sort par la porte ouverte, tout l'or reste au premier plan. Déjà fait : tas plus bas et plus serré. `ouverture-2ac.jpg`.
- **Ouverture, plans 3 et 4, à valider** : `ouverture-d-choix.jpg`, et la suite conseillée dans `ouverture-d.jpg`. 3a (conseillée) : derrière les barreaux, c'est lui qui tient la clé. 3b : deux agents le cherchent ailleurs, il entre seul au commissariat. 4a (conseillée) : la ville sous le soleil, vue de sa fenêtre ouverte, carafe presque vide et fleur séchée. 4b : les promeneurs et leurs ombrelles sur le pont.
- **Niveau de détail de l'ouverture** : un cran en dessous des étagères et de l'or du deuxième essai, à la demande de l'artiste.
- **Couleur de l'ouverture** : une seule, de l'ivoire au presque noir en passant par la pêche, le vermillon et le carmin ; l'ocre est gardé pour l'or et les lampes. Si c'est validé, la 4 et les suivantes s'y accordent.
- **Raccords** : un rond de lumière à la même place et à la même taille du 1 au 4. La fenêtre devient la porte ; la porte devient la fenêtre, les barreaux descendent ; les barreaux s'en vont, la fenêtre s'ouvre. Du 4a au 5, on est déjà dans son réduit.
- **Refusé** : la balance dont la hache est le pied. L'ombre du 2 en forme de hache ne la convainc pas.
- **À prévoir** : si l'œil du 1 disparaît, l'éclat du 27 est à repenser.
- **Fabrication** : `ouverture_b.py 1`, `ouverture_c.py 2a`, `ouverture_d.py [3a 3b 4a 4b]` (avec les outils de `ouverture.py`), `planches.py` (outils communs et anciennes 1, 2), `scenes.py [numéros]` (4, 12, 25, 29, 31).
