# 09 · Camus, La Chute

## État au 22 décembre 2026

Épisode entier fait d'une traite, sans pilotes, à la demande de l'artiste (essai de production en une fois). 32 plans animés avec leurs raccords, calés sur la voix, bruitages posés. **Sept relectures faites. La version 8 essaie la voiture (7) en trois tons francs, pour qu'elle ne tache plus à côté des autres plans ; si l'essai ne convient pas, reprendre `affiche/noir.py` et les images du plan 7 au commit `8f3428c` (version 7, voiture modelée). Le reste convient à l'artiste.**

- **Voix** : `voix/09-camus-la-chute.mp3`, 77,6 s, conforme au script mot pour mot. Minutage dans `.timings.json`, fait avec un modèle de reconnaissance français et recoupé avec les silences.
- **Couverture** : Folio, photo de plage en noir et blanc, mouettes, nom de l'auteur en rouille.
- **Palette, rouille, charbon et crème** : rouille #cd5218, rouille foncé #8c3510, rouille clair #e98a57, papier crème #f8f1e3, sable #e5d5b9, charbon #4a3f3b à #1f1918. Le gris moyen (« acier ») est abandonné : trop fade.

## Parti pris

- **Le projecteur se retourne.** La lumière rouille est celle de Clamence : son succès, le regard qu'il attire. À la fin, elle tourne et tombe sur nous. Le gris est l'eau, ce qu'il tait.
- **Les mouettes sont le rire** (1 à 3, puis 32).
- **Une seule ville** : mêmes toits, même coupole, mêmes réverbères de 1 à 32 (`ville`, `reverbere`, `nuages` dans `commun.py`). Changer l'un change tous les plans.
- **La clé** : pour un rire, il se retourne ; pour elle, non. La question finale renvoie à la première image.
- **Ordre du récit** : celui du roman, le rire d'abord, la nuit du pont ensuite.
- **Personnages**, sans portrait de face : Clamence, la quarantaine, large, long manteau, chapeau, de dos ou en contre-jour ; la jeune femme, mince, en noir, de dos ; le patron du bar, une masse de dos ; l'inconnu, jamais dessiné : c'est le spectateur ; le rire, sans corps.
- **TikTok** : le mot « suicide » n'est jamais dit. La chute n'est pas dessinée : bruit d'eau, rond, silence. Clamence l'entend sans la voir, on reste avec lui.
- **Le tableau volé** : dans le script on dit « des juges », pas le titre. Le titre (Les Juges intègres, panneau de Van Eyck volé à Gand en 1934) va dans la description TikTok. Silhouettes originales, sans copier le tableau.
- **À ne pas refaire** : un verre qui ouvre et ferme l'épisode (Céline), un secret derrière un tableau (Orwell).

## Script validé (231 mots, 77,6 s à la voix)

**Miniature** (`hook`) : « Il a tout entendu. Il n'a rien fait. »

| Temps | Voix |
| --- | --- |
| 0:00 | Un soir, sur un pont de Paris, un homme entend rire dans son dos. Il se retourne : personne. Et ce rire va détruire sa vie. |
| 0:07 | Il s'appelle Clamence. Grand avocat, et surtout, homme bien. Il défend les pauvres, il aide les aveugles à traverser. Puis il les salue d'un coup de chapeau. Or un aveugle ne voit rien. Alors, c'est pour qui ? Pour le public. |
| 0:18 | Mais depuis ce rire, quelque chose cloche. Dans son miroir, son sourire est double. Et un souvenir remonte. |
| 0:23 | Une nuit de novembre, des années plus tôt, il traverse un autre pont. Une jeune femme en noir regarde le fleuve. Il hésite. Et il passe. Quelques pas plus loin, derrière lui, un corps tombe à l'eau. |
| 0:35 | Un cri. Puis plus rien. Il s'arrête. Il ne se retourne pas. Il se dit : « Trop tard, trop loin... » Et il rentre, sans prévenir personne. |
| 0:42 | Alors, il quitte tout pour Amsterdam, et chaque soir, dans un bar, il raconte son histoire à un inconnu. Dans son placard, il cache même un tableau volé, un vrai, jamais retrouvé. Dessus : des juges. |
| 0:52 | Car il a trouvé la parade : « Plus je m'accuse et plus j'ai le droit de vous juger. » Et cet inconnu qui l'écoute, c'est toi. |
| 0:58 | À la fin, il imagine une seconde chance de la sauver. Et il se rassure : « Il sera toujours trop tard. Heureusement ! » |
| 1:05 | Et toi, tu te serais retourné ? |

