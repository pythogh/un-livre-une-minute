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
   le répéter. **Pour chaque nouveau livre, proposer 4 à 5 textes d'accroche différents** (angles variés : le
   paradoxe, la question au spectateur, le détail choquant, le retournement, la provocation), en indiquer un
   recommandé ; l'artiste choisit, et seul le choix va dans le champ `hook`.

La citation ouvre la vidéo seulement si elle choque toute seule (« Aujourd'hui, maman est morte. ») ; sinon elle vient
juste après le hook (Le Horla : la carafe d'abord, « Quelle journée admirable ! » en retour en arrière). La question
finale répond à la boucle ouverte du début. Juge final : le taux de spectateurs encore là à 3 s dans TikTok.

| Livre | Voix (hook) | Texte de la miniature |
| --- | --- | --- |
| La Métamorphose | Un matin, Gregor Samsa se réveille transformé en insecte géant. Et ce n'est même pas le pire. | Il devient un cafard. Sa famille, c'est pire. |
| L'Étranger | « Aujourd'hui, maman est morte. Ou peut-être hier, je ne sais pas. » | Il tue un homme. On le condamne pour autre chose. |
| Le Horla | Chaque nuit, quelqu'un boit son eau. Il vit seul. | Il l'a invité chez lui sans le savoir. |

## Écrire pour l'oreille (obligatoire)

Le script est dit par l'artiste, à voix haute. Il doit s'écouter comme une histoire racontée, pas comme une suite de
cases cochées (hook, citation, retournement).
- Chaque phrase s'enchaîne à la précédente : liaisons audibles (« Pourtant », « Tout a commencé… », « Ce jour-là »,
  « Alors », « Mais », « Puis »), sujets clairs (qui fait quoi), pas de fragments empilés.
- Une citation est toujours introduite : qui la dit ou l'écrit, et quand (« Dans son journal, il écrit : « … » »).
- Le hook mène au récit par une transition explicite (« Tout a commencé un 8 mai… »).
- Test avant de proposer : relire tout le script d'un trait, comme enregistré. Si une phrase saute du coq à l'âne,
  ou si on ne comprend pas qui parle, la réécrire.
- Contre-exemple (première version du Horla, refusée à l'enregistrement) : « Chaque nuit, quelqu'un boit son eau. Il
  vit seul. « 8 mai. Quelle journée admirable ! » Un homme vit au bord de la Seine, près de Rouen. »
  Version corrigée : « Chaque nuit, quelqu'un boit son eau. Pourtant, il vit seul. Tout a commencé un 8 mai. Dans son
  journal, il écrit : « Quelle journée admirable ! » Ce jour-là, au bord de la Seine, près de Rouen, un beau
  trois-mâts brésilien passe, tout blanc. »

## Structure en six temps

1. **Hook (0 à 5 s)** : voir ci-dessus — phrase choc, puis un retournement qui donne envie de rester
   (« Et ce n'est même pas le pire. », « Et tout le livre est là. », « Il vient de faire entrer le monstre. »).
2. **Le détail absurde qui définit le héros** (5 à 15 s).
3. **L'escalade**, en phrases courtes.
4. **La bascule**, au milieu, coupée en micro-plans et en aplats.
5. **La conséquence, puis la chute.**
6. **Une question finale** qui renverse la lecture, sur le retour d'une image du début, gardée à l'écran jusqu'à la
   boucle pour pousser aux commentaires.

## Citations

Chaque épisode cite le livre au moins une fois, entre guillemets, en moins de 15 mots : de préférence la première
phrase, sinon une réplique culte. Pour une œuvre encore protégée (Camus, mort en 1960), s'en tenir à 1 ou 2 citations
courtes et reformuler le reste. Pour une œuvre du domaine public (Kafka, Maupassant, Dostoïevski…), citer librement.

## Présenter le script à l'artiste

Le hook en premier (voix, première image, puis les 4 à 5 propositions de texte pour la miniature), puis les blocs minutés (`book.script_blocks`), puis en quelques lignes : les citations exactes et les passages reformulés,
les choix d'interprétation (ex. « l'Arabe dont le roman ne dira jamais le nom »), ce qui peut freiner la diffusion
sur TikTok (suicide, violence explicite) avec une alternative, et les 4 premiers plans prévus.

Pour chaque livre, ajouter 3 conseils d'enregistrement (`tips`) : le ton de l'ouverture, où ralentir ou couper net,
la tenue de la question finale.

Les scripts validés des livres déjà faits sont dans leur entrée du storyboard (voix plan par plan) : ne les lire que pour
un livre précis.
