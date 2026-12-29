# 09 · Camus, La Chute

Aussi dans ce dossier : [découpage](decoupage.md) · [refus](refus.md).

<!-- sauts -->
**Sauts restants**, trouvés à l’audit du 27 décembre 2026, à corriger si l’artiste est d’accord :
- 2,70 s (2) : les mouettes passent de posées à ailes ouvertes en une image (presque invisible) ;
- 3,95 s (2 → 3) : la mouette bouche presque tout le cadre et le ciel change de couleur derrière elle (un peu visible) ;
- 8,27 s (4 → 5) : un grand pan noir à bord droit traverse l’image, presque toute noire pendant deux images (un peu visible) ;
- 13,52 s (7) : Clamence et le sol du palais disparaissent en une image, remplacés par le passage piéton (raccord validé, mais ce détail saute) (un peu visible) ;
- 13,64 s (7) : la canne blanche apparaît d’un coup, déjà entière en travers de l’image (très visible) ;
- 18,78 s (9) : les deux silhouettes apparaissent d’un coup dans les verres, très sombres (presque invisible) ;
- 47,55 s (21) : la pointe du parapluie disparaît avant d’être sortie du cadre (un peu visible) ;
- 53,10 s (23 → 24) : une bande noire à bord droit couvre jusqu’aux trois quarts de l’image (un peu visible) ;
- 62,50 s (26 → 27) : le trait de lumière entre les battants change de couleur en une image (presque invisible).

Caméra immobile plus de 0,8 s, mesurée dans les images (à l’artiste de dire si c’est voulu) : 70,0 à 70,9 s (30).
<!-- /sauts -->

## État au 26 décembre 2026