**Ton** : 1, commencer comme une histoire de fantôme ; 2, ralentir sur « Il ne se retourne pas » ; 3, dire « c'est toi » très simplement, presque doucement, puis tenir la question finale.

## Découpage réalisé (32 plans)

| Plan | Voix | Image | Raccord vers le suivant |
| --- | --- | --- | --- |
| 1 | Un soir, sur un pont de Paris, | un grand soleil, la ville, le pont de fer et ses réverbères, lui de dos au milieu ; mouettes sur la rambarde | même image |
| 2 | un homme entend rire dans son dos. | les mouettes s'envolent, son chapeau bouge à peine | une mouette fonce sur nous, puis s'éloigne dans le ciel d'en face |
| 3 | Il se retourne : personne. | ce qu'il voit : le pont vide, la coupole de l'Institut au bout ; son ombre pivote sur ses pieds, puis reste là | la caméra descend vers l'eau |
| 4 | Et ce rire va détruire sa vie. | même image | un pilier noir passe devant nous ; derrière, des arches éclairées |
| 5 | Il s'appelle Clamence. Grand avocat, | une enfilade d'arches, le soleil au bout ; il est debout, immobile, et c'est nous qui avançons vers lui | même image, on se rapproche |
| 6 | et surtout, homme bien. | on arrive dans son dos, le soleil juste derrière sa tête | on entre dans le noir de son manteau ; de l'autre côté, la nuit |
| 7 | Il défend les pauvres, il aide les aveugles à traverser. | on passe devant une voiture arrêtée, vue de biais, au ras des phares ; un passage piéton à bandes blanches, la canne qui tâte le sol | les deux phares grossissent : ce sont les deux verres de l'aveugle |
| 8 | Puis il les salue d'un coup de chapeau. | les lunettes noires, en très gros ; la lumière s'y resserre en soleil et Clamence soulève son chapeau | même image |
| 9 | Or un aveugle ne voit rien. Alors, c'est pour qui ? | les verres s'éteignent : il ne reste que du noir | on entre dans un verre ; dans ce noir, un théâtre s'allume |
| 10 | Pour le public. | une scène de théâtre : le rideau, le faisceau d'une poursuite, lui debout dans le rond de lumière ; la salle, de dos | même image |
| 11 | Mais depuis ce rire, quelque chose cloche. | les têtes se mettent à rire, puis tout s'éteint sauf le rond | le rond devient le miroir ; il n'a pas bougé |
| 12 | Dans son miroir, son sourire est double. | un miroir rond ; un double rouille se décale derrière son reflet, comme une encre mal calée | la lumière s'éteint dans le miroir |
| 13 | Et un souvenir remonte. | au fond du miroir noir, un pont sous la pluie s'allume ; sa silhouette descend et devient son ombre sur les dalles | on entre dans le miroir : on est sur le pont |
| 14 | Une nuit de novembre, des années plus tôt, il traverse un autre pont. | vue subjective : on avance sur le pont, la nuit, sous la pluie ; son ombre devant nous, un parapluie clair au loin | même image |
| 15 | Une jeune femme en noir regarde le fleuve. | le parapluie grandit ; elle est dessous, de dos, presque cachée | même image |
| 16 | Il hésite. Et il passe. | son ombre s'approche d'elle, hésite, puis revient au milieu ; le parapluie sort du cadre | même image |
| 17 | Quelques pas plus loin, derrière lui, un corps tombe à l'eau. | le pont vide, on marche encore ; au bruit, la lumière tremble et on s'arrête net | coupe nette sur le bruit d'eau |
| 18 | (bruit d'eau) | au bord du fleuve, sous le pont : la lumière d'un réverbère tombe sur l'eau, un seul rond | même image |
| 19 | Un cri. Puis plus rien. | le rond s'élargit, puis la lumière s'éteint | le noir ; la lumière du réverbère remonte |
| 20 | Il s'arrête. Il ne se retourne pas. | vue basse : le parapluie seul au premier plan ; lui, loin, de dos, immobile | même image |
| 21 | Il se dit : « Trop tard, trop loin... » | il s'éloigne vraiment, pas après pas, jusqu'au bout du pont ; les lumières s'éteignent | le noir |
| 22 | Et il rentre, sans prévenir personne. | une fenêtre s'allume dans la façade, puis s'éteint ; son reflet dans une flaque | la caméra file le long des façades |
| 23 | Alors, il quitte tout pour Amsterdam, | Paris finit, Amsterdam commence : maisons à pignon, canal, péniche, vélos | même travelling : un mur passe tout près de nous, derrière lui c'est le bar |
| 24 | et chaque soir, dans un bar, il raconte son histoire à un inconnu. | le bar presque noir, une lampe, deux verres, lui en contre-jour | la caméra descend sous la table, dans le noir |
| 25 | Dans son placard, il cache même un tableau volé, | dans le même noir, une lampe torche s'allume : un placard, un tableau | même image |
| 26 | un vrai, jamais retrouvé. Dessus : des juges. | le faisceau passe sur les chapeaux, les visages, les chevaux, puis découvre tout le panneau | la fente se referme, puis s'évase en cône de lampe et découpe Clamence en noir |
| 27 | Car il a trouvé la parade : | il est à sa table, sous la lampe | même image |
| 28 | « Plus je m'accuse et plus j'ai le droit de vous juger. » | on revient vers lui, jusqu'à entrer dans le noir de son visage | le noir |
| 29 | Et cet inconnu qui l'écoute, c'est toi. | la lampe descend et se tourne vers nous, d'un seul geste | son disque prend des baleines : c'est le parapluie |
| 30 | À la fin, il imagine une seconde chance de la sauver. | le parapluie seul ; son ombre vient jusqu'à lui, puis se retire | même image |
| 31 | Et il se rassure : « Il sera toujours trop tard. Heureusement ! » | le vent emporte le parapluie, le soleil se lève au bout du pont | le soleil et la ville restent ; le pont de pierre descend, le pont de fer monte |
| 32 | Et toi, tu te serais retourné ? | la même image qu'au début, sans lui, réverbères éteints ; une mouette se pose à sa place | boucle vers le 1 |

## Fabrication

- `affiche/commun.py` : palette, personnages, ville, pluie, trottoir de nuit. `jour.py` : 1 à 3 et 32. `noir.py` : 4 à 17, 20, 21, 24, 27 à 31. `nuit.py` : 18, 19, 22, 23, 25, 26. `episode.py` : l'ordre et les raccords, en temps de voix.
- Rendu : `PYTHONPATH=outils python3 livres/09-camus-la-chute/affiche/episode.py [début fin]`, puis `python3 outils/decoupe.py chute out/chute-episode`.
- **Bruitages** : clapotis (1, 32), pluie sous un parapluie (14 à 17, coupée net par la chute), chute dans l'eau (18, puis silence avant « Un cri »), terrasse (24). L'artiste a retiré la porte (25) et n'a pas retenu : rire lointain (2, 32), coups de canne (7), applaudissements (10).
- **Refusé en relecture** : le gris acier ; l'ombre qui glisse sur le pont (3) ; deux silhouettes trop semblables côte à côte (7) ; le double sourire (12, 13) ; un bonhomme entier minuscule qui marche (14) ; la porte plate (25) ; les ombres des cavaliers et la toque au mur (27 à 29) ; le cône qui s'ouvre comme raccord (29, 30).
- **Refusé à la deuxième relecture** : les marches et les barres horizontales, l'accompagnement de l'aveugle et le coup de chapeau vus de face, le miroir fêlé, l'eau qui monte, les deux silhouettes de profil sur le pont, le placard qui se referme, la chaise blanche. **Validé** : le parapluie seul.
- **Refusé à la troisième relecture** : la silhouette qui marche sous les arches (5, 6), l'homme debout dans les phares et son coup de chapeau à trois bras (7, 8), le rideau (10), l'oiseau (11), la porte du placard (25), et les raccords 12→13, 17→18, 26→27, 30→31. **Validé** : la vue subjective du 14.
- **Refusé à la quatrième relecture** : la traversée frontale vers le café (7), le disque blanc sans explication (10), la fenêtre après le miroir (12→13), la barre orange du reflet (18), la ville vue du ciel (23), la fente après la trace au mur (24→25), la lampe qui s'arrête en tournant (29), des ponts et des toits de détail inégal (1, 3, 31, 32).
- **Refusé à la cinquième relecture** : un détail du manteau qui disparaît d'un coup (6), les clous à la place des bandes blanches (7), le chapeau de travers (10, 11), le bord du miroir qui tremble (12), l'eau vue d'en haut en ronds concentriques (18), le zoom dans la vitrine du bar (23→24), la trace claire du mur qui devient le tableau (24→25). Le plan 1 demandait un peu de recul.
- **Demandé à la sixième relecture** : une voiture en vrai volume (7 ; `berline` dans `noir.py`), des ondes plus fines (18), le contour de lumière gardé jusqu'au bout du zoom (28).
- **Le parapluie est un ajout** : il n'est pas dans le roman.

## À vérifier dans le Folio avant de publier la vidéo

- « Trop tard, trop loin... », « Plus je m'accuse et plus j'ai le droit de vous juger. », « il sera toujours trop tard. Heureusement ! » (relevées en ligne).
- Le manteau, la carrure de Clamence et le surnom du patron, « le gorille ».
