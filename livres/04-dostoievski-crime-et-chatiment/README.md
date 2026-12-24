# Livre 04 · Crime et Châtiment

Le lecteur en ligne montre la version en affiches, animée d'un bout à l'autre : 33 plans, 1 310 images, 88 secondes, calés sur la voix. Statut : validé dans l'ensemble le 22 décembre 2026 ; l'artiste donnera quelques dernières retouches et publiera ses réglages d'image.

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
- **Plan 29.** La Sibérie, vue de très loin : une plaine blanche presque vide, le camp minuscule à l'horizon (pieux, mirador à droite), deux silhouettes de quelques millimètres et la ligne de leurs traces. Écarté : la version rapprochée, trop détaillée.
- **Plan 27a.** Tête nue : c'est le même homme qu'au 27b ; il se tourne avant de s'agenouiller.
- **Plan 03.** La même ombre qu'au 02 devient les barreaux d'une prison, couchés devant lui ; puis la grille se lève. Il porte sa prison avec lui. `ombre.py`. Écartés : le couloir, le policier de dos, les poings, les menottes, la cellule ouverte (changeait de lieu après le 02).
- **Plan 30.** Un soleil immense, un fleuve gravé comme la Neva, eux deux tout petits ; il tombe à genoux sur « il pleure ». Sur l'autre rive, la steppe et quelques tentes de nomades, comme dans l'épilogue. Écartés : le couple assis de dos, les grandes silhouettes, la larme.
- **Plan 02.** Il tourne le dos à l'or, son ombre est une hache. Pièces : roubles frappés, en piles ; derrière, le coffre de l'usurière et des gages (perles, montre). Au loin, dans la brume, la ville du 04. Écartés : la pièce et la hache, les traces, la balance, la pièce fendue, l'ampoule.
- **Plans 09 et 10.** Il est dans la rue, la nuit, en bas de chez la vieille ; une seule fenêtre est allumée, la sienne. Dans le silence, on s'approche jusqu'au noir de son manteau : la réponse est dedans. `rue.py`. Écartés : la place, la hache géante sous ses pieds, le fil devant le soleil rouge (James Bond), la hache plantée, le trou.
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

## Raccords

Méthode : `.agents/skills/un-livre-une-minute/references/raccords.md`.

| Coupe | Raccord | Retouches |
| --- | --- | --- |
| 1 → 2 | La hache du 01 noircit, s'abat et devient l'ombre d'un petit homme ; l'horizon descend | animé |
| 2 → 3 | Même image, il marche : le manche de la hache se divise en barreaux, le fer s'aplatit en traverse, la grille se lève | animé |
| 3 → 4 | On passe entre les barreaux ; le dernier barreau ralentit, reste au bord et devient le tronc, d'où sort le feuillage ; la traverse de la grille s'incline et devient la rive | animé |
| 4 → 5 | Élément fixe : le soleil reste et rougit ; la ville descend, les toits montent ; les oiseaux continuent | animé |
| 5 → 6 | Sens : on entre par la lucarne, la silhouette de l'étudiant devient l'ombre du roi quand le pion avance | animé |
| 6 → 7 | Même mur : la table et le pion sortent par le bas, l'ombre du roi devient l'étudiant, le bicorne tombe sur « Napoléon » | animé |
| 7 → 8 | Caméra : le mur était l'intérieur d'une fenêtre ; les autres s'éteignent, il choisit la sienne ; la bande rouge devient le col de la vieille | animé |
| 8 → 9 | Caméra : un recul depuis la fenêtre, dès la fin de la phrase du 08 ; tout l'immeuble apparaît, puis la rue, et lui, immobile, qui était là depuis le début | animé |
| 9 → 10 | Caméra : un seul travelling avant vers lui, commencé quand il se demande s'il en est capable ; son manteau remplit l'image de noir, il ne reste qu'un trait d'ocre | animé |
| 10 → 11 → 12 | Le trait d'ocre est le bord du manteau : il s'ouvre sur la doublure rouge et la hache pendue ; les pans se referment, puis le fil de la lame devient le fil de lumière de la porte, qui reste visible jusqu'au 14 | animé |
| 12 → 13 | Caméra : la sonnette tinte au bout du couloir, on va jusqu'à elle, sans coupe | animé |
| 13 → 14 | Caméra : un seul panoramique de la sonnette à la porte, arrêté exactement sur le cadre du 14 | animé |
| 15 → 16 | Mouvement : le coup part dans le mur, la lame arrive dans le plancher | animé |
| 16 → 17 | La fente s'ouvre sur la vraie pièce du 17 (papier peint et plinthe), qui s'éclaire ; la porte rouge s'assombrit autour et reste le cadre du 17 et du 18 | animé |
| 17 → 18 | Élément fixe : même mur, même rectangle, tout passe au rouge | animé |
| 18 → 19 | Même ombre : le manche de la hache devient le réverbère ; vue subjective de la course | animé |
| 19 → 20 | Caméra : la course passe derrière un mur et débouche sur la cour ; la pierre tombe et cache entièrement la pièce | animé |
| 20 → 21 | Noir, puis ses paupières s'ouvrent ; la fièvre trouble et dédouble la vue, elles retombent | animé |
| 21 → 22 | Noir : ses paupières se ferment ; une allumette éclaire le profil du juge, qui allume sa cigarette | animé |
| 22 → 23 | Une seule pièce, sans coupe : sur « ne l'arrête pas », une porte s'ouvre derrière l'homme assis, au cadre rouge comme celle du 03 ; il est libre de partir et il reste. La flamme devient la braise, la fumée monte | animé |
| 23 → 24 | La porte se referme, la lumière s'éteint ; la fumée s'enroule sur elle-même en anneau, l'anneau se remplit et c'est la lune ; la fenêtre s'ouvre autour d'elle | animé |
| 24 → 25 | Forme : la lune s'étire et devient le miroir, son mur s'ouvre à partir de son bord ; le chapeau monte avec la table, puis son reflet devient le bicorne sur « le droit » | animé |
| 25 → 26a | Travelling avant continu ; le miroir se fend, puis tombe en morceaux, le chapeau devant | animé |
| 26a → 26b | On plonge par le cadre vide jusqu'au parquet du 01 ; un éclat s'y plante sur « Non » : son œil s'ouvre et se ferme sur « tué » | animé |
| 26b → 27a | Noir court, dans le silence | animé |
| 27a → 27b | Dès « à tous », le soleil rouge grandit et remplit le ciel, la foule descend derrière l'horizon ; un soleil ocre se lève derrière elle, disque parfait du début à la fin, et le chemin de lumière, son reflet, se retire vers l'horizon ; l'homme grandit et tourne de face à profil devant lui, jusqu'à plier le genou | animé |
| 27b → 28 | Caméra et forme : la place descend, la feuille arrive derrière le soleil, qui rétrécit et devient le cachet de cire | animé |
| 28 → 29 | Caméra : on plonge dans un coin vierge de la feuille, ce blanc est la neige ; puis un seul recul, lent, découvre l'horizon et les rend minuscules | animé |
| 29 → 30 | Élément fixe : le soleil pâle rougit et grandit, la neige s'en va, le fleuve monte | animé |
| 30 → 31 | Forme : le paysage descend, la table monte ; le soleil, seul au milieu, rétrécit et se pose en cocarde sur le bicorne | animé |

