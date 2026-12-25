# Les réseaux sociaux changent-ils nos votes ?

[![tests](https://github.com/nicolleremanto/reseaux-sociaux-et-vote/actions/workflows/tests.yml/badge.svg)](https://github.com/nicolleremanto/reseaux-sociaux-et-vote/actions/workflows/tests.yml)

On accuse les réseaux sociaux de fabriquer des électeurs, des complotistes et des populistes. Ce projet confronte l'accusation à quatre jeux de données : une expérience où l'on a payé des gens
pour quitter Facebook avant une élection, des sondages dans sept pays, des forums politiques observés de près, et trente ans d'élections dans 115 pays.

Le rapport complet est le notebook [`notebooks/rapport.ipynb`](notebooks/rapport.ipynb). Ce README en donne la version courte, lisible sans connaissance en statistiques.

La partie sur la confiance, le populisme et les complots fait l'objet d'un **article en anglais** : [manuscrit](article/manuscript.md), [supplément](article/supplement.md), [protocole](docs/protocole.md) publié avant l'analyse des trois dernières enquêtes. Le manuscrit attend la relecture et la signature d'un auteur humain.

## Sommaire

1. [En bref](#en-bref)
2. [Contexte](#contexte)
3. [Les questions et leur difficulté](#les-questions-et-leur-difficulté)
4. [La démarche](#la-démarche)
5. [Les données](#les-données)
6. [Les résultats en neuf points](#les-résultats-en-neuf-points)
7. [Glossaire](#glossaire)
8. [Reproduire](#reproduire)
9. [Organisation du dépôt](#organisation-du-dépôt)
10. [Limites](#limites)

## En bref

**Les réseaux sociaux changent un peu ce que l'on sait et ce que l'on suit. Sur le bulletin, les effets mesurés sont petits : quelques dixièmes de point sur la participation, et un seul indice sérieux d'influence sur le choix du candidat.
Petit n'est pas négligeable : beaucoup d'élections se jouent à moins.**

| Question | Ce que l'analyse montre | Ce qu'elle ne montre pas |
| --- | --- | --- |
| Quitter Facebook change-t-il le vote ? | Dans nos données, rien de visible : participation −1,7 point [−5,9 ; 2,5]. Dans une étude dix fois plus grande, 2,6 points d'écart Trump − Biden en moins [−4,6 ; −0,5], résultat qui manque de peu le seuil de preuve fixé par les auteurs | Que l'effet est nul : nous ne verrions un effet de 2 points que dans 19 % des cas |
| Un réseau peut-il faire voter ? | Oui, un peu : un message montrant les amis qui ont voté a ajouté 0,39 point de participation, mesuré sur 6,3 millions de personnes retrouvées dans les listes électorales. Le même message sans les amis n'a rien changé | Qu'il fait voter *pour quelqu'un* |
| Rend-il mieux informé ? | On connaît un peu mieux l'actualité avec Facebook, y compris en France | Qu'on est mieux informé au total : on distingue peut-être moins bien le vrai du faux |
| Polarise-t-il ? | En 2018, quitter Facebook réduit la polarisation sur les sujets (étude d'origine) ; en 2020, rien de visible | L'effet de dix ans d'usage : ces expériences durent quelques semaines |
| Ceux qui font confiance aux réseaux sont-ils plus populistes ? | Pris tels quels, non : plutôt moins, ou autant, selon les questions posées. À confiance égale dans tout le reste, plutôt oui : en moyenne, et nettement dans six enquêtes sur huit (au Brésil et en Italie, l'intervalle touche zéro) | Qu'une des deux réponses est « la bonne » : ce sont deux questions |
| Plus complotistes ? | À confiance égale dans le reste, oui en moyenne ; très net en France et en Italie, nul en Argentine | Qui cause quoi : les réseaux peuvent créer ces croyances ou les attirer |
| Les réseaux sont-ils un cas à part ? | Plus que la moyenne des autres objets de confiance, dans les huit enquêtes. Plus que *chacun* d'eux : pas établi | Que c'est propre aux réseaux : la police et les scientifiques les suivent de près, et l'avance dépend des enquêtes gardées |
| Internet nourrit-il le populisme ? | Selon le calcul : moins, plus, ou rien | La réponse : indécidable avec ces données |

## Contexte

Depuis 2016, le Brexit et l'élection de Donald Trump, les réseaux sociaux sont accusés de fausser les élections. Les chercheurs ont répondu de deux façons. Les uns comparent ceux qui les utilisent et les autres, et trouvent souvent des liens inquiétants. Les autres tirent au sort qui
quitte un réseau, voit une publicité ou change d'algorithme, et trouvent souvent des effets petits. Ce projet met les deux côte à côte, sur des données publiques, pour comprendre pourquoi ils ne disent pas la même chose.

## Les questions et leur difficulté

**Ceux qui aiment les réseaux ne sont pas des gens comme les autres.** Plus jeunes, plus défiants ou plus politisés : s'ils votent autrement, est-ce le réseau ou eux ? Seul un tirage au sort permet de le savoir.

**Un petit effet compte.** En 2016, le Wisconsin s'est joué à [0,77 point](https://pubmed.ncbi.nlm.nih.gov/36624094/). Une étude qui ne voit que les effets de 6 points peut conclure « rien » et se tromper.

**« Les réseaux » n'existent pas.** Facebook en 2018, X en 2023 et un forum Reddit ne montrent pas la même chose, ni de la même façon.

**Tout monte en même temps.** Internet, le populisme, l'âge moyen : deux courbes qui montent se ressemblent toujours.

## La démarche

Du plus solide au plus fragile :

1. **Rejouer** une expérience avec tirage au sort sur 1 650 Américains, et mesurer ce qu'elle est *capable* de voir.
2. **Confronter** à 20 études publiées, y compris celles qui contredisent nos résultats, dont chaque chiffre est recherché mot pour mot dans l'article.
3. **Comparer** dans sept pays ceux qui font confiance aux réseaux et les autres, avec et sans prise en compte du reste de leur confiance ; refaire le calcul pour huit autres objets de confiance ; puis publier sept prédictions et les tester sur trois nouvelles enquêtes.
4. **Observer** qui parle et qui se tait dans des forums créés pour l'étude.
5. **Tester** le lien entre internet et populisme avec un témoin absurde : l'internet de cinq ans *plus tard* ne peut pas agir sur une élection passée.

Le détail est dans [`docs/methode.md`](docs/methode.md).

## Les données

| Source | Contenu | Volume |
| --- | --- | --- |
| [Allcott, Braghieri, Eichmeyer et Gentzkow](https://doi.org/10.1257/aer.20190658) | arrêt de Facebook pendant quatre semaines, élections américaines de 2018 (table non redistribuée) | 2 823 personnes, dont 1 650 retenues |
| [Enquêtes UNED](https://zenodo.org/records/12706958) | attitudes politiques en 2023 : France, Espagne, Pologne, Brésil, Argentine | 7 494 personnes |
| [Enquêtes UNED de 2022](https://zenodo.org/records/20772797) | mêmes questions, réservées à la vérification : Italie, Grèce, Espagne | 3 219 personnes |
| [Oswald, Schulz et Lorenz-Spreen](https://zenodo.org/records/16109520) | forums politiques Reddit créés pour l'étude, 2024 | 520 inscrits, 5 744 messages |
| [V-Party](https://www.v-dem.net/data/v-party-dataset/) et [accès à internet](https://ourworldindata.org/grapher/share-of-individuals-using-the-internet) | score populiste des partis et part de la population connectée, 1990-2019 | 713 élections, 115 pays |

**Le piège du fichier.** L'offre de 102 dollars pour quitter Facebook a été tirée au sort, mais 1 059 personnes en demandaient davantage : elles l'ont refusée, ou l'auraient refusée. Le fichier les range avec ceux qui sont restés, sans avertissement.
Les garder ferait passer de trois à cinq le nombre d'effets « significatifs », hors temps passé. Ces personnes servent en revanche de témoin : recevoir l'offre sans partir ne doit rien changer, et de fait rien ne change nettement chez elles.

**Une table absente.** Faute de licence claire, les réponses individuelles de l'expérience Facebook ne sont pas redistribuées ici. Le programme les télécharge depuis la source publique à la première exécution (5 Mo).

**Contrôles.** Vingt-quatre contrôles, aucun échec, deux alertes : l'échantillon Facebook penche démocrate (64 %), et trois personnes ont écrit sur Reddit sans être notées comme inscrites. Ils sont dans [`controles_qualite.csv`](data/processed/controles_qualite.csv), et chacun est testé
sur une anomalie fabriquée.

## Les résultats en neuf points

### 1. Sans Facebook, on suit moins la politique. Le vote ne bouge pas de façon visible

![Effet de quatre semaines sans Facebook sur onze critères](reports/figures/01_effets_facebook.png)

**Comment lire.** À gauche de zéro, quitter Facebook fait baisser le critère. Si le trait touche zéro, on ne peut pas exclure l'absence d'effet.

**Ce qu'on en conclut.** L'intérêt pour la politique recule, et ce résultat résiste à la correction pour onze tests. L'attention à Trump et le score au quiz d'actualité baissent aussi, mais manquent de peu ce seuil corrigé. Pour le vote, rien de visible.

**Limites.** Vote déclaré, donc embelli : 77 % disent avoir voté. Et l'article d'origine, qui disposait d'un questionnaire rempli avant l'expérience, est plus précis que nous : il conclut à une *baisse* de la polarisation, nette sur les sujets, non sur les sentiments. Nos chiffres vont dans ce sens sans pouvoir le confirmer.

### 2. « Rien vu » ne veut pas dire « rien »

![Part des simulations où l'effet introduit est détecté](reports/figures/03_puissance.png)

**Comment lire.** On rejoue l'expérience en y ajoutant un effet connu, puis on compte combien de fois elle le voit.

**Ce qu'on en conclut.** Un effet réel de deux points ne serait détecté que dans 19 % des cas ; il en faut six pour atteindre 85 %. L'expérience exclut un bouleversement, pas un basculement.

**Limites.** La simulation suppose que tout le monde réagit de la même façon. Un effet fort sur un petit groupe serait encore plus difficile à voir.

### 3. Les études plus grandes trouvent des effets petits, mais pas nuls

![Effets sur le vote, en points de pourcentage](reports/figures/02_vote.png)

**Comment lire.** En bleu, notre calcul ; en gris, les études publiées. Plus le trait est court, plus l'étude est précise.

**Ce qu'on en conclut.** Trois résultats méritent l'attention :

* **Faire voter.** En 2010, 61 millions d'Américains ont participé à un essai sur Facebook. Un message montrant les amis ayant voté a augmenté la participation, vérifiée sur les listes électorales, de [0,39 point](https://pubmed.ncbi.nlm.nih.gov/22972300/) chez les 6,3 millions de personnes retrouvées dans ces listes. Sans les amis, le message n'a rien changé.
* **Changer de candidat.** En 2020, quitter Facebook a réduit l'écart Trump − Biden de [2,6 points](https://pubmed.ncbi.nlm.nih.gov/38739793/) parmi les participants, soit 1,2 point de part de voix. Une fois corrigé du nombre de tests, l'effet manque de peu le seuil de preuve fixé d'avance. C'est l'indice le plus sérieux en faveur d'une influence sur le choix.
* **La publicité.** Huit mois de publicité contre Trump changent la participation de [quelques dixièmes de point](https://pubmed.ncbi.nlm.nih.gov/36635584/). Retirer toute publicité politique pendant six semaines n'a eu [aucun effet détectable](https://pubmed.ncbi.nlm.nih.gov/41772056/).

**Limites.** Études choisies pour représenter le débat, pas une revue systématique. Celle sur les comptes russes n'a pas de tirage au sort, et son intervalle est à 90 %.

### 4. Quitter Facebook fait moins connaître l'actualité, y compris en France

![Études publiées sur l'arrêt des réseaux sociaux](reports/figures/05_etudes_publiees.png)

**Comment lire.** À gauche de zéro, ceux qui quittent le réseau ont un niveau plus bas. Un point sans trait : l'article ne donne pas l'intervalle à l'endroit cité.

**Ce qu'on en conclut.** C'est l'effet le mieux répété, [élection présidentielle de 2022](https://pubmed.ncbi.nlm.nih.gov/39386992/) comprise. Il est modeste, et il a peut-être un revers : en 2020, ceux qui avaient quitté Facebook distinguaient un peu mieux le vrai du faux (+0,04, non confirmé après correction). Au total, l'indice de
connaissances de cette étude ne bouge pas de façon significative.
Sur l'hostilité, les résultats se contredisent : presque rien aux États-Unis, une hostilité *accrue* en [Bosnie](https://pubmed.ncbi.nlm.nih.gov/34131075/).

**Et l'algorithme ?** Le modifier pendant trois mois sur [Facebook et Instagram](https://pubmed.ncbi.nlm.nih.gov/37498999/) n'a pas changé les attitudes. Sur [X en 2023](https://pubmed.ncbi.nlm.nih.gov/41708846/), y passer a déplacé vers la droite les priorités politiques, le jugement sur les enquêtes visant Trump et celui sur la guerre en Ukraine, sans changer l'attachement à un
parti ; en sortir n'a rien changé.

**Limites.** Les volontaires d'une telle expérience ne sont pas des utilisateurs ordinaires : ils acceptent de partir.

### 5. Presque tout le monde croit que Facebook polarise

![Croyance des participants et effet mesuré sur eux](reports/figures/04_croyance.png)

**Comment lire.** À gauche, ce que répondent les participants. À droite, ce que l'arrêt a changé chez eux.

**Ce qu'on en conclut.** 84 % placent Facebook au-dessus de 5 sur 10. L'effet mesuré est petit. Les deux peuvent être vrais : quatre semaines ne défont pas dix ans, et un réseau peut polariser un pays par les médias et les élus.

**Limites.** Notre mesure est trop imprécise pour exclure un effet modeste, que l'article d'origine détecte.

### 6. En France, tout dépend de ce qu'on compare

![Vote déclaré selon la confiance dans les réseaux sociaux](reports/figures/06_vote_france.png)

**Comment lire.** De gauche à droite dans chaque cadre, une confiance croissante dans les réseaux sociaux.

**Ce qu'on en conclut.** Pris seul, faire confiance aux réseaux ne va pas avec un vote Le Pen ou Zemmour. À confiance *égale dans les institutions*, un écart apparaît : +25 points [14 ; 37] entre une confiance de 0 et de 10. Il vient du vote Le Pen (+23), pas du vote Zemmour (+2), et se voit aussi bien chez ceux qui font confiance aux
institutions que chez les autres. Il tombe à +11 [0 ; 21] si l'on compare des gens de même position gauche-droite.

**Limites.** On mesure la confiance dans les réseaux, pas le temps passé dessus. Et une corrélation ne dit pas ce qui vient en premier.

### 7. Populisme et complots : la réponse dépend de ce qu'on tient égal

![Lien entre confiance dans les réseaux et attitudes, selon l'ajustement, dans huit enquêtes](reports/figures/07_signe.png)

**Comment lire.** En gris, à âge, genre et études égaux. En bleu, on compare en plus des gens qui font la même confiance aux huit autres objets : Parlement, police, scientifiques, médias… À droite de zéro, plus on fait confiance aux réseaux, plus on adhère.

**Ce qu'on en conclut.** À confiance égale, le lien remonte dans les huit enquêtes. Pour le **populisme**, il passe en moyenne de −0,43 écart-type [−0,63 ; −0,22] à +0,34 [0,18 ; 0,49]. Le changement de sens n'est net des deux côtés que dans quatre enquêtes sur huit : France, Pologne, Grèce, Espagne 2022. Pour les **complots**, pas de changement de sens en moyenne : de rien du tout à +0,52 [0,22 ; 0,81].
Les pays diffèrent beaucoup : dans une nouvelle enquête, on pourrait trouver de −0,05 à +0,73 pour le populisme, de −0,34 à +1,38 pour les complots.
Les deux calculs sont justes. Le premier décrit ceux qui font confiance aux réseaux. Le second isole ce que cette confiance a de particulier.

**Vérifié sur des données neuves.** Ces résultats viennent d'abord de cinq enquêtes explorées librement. Sept prédictions ont ensuite été [publiées](docs/protocole.md) avant tout calcul sur l'Italie, la Grèce et l'Espagne de 2022, avec l'empreinte des deux fichiers qui font les tests ; le code lui-même n'a été publié qu'après. Selon la règle fixée d'avance, six se sont vérifiées et la septième était fausse : nous pensions que, pour le populisme, les réseaux ne dépasseraient pas les scientifiques. Les cinq premières sont solides, les deux dernières non.

![Le même calcul pour neuf objets de confiance](reports/figures/08_objets_de_confiance.png)

**Comment lire.** Un gros point par objet pour la moyenne, un petit par enquête.

**Les réseaux sont-ils un cas à part ?** En moyenne, ils arrivent en tête pour les deux attitudes. Mais un rival les suit de près à chaque fois : la confiance dans les **scientifiques** pour le populisme, dans la **police** pour les complots. En Argentine, faire confiance aux scientifiques va même davantage avec le populisme.

![Réseaux sociaux comparés à chaque autre objet](reports/figures/14_ecarts.png)

**Comment lire.** À droite de zéro, les réseaux ont un lien plus fort que cet objet. En bleu, les trois enquêtes de vérification.

**Ce qu'on en conclut.** Dans la vérification, les réseaux dépassent chacun des huit autres objets, mais de justesse pour ces deux rivaux (p = 0,040 et 0,048), et cela ne résiste pas. Sans l'Italie, l'avance sur la police disparaît (−0,03 [−0,29 ; 0,23]) ; elle n'est pas nette non plus quand les neuf confiances entrent dans le même calcul (+0,10 [−0,10 ; 0,31]), contrôle pourtant annoncé. Sans la Grèce ou sans l'Italie, l'avance sur les scientifiques n'est plus nette. Enquête par enquête, les réseaux ne dépassent nettement tous les autres que dans cinq cas sur seize.

**Limites.**

* Une corrélation : les réseaux ont pu nourrir ces idées, ou accueillir ceux qui les avaient déjà. Un facteur caché pourrait même tout expliquer, sauf pour les complots en France.
* Avec une autre série de questions sur le populisme, le lien pris tel quel est proche de zéro en moyenne (−0,07), mais négatif dans les trois enquêtes de vérification (−0,20 [−0,35 ; −0,06]). Celui à confiance égale reste positif partout.
* Un lien plus fort chez les gens confiants en général : tentant à interpréter, mais la plupart des autres objets montrent la même chose.
* L'échantillon n'est pas tiré au sort dans la population : ce sont des volontaires de panels en ligne.

### 8. Une minorité parle, une minorité plus petite reçoit la désinformation

![Concentration des messages et de l'exposition](reports/figures/09_concentration.png)

**Comment lire.** À gauche, plus la courbe s'éloigne de la diagonale, plus la parole est concentrée. À droite, la part du 1 % le plus actif ou le plus exposé.

**Ce qu'on en conclut.** Dans les forums étudiés, 10 % des inscrits écrivent 48 % des messages et 36 % n'écrivent jamais. Sur Twitter en 2016, [1 % des utilisateurs](https://pubmed.ncbi.nlm.nih.gov/30679368/) recevaient 80 % des fausses informations : difficile, dans ces conditions, de déplacer directement beaucoup de votes.

![Écart entre ceux qui écrivent et les silencieux](reports/figures/10_parleurs.png)

**Comment lire.** À droite de zéro, ceux qui écrivent ont un niveau plus élevé que les silencieux.

**Ce qu'on en conclut.** Ils ne sont pas visiblement plus extrêmes.

![Opinion réelle et opinion prêtée au groupe](reports/figures/11_perception.png)

**Comment lire.** Sur la diagonale, le groupe est perçu tel qu'il est.

**Ce qu'on en conclut.** Les membres devinent bien l'opinion de leur groupe. Même à sujet égal, quand les autres membres sont plus favorables d'un point, on leur prête 0,75 point de plus [0,47 ; 1,03].

**Limites.** Des volontaires payés, dans six petits forums créés pour l'étude. La déformation n'est donc pas une fatalité ; elle peut exister ailleurs.

### 9. Internet et populisme : la réponse dépend du calcul

![Accès à internet et score populiste depuis 1990](reports/figures/12_tendances.png)

**Comment lire.** Deux moyennes mondiales, par période de cinq ans. Elles montent ensemble, comme presque tout depuis 1990.

![Effet estimé selon le modèle](reports/figures/13_pays.png)

**Comment lire.** Chaque ligne répond à la même question avec une comparaison différente. La quatrième est la plus exigeante.

**Ce qu'on en conclut.** « Chaque pays avec lui-même » donne un résultat très net, et trompeur : il attribue à internet tout ce qui a changé depuis trente ans. À année égale, il reste +0,2 point [−0,5 ; 0,9], et l'internet du futur fait aussi bien. Indécidable.

**Limites.** L'accès à internet n'est pas l'usage des réseaux sociaux.

## Glossaire

| Terme | En clair |
| --- | --- |
| **Tirage au sort** | Le hasard décide qui quitte Facebook. Les deux groupes se ressemblent donc, et l'écart final vient de l'arrêt. |
| **[−5,9 ; 2,5]** | Intervalle à 95 % : les valeurs compatibles avec les données. S'il contient 0, on ne peut pas exclure l'absence d'effet. |
| **Écart-type** | Unité commune pour comparer des mesures différentes. 0,1 est petit, 0,8 est grand. |
| **Puissance** | Probabilité de voir un effet quand il existe. |
| **Correction pour onze tests** | En posant onze questions, le hasard en rend souvent une « significative ». On relève donc l'exigence. |
| **À confiance égale** | On compare des gens qui font la même confiance à tout le reste, pour isoler ce que la confiance dans les réseaux a de particulier. |
| **Protocole public** | Les prédictions et les règles de décision sont publiées avant l'analyse. Ici, le code ne l'était pas : seules les empreintes de deux fichiers l'étaient, ce qui permet de vérifier qu'ils n'ont pas changé. |
| **Polarisation affective** | Écart entre la sympathie pour son camp et pour l'autre. |
| **Témoin** | Question dont on connaît la réponse. Si le calcul se trompe dessus, on se méfie du reste. |

## Reproduire

```bash
git clone https://github.com/nicolleremanto/reseaux-sociaux-et-vote.git
cd reseaux-sociaux-et-vote
pip install -r requirements.txt
```

Ouvrir `notebooks/rapport.ipynb` et faire **Run All** (Python 3.11 ou plus récent, moins d'une minute). Les tables nécessaires, environ 2 Mo, sont dans le dépôt, sauf celle de l'expérience Facebook, téléchargée automatiquement (connexion nécessaire la première fois).

Pour tout reconstruire depuis les sources (environ 15 Mo) :

```bash
make pipeline
```

Autres cibles : `make rapide` (depuis les tables versionnées), `make tests`, `make qualite`, `make figures`, `make rapport`, `make article` (tous les chiffres, figures et textes de l'article, avec pandoc). À chaque poussée, GitHub Actions lance les tests et exécute le notebook sur un clone neuf.

## Organisation du dépôt

```
src/reseaux/
├── config.py        sources, variables, seuils et leurs raisons
├── collect.py       téléchargement idempotent et manifeste
├── parse.py         formats d'origine → tables, exclusions, corrigé du quiz
├── analyse.py       régressions et réponses aux questions
├── litterature.py   études citées, extraits et vérification
├── robustesse.py    variantes, permutations et effets introduits
├── quality.py       contrôles de qualité
├── viz.py           figures du rapport
├── specificite.py   lien propre aux réseaux : écarts, décomposition, deux mondes, synthèses
├── mesure.py        fiabilité et analyse factorielle entre pays
├── confirmatoire.py les sept tests du protocole (empreinte publiée avant l'analyse)
├── puissance.py     puissance annoncée dans le protocole
├── complements.py   fragilité des tests, collision, facteur unique : ajouts de relecture
├── article.py       toutes les tables de l'article
├── viz_article.py   ses figures, en anglais et en français
└── pipeline.py      orchestration (python -m reseaux.pipeline)

notebooks/rapport.ipynb   le rapport
article/                  manuscrit, supplément, références, figures et tables (anglais)
docs/                     méthode, sources, protocole, journal des décisions
data/processed/           tables légères versionnées
reports/                  figures, resultats.json et article.json
tests/                    tests sur données fabriquées
```

## Limites

Par ordre de gravité :

1. **L'essentiel est peut-être hors de portée.** Ces expériences retirent un réseau à quelques personnes, quelques semaines, dans un monde où tous les autres y restent. Elles ne mesurent ni l'effet sur les médias, les partis et les candidats, ni celui de dix ans d'usage.
2. **Notre expérience est trop petite pour le vote** : elle ne verrait un effet de 6 points que dans 85 % des cas, et un effet de 2 points dans 19 %.
3. **La seule preuve causale que nous calculons est américaine et date de 2018.** Ni TikTok, ni la France.
4. **Les sondages mesurent la confiance dans les réseaux, pas leur usage**, et ne disent pas ce qui cause quoi. Ils ont été remplis par des volontaires de panels en ligne.
5. **Le vote et l'opinion sont déclarés**, et l'échantillon Facebook penche démocrate.
6. **Les études publiées sont une sélection**, pas une revue systématique.
