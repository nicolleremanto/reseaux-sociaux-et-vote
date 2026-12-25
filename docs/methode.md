# Méthode, et ce qu'elle ne permet pas de dire

Les décisions dans l'ordre où elles ont été prises, y compris celles qui ont été annulées.

## 1. L'expérience Facebook

**Le dispositif.** À l'automne 2018, des chercheurs demandent à chaque participant à quel prix il quitterait Facebook quatre semaines, puis tirent une offre au sort : 102 dollars pour environ un tiers, rien pour les autres, à six exceptions près. Ceux qui reçoivent l'offre et demandaient 102 dollars ou moins partent. Le questionnaire final suit les élections du 6 novembre.

**Exclusions**, dans cet ordre :

| Motif | Personnes | Raison |
| --- | --- | --- |
| réponses signalées peu fiables par les auteurs | 113 | leur propre critère |
| prix demandé supérieur à 102 dollars, ou illisible | 1 059 | l'offre ne pouvait pas les faire partir ; rangées avec les restés, qu'elles l'aient reçue ou non |
| offre de 102 dollars dans le groupe témoin | 1 | incohérence du fichier |

Restent 1 072 témoins et 578 personnes ayant quitté Facebook. `analyse.piege` montre ce que donnerait le fichier entier.

**Deux vérifications gratuites** (`analyse.effet_offre`). L'offre ayant été tirée au sort pour tous, on peut comparer ceux qui l'ont reçue aux autres sans exclure personne sur son prix : le suivi de la politique (−0,09 [−0,16 ; −0,01]) et le score au quiz (−2,6 points) baissent encore, le vote ne bouge pas. Et chez ceux qui demandaient
davantage, l'offre n'a fait partir personne : elle ne doit rien changer. C'est le cas (suivi de la politique 0,00 [−0,13 ; 0,13]), sauf que le quiz y baisse aussi un peu (−2,2 [−5,0 ; 0,6]) : à lui seul, il ne prouverait pas grand-chose.

**Effet mesuré.** Celui d'avoir été *tiré au sort pour partir*, qu'on ait tenu parole ou non. C'est la comparaison que le hasard garantit. Le temps passé chute de 71 minutes sur 81 : presque tous ont tenu parole.

**Modèle.** Régression linéaire du critère sur le groupe, le camp politique, l'origine, les études et le logarithme des minutes passées avant. Erreurs-types robustes (HC1), vérifiées contre `statsmodels`. Les covariables, mesurées avant l'expérience, ne servent qu'à gagner
en précision : sans elles, les conclusions sont les mêmes (variante « sans ajustement »).

**Critères.**

* *Quiz d'actualité.* Le corrigé n'est pas dans les fichiers publics. Il est déduit : une question est retenue si au moins 80 % des témoins qui osent répondre donnent la même réponse. Huit questions sur quinze passent. Le groupe qui a
  quitté Facebook n'intervient pas dans le choix. Risque : si une majorité se trompe, le score mesure le conformisme. Le contrôle vérifie que le score croît avec l'intérêt pour la politique (corrélation de 0,56).
* *Vote démocrate, vote républicain.* Part de **tous** les répondants, abstentionnistes compris (0 pour eux) : l'effet mêle donc choix et participation.
* *Polarisation sur les sujets.* Neuf questions, chacune orientée dans le sens où républicains et démocrates s'opposent chez les témoins, puis comptée positivement quand on penche du côté de son camp. Les indépendants sans préférence n'ont pas de valeur.
* *Polarisation affective.* Sympathie pour son camp moins sympathie pour l'autre.

**Onze critères, onze chances de se tromper.** Les valeurs q (Benjamini-Hochberg) disent quelle part de fausses alertes on accepte. Le temps passé sur Facebook n'est pas compté : c'est la manipulation.

**Permutations.** On redistribue 2 000 fois l'étiquette « a quitté Facebook », après avoir retiré l'effet des covariables. Les probabilités obtenues diffèrent de moins de 0,02 de celles de la régression.

**Puissance.** Plus petit effet visible quatre fois sur cinq = 2,80 × erreur-type : 6 points pour la participation, 5,7 pour le vote démocrate. Une simulation le confirme sans la formule : on rééchantillonne les témoins, on tire de nouveaux groupes au sort, on convertit x points d'électeurs, et on applique le modèle.

**Différence avec l'article.** Allcott et ses coauteurs disposent d'un questionnaire rempli avant l'expérience, avec les mêmes questions. Il réduit beaucoup le bruit, mais n'est pas dans les fichiers que nous avons trouvés. Leurs conclusions priment sur les nôtres quand elles diffèrent : ils trouvent −0,10 écart-type sur les sujets (significatif) et −0,06 sur les sentiments (non significatif), là où nous trouvons −0,07 et −0,05.

