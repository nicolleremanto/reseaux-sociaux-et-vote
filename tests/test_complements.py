"""Analyses ajoutées en relecture, sur des données dont on connaît la réponse."""

import numpy as np
import pandas as pd
import pytest

from reseaux import article, config
from reseaux import complements as co
from reseaux import confirmatoire as cf
from reseaux import puissance as pu
from reseaux import specificite as sp


def test_facteurs_retrouve_un_facteur_exact():
    l = np.array([.9, .8, .7, .6, .5, .4])
    R = np.outer(l, l)
    np.fill_diagonal(R, 1)
    assert co.facteurs(R, 1) == pytest.approx(R, abs=1e-4)


def test_facteurs_deux_facteurs():
    """Deux facteurs exacts : un seul ne suffit pas, deux suffisent."""
    L = np.array([[.8, 0], [.7, .1], [.6, .2], [.7, 0], [.1, .8], [0, .7], [.2, .6], [0, .8]])
    R = L @ L.T
    np.fill_diagonal(R, 1)
    assert co.facteurs(R, 2) == pytest.approx(R, abs=1e-3)
    assert np.abs(co.facteurs(R, 1) - R).max() > 0.1


def _monde(n=6000, propre=0.0, graine=0):
    """Une confiance générale unique, liée négativement à l'attitude ; « propre » : lien direct des réseaux."""
    r = np.random.default_rng(graine)
    g = r.normal(size=n)
    t = pd.DataFrame({o: 5 + 1.5 * g + r.normal(size=n) for o in sp.OBJETS})
    t["complot"] = -0.5 * g + propre * (t[sp.RESEAUX] - 5) + r.normal(size=n)
    return t.assign(age=r.integers(18, 80, n), genre=r.integers(1, 3, n), etudes=r.integers(1, 6, n), poids=1.0, pays="A")


def test_lien_implique():
    t = _monde()
    a, _ = sp.coefficients(t, "complot")
    observe = a.query("quantite == 'conditionnel' and objet == @sp.RESEAUX")["effet"].item()
    r = co.lien_implique(t, "complot")
    assert r["observe"] == pytest.approx(observe, abs=1e-6)                # même calcul que les moindres carrés
    assert r["un_facteur"] < 0 and r["observe"] == pytest.approx(r["un_facteur"], abs=0.15)
    p = co.lien_implique(_monde(propre=0.3), "complot")
    assert p["observe"] > 1 and p["observe"] - p["un_facteur"] > 0.5       # un lien propre ne se confond pas avec le facteur commun


def test_effet_requis():
    t = _monde(3000)                       # lien descriptif négatif : la collision reste possible
    r = co.effet_requis(t, "complot", 200)
    m = sp.deux_mondes(*sp.correlations(t, "complot"))
    assert r["requis"] == pytest.approx(m["institutions_vers_attitude_B"]) and r["force"] == pytest.approx(m["force_B"])
    assert r["requis_bas"] < r["requis"] < r["requis_haut"] and r["statut"] == "compatible"
    assert co.effet_requis(_monde(3000, propre=0.6), "complot", 200)["exclu"]


def _est(police):
    lignes = []
    for i, pays in enumerate("ABC"):
        for c in sp.CRITERES:
            for q in ("descriptif", "conditionnel", "écart à la moyenne des huit"):
                lignes.append((pays, c, q, 0.5, 0.1, 0.0))
            for o in sp.AUTRES:
                n = config.CONFIANCES[o]
                lignes.append((pays, c, f"écart : {n}", police[i] if n == "Police" else 0.8, 0.1, 0.0))
    return pd.DataFrame(lignes, columns=["pays", "critere", "quantite", "effet", "es", "p"])


def test_retrait_et_holm():
    est = _est([0.9, 0.0, 0.0])
    v = pd.DataFrame({"hypothese": ["H1", "H6"], "critere": ["populisme", "complot"], "quantite": ["conditionnel", "écart : Police"], "p": [0.001, 0.04]})
    r = co.retrait(est, v).query("hypothese == 'H6'").set_index("sans")
    assert r.loc["aucun", "effet"] == pytest.approx(0.3) and r.loc["aucun", "nets"] == 8
    assert r.loc["A", "effet"] == pytest.approx(0) and r.loc["A", "nets"] == 7 and r.loc["A", "moins_net"] == "Police"
    assert co.holm_sept(v)["p_holm_sept"].tolist() == pytest.approx([0.002, 0.04])


def test_espagne_reunie():
    pays = ["France", "Espagne", "Espagne 2022"]
    m = pd.DataFrame({"pays": pays, "critere": "complot", "quantite": "conditionnel", "objet": sp.RESEAUX, "libelle": "x", "effet": [0.2, 0.4, 0.8], "es": 0.1})
    e = m.assign(compare_a="Q15_113", libelle="Police")
    r = co.espagne_reunie(m, e).set_index("quantite")
    assert set(r["k"]) == {2} and r.loc["conditionnel", "effet"] == pytest.approx((0.2 + 0.6) / 2, abs=0.05)


def test_puissance(jeu):
    """Fort lien fabriqué avec les complots, aucun avec le populisme."""
    p = pu.puissance(jeu["enquetes"], 200).set_index(["hypothese", "pays"])["puissance"]
    assert p["H2", "homogène"] == 1 and p["H1", "homogène"] < 0.2 and p.between(0, 1).all() and len(p) == 14


def test_age_de_2022_par_tranches():
    t = pd.DataFrame({"age": [30, 60, 30, 60, 30], "tranche": [np.nan, np.nan, 5, 2, 0]})
    assert article.moins_de_45(t).tolist() == [True, False, False, True, False]