Épisode entier fait d'une traite, sans pilotes, à la demande de l'artiste (essai de production en une fois). 32 plans animés avec leurs raccords, calés sur la voix, bruitages posés. **Sept relectures faites. La version 8 essaie la voiture (7) en trois tons francs, pour qu'elle ne tache plus à côté des autres plans ; si l'essai ne convient pas, reprendre `affiche/noir.py` et les images du plan 7 au commit [8f3428c](https://github.com/pythogh/un-livre-une-minute-archive/commit/8f3428c) de l'archive (version 7, voiture modelée).**

**Reprise du 26 décembre, à valider** : la jeune femme redessinée (13 à 16), robe longue, nuque claire et cheveux pris dans le vent, qui vient de droite comme la pluie ; l'eau du plan 18 et 19 en relief, lumière brisée par les vagues, gerbe à l'impact, refaite en filets et en gouttes ; un vrai raccord 21 → 22 : la caméra passe au-dessus du parapluie et du pont jusqu'à sa fenêtre (`vers_chez_lui` dans `noir.py`). **Validé et publié le 26 décembre (7)** : « Il défend les pauvres », le palais de justice seul, Clamence minuscule devant la grande porte ; la voiture n'arrive que sur « il aide les aveugles ». Raccords : les arches s'ouvrent et le soleil du 6 devient la porte ; les deux globes des réverbères deviennent les phares, d'une seule trajectoire sans arrêt (`scene_palais`, `vers_phares` dans `noir.py`) ; un seul travelling avant du 6 à la voiture, à la même allure (`ALLURE`), sans pause devant le palais. La voix ne change pas. **Raccord 19 → 20 (26 décembre)** : plus de noir ; le dernier rond dans l'eau **est** le bord du parapluie : la toile se referme du bord vers le centre en se bombant hors de l'eau, puis bascule vers nous (refait le 27 décembre, à valider : avant, un petit parapluie grandissait à l'intérieur du rond) ; Clamence entre par la droite, en marchant, au lieu d'apparaître en fondu ; le même réverbère reste allumé, sa lumière sur l'eau devient celle des dalles, le pont vu du quai s'enfonce et les parapets poussent (`naissance` dans `noir.py`, `dernier_rond` dans `nuit.py`). **Raccord 17 → 18, validé et publié le 26 décembre** : la caméra dépasse Clamence, le même réverbère reste allumé, sa lumière sur les dalles devient celle de l'eau, le pont se dresse vu du quai (`vers_eau`, `passage` dans `noir.py`). **Raccord 9 → 10, validé et publié le 27 décembre** : sur « Alors, c'est pour qui ? », le théâtre s'allume au fond des deux verres, là où il saluait ; un seul travelling avant traverse le verre droit et arrive dans la salle (`scene_lunettes`, `scene_salle` dans `noir.py`). **Raccords 28 → 29 et 29 → 30 (28 décembre, à valider)** : plus de noir ; pendant le zoom dans son visage, le ruban orange du chapeau reste en haut du cadre, se resserre et devient l'abat-jour, puis dans l'ordre : la bouche de la lampe, éteinte, se bombe, elle s'allume, et la lumière s'évase depuis un trait. **La lumière de cette lampe (24, 27, 28, 29) suit la planche 36 du Meilleur des mondes, modèle choisi par l'artiste le 29 décembre** : deux voiles transparents aux bords francs, le décor visible à travers, des poussières, la bouche de l'abat-jour en fente claire, deux ronds sur la table ; quand la lampe se tourne vers nous, les voiles deviennent deux ronds autour d'elle (`VOILE`, `lueur`, `poussiere`, `ruban_lampe`, `pose_lampe`, `scene_lampe` dans `noir.py`) ; l'ombre du parapluie part de rien et s'élargit pendant qu'il se pose. Le reste convient à l'artiste.

- **Voix** : `voix/09-camus-la-chute.mp3`, 77,6 s, conforme au script mot pour mot. Minutage dans `.timings.json`, fait avec un modèle de reconnaissance français et recoupé avec les silences.
- **Couverture** : Folio, photo de plage en noir et blanc, mouettes, nom de l'auteur en rouille.
- **Palette, rouille, charbon et crème** : rouille #cd5218, rouille foncé #8c3510, rouille clair #e98a57, papier crème #f8f1e3, sable #e5d5b9, charbon #4a3f3b à #1f1918. Le gris moyen (« acier ») est abandonné : trop fade.

## Parti pris

- **Le projecteur se retourne.** La lumière rouille est celle de Clamence : son succès, le regard qu'il attire. À la fin, elle tourne et tombe sur nous. Le gris est l'eau, ce qu'il tait.
- **Les mouettes sont le rire** (1 à 3, puis 32).
- **Une seule ville** : mêmes toits, même coupole, mêmes réverbères de 1 à 32 (`ville`, `reverbere`, `nuages` dans `commun.py`). Changer l'un change tous les plans.
- **La clé** : pour un rire, il se retourne ; pour elle, non. La question finale renvoie à la première image.
- **Ordre du récit** : celui du roman, le rire d'abord, la nuit du pont ensuite.
- **Personnages**, sans portrait de face : Clamence, la quarantaine, large, long manteau, chapeau, de dos ou en contre-jour ; la jeune femme, mince, en noir, de dos, robe longue au vent (`femme` dans `commun.py`) ; le patron du bar, une masse de dos ; l'inconnu, jamais dessiné : c'est le spectateur ; le rire, sans corps.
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

## Fabrication

- `affiche/commun.py` : palette, personnages, ville, pluie, trottoir de nuit. `jour.py` : 1 à 3 et 32. `noir.py` : 4 à 17, 20, 21, 24, 27 à 31. `nuit.py` : 18, 19, 22, 23, 25, 26. `episode.py` : l'ordre et les raccords, en temps de voix.
- Rendu : `PYTHONPATH=outils python3 livres/09-camus-la-chute/affiche/episode.py [début fin]`, puis `python3 outils/decoupe.py chute out/chute-episode`.
- **Bruitages** : clapotis (1, 32), mouette en vol (1 à 3), pluie sur un parapluie (14 à 18, continue pendant la chute), chute dans l'eau (18, puis silence avant « Un cri »), terrasse (24). L'artiste a retiré la porte (25) et n'a pas retenu : rire lointain (2, 32), coups de canne (7), applaudissements (10).
- **Validé** : le parapluie seul ; la vue subjective du 14.
- **Demandé à la sixième relecture** : une voiture en vrai volume (7 ; `berline` dans `noir.py`), le contour de lumière gardé jusqu'au bout du zoom (28).
- **Le parapluie est un ajout** : il n'est pas dans le roman.

## À vérifier dans le Folio avant de publier la vidéo

- « Trop tard, trop loin... », « Plus je m'accuse et plus j'ai le droit de vous juger. », « il sera toujours trop tard. Heureusement ! » (relevées en ligne).
- Le manteau, la carrure de Clamence et le surnom du patron, « le gorille ».
