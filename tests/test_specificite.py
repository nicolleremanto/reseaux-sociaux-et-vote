"""Chaque calcul de l'article sur des données dont on connaît la réponse."""

import numpy as np
import pandas as pd
import pytest

from reseaux import analyse, config, mesure
from reseaux import confirmatoire as cf
from reseaux import specificite as sp


def population(n=1500, graine=0, propre=0.0, propre_science=0.0, general=-0.25, pays="A"):
    """Une confiance générale, neuf objets, et un effet propre éventuel des réseaux ou des scientifiques."""
    r = np.random.default_rng(graine)
    g = r.normal(0, 1, n)
    e = {c: r.normal(0, 1, n) for c in sp.OBJETS}
    t = pd.DataFrame({c: 5 + 1.2 * g + 1.2 * e[c] for c in sp.OBJETS})
    y = general * g + propre * e[sp.RESEAUX] + propre_science * e["Q15_117"]
    for items in (config.COMPLOT, config.POPULISME):
        for c in items:
            t[c] = 3 + 0.7 * y + r.normal(0, 0.8, n)
    return t.assign(complot=t[config.COMPLOT].mean(axis=1), populisme=t[config.POPULISME].mean(axis=1), pays=pays, age=r.integers(18, 80, n),
                    genre=r.integers(1, 3, n), etudes=r.integers(1, 5, n), poids=r.uniform(0.5, 1.5, n), accord=r.normal(3, 1, n),
                    droite=r.integers(0, 11, n) * 1.0, interet=r.integers(1, 5, n) * 1.0)


def test_ajuster_egal_regression():
    t = population()
    x = t[[sp.RESEAUX]].join(sp.covariables(t))
    b, i = sp.ajuster(t["complot"], x, t["poids"])
    r = analyse.regression(t["complot"], x, t["poids"]).loc[sp.RESEAUX]
    assert b[sp.RESEAUX] == pytest.approx(r["effet"])
    assert np.sqrt((i[sp.RESEAUX] ** 2).sum()) == pytest.approx(r["es"])


def test_covariance_entre_modeles_contre_bootstrap():
    """L'erreur-type d'un écart entre deux modèles différents, contre un rééchantillonnage."""
    t = population(600, propre=0.3)
    ligne = lambda d: sp.ecarts(sp.coefficients(d, "complot")[1]).set_index("compare_a").loc["Q15_117"]
    r = np.random.default_rng(1)
    b = [ligne(t.iloc[r.integers(0, len(t), len(t))].reset_index(drop=True))["effet"] for _ in range(150)]
    assert np.std(b) == pytest.approx(ligne(t)["es"], rel=0.2)


def test_effet_propre_retrouve_et_specifique():
    _, inf = sp.coefficients(population(4000, propre=0.35), "complot")
    e = sp.ecarts(inf).set_index("compare_a")
    assert (e.loc[sp.AUTRES, "effet"] > 0).all() and (e.loc[sp.AUTRES, "p_holm"] < 0.05).all()


def test_sans_effet_propre_aucune_specificite():
    faux = [(sp.ecarts(sp.coefficients(population(500, g), "complot")[1])["p_holm"] < 0.05).any() for g in range(60)]
    assert np.mean(faux) <= 0.12


def test_le_signe_se_retourne_par_suppression():
    a, _ = sp.coefficients(population(6000, propre=0.12, general=-0.6), "populisme")
    a = a[a["objet"] == sp.RESEAUX].set_index("quantite")
    assert a.loc["descriptif", "haut"] < 0 < a.loc["conditionnel", "bas"]


def test_decomposition_est_une_identite():
    d = sp.decomposition(population(propre=0.2), "complot").set_index("terme")["effet"]
    assert d["descriptif"] - d["conjoint"] == pytest.approx(d["total"])
    assert d[sp.AUTRES].sum() == pytest.approx(d["total"]) == pytest.approx(d["objets politiques"] + d["objets non politiques"])


