# Un livre, une minute

Chaque épisode raconte un livre en français en 60 à 70 secondes. Le [storyboard](https://pythogh.github.io/un-livre-une-minute/) permet de prévisualiser les plans, régler le montage et exporter la vidéo.

## Créer ou reprendre un épisode

1. Ouvrir ce dépôt dans Codex sur la branche principale. Le [skill](.agents/skills/un-livre-une-minute/SKILL.md) et les [instructions de démarrage](AGENTS.md) sont fournis avec le projet.
2. Choisir le dossier dans [livres](livres/). Son README rassemble les décisions, les plans validés et la prochaine étape. Pour un nouvel épisode, créer cette fiche avec le titre, la palette, les personnages et les choix de mise en scène.
3. Consulter la [direction artistique](outils/bibliotheque/direction.jpg) avant de dessiner. Valider les fixes avant de préparer les animations.

## Où trouver les fichiers

| Dossier | Contenu |
| --- | --- |
| [livres](livres/) | Un dossier par épisode, avec la fiche et les sources de dessin |
| [img](img/) | Images du lecteur |
| [voix](voix/) | Narrations et minutages |
| [sons](sons/) | Bruitages et placements |
| [coupes](coupes/) | Réglages manuels publiés depuis le lecteur, un fichier par épisode concerné |
| [outils](outils/) | Moteur graphique, bibliothèque et contrôles |

## Bibliothèque visuelle

- **[Direction](outils/bibliotheque/direction.jpg)** — sélection courte pour juger la cohérence artistique. Commencer ici.
- **[Références](outils/bibliotheque/references.jpg)** — exemples associés aux [compositions réutilisables](outils/compositions.tsv). Ouvrir pour choisir un cadrage.
- **[Archives](outils/bibliotheque/archives.jpg)** — inventaire des plans des épisodes de référence. Consulter pour retrouver une scène précise.

## Production

Depuis la racine du dépôt, utiliser Python 3.12. Exécuter `python outils/reprise.py` pour vérifier les fiches ou ajouter un numéro pour cibler un livre. Pour dessiner, installer les dépendances avec `python -m pip install -r outils/requirements-v4.txt`.

Consulter le [guide de production](outils/V4.md), les [réglages du montage](outils/montage.md) ou la [procédure de livraison](.agents/skills/un-livre-une-minute/references/storyboard.md) selon le besoin.
