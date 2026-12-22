# Ancien style : la maquette riso main levée

**Ne pas utiliser pour dessiner.** Sert seulement à comprendre les livres 01, 02, 03, 05 et 06 tant qu'ils ne sont pas refaits. La direction en vigueur est dans [style.md](style.md).

## Style v2 « affiche » — la règle pour tout dessin

**Chaque planche est une affiche** : belle d'abord, ni cheap, ni brouillon, ni trop simplifiée. Composer chaque plan à
partir des règles ci-dessous, jamais en recopiant une image de référence (recopier produit des incohérences).

| Élément | Règle | Dans le moteur |
| --- | --- | --- |
| Finition | Traits nets, sans tremblé sur les sujets ; grain fin régulier sur toute l'image | `use_finish("propre")`, `toile()` |
| Trait | 3 épaisseurs : sujet, objets, décor, proportionnées à la taille | `LW`, `Figure.lw()`, `forme()`, `trait()` |
| Personnage de dos ou de profil | Silhouette noire lisse, sans visage ; un détail suffit (chapeau, mèche) ; geste en lignes blanches intérieures ; double de couleur décalé régulier | `lisse()`, `Figure(...).draw(p, "ombre")` |
| Personnage de face | Tête de face travaillée, avec du caractère (rides, bajoues, sourcils, pilosité, accessoires). Chaque livre compose ses têtes (époque, pays, couverture) : jamais la même tête d'un livre à l'autre. Bouche et yeux lisibles en vignette | `visage(**fiche)` + traits de caractère par-dessus |
| Corps de face | Le moins possible en entier : cadrage à la taille, meuble ou tribune devant. Tête d'abord, vêtement par-dessus : une seule encolure, aucun trait qui se superpose. Manches amples, rabats, drapés | `Figure(head=False)`, `drape()` |
| Décor | Très détaillé et organisé : motifs, moulures, objets ; une trame par objet. Volume : reflet blanc, trame en dégradé côté ombre, ombre portée de couleur | `reflet()`, `ombre_trame()`, `ombre_couleur()`, `boite()`, `livre_ouvert()` |
| Décor vivant | 1 à 3 éléments animés sur leur propre calque (ventilateur, foule qui frémit, poussière, flamme, rideau, fumée) : le décor n'est jamais 100 % figé | une fonction par calque, une graine ou un angle par image |
| Sujet mobile | Sans liseré blanc. Détacher par la lumière, une ombre douce ou un trait d’encre local. Garder le blanc des reflets, du papier et des détails intérieurs. | `sticker_doc()`, `reperage()` |
| Lumière | Une seule source par plan ; ombres et taches en découlent (une fenêtre projetée garde ses croisillons, dans l'axe). Chaque objet est posé sur quelque chose | `lumiere()`, `ombre_portee()` |
| Nuit | Masses d'encre superposées, lumière en papier nu ; ou noir + quelques tailles blanches longues, espacées, dans le même sens. Jamais de réseau dense de traits blancs (effet tableau noir) | `ink()`, `dot_ramp()`, `Reserve`, `tailles()` |
| Composition | Contraste d'échelle bienvenu : un grand objet coupé par le cadre, ou de minuscules silhouettes dans un grand espace | — |

**Réglages**

- **Deux finitions dans un même plan** : le décor en finition riso (`R.use_finish("brouillon")` avant de construire le
  décor : tracés `lisse()`/`forme()` légèrement tremblés, jamais de ligne à la règle, couleur décalée sous le trait,
  encre irrégulière ; `doc(..., wob=3 à 4)`) + `toile(0.4)` et `gaufrage(0.55)` en dernier ; puis `R.use_finish("propre")`
  et `R.STK_R = 10` pour les personnages, les objets clés et la table.
- **Le mouvement au cas par cas** (pas une règle universelle) : un sticker ne bouge que si ça sert le plan,
  et discrètement (`sticker_doc(body, seed, k=k, n=N, pivot=(x, y))`, amplitude par défaut 0,35 ≈ 1 px et ±0,3°).
  Ce qui doit se voir, ce sont les éléments animés du décor qui portent le sens (flamme, lueur, ombres au mur,
  brume, ventilateurs, foule).
- **Rythme des cadrages** — Lire les plans voisins, y compris les derniers du lot précédent. Réserver la face aux réactions décisives. Après une série de portraits, raconter le geste par les mains, un objet, une vue subjective, un profil ou des traces. Répartir les quatre ou cinq visages de face souhaités sur l’ensemble de l’épisode, en comptant les plans conservés. Une répétition doit avoir une raison narrative. Laisser voir le décor autour des épaules.
- **Ombre et silhouette** — Construire les deux depuis la même pose et le même instant. Vérifier appuis, direction, occultation et cadence au début, au milieu et à la fin. Une ombre peut s’allonger selon la lumière. Si la silhouette détonne, garder les traces seules ou changer le cadrage.
- **Matière** — Texturer aussi les vêtements, le mobilier et les grands aplats. Distinguer les matières par la trame, garder nets les yeux et les contours.
- **Contraste d’échelle** — Une figure en pied reste petite et entière dans un grand décor.
  Un bras levé se fait dans la `Figure` (pose, `bras_p`), jamais en pièce ajoutée : sinon le raccord se voit.
- **Recette « deux profils découpés »** (scène intime à deux) : deux silhouettes noires de profil face à face, bustes
  coupés par une table et pas trop grands (le mur respire), la lumière entre eux et plus basse que les visages, leurs
  ombres immenses qui montent sur le mur et vacillent avec elle.
- **Les traces plutôt que le corps** : quand un personnage en mouvement ne tient pas (course, chute, fuite), on ne le
  dessine pas : on montre ses traces — son ombre portée qui court (`ombre_portee()` d'une `Figure`, animée), un bout de
  vêtement qui disparaît derrière un chambranle, les objets qu'il abandonne (ex. le chef qui a déjà passé la porte).
- **Action violente entre deux personnages** — Suggérer le geste à distance, avec
  ouvert et franc (bras tendu vers l'autre, sans contact rapproché), l'émotion portée par des traits d'éclat et des lignes
  cinétiques (`motion_lines()`, rayons autour de la tête). Jamais de corps collés (se lit comme une étreinte), ni de gros
  plan sur un poing (forme ambiguë).

## Dessin et rendu

- Plaque de 1080 × 1360 sous le bandeau. Remplir les bords, y compris pendant une rotation. Laisser les sujets importants hors de la colonne de boutons. Repère de lisibilité pour un visage ou un objet clé, environ 15 % de la largeur. Dans une pièce, viser cinq ou six détails ancrés dans le décor.
- Une silhouette continue pour les pièces attachées, sans trait de jonction. Le décalage d’encre reste régulier, sans brouiller le bord. Regrouper les doigts, dégager le pouce. Garder murs, sol et textes intégrés au décor. Les plans muets ont leurs propres images texturées avec une onomatopée ou un signe de silence.
- Initialiser la palette avant les calques. Suivre `outils/moteur.md` pour le rendu. Chercher les dessins propres à l’épisode dans `livres/<slug>/`.

## Textes sur l'image (sous-titres, miniature)

Jamais de texte blanc détouré posé directement sur le dessin : sur une planche chargée, il se confond avec les
tailles claires. Tout texte à l'écran est posé sur une **bande de papier** crème (#fffdf7), texte noir, avec l'ombre
décalée de l’encre 1 du livre et légèrement inclinée (−1,5 à −2°).
Sous-titres : mot à mot, le mot en cours mis en valeur selon `col.st`, les mots à venir atténués. Même règle au
montage final.

Une seule couche de texte à la fois : dans la vidéo, seulement les sous-titres (l'accroche ne sert qu'à la miniature,
voir [script.md](script.md)).
Les sous-titres sont en bas par défaut ; un plan peut les passer en haut ou s'en passer (« sans ») quand le dessin
porte déjà du texte. Au dessin, alléger légèrement la zone qui les recevra, sans la vider : le détail fait le charme
des planches, on enlève seulement le petit détail qui se battrait avec le texte.

## Animation et raccords

- **Frémissement** — Réserver `loop` aux cycles sans saut visible. Pour une texture vivante, 3 à 5 variantes à 8 images/s suffisent. Garder stables les motifs fixes et les contours du visage.
- **Geste unique** — Pour une entrée, une ouverture ou une réaction, choisir `once`. Partir de 8 images par seconde de montage réel et ajuster à la vitesse du geste. Utiliser `once_seeds(n)` pour les graines. Vérifier le dernier tiers après calage. Si l’action finit tôt, prolonger un mouvement secondaire motivé ou assumer une pause voulue.
- **Gestes liés** — Déduire le geste secondaire du geste principal. Le sourcil suit légèrement la paupière puis se stabilise. La tête accompagne l’archet. Pour une porte, fixer les gonds et masquer le personnage et son ombre jusqu’à leur apparition. Décaler les réactions d’un groupe et séparer les traits d’impact.
- **Raccord** — Comparer la dernière image et la première suivante à taille égale, zoom et transition compris. Réutiliser le dessin, le pivot, l’échelle, l’orientation et le grain du sujet continu. Une image commune à la coupe est possible. Chaque plan garde ses fichiers et fait avancer l’action.
- **Matière** — Comparer aussi les plans conservés au reste du lot. Sur un lit ou un vêtement trop lisse, renforcer la trame localement en préservant les contours. Réutiliser les calques fixes et ne recalculer que les éléments mobiles.

## Repérage et mouvement

Appliquer `riso.reperage` à quelques aplats fermés. À 1080 px, contour noir de 7 px, C1 décalée de (+12, −7), C2 de (−9, +6). Garder chaque décalage stable dans le temps. Atténuer sur les traits fins et ne pas doubler un effet existant. Préserver la lisibilité des yeux et du texte.

Faire vivre les ombres et la lumière sans imposer de silhouette à la composition. Contrôler les mouvements extrêmes, les raccords et les bords. Éviter les boucles courtes répétées et les fins figées.