## Reproduction

Depuis la racine, avec Pillow, NumPy, OpenCV, resvg-py, svgelements et shapely (`R=livres/04-dostoievski-crime-et-chatiment/recomposition`) :

```
for a in anim_1_3 anim_4_10 anim_11_20 anim_21_31; do PYTHONPATH=outils python3 $R/$a.py; done
python3 $R/storyboard.py
```

`animation.py`, le script historique et le dossier `valides` documentent la version précédente ; ne plus lancer `animation.py`, il écraserait les images du lecteur.

La voix et le texte restent inchangés. Les plans jouent une fois sur leur durée effective. Traduction de référence de 1884, Derély.

**Lecture continue.** Dans `index.html`, l'entrée `crime` porte `"continu": 1` : les images sont lues à 15 i/s en temps absolu de la voix et traversent les coupes. Sans cela, le lecteur retient la dernière image de chaque carte 0,1 s, puis saute.

**Refusé en relecture** : le lampadaire des plans 2 et 3 (inutile) ; un trapèze de lumière qui se déforme en soleil (forme de médiator) ; mélanger les contours de deux poses pour un geste (la nuque du 23) : `assis()` fait pivoter dos, nuque et tête.

**La marche** de cet épisode (`marcheur`) est validée ; elle est devenue la marche commune de la série, `outils/marche.py`.

**Bruitages.** Choisis par l'artiste : un battement de cœur dans le silence du 10, le coup du 18 (calé sur la hache, 40,75 s), le miroir qui se brise au 26, le vent du 31 (il part sous la fin du 30). Déjà là : 12, 13, 14, 16. Proposés et non retenus : serrure 3, clapotis 4 et 32, mouche 5, pion 6, pas 19, horloge 21, porte 23, cloche 29, plume 30.

## Refonte « la lumière traverse », en cours (24 décembre 2026)

Référence : le livre 11, en rouge. L'épisode en ligne reste la version actuelle ; voix, minutage et bruitages sont conservés.

- **Étape 1, à valider par l'artiste** : six scènes clés fixes, `pistes-lumiere/scenes-cles.jpg` (1, 4, 12, 25, 29, 31). **Étape 2** : les 33 planches fixes. **Étape 3** : l'animation, seulement après validation des planches.
- **Niveau de détail** : celui des planches 1 et 2 de `pistes-lumiere/`, qu'elle trouve juste : assez de détails, lisible d'un coup d'œil, ni vide ni chargé.
- **Palette** : rouge dominant, noir chaud, ocre et ivoire pour la lumière ; la Sibérie presque blanche, un seul soleil rouge.
- **Raccords** : simples. Du 1 au 2, on avance dans la serrure ; au 3, on la traverse.
- **Refusé** : la balance dont la hache est le pied. L'ombre du 2 en forme de hache ne la convainc pas.
- **À prévoir** : si l'œil du 1 disparaît, l'éclat du 27 est à repenser.
- **Fabrication** : `planches.py` (1, 2), `scenes.py [numéros]` (4, 12, 25, 29, 31).