def test_decomposition_intervalle_contre_bootstrap():
    t = population(600, propre=0.2)
    f = lambda d: sp.decomposition(d, "complot").set_index("terme").loc["total"]
    r = np.random.default_rng(2)
    b = [f(t.iloc[r.integers(0, len(t), len(t))].reset_index(drop=True))["effet"] for _ in range(150)]
    assert np.std(b) == pytest.approx(f(t)["es"], rel=0.2)


def test_deux_mondes_indiscernables():
    m = sp.simuler_mondes(0.45, -0.10, -0.40).set_index("monde")
    assert m.loc["suppression", "coefficient_avec"] == pytest.approx(m.loc["collision", "coefficient_avec"], abs=0.01)
    assert m.loc["suppression", "coefficient_sans"] == pytest.approx(m.loc["collision", "coefficient_sans"], abs=0.01)
    assert m.loc["collision", "effet_direct_vrai"] == 0 and m.loc["collision", "coefficient_avec"] > 0.05
    assert not sp.deux_mondes(0.45, 0.10, -0.25)["B_credible"]      # lien brut positif : il faudrait un effet absurde


def test_valeur_robustesse():
    """Un facteur caché de force exactement égale à la valeur de robustesse annule le coefficient."""
    r = np.random.default_rng(3)
    n = 200_000
    u = r.normal(size=n)
    s = 0.3 * u + r.normal(size=n)
    y = 0.4 * u + r.normal(size=n)                                  # aucun effet de s
    b = np.cov(s, y)[0, 1] / s.var()
    es = np.sqrt((y - b * s).var() / (n * s.var()))
    d2 = np.corrcoef(u, s)[0, 1] ** 2
    ry = y - s * b
    ru = u - s * np.cov(u, s)[0, 1] / s.var()
    y2 = np.corrcoef(ru, ry)[0, 1] ** 2
    assert min(d2, y2) - 0.01 < sp.valeur_robustesse(b, es, n) < max(d2, y2) + 0.01


def test_synthese():
    s = sp.synthese([0.5, 0.5, 0.5], [0.1, 0.1, 0.1])
    assert s["effet"] == pytest.approx(0.5) and s["tau"] == 0 and s["es"] == pytest.approx(0.1 / np.sqrt(3))
    r = np.random.default_rng(4)
    dedans = 0
    for _ in range(400):
        vrai, es = r.normal(0.3, 0.2, 6), r.uniform(0.05, 0.15, 6)
        s = sp.synthese(r.normal(vrai, es), es)
        dedans += s["bas"] < 0.3 < s["haut"]
    assert 0.92 < dedans / 400 < 0.99


def test_produit_commun_a_tous_les_objets():
    """Une attitude courbe selon la confiance générale donne un produit positif à TOUS les objets, réduit par les carrés."""
    t = population(4000)
    g = t[sp.OBJETS].mean(axis=1) - 5
    t["complot"] = 0.15 * g ** 2 + np.random.default_rng(5).normal(0, 1, len(t))
    m, _ = sp.interaction_placebo(t, "complot")
    p, e = (m.pivot(index="objet", columns="modele", values=v) for v in ("p", "effet"))
    assert (p["simple"] < 0.05).all() and e["courbe"].abs().mean() < 0.5 * e["simple"].mean()


def test_specifications():
    s = sp.specifications(population(500))
    assert len(s) == 2 * 8 * 5 * 4 * 2 and s["effet"].notna().all()


def test_facteur_omis_et_courbure():
    t = population(propre=0.3)
    assert 0 < sp.facteur_omis(t, "complot")["valeur_robustesse"].iloc[0] < 1
    assert 0 <= sp.courbure(t, "complot")["p_courbure"] <= 1
    assert len(sp.interaction(t, "complot")) == 4


