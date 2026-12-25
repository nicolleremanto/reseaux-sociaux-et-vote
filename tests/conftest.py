"""Données fabriquées : les tests n'ont besoin d'aucun téléchargement."""

import numpy as np
import pandas as pd
import pytest

from reseaux import config


def fabriquer_facebook(n=1600, effet_vote=0.0, graine=0):
    """Expérience fictive : quitter Facebook retire 60 minutes, et « effet_vote » points de vote démocrate."""
    r = np.random.default_rng(graine)
    g = (np.arange(n) % 3 == 0).astype(int)
    camp = r.choice([-3, -2, -1, 0, 1, 2, 3], n)
    dem = r.random(n) * 100 < np.clip(50 - 15 * camp + effet_vote * g, 0, 100)
    suit = r.integers(1, 5, n).astype(float)
    return pd.DataFrame({
        "id": np.arange(n), "statut": "retenu", "quitte": g, "prix": r.uniform(5, 102, n), "camp": camp,
        "origine": r.choice(["White / Caucasian", "Black"], n), "etudes": r.choice(["Bachelor's degree", "High school"], n),
        "offre": 102.0 * g, "minutes_avant": r.uniform(20, 300, n), "minutes": np.clip(r.normal(80, 20, n) - 60 * g, 0, None),
        "suit_politique": suit, "suit_trump": r.integers(1, 5, n).astype(float), "actu_assurance": r.uniform(0, 100, n),
        "actu_score": np.clip(15 * suit + r.normal(20, 10, n), 0, 100), "vote": 100.0 * (r.random(n) < 0.7),
        "democrate": 100.0 * dem, "republicain": 100.0 * ~dem, "conviction": r.uniform(0, 100, n),
        "polar_sujets": r.normal(0.4, 0.5, n), "polar_affective": np.clip(r.normal(50, 20, n), -100, 100), "note_trump": r.uniform(0, 10, n),
        "croit_polarise": r.integers(0, 11, n).astype(float)})


def fabriquer_enquetes(n=1500, graine=0, liste=tuple(config.ENQUETES)):
    """Confiance générale commune à toutes les institutions ; seul l'excès de confiance dans les réseaux nourrit les complots."""
    r = np.random.default_rng(graine)
    t = []
    for pays in liste:
        generale = r.normal(5, 2, n)
        d = pd.DataFrame({c: np.clip(generale + r.normal(0, 1, n), 0, 10) for c in config.CONFIANCES})
        exces = d[config.RESEAUX] - generale
        d["complot"] = np.clip(3 + 0.5 * exces - 0.15 * (generale - 5) + r.normal(0, 0.3, n), 1, 5)
        d["populisme"] = np.clip(r.normal(3.5, 0.5, n), 1, 5)
        votes = [*config.RESULTAT_2022, "autre"]
        poids = np.array([*config.RESULTAT_2022.values(), 100 - sum(config.RESULTAT_2022.values())])
        t.append(d.assign(pays=pays, age=r.integers(18, 80, n), genre=r.integers(1, 3, n), etudes=r.integers(1, 6, n), poids=1.0, accord=r.uniform(1, 5, n),
                          droite=r.integers(0, 11, n), vote_2022=r.choice(votes, n, p=poids / poids.sum()) if pays == "France" else None))
    t = pd.concat(t, ignore_index=True)
    items = {c: (t[k] + r.normal(0, 0.4, len(t))).round().clip(1, 5) for k, cs in (("complot", config.COMPLOT), ("populisme", config.POPULISME)) for c in cs}
    return t.assign(**items, interet=1.0, akkerman=t["populisme"], tranche=pd.cut(t["age"], [0, 24, 34, 44, 54, 100], labels=False) + 1)


def fabriquer_reddit(n=400, graine=0):
    r = np.random.default_rng(graine)
    c = np.where(r.random(n) < 0.5, 0, r.geometric(0.1, n))
    return pd.DataFrame({"ParticipantID": np.arange(n), "on_reddit": 1, "commentaires": c, "toxiques": 0, "leftright": r.integers(1, 12, n) * 1.0,
                         "age": r.integers(18, 80, n) * 1.0, **{v: r.normal(0, 1, n) for v in ("eloignement_centre", "extremite", "polinterest",
                         "affective_polarization", "pol_cynicism", "comments_online")}})


def fabriquer_avis(graine=0, biais=0.0, n=30):
    r = np.random.default_rng(graine)
    lignes = []
    for groupe in "ABCDEF":
        for sujet in range(10):
            m = r.uniform(2, 5)
            for i in range(n):
                lignes.append((f"{groupe}{i}", groupe, 1, f"sujet {sujet}", np.clip(m + r.normal(0, 1), 1, 6), np.clip(m + biais + r.normal(0, .3), 1, 6)))
    return pd.DataFrame(lignes, columns=["id", "groupe", "semaine", "sujet", "moi", "autres"])


def fabriquer_scrutins(effet=0.0, graine=0, pays=80):
    """Internet et populisme montent partout ; « effet » est le vrai lien au sein des pays."""
    r = np.random.default_rng(graine)
    codes = ["BOL", "VEN", "DEU", "SWE", "NLD"] + [f"P{i:02d}" for i in range(pays)]
    lignes = []
    for i, c in enumerate(codes):
        niveau = {0: 80, 1: 80, 2: 10, 3: 10, 4: 10}.get(i, r.uniform(30, 40))
        vitesse = r.uniform(1, 3)
        for a in range(1991, 2020, 4):
            net = min(vitesse * (a - 1990) + r.uniform(0, 1), 100)
            lignes.append((c, a, net, niveau + 0.4 * (a - 1990) * (i > 4) + effet * net + r.normal(0, 1)))
    t = pd.DataFrame(lignes, columns=["code", "annee", "internet", "score"])
    return t.assign(score=t["score"].clip(0, 100), voix=95.0, part_populiste=10.0, region=5.0, internet_futur=t["internet"] + 5, liste_sans_note=0.0)


@pytest.fixture(scope="session")
def jeu():
    return {"facebook": fabriquer_facebook(), "enquetes": fabriquer_enquetes(),
            "replication": fabriquer_enquetes(800, 1, tuple(config.FICHIERS_REPLICATION)), "participants": fabriquer_reddit(),
            "avis": fabriquer_avis(), "scrutins": fabriquer_scrutins()}
