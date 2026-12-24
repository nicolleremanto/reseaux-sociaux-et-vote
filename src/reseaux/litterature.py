"""Études publiées : chaque chiffre est accompagné de l'extrait d'où il vient, et vérifié mot pour mot."""

from __future__ import annotations

import hashlib
import html
import re

import numpy as np
import pandas as pd

OFF, ON = "quitter la plateforme ou l'algorithme", "y entrer"

# Effets en écarts-types. « bas » et « haut » manquent quand l'article donne seulement une valeur p.
# Le signe est celui de l'article : effet de l'intervention, pas des réseaux sociaux.
EFFETS = pd.DataFrame([
    ("Facebook, États-Unis 2020", "polarisation affective", -0.031, -0.062, 0.000, "38739793", "11126999",
     "95% CI bounds = − 0.062 , − 0.000"),
    ("Instagram, États-Unis 2020", "polarisation affective", -0.030, -0.064, 0.003, "38739793", "11126999",
     "reduced affective polarization by 0.031 and 0.030 SD"),
    ("Facebook, Bosnie 2019", "hostilité envers l'autre groupe", 0.24, 0.24 - 1.96 * 0.105, 0.24 + 1.96 * 0.105,
     "34131075", "8237683", "reducing the feeling thermometer score by 0.24 SD (SE = 0.105"),
    ("Facebook, États-Unis 2020", "connaissance de l'actualité", -0.098, np.nan, np.nan, "38739793", "11126999",
     "decreased news knowledge by a point estimate of 0.098 SD"),
    ("Facebook, Bosnie 2019", "connaissance de l'actualité", -0.27, -0.27 - 1.96 * 0.106, -0.27 + 1.96 * 0.106,
     "34131075", "8237683", "a reduction of news knowledge by 0.27 SD (SE = 0.106"),
    ("Facebook, France 2022", "connaissance de l'actualité", -0.07, np.nan, np.nan, "39386992", "11461047",
     "d = – 0.07 , p = 0.003"),
    ("Facebook, synthèse des essais", "connaissance de l'actualité", -0.09, np.nan, np.nan, "39386992", "11461047",
     "deactivating Facebook decreases knowledge about politics by 0.09 s.d."),
    ("Facebook, États-Unis 2020", "participation politique", -0.167, np.nan, np.nan, "38739793", "11126999",
     "by point estimates of 0.167 and 0.090 SD"),
    ("Instagram, États-Unis 2020", "participation politique", -0.090, np.nan, np.nan, "38739793", "11126999",
     "by point estimates of 0.167 and 0.090 SD"),
    ("Facebook, États-Unis 2020", "distinguer le vrai du faux", 0.042, np.nan, np.nan, "38739793", "11126999",
     "Facebook deactivation increased fact knowledge by 0.042 SD"),
    ("Facebook, États-Unis 2018", "polarisation affective", -0.06, np.nan, np.nan, "38739793", "11126999",
     "a statistically insignificant reduction of 0.06 SD in a measure of affective polarization"),
    ("Facebook, États-Unis 2018", "polarisation sur les sujets", -0.10, np.nan, np.nan, "38739793", "11126999",
     "a significant reduction of 0.10 SD in a measure of issue polarization"),
    ("Facebook ou Instagram, États-Unis 2020", "polarisation sur les sujets", np.nan, -0.04, 0.04, "38739793", "11126999",
     "significantly affected issue polarization , and the 95% CI bounds rule out effects of ± 0.04 SD"),
], columns=["etude", "issue", "effet", "bas", "haut", "pmid", "pmc", "extrait"])

