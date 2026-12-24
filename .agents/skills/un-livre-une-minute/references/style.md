# Style : l'affiche

Direction en vigueur pour tout nouveau dessin et tout nouveau livre. Regarder d'abord `outils/bibliotheque/affiches-kafka.jpg` (livre 01), `affiches-huxley.jpg` (livre 08) et `affiches-la-chute.jpg` (livre 09), les modèles validés. S'en inspirer pour le niveau (masses, lumière, détail, palette réduite), jamais pour recopier une composition. S'en inspirer pour le niveau et la logique, sans recopier ses compositions.

## Direction de référence : la lumière traverse (validée le 24 décembre 2026, livre 11)

L'artiste veut s'appuyer dessus pour les prochains livres. Regarder d'abord `outils/bibliotheque/affiches-gary.jpg`, surtout l'église (30), sa préférée, puis le salon (1, 2) et les étoiles (14). Le reste de la planche attend encore sa relecture. En cas de désaccord avec une règle plus bas, celle-ci l'emporte.

- **Une seule lumière, et elle traverse quelque chose** : rideau de perles, vitrail, papier tendu, feuillage, volets, planches, âtre. Elle tombe au sol jusqu'à nous, en carreaux, pavés, taches ou couleurs.
- **Un point de fuite au centre**, vers cette lumière. Le cadre est sombre : murs, troncs, foule ou porche en masses presque noires.
- **Une figure minuscule** dans l'axe, à contre-jour, avec une longue ombre qui vient vers nous.
- **Le détail est là où la lumière touche** : un filet clair sur chaque épaule, chaque arête, chaque flacon. Ailleurs, le noir reste habité, à peine.
- **Aplats découpés, sans dégradé** : la lueur est faite d'anneaux superposés, le rai d'un aplat transparent.
- **Chaque livre trouve sa matière traversée et ses lieux** : ne pas recopier l'église, le damier ou la rue de Gary. Reprendre la mécanique (`livres/11-gary-les-cerfs-volants/affiche/lumiere.py` et `planches.py`), jamais les compositions.
- **Varier** : pas plus de deux plans de suite avec la même fuite centrale. Intercaler un très gros plan, une vue à travers, un mur, un ciel.

## La règle

**Chaque plan est une affiche** : de grandes masses, une seule idée, deux ou trois couleurs avec le noir et le papier, presque pas de contour. On doit la comprendre en une seconde, en petit, avec la phrase qu'on entend.

| Oui | Non |
| --- | --- |
| Aplats francs, contraste d'échelle, grands vides | Illustration au trait, dessin vectoriel, effet PowerPoint |
| Silhouette, ombre, dos, main, trace, objet | Portrait de face, visage expressif, personnage détaillé au centre |
| Une source de lumière, une diagonale d'ombre qui compose l'image | Décor rempli de petits objets, motifs partout |
| Détail rare et placé (un liseré, une cocarde, une fenêtre allumée) | Liseré blanc de sticker, contour noir régulier autour de tout |
| Point de vue fort : contre-plongée, vue subjective, très gros plan, minuscule dans le vide | Même cadrage deux plans de suite |