## 2. Les sondages

**Mesures.** Confiance de 0 à 10 dans neuf objets, dont les réseaux sociaux. Complots : moyenne de deux affirmations (propagation délibérée et secrète de virus, organisations secrètes influençant les décisions politiques). Populisme : moyenne de quatre affirmations.

**Trois modèles.** Sans ajustement ; à âge (et son carré), genre et études égaux ; puis à confiance moyenne égale dans les huit autres objets. Pondération de sondage, erreurs-types robustes. Le coefficient est l'écart entre une confiance de 0 et de 10, en écarts-types de l'attitude dans le pays.

**Pourquoi présenter les deux derniers ?** Parce qu'ils répondent à deux questions. Le deuxième décrit : ceux qui font confiance aux réseaux sont-ils plus complotistes ? Le troisième isole ce qui est propre aux réseaux, sachant que la confiance va par paquets. Le troisième n'est pas « le vrai » : si les réseaux
sapent la confiance dans les institutions, l'ajuster efface une partie de leur effet. **Aucun des deux n'est causal.**

**Une troisième quantité : l'écart aux autres objets.** Pour dire que les réseaux ont quelque chose de propre, il faut les comparer à la police, aux scientifiques, aux médias, chacun traité de la même façon. `specificite.ecarts` calcule la différence entre deux coefficients issus de modèles différents ; les fonctions d'influence donnent leur covariance, vérifiée par rééchantillonnage.

**Suppression ou collision ?** Deux histoires donnent exactement les mêmes corrélations. Dans la première, la confiance générale masque un lien propre aux réseaux. Dans la seconde, ce lien n'existe pas : il est fabriqué par l'ajustement, parce que les réseaux et un facteur caché agissent tous deux sur la confiance.
`specificite.deux_mondes` calcule ce que la seconde exige, et `complements.effet_requis` y ajoute un intervalle. Pour le populisme, elle reste possible partout, avec un facteur caché dont la corrélation avec le reste de la confiance et avec le populisme, *à confiance dans les réseaux égale*, irait de 0,29 à 0,56. Pour les complots, elle exige en France que la confiance dans les institutions *nourrisse* la croyance aux complots (+0,26 [0,14 ; 0,40]) : là, elle est peu crédible. Dans les deux enquêtes espagnoles et au Brésil, l'intervalle contient zéro : on ne peut pas trancher. Ailleurs, elle reste possible.

