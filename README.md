# Un livre, une minute

Chaque épisode raconte un livre en français en 60 à 70 secondes. Le [storyboard](https://pythogh.github.io/un-livre-une-minute/) permet de prévisualiser les plans, régler le montage et exporter la vidéo.

## Créer ou reprendre un épisode

1. Ouvrir ce dépôt dans Codex ou Claude, sur la branche principale. Le [skill](.agents/skills/un-livre-une-minute/SKILL.md) et les [instructions de démarrage](AGENTS.md) sont fournis avec le projet.
2. Choisir le dossier dans [livres](livres/). Son README rassemble les décisions, les plans validés et la prochaine étape. Pour un nouvel épisode, créer cette fiche avec le titre, la palette, les personnages et les choix de mise en scène.
3. Lire la [direction artistique](.agents/skills/un-livre-une-minute/references/direction.md), « la lumière traverse », en vigueur pour tous les livres, et regarder les [affiches du livre 11](outils/bibliotheque/affiches-gary.jpg). Suivre la [production](.agents/skills/un-livre-une-minute/references/production.md) : script, transposition, découpage, images fixes dans le lecteur, animation, livraison.

## Les règles, et où les changer

| Document | Ce qu'il dit |
| --- | --- |
| **[regles.md](.agents/skills/un-livre-une-minute/references/regles.md)** | **les douze règles non négociables, à lire à chaque fois. Elles l'emportent sur tout le reste** |
| [direction.md](.agents/skills/un-livre-une-minute/references/direction.md) | à quoi ressemble la série : image, mouvement, personnages, juste dose |
| [refus.md](.agents/skills/un-livre-une-minute/references/refus.md) | ce que l'artiste a refusé, par sujet, et ce qui a marché |
| [relecture.md](.agents/skills/un-livre-une-minute/references/relecture.md) | ce qu'il faut regarder avant de lui montrer quoi que ce soit |
| [relecteur.md](.agents/skills/un-livre-une-minute/references/relecteur.md) | le deuxième Claude : sa consigne et la boucle de correction |
| [production.md](.agents/skills/un-livre-une-minute/references/production.md) | les six étapes, et comment refaire un livre existant |
| [script.md](.agents/skills/un-livre-une-minute/references/script.md), [raccords.md](.agents/skills/un-livre-une-minute/references/raccords.md), [style.md](.agents/skills/un-livre-une-minute/references/style.md), [sons.md](.agents/skills/un-livre-une-minute/references/sons.md), [storyboard.md](.agents/skills/un-livre-une-minute/references/storyboard.md) | le détail, par métier |

## Où trouver les fichiers

| Dossier | Contenu |
| --- | --- |
| [livres](livres/) | Un dossier par épisode, avec la fiche et les sources de dessin |
| [img](img/) | Images du lecteur |
| [voix](voix/) | Narrations et minutages |
| [sons](sons/) | Bruitages et placements ; contrôle : `python3 outils/audit.py sons <livre>` |
| `livres/<slug>/montage.json` | Réglages de montage publiés depuis le lecteur pour cet épisode |
| [outils](outils/) | Moteur graphique, bibliothèque et contrôles |

## Bibliothèque visuelle

- **Direction en vigueur** : [livre 11, Les Cerfs-volants](outils/bibliotheque/affiches-gary.jpg).
- **Direction précédente**, pour les masses et la palette : [livre 01, Kafka](outils/bibliotheque/affiches-kafka.jpg), [livre 08, Huxley](outils/bibliotheque/affiches-huxley.jpg), [livre 09, La Chute](outils/bibliotheque/affiches-la-chute.jpg).
- **Corps** : [marche de profil](outils/bibliotheque/marche.jpg), [de dos](outils/bibliotheque/marche-de-dos.jpg), [demi-tour et s'asseoir](outils/bibliotheque/marche-demi-tour.jpg).
- **[Raccords du livre 01](outils/bibliotheque/raccords-kafka.jpg)** — les transitions image par image.

## Production

Depuis la racine du dépôt, utiliser Python 3.12. Exécuter `python outils/reprise.py` pour vérifier les fiches ou ajouter un numéro pour cibler un livre. Pour dessiner, installer les dépendances avec `python -m pip install -r outils/requirements.txt`.

Consulter les [réglages du montage](outils/montage.md) ou la [procédure de livraison](.agents/skills/un-livre-une-minute/references/storyboard.md) selon le besoin.