- **Privilégier les cadrages qui donnent de la profondeur**, dès que la phrase s'y prête : vue subjective (on voit ce que voit le personnage : la route depuis la voiture, le pont où l'on marche), grands volumes avec une belle hauteur sous plafond, longs points de fuite (nef, couloir, allée, pont), un fond lumineux (vitrail, porte, disque) vers lequel tout converge. Ce sont les planches qui rendent le mieux. Ne pas en faire un tic : au moins trois ou quatre par épisode, jamais deux identiques de suite. Modèles : livre 09, plans 3 et 7 (le pont, la voiture) ; livre 08, plans 26, 27 et 31 (la nef aux vitraux, la lumière au bout).
- **Personnages implicites au maximum.** Un œil ou une main en très gros plan reste possible s'il porte l'idée.
- **Lisible sans avoir lu le livre.** Une métaphore qui demande une explication est à refaire. Si la phrase nomme quelqu'un, l'image le montre ou le fait sentir au même moment. (Livre 04, plan 22 : un papillon autour d'une flamme, tiré du roman, a été remplacé par une porte ouverte.)
- **Un élément récurrent n'a qu'un seul dessin** dans tout l'épisode (chapeau, silhouette, papier peint, objet). Modifié une fois, il l'est partout.
- **Palette du livre** : les deux encres `col.or` et `col.gr`, leurs versions foncées, un papier clair, un noir chaud. Le livre se reconnaît à sa palette et à ses objets ; la chaîne, à la direction.
- **Partir de la phrase**, jamais d'une ancienne planche.
- **Un personnage est montré en entier, de profil et bien proportionné, ou pas du tout.** Un morceau de corps isolé (pieds, bras coupé, vue d'en haut) se lit mal ; préférer alors un objet.
- **Le décor est un vrai lieu.** Une porte garde partout sa taille, sa serrure à hauteur de main et son sens d'ouverture, inversé quand on passe de l'autre côté. Mesurer chaque silhouette à la porte ou au meuble voisin. Contrôler ces points à chaque plan.
- **Le sujet important est assez grand** pour se voir sur un téléphone.
- **Une couleur par camp** quand le livre s'y prête : chez Kafka, le vert pour Gregor, l'orange pour les autres.
- **Le costume suit le personnage.** Un soldat garde son uniforme dans tous les plans où il est soldat, vu de près, de loin ou de dos. Vérifier chaque plan un par un.
- **Un décor habité.** Trois à cinq détails justes par décor (enseigne, meuble, objet d'époque, végétation), placés loin du sujet. Ni décor vide, ni accumulation.
- **La perspective vient du calcul, le rendu reste une affiche.** Un objet qui s'ouvre ou qui bouge peut être construit en 3D pour que ses plis et ses proportions soient justes (`livres/07-orwell-1984/affiche/volume.py`), mais il est peint en aplats francs, avec un bord un peu irrégulier, des hachures et une ombre nette. Dégradés métalliques, tubes brillants, objet lisse et parfait : refusés, c'est du jeu vidéo. En cas de doute, le dessiner à plat, vu d'en haut ou de face. (Livre 07, plans 8 et 24.)
- **« Trop PowerPoint » parle de composition, jamais de technique.** La réponse n'est pas la 3D : un épisode entier en volume a été refusé, « ce n'est pas du tout notre direction artistique ». Rester en aplats et recomposer : une seule grande masse sombre, une seule lumière franche (disque, porte, fenêtre), un écart d'échelle fort, un premier plan qui cadre. Avant de dessiner, regarder les planches de deux livres validés. (Livre 08.)
- **Test avant de montrer une planche** : est-ce que des formes propres sont posées au centre d'un fond uni, toutes aussi claires ? Si oui, c'est du PowerPoint. Y remédier par : un fond presque noir mais habité (rayures, planches, fenêtres éteintes, traits, à peine plus clairs que lui) ; une lumière en faisceau transparent qui traverse tout, objets compris ; un ou deux coins mangés par l'ombre ; un sujet décentré ; des premiers plans assombris. Mettre la planche à côté de Kafka et de *La Chute* avant de l'envoyer. (Livre 08.)
- **Un héros en silhouette a un costume qui le nomme** (manteau, chapeau, écharpe) et un filet de lumière ; jamais un bonhomme découpé. **Aucun trait pour les plis, les coutures ou les mèches** : c'est laid et ça sort de la série. Le regarder en taille réelle dans chaque pose. (Livre 08.)
- **Un aplat qui glisse pour changer d'image est un volet de PowerPoint** : préférer la lumière qui baisse, un recul, un même lieu. (Livre 08.)
- **Un liseré de lumière se calcule sur la forme** (la forme moins la même forme décalée) : une bande posée à la main ressemble à une écharpe. (Livre 07, plan 3.)
- **Une tête de dos a une nuque, des oreilles et un col** ; jamais un ovale posé sur les épaules.
- **Une silhouette qui en devient une autre arrive exactement sur le contour du dessin suivant**, sans fondu ni détail qui apparaît après. (Livre 07, plan 27.)
- **Un bras qui se lève pivote à l'épaule puis au coude** ; il ne s'allonge pas.
- **Une lumière qui déborde est une lueur douce**, jamais un halo de gros points autour d'une fenêtre ou d'un écran ; vérifier aussi en zoom, où la trame grossit. (Livre 07, plans 2 et 33.)
- **La 3D sert l'objet, pas le trajet** : pas de caméra qui vole d'une vue large jusqu'à un objet. Changer de cadre par le noir ou par une masse qui passe, puis montrer l'objet composé en gros plan. (Livre 07, plan 8.)
- **Un texte sur un papier qui bouge plie avec le papier.** (Livre 07, plan 12.)
- **Quand un déplacement de personnage ne tient pas, il ne bouge plus : c'est la caméra qui avance** et le dépasse. (Livre 07, plan 24.)
- **Une porte a une épaisseur.** Panneaux en relief, chant, poignée en volume, profondeur derrière elle : jamais une feuille à plat qui pivote.
- **Deux personnages côte à côte ne se ressemblent pas** : couleur, coiffe et carrure différentes, et pas d'ombre géante à côté. Deux silhouettes voisines se lisent comme un seul homme dédoublé. (Livre 09, plan 7.)
- **Le même niveau de détail partout.** Ville, ponts, réverbères et ciel sortent des mêmes fonctions dans tout l'épisode ; un plan plus nu que ses voisins se voit. (Livre 09, plans 1, 3, 31, 32.)
- **Chaque forme se nomme au premier regard.** Un disque blanc seul ou une barre de couleur ne disent rien : montrer d'où vient la lumière (rideau et faisceau, parapet et réverbère). (Livre 09, plans 10, 18.)
- **Une lumière qui s'éteint passe par la rouille**, jamais par un gris né de la transparence. (Livre 09.)
- **Le chapeau tient sur la tête** : il pivote d'un degré ou deux, jamais plus, et ne glisse pas. Il ne quitte la tête que dans la main. (Livre 09, plan 10.)
- **Un véhicule se construit en volume, et se rend en aplats** : surfaces bombées, vraie perspective, mais trois tons aux bords nets, une bonne part de noir, le crème pour une ou deux lignes. En dégradés et tout en détails, il paraît sorti d'un autre livre ; en silhouette à contour, il fait diaporama. (Livre 09, plan 7 : `berline`, à l'essai.)
- **Un détail ne s'éteint jamais d'une image à l'autre** : filet de lumière, couture ou ruban se fondent peu à peu dans la couleur du corps quand la caméra approche. (Livre 09, plan 6.)
- **L'eau se montre dans un lieu** : une berge, un pont, un réverbère, l'horizon. Des ronds concentriques vus d'en haut font schéma. (Livre 09, plan 18.)
- **Pas de gris moyen fade.** Un gris est un charbon franc ou un crème chaud, avec un vrai contraste entre les deux. (Livre 09.)
- **Rien ne flotte.** Un objet posé, vissé ou pendu montre son support et son attache.
- **Les mots dessinés** (enseigne, fronton) utilisent une vraie police convertie en tracés, jamais des lettres bricolées.
- **Simple et souple plutôt que géométrique.** Pour une scène à deux, éviter les corps de profil aux membres pliés et l'accumulation de meubles et de barreaux : deux dos en courbes douces, un seul décor fort. (Livre 06, plan 14 : au bord du lit, devant la fenêtre.)
- **Jamais une scène posée de face.** Un décor en élévation avec des personnages de profil devant, c'est l'effet PowerPoint. Chercher la perspective, la vue subjective, l'objet au premier plan et la silhouette au loin, et oser de grands noirs. (Livre 09 : deux silhouettes de profil sur un pont, refusées ; le pont en vue subjective, puis le parapluie seul au premier plan.)
- **Pas d'empilement de barres horizontales** : marches, bandes d'eau, rayures qui remplissent le cadre. (Livre 09, plan 5.)
- **Une scène avant une métaphore.** Pour un lieu ou un métier, montrer le lieu ou le métier : New York se reconnaît à ses immeubles, pas à une idée sur l'argent.
- **Violence hors champ**, sans sang : l'ombre, l'objet, la conséquence.

## Matière

Les images sont livrées **sans grain ni gaufrage**. L'artiste règle tout dans le volet « Image » du lecteur, livre par livre, puis publie : matière (gaufrage, grain) et impression (trame, bavure, contours vivants). Ne rien graver dans les dessins, sauf le foulage posé par `outils/affiche.py`. Écarter les effets qui se posent par-dessus comme un calque (usure, plis) : ils font cheap.

L'impression sépare l'image selon `col.or`, `col.gr` et le noir : garder des aplats proches de ces encres, et des traits d'au moins 5 px à 1080.

## Mouvement

- 15 images par seconde, calées sur les mots de la voix. Chaque plan vit : une image presque figée reçoit au moins un travelling lent et continu, raccords compris. Personne n'attend immobile : on marche, on respire, on se retourne. Vérifier avec `python3 outils/scene.py out/<dossier>`.
- Mouvements naturels : personne ne glisse ni ne traverse l'image trop vite. Un personnage lointain reste en place, son ombre bouge.
- Une ombre au sol reste accrochée aux pieds et au sol : si la caméra avance, les deux bougent ensemble. (Livre 09, plan 3.)
- En marche, le pied posé ne glisse pas : il recule sous le corps à la vitesse de l'avancée, et c'est l'autre pied qui se lève vers l'avant. Sinon le personnage fait du « moonwalk ».
- Un geste du corps se fait avec `outils/corps.py` (articulations, appuis fixes), jamais en déformant une silhouette.
- Les oiseaux battent des ailes : `oiseaux()` de `outils/affiche.py`.
- Pas d'effet sans raison : ni flash, ni halo, ni ondulation.
- Les raccords suivent [raccords.md](raccords.md) : transformer, jamais superposer.

## Texte à l'écran

Sous-titres et accroche sont posés par le lecteur sur une bande de papier. Laisser respirer la zone du bas (ou du haut si `st` vaut `haut`), sans texte dessiné dans l'image, sauf inscription qui a un sens.

## Outils

`outils/affiche.py` : dessin SVG, rythme (`rampe`, `sort`, `douce`, `amorti`, `zoom`), transformation de formes (`bez`, `contour`, `mix`), rendu et planche contact. `outils/corps.py` : corps articulé. `outils/scene.py` : bras et jambes, marche, chute d'objet, décor qui pivote, contrôle des images figées, aperçu vidéo avec la voix. `outils/decoupe.py` : passage dans le lecteur. Exemples complets : `livres/01-kafka-la-metamorphose/affiche/` et `livres/04-dostoievski-crime-et-chatiment/recomposition/`. Reprendre la mécanique, pas les personnages : chaque livre a les siens.
- **Personne ne glisse.** Un personnage qui se déplace marche : un pied se lève pendant que l'autre porte, le corps monte, descend et se balance, et la longueur des pas suit la distance parcourue. Sinon, il reste immobile et c'est la caméra qui bouge. En groupe et de dos, la marche paraît vite mécanique : préférer l'attente et la caméra. (Livre 08, plans 3 et 26 ; `john(pas=…)`, `debout(pas=…)`.)
- **La grandeur vient de l'architecture** : ogives à perte de vue, plafond très haut, verrière au fond, sol dallé où la lumière se couche, personnages minuscules. Très aimé. Une même architecture peut relier plusieurs lieux d'un même pouvoir. (Livre 08, plans 8 et 26.)
- **Une émotion se lit dans la posture**, pas dans une silhouette debout : plier, tomber la tête dans les mains, coudes écartés. Une ombre agenouillée vue de face devient une masse illisible : la garder debout. Garder un jour entre le bras et le corps, sinon la silhouette devient un rocher. (Livre 08.) Une ombre géante qui mime la douleur a été refusée deux fois : la situation (seul, encerclé, minuscule) la dit mieux que le geste.
- **Un corps couché et son visage suivent le même sens.** Pas de lit de profil avec un visage de face : tourner le lit vers nous ou le visage de profil. (Livre 08, plan 12.)
- **Pas d'effet de regard** (paupières qui battent, vision d'un personnage) : refusé au livre 08, plans 26 à 28. La caméra qui avance dans un lieu, elle, est aimée (livre 09).
- **Une foule tient au sol.** Des bustes coupés net, alignés sur un sol clair, flottent. Deux solutions : des rangs serrés dont la masse sombre descend jusqu'au bas du cadre, ou la vue d'en haut, rien que des chapeaux. (Livre 10, plans 2, 25.)
- **Une porte s'ouvre et se ferme à vitesse humaine** (deux secondes environ). Si le plan est trop court, elle est déjà ouverte quand la lumière revient. (Livre 10, plan 7.)
- **Rien ne « pop », même le décor** : avant tout rendu définitif, passer `outils/ruptures.py` sur l'épisode entier. Un élément transparent dans un groupe transparent découpé peut disparaître au rendu : poser la transparence sur la couleur (`fill-opacity`), pas sur l'élément. (Livre 10, plan 10.)
- **De la profondeur sans 3D.** Des décors construits avec une caméra en volume (rues, places, chambres en perspective calculée) ont été refusés sur tout un épisode : « trop jeu vidéo ». Dessiner à plat et de face, centré au pixel près, et donner la profondeur par des plans découpés qui grandissent chacun à leur vitesse, comme un décor de théâtre. (Livre 10.)
- **Une odeur, un souffle** : un voile de soie, quelques plis transparents qui se recouvrent et une poignée de fibres prises dedans. Un ruban plein fait solide, des fils seuls font maigre. Montrer d'où elle vient ; elle repart, elle ne fond pas. (Livre 10, `fum` dans `affiche/plat.py`.)
- **La vue par les yeux du personnage** peut porter une marche de nuit : perspective droite et nette, presque tout dans le noir, un léger pas. Demandée par l'artiste au livre 10, plans 9 et 10.
- **Une menace commence par des yeux dans le noir**, puis des silhouettes debout, armées, qui ferment l'image au premier plan. Vus du ciel, des assassins deviennent un troupeau. (Livre 10, plan 31.)