# --- Mesure ---------------------------------------------------------------------------------------------
def test_facteur_unique_contre_statsmodels():
    from statsmodels.multivariate.factor import Factor
    x = population(2000)[sp.AUTRES]
    r = mesure.Modele({"g": sp.AUTRES}).ajuster([mesure.moments(x)])
    attendu = np.abs(Factor(x.to_numpy(), n_factor=1, method="ml").fit().loadings[:, 0])
    assert np.allclose(np.abs(r.charges()), attendu, atol=5e-3)


def test_invariance_acceptee_et_refusee():
    a, b = population(3000, 1, pays="A"), population(3000, 2, pays="B")
    ok = mesure.invariance(pd.concat([a, b])).set_index("modele")
    assert ok.loc["configural", "cfi"] > 0.99 and ok.loc["constantes", "p"] > 0.001
    b2 = b.assign(Q11_74=b["Q11_74"] + 0.8)                            # même charge, autre niveau
    ko = mesure.invariance(pd.concat([a, b2])).set_index("modele")
    assert ko.loc["charges", "p"] > 0.001 and ko.loc["constantes", "p"] < 1e-6


def test_lien_latent_corrige_l_erreur_de_mesure():
    """Sans effet propre des réseaux, le modèle latent rend un lien conditionnel nul ; la moyenne observée, non."""
    t = population(20_000, general=-0.8)
    l = mesure.lien_latent(t, sp.covariables(t), 2).set_index(["critere", "quantite"])["effet"]
    observe = sp.coefficients(t, "populisme")[0].set_index(["quantite", "objet"]).loc[("conditionnel", sp.RESEAUX), "effet"]
    assert abs(l["populisme", "conditionnel"]) < 0.15 < abs(observe)


def test_alpha():
    x = pd.DataFrame({"a": [1, 2, 3.0], "b": [1, 2, 3.0]})
    assert mesure.alpha(x) == pytest.approx(1)


# --- Tests confirmatoires -----------------------------------------------------------------------------------
def trois(**k):
    return pd.concat([population(1000, 10 + i, pays=p, **k) for i, p in enumerate("ABC")], ignore_index=True)


def test_verdicts_effet_propre():
    v, _ = cf.verdicts(trois(propre=0.35, general=-0.8))
    v = v.set_index("hypothese")["verdict"]
    assert v[["H1", "H2", "H4", "H5", "H6"]].eq(cf.CONFIRMEE).all() and v["H7"] == cf.INFIRMEE


def test_verdicts_placebo_aussi_fort():
    v, _ = cf.verdicts(trois(propre=0.3, propre_science=0.3, general=-0.8))
    v = v.set_index("hypothese")
    assert v.loc["H6", "verdict"] != cf.CONFIRMEE and "Scientifiques" in v.loc["H7", "quantite"]


def test_verdicts_sans_effet():
    v, _ = cf.verdicts(trois(general=0.0))
    assert not v.set_index("hypothese")["verdict"][["H1", "H2", "H3", "H4", "H5", "H6"]].eq(cf.CONFIRMEE).any()


def test_verdict_sens_contraire():
    v, _ = cf.verdicts(trois(propre=-0.35, general=0.5))
    assert v.set_index("hypothese")["verdict"][["H1", "H2"]].eq(cf.INFIRMEE).all()


def test_table_de_replication():
    n = 5
    d = pd.DataFrame({"age_yrs": [30, 17, 40, 50, 60], "gender": 1, "education": 3, "lrscale": 5,
                      **{f"trust{i}": [i % 11] * n for i in range(1, 10)}, **{f"pol_ideas1.{i}": [2] * n for i in range(1, 15)},
                      "social_views1.3": [4, 4, 9, 4, 4], "social_views1.4": 2})
    s = cf.replication(d, "Italie")
    assert len(s) == 3                                               # un mineur et une réponse hors échelle écartés
    assert s[config.RESEAUX].eq(9).all() and s["complot"].eq(3).all() and s["populisme"].eq(2).all()
