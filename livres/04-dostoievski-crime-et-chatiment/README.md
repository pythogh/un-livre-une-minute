# Livre 04 · Crime et Châtiment

Les 31 plans fixes et leurs animations sont validés pour le storyboard. Les prochaines retouches partent de cette version. Le montage compte 680 images en 68 secondes avant calage vocal.

## Direction artistique

Affiche en rouge, ocre et noir, sans liseré blanc. Préserver la silhouette, le bicorne et la hache entre les plans. Les portraits des plans 09 et 23 marquent le doute puis l’interrogatoire. Sur le 06, raccorder les deux parties de l’ombre. Sur le 08, maintenir le corps derrière le rebord.

## Reproduction

Depuis la racine avec Pillow, NumPy et resvg-py, lancer `PYTHONPATH=outils python3 livres/04-dostoievski-crime-et-chatiment/animation.py`. Le script lit `dessins.json`, génère les boucles dans `out/crime` et les JPEG du lecteur dans `img/04-dostoievski-crime-et-chatiment`. Les anciens essais, le script historique et le dossier `valides` documentent la recherche initiale.

La voix, les sous-titres et les coupes publiées restent inchangés. Les plans jouent une fois sur leur durée effective. Traduction de référence de 1884, Derély.