# Effets sur le vote, en points de pourcentage.
VOTE = pd.DataFrame([
    # La variable publiée vaut 1 pour Trump, -1 pour Biden, 0 sinon : 0,026 unité = 2,6 points d'écart Trump-Biden.
    ("Quitter Facebook, 2020", "écart Trump − Biden", -2.6, -4.6, -0.5, "38739793", "11126999",
     "a reduction of 0.026 units ( P = 0.015 , Q = 0.076 , 95% CI bounds = − 0.046 , − 0.005 )"),
    ("Message « j'ai voté » des amis, 2010", "participation", 0.39, 0.39 - 1.96 * 0.17, 0.39 + 1.96 * 0.17, "22972300", "3834737",
     "users who received the social message were 0.39% (s.e.m., 0.17%; t -test, P =0.02) more likely to vote"),
    ("Le même message, sans les amis, 2010", "participation", 0.0, -1.96 * 0.28, 1.96 * 0.28, "22972300", "3834737",
     "treatment effect 0.00%, s.e.m., 0.28%; P =0.98"),
    # L'article exclut les effets de plus de 1,6 point sans donner ici l'estimation centrale.
    ("Quitter Facebook ou Instagram, 2020", "participation", np.nan, -1.6, 1.6, "38739793", "11126999",
     "rule out effects larger than about 1.6 percentage points in either direction"),
    ("Huit mois de publicité anti-Trump, 2020 : pro-Biden", "participation", 0.4, 0.4 - 1.96 * 0.2, 0.4 + 1.96 * 0.2,
     "36635584", "", "increased voting among Biden leaners by 0.4 percentage points (s.e. = 0.2 pp)"),
    ("Huit mois de publicité anti-Trump, 2020 : pro-Trump", "participation", -0.3, -0.3 - 1.96 * 0.3, -0.3 + 1.96 * 0.3,
     "36635584", "", "decreased voting among Trump leaners by 0.3 percentage points (s.e. = 0.3 pp)"),
    ("Comptes russes sur Twitter, 2016 (observé)", "vote Trump", -0.18, -1.15, 0.78, "36624094", "9829855",
     "a −0.18 percentage point decrease in vote for Trump (90% CI: −1.15, 0.78)"),
], columns=["etude", "issue", "effet", "bas", "haut", "pmid", "pmc", "extrait"])

# Part de l'exposition qui revient à la petite part d'utilisateurs la plus exposée.
CONCENTRATION = pd.DataFrame([
    ("Fausses informations, Twitter 2016", 1, 80, "30679368", "",
     "Only 1% of individuals accounted for 80% of fake news source exposures"),
    ("Propagande russe, Twitter 2016", 1, 70, "36624094", "", "only 1% of users accounted for 70% of exposures"),
], columns=["etude", "part_utilisateurs", "part_exposition", "pmid", "pmc", "extrait"])

CONSTATS = pd.DataFrame([
    ("38739793", "11126999", "Allcott 2024, vote Trump", "two-party vote share within our sample is 1.16 percentage points"),
    ("38739793", "", "Allcott 2024, connaissances", "Facebook deactivation had no significant effect on an index of knowledge"),
    ("41708846", "13061628", "Algorithme de X, 2023", "0.08 s.d. more likely to consider them completely unacceptable"),
    ("38739793", "11126999", "Allcott 2024, vote Trump", "This effect falls just short of our preregistered significance threshold"),
    ("41708846", "13061628", "Algorithme de X, 2023", "prioritized a conservative policy agenda over a liberal one by 0.11 s.d."),
    ("41708846", "", "Algorithme de X, 2023", "switching from the algorithmic to the chronological feed had no comparable effects"),
    ("41708846", "", "Algorithme de X, 2023", "Neither switching the algorithm on nor switching it off "
     "significantly affected affective polarization or self-reported partisanship"),
    ("37500978", "10396953", "Nyhan 2023, sources amies", "We can confidently rule out effects of ±0.12 s.d. or more on each of these outcomes"),
    ("37500978", "10396953", "Nyhan 2023, sources amies", "declined to 36.2% in the treatment group while remaining stable at 53.7% in the control group"),
    ("37498999", "", "Guess 2023, fil chronologique", "did not significantly alter levels of issue polarization, affective "
     "polarization, political knowledge, or other key attitudes during the 3-month study period"),
    ("37499012", "", "Guess 2023, partages", "does not significantly affect political polarization or any measure of "
     "individual-level political attitudes"),
    ("41308156", "", "Piccardi 2025, hostilité filtrée", "shifted out-party partisan animosity by more than 2 points on a "
     "100-point feeling thermometer"),
    ("30154168", "", "Bail 2018, opinions adverses", "Republicans who followed a liberal Twitter bot became substantially "
     "more conservative posttreatment"),
    ("31767743", "", "Bail 2020, comptes russes", "we find no evidence that interaction with IRA accounts substantially impacted "
     "6 distinctive measures of political attitudes and behaviors"),
    ("33782116", "", "Guess 2021, médias partisans", "a lasting and meaningful decrease in trust in the mainstream media up to 1 y later"),
    ("36624094", "9829855", "Eady 2023, marge du Wisconsin", "in Wisconsin, was 0.77 percentage points"),
    ("34934011", "", "Huszár 2022, amplification", "In six out of seven countries studied, the mainstream political right enjoys "
     "higher algorithmic amplification than the mainstream political left"),
    ("37499003", "", "González-Bailón 2023, ségrégation", "ideological segregation is high and increases as we shift from "
     "potential exposure to actual exposure to engagement"),
    ("22972300", "", "Bond 2012, message « j'ai voté »", "the messages directly influenced political self-expression, "
     "information seeking and real-world voting behaviour of millions of people"),
    ("32917601", "", "Coppock 2020, publicité politique", "We find small average effects on candidate favorability and vote"),
    ("41772056", "", "Allcott 2026, publicité politique", "we found no detectable effects of removing political ads on political "
     "knowledge, polarization, perceived legitimacy of the election, political participation (including campaign contributions), "
     "candidate favourability and turnout"),
    ("36344657", "", "Lorenz-Spreen 2023, revue", "declining political trust, increasing populism and growing polarization, are "
     "likely to be detrimental to democracy and were more pronounced in established democracies"),
    ("39386992", "", "Arceneaux 2024, France 2022", "deactivating Facebook had no overall effect on the level of political or social "
     "polarization during the election"),
], columns=["pmid", "pmc", "source", "extrait"])