**Un artefact de l'ajustement ?** Si les neuf confiances et l'attitude n'avaient qu'un facteur commun, le lien à confiance égale serait légèrement négatif (de −0,15 à −0,03 selon l'enquête). Un lien positif n'est donc pas fabriqué par l'ajustement seul. Avec deux facteurs, il reste en général loin du lien observé, sauf en Argentine.

![Deux histoires causales et ce que la seconde exige](../reports/figures/16_deux_mondes.png)

**Tous les choix à la fois.** 5 120 calculs croisent enquête, question, covariables, poids, exclusions et façon de prendre en compte la confiance. De tous ces choix d'analyse, le dernier pèse le plus. Pour le populisme : 7 % de résultats positifs sans, 87 % avec ; pour les complots, 40 % et 92 %.

![Courbe de spécifications](../reports/figures/15_specifications.png)

**Synthèse.** Moyenne à effets aléatoires (Paule-Mandel), intervalle de Hartung-Knapp : avec huit enquêtes, il est plus large et plus honnête que l'intervalle classique.

**Réplication.** Le [protocole](protocole.md) a été publié avant le calcul, avec l'empreinte de `specificite.py` et `confirmatoire.py`. Le code a été publié ensuite. `analyse.py`, qu'ils importent, était public depuis la veille et n'a pas changé ; `config.py`, sans empreinte, a reçu deux ajouts. H1 à H5 tiennent quelle que soit l'enquête retirée. H6 et H7 sont fragiles : p = 0,080 si l'on corrige pour les sept tests, et H6 échoue quand les huit autres confiances entrent séparément, variante annoncée au protocole.

Quatre écarts : l'âge des fichiers de 2022 est un rang et non un nombre d'années (refait avec les tranches d'âge, mêmes verdicts) ; 27 personnes au code 99 sont écartées ; une seconde échelle de populisme et une coupe par âge (par tranches en 2022) ont été ajoutées après coup ; les épreuves de fragilité ont été ajoutées en relecture. La puissance annoncée se recalcule par `python -m reseaux.puissance`.

**Mesure.** Les échelles sont courtes et peu fiables (alpha de 0,54 à 0,76 pour les complots). Entre pays, les questions pèsent à peu près autant, mais les niveaux de réponse ne sont pas comparables : on compare des liens, jamais des moyennes. Le détail est dans le [supplément](../article/supplement.md).

**Répondre oui à tout.** Certaines personnes approuvent toutes les phrases qu'on leur propose, complots compris. On mesure cette tendance par l'accord moyen avec sept phrases modérées et pluralistes, à l'opposé du populisme. À tendance égale, le lien avec les complots tient : France +1,25, Espagne +0,73, Brésil +0,44, Pologne +0,31, Argentine +0,05.

**Vote.** Vote déclaré au premier tour de 2022, à une bonne année de distance. `robustesse.vote_france` refait le calcul candidat par candidat, à position gauche-droite égale, à tendance égale à dire oui, sans pondération, et séparément selon la confiance dans les institutions. Le lien vient de Le Pen ; il est divisé par deux à position
gauche-droite égale (mais cette position peut elle-même dépendre des réseaux) ; il n'est pas propre à ceux qui se méfient des institutions. Les intervalles des parts utilisent l'effectif efficace de Kish, qui tient compte des poids.

**Abandonné.** Les probabilités de vote futur parti par parti : elles montent toutes avec la confiance dans les réseaux, ce qui trahit une façon de répondre plus qu'une préférence.

## 3. Les forums Reddit

**Qui est silencieux ?** 268 invités sur 788 n'ont jamais rejoint leur groupe. Ils sont absents, pas silencieux : l'analyse porte sur les 520 inscrits.

**Perception.** Pour chaque groupe, semaine et sujet (au moins 10 réponses), on compare l'opinion moyenne réelle à l'opinion moyenne prêtée aux autres. La corrélation de 0,97 vient en partie des sujets : certains font l'unanimité partout.

**À sujet égal.** Régression de l'opinion prêtée aux autres sur l'opinion réelle des *autres* membres et sur la sienne, avec un effet propre à chaque sujet : 0,75 [0,47 ; 1,03] pour la première, 0,12 [0,06 ; 0,18] pour la seconde. Erreurs groupées par forum ; il n'y en a que six, l'intervalle est donc approximatif.

**Conditions de l'étude ignorées.** Les groupes différaient par leurs règles (modération, incitations). Les auteurs les étudient ; nous ne nous en servons pas.

## 4. Les pays

**Score.** Moyenne des scores populistes des partis (V-Party, 0 à 100), pondérée par leurs voix.

**Scrutins écartés.** Moins de 50 % des voix décrites, ou une liste de plus de 20 % des voix sans note. La seconde règle a été ajoutée après l'échec d'un contrôle : voir le [journal](journal.md).

**Quatre modèles**, du plus naïf au plus exigeant : tout confondu ; à année égale ; chaque pays avec lui-même ; les deux. Erreurs groupées par pays. Un test sur données fabriquées vérifie que deux tendances sans lien trompent le troisième modèle et pas le quatrième.

**Témoin.** L'internet de cinq ans plus tard ne peut pas agir sur une élection passée. Il est très corrélé à celui du moment : le témoin est donc peu sévère, et sert surtout à montrer que le modèle ne distingue pas les deux.

**Ce qu'on ne corrige pas.** Crises économiques, migrations, scandales : tout ce qui varie d'un pays à l'autre au même rythme qu'internet.

## 5. Les études publiées

Chaque chiffre est stocké avec l'extrait d'où il vient. `litterature.verifier` recherche cet extrait dans le résumé PubMed ou le texte intégral. Les articles n'étant pas redistribués, le dépôt versionne une empreinte de chaque extrait vérifié : retoucher un extrait fait échouer le contrôle.

Le choix des études est le nôtre : expériences à grande échelle sur l'arrêt, l'algorithme ou la publicité, plus quelques observations souvent citées. La grande expérience de 2020 a fait l'objet d'un [correctif](https://pubmed.ncbi.nlm.nih.gov/41849406/) en 2026 : il déclare le financement d'un relecteur par Facebook et ne touche pas aux résultats.

**Unités.** Le « vote Trump » de cette expérience vaut 1 pour Trump, −1 pour Biden, 0 sinon. Son effet de −0,026 est donc un écart Trump − Biden de 2,6 points, soit 1,16 point de part des voix entre les deux candidats. Les intervalles calculés à partir d'une erreur-type supposent une loi normale. Quand l'article ne donne qu'une valeur p, la figure n'a pas de trait.

## 6. Protection des personnes

Les données publiques d'origine sont déjà anonymes. Par prudence, les identifiants sont remplacés par des numéros, et ni l'État de résidence, ni le comté, ni le texte des messages ne sont versionnés. Les réponses individuelles de l'expérience Facebook ne sont pas versionnées du tout, faute de licence établie : elles sont téléchargées depuis une version figée de la source.
