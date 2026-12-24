import numpy as np
import pandas as pd
import pytest
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests

from conftest import fabriquer_avis, fabriquer_enquetes, fabriquer_facebook, fabriquer_scrutins
from reseaux import analyse, config, robustesse


@pytest.fixture
def regressions():
    r = np.random.default_rng(0)
    x = pd.DataFrame(r.normal(size=(400, 3)), columns=list("abc"))
    y = 1 + x["a"] - 0.5 * x["b"] + r.normal(size=400) * (1 + x["a"].abs())
    return y, x, pd.Series(r.uniform(0.5, 2, 400)), pd.Series(r.integers(0, 40, 400))


def test_regression_contre_statsmodels(regressions):
    y, x, w, g = regressions
    X = sm.add_constant(x)
    for nous, eux in ((analyse.regression(y, x), sm.OLS(y, X).fit(cov_type="HC1")),
                      (analyse.regression(y, x, w), sm.WLS(y, X, weights=w).fit(cov_type="HC1")),
                      (analyse.regression(y, x, grappes=g), sm.OLS(y, X).fit(cov_type="cluster", cov_kwds={"groups": g}))):
        np.testing.assert_allclose(nous["effet"], eux.params.iloc[1:], rtol=1e-8)
        np.testing.assert_allclose(nous["es"], eux.bse.iloc[1:], rtol=1e-8)


def test_benjamini_hochberg_contre_statsmodels():
    p = pd.Series([0.001, 0.04, 0.03, 0.5, 0.2, 0.012], index=list("abcdef"))
    np.testing.assert_allclose(analyse.benjamini_hochberg(p), multipletests(p, method="fdr_bh")[1])


def test_detectable():
    assert analyse.detectable(1) == pytest.approx(2.8016, abs=1e-3)


# --- Facebook : effet réel retrouvé, effet nul non inventé
def test_effet_introduit_retrouve():
    avec, sans = (fabriquer_facebook(8000, effet_vote=x, graine=1) for x in (-15, 0))
    attendu = (avec["democrate"] - sans["democrate"])[avec["quitte"] == 1].mean()       # la même personne, avec et sans l'effet
    e = analyse.effets_facebook(avec).set_index("critere").loc["democrate"]
    assert e["effet"] == pytest.approx(attendu, abs=3)
    assert e["haut"] < 0


def test_effet_nul_pas_plus_de_5_pour_cent_de_fausses_alertes():
    faux = [analyse.effets_facebook(fabriquer_facebook(400, graine=g)).set_index("critere").loc["democrate", "p"] < 0.05 for g in range(150)]
    assert np.mean(faux) < 0.11


def test_offre_temoin_negatif():
    """Chez ceux qui refusent l'argent, l'offre ne change rien ; sur tous, son effet est dilué mais visible."""
    fb = fabriquer_facebook(4000)
    refus = fabriquer_facebook(4000, graine=5).assign(statut="aurait refusé 102 dollars", quitte=0)
    refus["minutes"] = 80.0 + refus["id"] % 7
    e = analyse.effet_offre(pd.concat([fb, refus], ignore_index=True)).set_index(["groupe", "critere"])["effet"]
    assert -40 < e["tout le monde", "minutes"] < -20
    assert abs(e["refusaient 102 dollars (témoin négatif)", "minutes"]) < 1


def test_vote_france_ne_trouve_rien_quand_il_n_y_a_rien():
    t = robustesse.vote_france(fabriquer_enquetes())
    assert len(t) == 8 and (t["p"] < 0.05).sum() <= 2


def test_usage_exclu_des_tests_multiples():
    e = analyse.effets_facebook(fabriquer_facebook()).set_index("critere")
    assert np.isnan(e.loc["minutes", "q"]) and e["q"].notna().sum() == 11


def test_permutations_d_accord_avec_la_regression():
    fb = fabriquer_facebook(800, effet_vote=-12, graine=2)
    perm = robustesse.permutations(fb, tirages=500).set_index("critere")["p_permutation"]
    reg = analyse.effets_facebook(fb).set_index("critere")["p"].reindex(perm.index)
    assert (perm - reg).abs().max() < 0.08
    assert perm["democrate"] < 0.05


def test_injection():
    t = robustesse.injection(fabriquer_facebook(), effets=(0, 10), repetitions=200).set_index("effet_reel")
    assert t.loc[0, "part_detectee"] < 0.12 and t.loc[10, "part_detectee"] > 0.7
    assert t.loc[10, "effet_retrouve"] == pytest.approx(10, abs=1)


# --- Enquêtes
def test_confiance_generale_masque_le_lien():
    """Le lien n'apparaît en entier qu'à confiance égale dans les institutions : c'est ce qu'on a fabriqué."""
    t = analyse.liens_confiance(fabriquer_enquetes(), "complot").set_index(["pays", "specification"])["effet"].unstack()
    assert (t[analyse.SPECIFICATIONS[2]] > t[analyse.SPECIFICATIONS[1]] + 1).all()


def test_attitude_sans_lien():
    t = analyse.liens_confiance(fabriquer_enquetes(graine=3), "populisme")
    assert (t["p"] < 0.05).mean() < 0.25


def test_proportion_ponderee():
    p, bas, haut = analyse._part(pd.Series([True, False, False, False]), pd.Series([3.0, 1.0, 1.0, 1.0]))
    assert p == pytest.approx(50) and bas < 50 < haut


# --- Reddit
def test_concentration():
    egal = pd.DataFrame({"on_reddit": 1, "commentaires": [5] * 10})
    seul = pd.DataFrame({"on_reddit": 1, "commentaires": [100] + [0] * 9})
    assert analyse.part_du_sommet(egal, 10) == pytest.approx(10)
    assert analyse.part_du_sommet(seul, 10) == pytest.approx(100)


def test_non_inscrits_ne_sont_pas_des_silencieux():
    t = pd.DataFrame({"on_reddit": [1, 1, 0], "commentaires": [1, 1, 0]})
    assert analyse.part_du_sommet(t, 50) == pytest.approx(50)


def test_perception():
    juste, biaisee = (analyse.perception(fabriquer_avis(biais=b)) for b in (0, 1))
    assert abs((juste["percu"] - juste["reel"]).mean()) < 0.1
    assert (biaisee["percu"] - biaisee["reel"]).mean() > 0.6
    assert analyse.perception(fabriquer_avis(n=config.MIN_GROUPE - 1)).empty


def test_projection():
    a = fabriquer_avis()
    assert abs(analyse.projection(a).loc["sa propre opinion", "effet"]) < 0.05
    a["autres"] = a["moi"]
    assert analyse.projection(a).loc["sa propre opinion", "effet"] == pytest.approx(1)
    assert set(analyse.projection(a).index) == {"opinion réelle du groupe", "sa propre opinion"}


# --- Pays
def test_tendance_commune_n_est_pas_un_effet():
    """Internet et populisme montent ensemble sans lien : seul le modèle à deux effets fixes ne s'y trompe pas."""
    e = analyse.effet_internet(fabriquer_scrutins()).set_index("modele")
    assert e.loc["+ pays", "p"] < 0.001
    assert e.loc["+ pays et années", "bas"] < 0 < e.loc["+ pays et années", "haut"]


def test_effet_dans_les_pays_retrouve():
    e = analyse.effet_internet(fabriquer_scrutins(effet=0.3)).set_index("modele").loc["+ pays et années"]
    assert e["effet"] == pytest.approx(3, abs=0.8)
