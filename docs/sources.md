# Provenance des données

Collecte de référence : 24 décembre 2026. `data/processed/manifeste.json` donne, pour chaque fichier, la taille et l'empreinte SHA-256.

| Source | Contenu | Conditions |
| --- | --- | --- |
| [Allcott, Braghieri, Eichmeyer et Gentzkow (2020)](https://doi.org/10.1257/aer.20190658), par une [copie publique sur GitHub](https://github.com/chrishwiggins/facebook-deactivation-welfare) | expérience « quitter Facebook » de 2018 | données de réplication publiques, licence non établie : **non redistribuées**, téléchargées à l'exécution depuis une version figée |
| UNED 2023 : [France](https://zenodo.org/records/12706958), [Espagne](https://zenodo.org/records/12706315), [Pologne](https://zenodo.org/records/20560547), [Brésil](https://zenodo.org/records/20559913), [Argentine](https://zenodo.org/records/20557661) | attitudes politiques, 7 494 personnes (Olivas Osuna et coll.) | CC BY 4.0 |
| [Oswald et Lorenz-Spreen (2025)](https://zenodo.org/records/16109520) | forums Reddit créés pour l'étude, été 2024 | CC BY 4.0 |
| [V-Party](https://www.v-dem.net/data/v-party-dataset/) (V-Dem), par le paquet [vdemdata](https://github.com/vdeminstitute/vdemdata) | positions et voix des partis | citer V-Dem |
| [Our World in Data](https://ourworldindata.org/grapher/share-of-individuals-using-the-internet), d'après l'UIT | part de la population connectée | CC BY 4.0 |
| Résultats du premier tour de 2022 | Conseil constitutionnel | information publique |
| [PubMed et PubMed Central](https://pubmed.ncbi.nlm.nih.gov/) (NCBI) | résumés et textes pour vérifier les citations | non redistribués |
| [Olivas Osuna et coll., Italie, Grèce et Espagne 2022](https://zenodo.org/records/20772797) | mêmes questions, 3 246 personnes, terrain de Qualtrics du 23 mars au 5 avril 2022 ; réservé à la réplication | CC BY 4.0 |

## Pièges rencontrés

* **Facebook** : 1 059 personnes que l'offre ne pouvait pas faire partir sont rangées avec les restés, y compris celles qui l'ont refusée.
* **Facebook** : le corrigé du quiz et le questionnaire d'avant l'expérience manquent.
* **UNED** : mêmes questions, mais la casse des variables et les codes d'études changent d'un pays à l'autre ; le nom du fichier aussi.
* **UNED 2022** : `age_yrs` n'est pas un âge mais le rang de l'âge dans le fichier, et 99 code une non-réponse au genre et aux études ; le codebook ne dit ni l'un ni l'autre.
* **V-Party** : les listes de coalition ont des voix mais pas de note.
* **Reddit** : trois personnes ont écrit sans être notées comme inscrites.

## Études citées dans le rapport

Celles de l'article sont dans `article/references.bib`, écrit et vérifié par `article/references.py`.

| Source | PMID | Extrait vérifié |
| --- | --- | --- |
| Facebook, États-Unis 2020 | [38739793](https://pubmed.ncbi.nlm.nih.gov/38739793/) | 95% CI bounds = − 0.062 , − 0.000 |
| Instagram, États-Unis 2020 | [38739793](https://pubmed.ncbi.nlm.nih.gov/38739793/) | reduced affective polarization by 0.031 and 0.030 SD |
| Facebook, Bosnie 2019 | [34131075](https://pubmed.ncbi.nlm.nih.gov/34131075/) | reducing the feeling thermometer score by 0.24 SD (SE = 0.105 |
| Facebook, États-Unis 2020 | [38739793](https://pubmed.ncbi.nlm.nih.gov/38739793/) | decreased news knowledge by a point estimate of 0.098 SD |
| Facebook, Bosnie 2019 | [34131075](https://pubmed.ncbi.nlm.nih.gov/34131075/) | a reduction of news knowledge by 0.27 SD (SE = 0.106 |
| Facebook, France 2022 | [39386992](https://pubmed.ncbi.nlm.nih.gov/39386992/) | d = – 0.07 , p = 0.003 |
| Facebook, synthèse des essais | [39386992](https://pubmed.ncbi.nlm.nih.gov/39386992/) | deactivating Facebook decreases knowledge about politics by 0.09 s.d. |
| Facebook, États-Unis 2020 | [38739793](https://pubmed.ncbi.nlm.nih.gov/38739793/) | by point estimates of 0.167 and 0.090 SD |
| Facebook, États-Unis 2020 | [38739793](https://pubmed.ncbi.nlm.nih.gov/38739793/) | Facebook deactivation increased fact knowledge by 0.042 SD |
| Facebook, États-Unis 2018 | [38739793](https://pubmed.ncbi.nlm.nih.gov/38739793/) | a statistically insignificant reduction of 0.06 SD in a measure of affective polarization |
| Facebook, États-Unis 2018 | [38739793](https://pubmed.ncbi.nlm.nih.gov/38739793/) | a significant reduction of 0.10 SD in a measure of issue polarization |
| Facebook ou Instagram, États-Unis 2020 | [38739793](https://pubmed.ncbi.nlm.nih.gov/38739793/) | significantly affected issue polarization , and the 95% CI bounds rule out effects of ± 0.04 SD |
| Quitter Facebook, 2020 | [38739793](https://pubmed.ncbi.nlm.nih.gov/38739793/) | a reduction of 0.026 units ( P = 0.015 , Q = 0.076 , 95% CI bounds = − 0.046 , − 0.005 ) |
| Message « j'ai voté » des amis, 2010 | [22972300](https://pubmed.ncbi.nlm.nih.gov/22972300/) | users who received the social message were 0.39% (s.e.m., 0.17%; t -test, P =0.02) more likely to vote |
| Le même message, sans les amis, 2010 | [22972300](https://pubmed.ncbi.nlm.nih.gov/22972300/) | treatment effect 0.00%, s.e.m., 0.28%; P =0.98 |
| Quitter Facebook ou Instagram, 2020 | [38739793](https://pubmed.ncbi.nlm.nih.gov/38739793/) | rule out effects larger than about 1.6 percentage points in either direction |
| Huit mois de publicité anti-Trump, 2020 : pro-Biden | [36635584](https://pubmed.ncbi.nlm.nih.gov/36635584/) | increased voting among Biden leaners by 0.4 percentage points (s.e. = 0.2 pp) |
| Huit mois de publicité anti-Trump, 2020 : pro-Trump | [36635584](https://pubmed.ncbi.nlm.nih.gov/36635584/) | decreased voting among Trump leaners by 0.3 percentage points (s.e. = 0.3 pp) |
| Comptes russes sur Twitter, 2016 (observé) | [36624094](https://pubmed.ncbi.nlm.nih.gov/36624094/) | a −0.18 percentage point decrease in vote for Trump (90% CI: −1.15, 0.78) |
| Fausses informations, Twitter 2016 | [30679368](https://pubmed.ncbi.nlm.nih.gov/30679368/) | Only 1% of individuals accounted for 80% of fake news source exposures |
| Propagande russe, Twitter 2016 | [36624094](https://pubmed.ncbi.nlm.nih.gov/36624094/) | only 1% of users accounted for 70% of exposures |
| Allcott 2024, vote Trump | [38739793](https://pubmed.ncbi.nlm.nih.gov/38739793/) | two-party vote share within our sample is 1.16 percentage points |
| Allcott 2024, connaissances | [38739793](https://pubmed.ncbi.nlm.nih.gov/38739793/) | Facebook deactivation had no significant effect on an index of knowledge |
| Algorithme de X, 2023 | [41708846](https://pubmed.ncbi.nlm.nih.gov/41708846/) | 0.08 s.d. more likely to consider them completely unacceptable |
| Allcott 2024, vote Trump | [38739793](https://pubmed.ncbi.nlm.nih.gov/38739793/) | This effect falls just short of our preregistered significance threshold |
| Algorithme de X, 2023 | [41708846](https://pubmed.ncbi.nlm.nih.gov/41708846/) | prioritized a conservative policy agenda over a liberal one by 0.11 s.d. |
| Algorithme de X, 2023 | [41708846](https://pubmed.ncbi.nlm.nih.gov/41708846/) | switching from the algorithmic to the chronological feed had no comparable effects |
| Algorithme de X, 2023 | [41708846](https://pubmed.ncbi.nlm.nih.gov/41708846/) | Neither switching the algorithm on nor switching it off significantly affected affective polarization or self-reported partisanship |
| Nyhan 2023, sources amies | [37500978](https://pubmed.ncbi.nlm.nih.gov/37500978/) | We can confidently rule out effects of ±0.12 s.d. or more on each of these outcomes |
| Nyhan 2023, sources amies | [37500978](https://pubmed.ncbi.nlm.nih.gov/37500978/) | declined to 36.2% in the treatment group while remaining stable at 53.7% in the control group |
| Guess 2023, fil chronologique | [37498999](https://pubmed.ncbi.nlm.nih.gov/37498999/) | did not significantly alter levels of issue polarization, affective polarization, political knowledge, or other key attitudes during the 3-month study period |
| Guess 2023, partages | [37499012](https://pubmed.ncbi.nlm.nih.gov/37499012/) | does not significantly affect political polarization or any measure of individual-level political attitudes |
| Piccardi 2025, hostilité filtrée | [41308156](https://pubmed.ncbi.nlm.nih.gov/41308156/) | shifted out-party partisan animosity by more than 2 points on a 100-point feeling thermometer |
| Bail 2018, opinions adverses | [30154168](https://pubmed.ncbi.nlm.nih.gov/30154168/) | Republicans who followed a liberal Twitter bot became substantially more conservative posttreatment |
| Bail 2020, comptes russes | [31767743](https://pubmed.ncbi.nlm.nih.gov/31767743/) | we find no evidence that interaction with IRA accounts substantially impacted 6 distinctive measures of political attitudes and behaviors |
| Guess 2021, médias partisans | [33782116](https://pubmed.ncbi.nlm.nih.gov/33782116/) | a lasting and meaningful decrease in trust in the mainstream media up to 1 y later |
| Eady 2023, marge du Wisconsin | [36624094](https://pubmed.ncbi.nlm.nih.gov/36624094/) | in Wisconsin, was 0.77 percentage points |
| Huszár 2022, amplification | [34934011](https://pubmed.ncbi.nlm.nih.gov/34934011/) | In six out of seven countries studied, the mainstream political right enjoys higher algorithmic amplification than the mainstream political left |
| González-Bailón 2023, ségrégation | [37499003](https://pubmed.ncbi.nlm.nih.gov/37499003/) | ideological segregation is high and increases as we shift from potential exposure to actual exposure to engagement |
| Bond 2012, message « j'ai voté » | [22972300](https://pubmed.ncbi.nlm.nih.gov/22972300/) | the messages directly influenced political self-expression, information seeking and real-world voting behaviour of millions of people |
| Coppock 2020, publicité politique | [32917601](https://pubmed.ncbi.nlm.nih.gov/32917601/) | We find small average effects on candidate favorability and vote |
| Allcott 2026, publicité politique | [41772056](https://pubmed.ncbi.nlm.nih.gov/41772056/) | we found no detectable effects of removing political ads on political knowledge, polarization, perceived legitimacy of the election, political participation (including campaign contributions), candidate favourability and turnout |
| Lorenz-Spreen 2023, revue | [36344657](https://pubmed.ncbi.nlm.nih.gov/36344657/) | declining political trust, increasing populism and growing polarization, are likely to be detrimental to democracy and were more pronounced in established democracies |
| Arceneaux 2024, France 2022 | [39386992](https://pubmed.ncbi.nlm.nih.gov/39386992/) | deactivating Facebook had no overall effect on the level of political or social polarization during the election |
