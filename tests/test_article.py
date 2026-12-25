"""Les tables de l'article se calculent, et leurs synthèses disent la même chose que leurs lignes."""

import numpy as np
import pandas as pd
import pytest

from reseaux import article, config, parse
from reseaux import specificite as sp


def test_synthetiser_range_les_phases():
    pays = [p for l in article.PHASES.values() for p in l]
    t = pd.DataFrame({"pays": pays, "critere": "complot", "effet": [0.1] * 5 + [0.5] * 3, "es": 0.05, "p": 0.001})
    s = article.synthetiser(t, ["critere"]).set_index("phase")
    assert s.loc["exploration", "effet"] == pytest.approx(0.1) and s.loc["replication", "effet"] == pytest.approx(0.5)
    assert s.loc["ensemble", "k"] == 8 and s.loc["ensemble", "positifs"] == 8 and s.loc["ensemble", "significatifs_neg"] == 0


def test_rangs():
    m = pd.DataFrame({"pays": "A", "critere": "complot", "quantite": "conditionnel", "objet": sp.OBJETS, "libelle": sp.OBJETS,
                      "effet": [0.9 if o == "Q15_113" else 0.5 if o == sp.RESEAUX else -0.1 for o in sp.OBJETS]})
    r = article.rangs(m).iloc[0]
    assert (r["rang_reseaux"], r["en_tete"], r["second"]) == (2, "Q15_113", sp.RESEAUX)


def test_reechantillonner_retrouve_les_erreurs_types(jeu):
    t = jeu["enquetes"].query("pays == 'France'")
    r = article.reechantillonner(t, 200).query("critere == 'complot'").set_index("quantite")
    m, _ = sp.matrice(t)
    m = m.query("critere == 'complot' and objet == @sp.RESEAUX").set_index("quantite")
    assert r.loc["conditionnel", "es_tirages"] == pytest.approx(m.loc["conditionnel", "es"], rel=0.2)


def test_variantes_changent_ce_qu_elles_annoncent(jeu):
    v = article.variantes(jeu["enquetes"].query("pays == 'France'"))
    f = lambda nom, c: v.query("variante == @nom and critere == @c and quantite == 'conditionnel'")["effet"].item()
    assert f("populisme sans « politiciens immoraux »", "complot") == pytest.approx(f("principal", "complot"))
    assert f("populisme sans « politiciens immoraux »", "populisme") != pytest.approx(f("principal", "populisme"), abs=1e-9)
    assert f("moins de 45 ans", "complot") != f("45 ans et plus", "complot")


def test_parse_replication(tmp_path, monkeypatch):
    """Âge en rang, code 99 écarté, et tranche d'âge recopiée sur la bonne personne."""
    n = 30
    r = np.random.default_rng(0)
    d = pd.DataFrame({f"trust{i}": r.integers(0, 11, n) for i in range(1, 10)})
    for c in [f"social_views1.{i}" for i in range(1, 6)] + [f"pol_ideas1.{i}" for i in range(1, 15)] + [f"pol_ideas2.{i}" for i in range(9, 17)]:
        d[c] = r.integers(1, 6, n)
    d = d.assign(age_yrs=np.arange(1, n + 1), gender=1, education=3, age_groups=np.arange(n) % 5 + 1, lrscale=5)
    d.loc[0, "gender"] = 99
    (tmp_path / "replication").mkdir()
    for nom in config.FICHIERS_REPLICATION.values():
        d.to_csv(tmp_path / "replication" / f"{nom}.csv", index=False)
    monkeypatch.setattr(config, "RAW", tmp_path)
    t = parse.replication()
    a = t[t["pays"] == "Italie"]
    assert len(a) == n - 1 and a["age"].tolist() == list(range(19, 18 + n))
    assert (a["tranche"].to_numpy() == (a["age"].to_numpy() - 18) % 5 + 1).all() and (a["droite"] == 5).all()
    assert a["akkerman"].tolist() == pytest.approx(d[[f"pol_ideas2.{i}" for i in range(9, 17)]].mean(axis=1)[1:].tolist())
