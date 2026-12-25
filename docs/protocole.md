# Protocole de la réplication

Déposé publiquement le 25 décembre 2026, **avant** tout calcul de lien sur les données de réplication. L'horodatage est celui du commit sur GitHub.

## 1. Question

Le lien entre la confiance dans les réseaux sociaux et les attitudes complotistes ou populistes est-il propre aux réseaux, ou produit par la confiance générale et par le choix d'ajustement ?

## 2. Ce qui a déjà été vu

**Exploré librement** : cinq enquêtes UNED/YouGov de 2023 (France, Espagne, Pologne, Brésil, Argentine ; 7 494 personnes). Toutes les hypothèses ci-dessous en viennent. Elles ne peuvent donc pas les confirmer.

**Données de réplication** : [Zenodo 20772797](https://zenodo.org/records/20772797), Italie, Grèce et Espagne, 2022, Qualtrics, licence CC BY 4.0. Avant ce dépôt :

* le codebook, la note de méthode et la fiche Zenodo ont été lus ;
* un relecteur automatique du projet (un autre agent Claude) a téléchargé les fichiers et relevé les noms de colonnes et l'effectif (3 246 personnes). Il déclare n'avoir calculé aucun lien, et ses scripts conservés n'en contiennent pas. Cette déclaration ne peut pas être prouvée de l'extérieur ;
* l'auteur de l'analyse n'a ouvert aucun fichier de réponses.

L'Espagne figure dans les deux jeux (2022 et 2023), avec deux instituts et des personnes différentes.

## 3. Données et variables

Trois fichiers, un par pays. Ils sont dits complets si leur réunion a l'effectif de `df_south.csv`. Aucun poids n'est annoncé : analyse sans poids. S'il en existe un, il ira en sensibilité.

| Rôle | Réplication 2022 | Exploration 2023 | Échelle |
| --- | --- | --- | --- |
| confiance, neuf objets | trust1 à trust9 (réseaux : trust9) | Q15_111 à Q15_119 | 0 à 10 |
| complot, moyenne de 2 | social_views1.3, 1.4 | Q9_61, Q9_62 | 1 à 5 |
| populisme, moyenne de 4 | pol_ideas1.1, 1.4, 1.5, 1.7 | Q11_68, 71, 72, 74 | 1 à 5 |
| dire oui, moyenne de 7 (sensibilité) | pol_ideas1.8 à 1.14 | Q11_75 à 81 | 1 à 5 |
| covariables | âge, âge², genre, études | identiques | |

Les énoncés sont les mêmes. Exclusions : moins de 18 ans, valeur hors échelle, réponse manquante à une variable du modèle principal. Aucune autre. Avant tout lien, seules les distributions **variable par variable** seront regardées. Si un codage diffère du codebook (échelle de 1 à 11, par exemple), il sera ramené à l'échelle annoncée et l'écart sera déclaré.

## 4. Quantités

Régression linéaire dans chaque pays, erreurs robustes HC1. Coefficients pour dix points de confiance, en écarts-types de l'attitude dans le pays.

* **Descriptif** : lien des réseaux, à âge, genre et études égaux.
* **Conditionnel** : en ajoutant la confiance moyenne dans les huit autres objets.
* **Écart** : coefficient conditionnel des réseaux moins celui d'un autre objet, calculé de la même façon (sa propre moyenne des huit autres). La covariance entre les deux modèles est prise en compte par les fonctions d'influence.

**Synthèse des trois pays** pour les décisions : moyenne pondérée par la précision. Elle ne parle que de ces trois échantillons. L'intervalle à effets aléatoires (Paule-Mandel, Hartung-Knapp modifié) sera donné pour les trois, puis pour les huit échantillons. Avec trois échantillons il sera très large : c'est attendu, et cela interdit de généraliser à partir d'eux seuls.

## 5. Hypothèses principales

| | Critère | Quantité | Prédiction | Exploration |
| --- | --- | --- | --- | --- |
| H1 | populisme | conditionnel | > 0 | +0,38 |
| H2 | complot | conditionnel | > 0 | +0,51 |
| H3 | populisme | descriptif | < 0 | −0,28 |
| H4 | complot | réseaux − moyenne des huit autres | > 0 | +0,70 |
| H5 | populisme | réseaux − moyenne des huit autres | > 0 | +0,71 |
| H6 | complot | réseaux − **chacun** des huit autres | tous > 0 | plus faible : police, +0,34 |
| H7 | populisme | réseaux − **chacun** des huit autres | **pas** tous > 0 | plus faible : scientifiques, +0,12 [−0,03 ; 0,27] |

H1 et H3 ensemble forment le changement de signe. H6 est la spécificité au sens strict ; H7 prédit qu'elle échoue pour le populisme. Aucune prédiction pour le lien descriptif avec les complots : il changeait de signe selon le pays.

## 6. Règles de décision

**H1 à H5.** *Confirmée* si la synthèse a le sens prédit, avec p < 0,05 après correction de Holm sur les cinq tests bilatéraux, si au moins deux pays sur trois vont dans ce sens, et si aucun n'est significativement contraire. *Infirmée* si la synthèse est significative (p < 0,05) dans le sens opposé. Sinon *non confirmée*.

**H6.** *Confirmée* si les huit écarts de la synthèse sont positifs avec p < 0,05 chacun (exiger les huit dispense de corriger). *Infirmée* si l'écart le moins net a une borne haute à 90 % sous 0,30 écart-type. Sinon *non confirmée*.

**H7.** *Infirmée* si les huit écarts sont positifs et significatifs : le populisme serait alors spécifique aussi. *Confirmée* si l'écart le moins net a une borne haute à 90 % sous 0,30. Sinon *non confirmée* : l'absence de preuve n'est pas une preuve.

**Échec de l'étude.** « Le signe dépend de la quantité » est abandonné pour le populisme si H1 ou H3 n'est pas confirmée. « Les réseaux sont un cas à part pour les complots » est abandonné si H6 n'est pas confirmée, même si H4 l'est.

## 7. Puissance

Avec 1 080 personnes par pays et les estimations de l'exploration (4 000 tirages) : au moins 87 % pour H1 à H5, que les pays se ressemblent ou diffèrent autant qu'en 2023. **H6 et H7 sont peu puissantes** : 56 à 74 % pour H6, 28 à 43 % pour H7. Un « non confirmée » y serait peu informatif.

## 8. Analyses secondaires, annoncées mais sans rôle dans la décision

* S1. Le produit réseaux × confiance dans les autres objets est positif pour les deux critères, **et** il l'est aussi pour au moins cinq des huit autres objets : il ne serait donc pas propre aux réseaux. Il diminue quand on ajoute les carrés.
* S2. Pour le populisme, la baisse du coefficient vient plus du Parlement, des partis et des responsables politiques que des cinq autres objets.
* S3. Analyse factorielle multigroupe : charges égales acceptables (baisse du CFI ≤ 0,010), constantes égales refusées.
* S4. Mêmes signes avec des variables latentes, et avec chaque question d'attitude prise seule.
* S5. Ajout de la tendance à dire oui, de la position gauche-droite ; retrait des réponses en ligne droite ; huit confiances séparées.

Tout autre calcul sera présenté comme exploratoire.

## 9. Ce que la réplication ne pourra pas dire

Aucun résultat ne sera causal. Une suppression par la confiance générale et une collision (les réseaux agissent sur la confiance dans les institutions, qu'un facteur caché influence aussi) donnent les mêmes corrélations. On mesure la confiance dans les réseaux, pas leur usage.

## 10. Code

Écrit et testé sur données fabriquées avant ce dépôt. Fonctions : `confirmatoire.replication` et `confirmatoire.verdicts`. Empreintes SHA-256 :

* `src/reseaux/confirmatoire.py` : `d3d419b9c9d5c889ed781f6fefb11901a9a44c968b15660113b7fc8c403019dd`
* `src/reseaux/specificite.py` : `56d8bd63f6e7c5d9c45ca7145c9035d15451c31c638eb4bb589f9249e1b44349`