# La question découpée en mécanismes, avec le verdict que nous en tirons. « ici » : mesuré dans ce dépôt.
SYNTHESE = pd.DataFrame([
    ("Changer directement le bulletin", "petit effet possible : un indice sérieux, non confirmé", "expériences"),
    ("Faire voter ou s'abstenir", "oui, de quelques dixièmes de point", "expériences"),
    ("Informer sur l'actualité", "oui, un peu ; peut-être aussi désinformer", "expériences"),
    ("Déplacer priorités et opinions du moment", "oui sur X en 2023, non sur Facebook en 2020", "expériences"),
    ("Faire détester l'autre camp", "faible, et contradictoire", "expériences"),
    ("Faire croire aux complots", "lien net dans trois pays, fragile dans un quatrième, cause inconnue", "sondages"),
    ("Déformer l'image de l'opinion", "peu, dans de petits forums", "une expérience"),
    ("Faire monter les partis populistes", "indécidable avec ces données", "comparaison de pays"),
], columns=["mecanisme", "verdict", "preuve"])


def pmids() -> list[str]:
    return sorted(set(EFFETS["pmid"]) | set(VOTE["pmid"]) | set(CONCENTRATION["pmid"]) | set(CONSTATS["pmid"]))


def pmcs() -> list[str]:
    return sorted((set(EFFETS["pmc"]) | set(VOTE["pmc"]) | set(CONSTATS["pmc"])) - {""})


def _normaliser(texte: str) -> str:
    """Les balises, espaces fines et entités varient d'un format à l'autre, pas les mots."""
    texte = html.unescape(re.sub(r"<[^>]+>", " ", texte))
    texte = re.sub(r"[–−‒]", "-", texte)
    return re.sub(r"\s+", "", texte)


def empreinte(extrait: str) -> str:
    return hashlib.sha256(_normaliser(extrait).encode()).hexdigest()[:16]


def extraits() -> pd.DataFrame:
    t = pd.concat([EFFETS.rename(columns={"etude": "source"}), VOTE.rename(columns={"etude": "source"}),
                   CONCENTRATION.rename(columns={"etude": "source"}), CONSTATS], ignore_index=True)
    t = t[["pmid", "pmc", "source", "extrait"]]
    return t.assign(empreinte=t["extrait"].map(empreinte))


def verifier(resumes: str, textes: dict[str, str]) -> pd.DataFrame:
    """Chaque extrait est-il mot pour mot dans le résumé, ou le texte intégral, de la bonne étude ?"""
    par_pmid = {}
    for bloc in re.split(r"\n\n\n(?=\d+\. )", resumes):
        m = re.search(r"^PMID: (\d+)", bloc, re.M)
        if m:
            par_pmid[m.group(1)] = _normaliser(bloc)
    corps = {k: _normaliser(v) for k, v in textes.items()}
    t = extraits()
    t["trouve"] = [_normaliser(r.extrait) in (corps.get(r.pmc, "") if r.pmc else par_pmid.get(r.pmid, ""))
                   for r in t.itertuples()]
    return t[["pmid", "pmc", "source", "empreinte", "trouve"]]


def relire(versionnees: pd.DataFrame) -> pd.DataFrame:
    """Sans les articles, on se fie au contrôle versionné, mais seulement pour les extraits inchangés."""
    verifies = set(versionnees.loc[versionnees["trouve"], "empreinte"])
    t = extraits()
    return t.assign(trouve=t["empreinte"].isin(verifies))[["pmid", "pmc", "source", "empreinte", "trouve"]]
