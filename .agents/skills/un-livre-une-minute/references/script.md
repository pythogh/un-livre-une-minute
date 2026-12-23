# Le script

## Format

- 60 à 65 s pour 210 à 230 mots : débit 3,55 mots par seconde.
- 27 à 31 plans de 0,6 à 5 s. Des plans de moins d'une seconde aux chocs, des plans longs pour respirer.
- 1 à 3 plans muets (aplat texturé + onomatopée dessinée) comme ponctuation. Dans le découpage, leur voix s'écrit entre parenthèses, par exemple « (cris) » : c'est une indication de bruitage, jamais un texte à dire. Elle n'apparaît ni dans le script à enregistrer, ni dans les sous-titres.
- Phrases courtes, présent de narration, ton oral et un peu ironique, jamais de jargon littéraire.

## Le hook : les 3 premières secondes (obligatoire)

Tout se joue avant 3 s. Un début « Ce livre raconte… » fait swiper. Trois couches en même temps :
1. **Image en mouvement dès la première seconde** : jamais un plan fixe au départ (un œil qui s'ouvre, un texte qui
   s'écrit, une carafe qui se vide). Dans le storyboard : images successives + `seq`.
2. **Phrase choc à la voix**, puis un **retournement avant 5 s** : la boucle ouverte qui retient.
3. **Texte d'accroche de la miniature** (champ `hook`), différent de la voix, adressé au spectateur, court (8 mots
   max) : il fait cliquer sur la miniature et n'apparaît pas dans la vidéo. Le bandeau donne déjà le titre : ne pas
   le répéter. Une ou deux phrases courtes, la chute en dernier (elle peut être surlignée) : viser deux lignes sur la miniature. **Pour chaque nouveau livre, proposer 4 à 5 textes d'accroche différents** (angles variés : le
   paradoxe, la question au spectateur, le détail choquant, le retournement, la provocation), en indiquer un
   recommandé ; l'artiste choisit, et seul le choix va dans le champ `hook`.

Réserver la citation d’ouverture aux phrases saisissantes. Sinon, l’introduire après l’accroche avec une transition audible. La fin répond à la question du début.

## Écrire pour l'oreille (obligatoire)

Le script est dit par l'artiste, à voix haute. Il doit s'écouter comme une histoire racontée, pas comme une suite de
cases cochées (hook, citation, retournement).
- Chaque phrase s'enchaîne à la précédente : liaisons audibles (« Pourtant », « Tout a commencé… », « Ce jour-là »,
  « Alors », « Mais », « Puis »), sujets clairs (qui fait quoi), pas de fragments empilés.
- Une citation est toujours introduite : qui la dit ou l'écrit, et quand (« Dans son journal, il écrit : « … » »).
- Le hook mène au récit par une transition explicite (« Tout a commencé un 8 mai… »).
- Test avant de proposer : relire tout le script d'un trait, comme enregistré. Si une phrase saute du coq à l'âne,
  ou si on ne comprend pas qui parle, la réécrire.

## Fidélité au livre (obligatoire)

Le script respecte le livre à 100 %. Aucune incohérence, aucun fait inventé, rien qui vienne d'un film ou d'un résumé.

- **Avant de proposer le script**, vérifier chaque fait dans le texte du livre (édition française, sinon texte original) : qui, quoi, où, quand, combien, dans quel ordre, et pourquoi. À défaut du texte, recouper deux sources fiables et le signaler. Ne jamais écrire de mémoire.
- **Se méfier des adaptations.** Une image très connue vient souvent du film. (Livre 10 : le mouchoir agité et la foule à genoux ne sont pas dans le roman.)
- **Chaque geste important a sa raison.** Si le héros agit sans qu'on comprenne pourquoi, le script est à reprendre. (Livre 10 : pourquoi il vide le flacon.)
- **Relier les causes à l'oral** : dire à quoi sert un acte, qui en est l'auteur, et ce qu'il entraîne. (Livre 10 : les victimes sont l'ingrédient du parfum.)
- **Un « ils » ou un « on » se comprend tout de suite**, surtout juste avant une citation.
- **Raccourcir, oui ; déformer, non.** Une ellipse ou un ordre changé est permis si le sens reste juste. Noter ces écarts dans la fiche.
- **Les images suivent la même règle** : lieu, époque, objets et gestes du livre. Un script juste peut être trahi par son image : contrôle plan par plan dans [production](production.md#contrôle-de-fidélité-des-images).
- **Dans la fiche**, garder une ligne « Vérifié dans le texte » avec les faits contrôlés.

## Structure en six temps

1. **Hook (0 à 5 s)** : voir ci-dessus — phrase choc, puis un retournement qui donne envie de rester
   (« Et ce n'est même pas le pire. », « Et tout le livre est là. », « Il vient de faire entrer le monstre. »).
2. **Le détail absurde qui définit le héros** (5 à 15 s).
3. **L'escalade**, en phrases courtes.
4. **La bascule**, au milieu, coupée en micro-plans et en aplats.
5. **La conséquence, puis la chute.**
6. **Une question finale** qui renverse la lecture, sur le retour d'une image du début, gardée à l'écran jusqu'à la
   boucle pour pousser aux commentaires.

**Varier la question finale d'un livre à l'autre.** Pas toujours « Et toi, tu aurais… ? » ni « Et si… ? » : la recette s'entend. Avant de proposer, relire les questions des autres épisodes, puis en proposer 4 à 6 aux formes différentes (débat, paradoxe, doute, adresse au spectateur, chute sans question) ; l'artiste choisit. Déjà pris : « combien de temps aurais-tu répondu quatre ? » (07), « tu la prendrais ? » (08), « tu te serais retourné ? » (09), « la haine, ou l'amour ? » (10).

## Découpage et raccords

Après validation du script, le découpage donne une ligne par plan : voix, image, et **raccord vers le plan suivant**
(famille, fin du plan, début du suivant, mot déclencheur), ou « coupe franche ». Environ une coupe sur deux porte un
raccord ; les chocs restent secs. Méthode et exemples : [raccords](raccords.md).

## Citations

Chaque épisode cite le livre au moins une fois, entre guillemets, en moins de 15 mots : de préférence la première
phrase, sinon une réplique marquante. Vérifier la source et la traduction. Garder les citations brèves et reformuler le reste.

## Présenter le script à l'artiste

Le hook en premier (voix, première image, puis les 4 à 5 propositions de texte pour la miniature), puis les blocs minutés (`book.script_blocks`), puis en quelques lignes : les citations exactes et les passages reformulés,
les choix d'interprétation (ex. « l'Arabe dont le roman ne dira jamais le nom »), ce qui peut freiner la diffusion
sur TikTok (suicide, violence explicite) avec une alternative, et les 4 premiers plans prévus.

Pour chaque livre, ajouter 3 conseils d'enregistrement (`tips`) : le ton de l'ouverture, où ralentir ou couper net,
la tenue de la question finale.

Les scripts validés des livres déjà faits sont dans leur entrée du storyboard (voix plan par plan) : ne les lire que pour
un livre précis.
