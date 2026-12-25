import json

import numpy as np
import pandas as pd
import pytest

from reseaux import collect, config, litterature, parse


def fichiers_facebook(n=60):
    r = np.random.default_rng(0)
    fin = pd.DataFrame({"id": range(n), "lowqual": 0, "wta1": 50, "t": [i % 2 for i in range(n)], "fb_minutes": 30,
                        "follow_politics": "Very closely", "follow_trump": "Not at all closely", "vote1": "Yes",
                        "vote2": "Democratic candidate", "vote3_1": 10, "pol_feeling_1": 80, "pol_feeling_2": 20, "fb_polarize_1": 8,
                        **{f"attitude_{s}_1": r.uniform(0, 10, n) for s in config.SUJETS},
                        **{f"news_knowledge_{i}": "True" for i in config.QUESTIONS_ACTU}})
    fin["first_4weeks_num"] = 102 * fin["t"]
    debut = pd.DataFrame({"ID": range(n), "repdem": ["Democrat (Strongly Democratic)", "Democrat (Strongly Democratic)",
                          "Republican (Strongly Republican)", "Republican (Strongly Republican)"] * (n // 4),
                          "race": "White / Caucasian", "educ_prescreen": "High school", "fb_minutes_prescreen": 60})
    return fin, debut


def test_exclusions():
    """Ceux que 102 dollars ne pouvaient pas faire partir sont rangés avec les restés : les garder fausserait la comparaison."""
    fin, debut = fichiers_facebook()
    fin.loc[0, "wta1"], fin.loc[1, "lowqual"], fin.loc[2, "first_4weeks_num"] = 300, 1, 102
    s = parse.facebook(fin, debut)["statut"]
    assert list(s[:4]) == ["aurait refusé 102 dollars", "réponses peu fiables", "offre incohérente avec le groupe", "retenu"]


def test_prix_illisible_exclu():
    fin, debut = fichiers_facebook()
    fin["wta1"] = fin["wta1"].astype(object)
    fin.loc[0, "wta1"] = "beaucoup"
    assert parse.facebook(fin, debut)["statut"][0] == "aurait refusé 102 dollars"


def test_criteres_facebook():
    s = parse.facebook(*fichiers_facebook())
    assert (s["polar_affective"] == s["camp"].map({-3: 60, 3: -60})).all()
    assert (s["actu_score"] == 100).all() and (s["suit_politique"] == 4).all() and (s["democrate"] == 100).all()
    assert s["polar_sujets"].groupby(s["camp"]).mean().sum() > 0


def test_corrige_du_quiz():
    q = pd.DataFrame({"net": ["True"] * 9 + ["False"], "dispute": ["True"] * 6 + ["False"] * 4, "vide": ["Unsure"] * 10})
    assert parse.corrige(q).to_dict() == {"net": "True"}


def test_enquete_autre_casse():
    d = pd.DataFrame({**{c: [5.0, 99.0] for c in config.CONFIANCES}, **{c: [4.0, 2.0] for c in config.COMPLOT + config.POPULISME + config.ACCORD},
                      "gender": 1, "age": 40, "education_BR": 3, "weight": 1.0, "q16_1": 7, "Q1": 2, "Q14_107": 5, **{c: 4 for c in config.AKKERMAN}})
    s = parse.enquete(d, "Brésil")
    assert s["complot"].tolist() == [4, 2] and np.isnan(s.loc[1, config.RESEAUX]) and s["droite"].tolist() == [7, 7]


def partis():
    def scrutin(code, annee, voix, notes):
        return pd.DataFrame({"country_text_id": code, "country_name": code, "year": annee, "v2pavote": voix, "v2xpa_popul": notes, "e_regionpol_6C": 5})
    return pd.concat([scrutin("AAA", a, [60.0, 40.0], [0.1, 0.9]) for a in (2000, 2004, 2008)]
                     + [scrutin("HUN", a, [30.0, 55.0, 15.0], [0.3, np.nan if a == 2006 else 0.5, 0.2]) for a in (1998, 2002, 2006, 2010)])


def test_scrutins():
    net = pd.DataFrame([("x", c, a, a - 1990) for c in ("AAA", "HUN") for a in range(1995, 2020)], columns=["Entity", "Code", "Year", "v"])
    s = parse.scrutins(partis(), net)
    a = s[s["code"] == "AAA"].iloc[0]
    assert a["score"] == pytest.approx(42) and a["part_populiste"] == pytest.approx(40)
    assert a["internet_futur"] == a["internet"] + config.AVANCE
    assert 2006 not in s.loc[s["code"] == "HUN", "annee"].tolist()      # une coalition majeure n'a pas de note


def test_avis_et_participants():
    apres = pd.DataFrame({"ParticipantID": ["a"], "subreddit": "g", "survey_week": 1,
                          **{f"topic_{i}": ["Un sujet"] if i == 1 else [""] for i in range(1, 6)},
                          **{f"issues_{q}_c1_{k}": [3.0] for q in ("self", "others") for k in parse.QUESTIONS_REDDIT}})
    assert len(parse.avis(apres)) == 1


def test_choix_du_fichier_sav():
    assert collect.choisir_sav({"files": [{"key": "a.SAV"}, {"key": "b.docx"}]}) == "a.SAV"
    with pytest.raises(ValueError):
        collect.choisir_sav({"files": [{"key": "b.docx"}]})


def test_source_modifiee():
    a = {"f": {"sha256": "1"}, "g": {"sha256": "2"}}
    assert collect.sources_modifiees(a, a) == [] and collect.sources_modifiees(a, {**a, "g": {"sha256": "3"}}) == ["g"]


def test_prevenir(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(collect.config, "PROCESSED", tmp_path)
    (tmp_path / "manifeste.json").write_text('{"f": {"sha256": "1"}}')
    collect.prevenir({"f": {"sha256": "1"}})
    assert capsys.readouterr().out == ""
    collect.prevenir({"f": {"sha256": "2"}})
    assert "f a changé" in capsys.readouterr().out


def test_verification_des_extraits(monkeypatch):
    monkeypatch.setattr(litterature, "extraits", lambda: pd.DataFrame(
        {"pmid": ["1", "1", "2"], "pmc": ["", "9", ""], "source": "x", "extrait": ["effet de -0,1", "p < 0.05", "absent"], "empreinte": ["a", "b", "c"]}))
    v = litterature.verifier("\n\n\n1. Titre\n\neffet de\n−0,1\n\nPMID: 1", {"9": "<p>p &lt; <i>0.05</i></p>"})
    assert v["trouve"].tolist() == [True, True, False]


def test_chiffres_cites_presents_dans_leur_extrait():
    """Le chiffre recopié dans la figure doit être celui de l'extrait."""
    for t, col in ((litterature.EFFETS, "effet"), (litterature.VOTE, "effet"), (litterature.CONCENTRATION, "part_exposition")):
        for r in t.to_dict("records"):
            v = r["haut"] if np.isnan(r[col]) else abs(r[col])
            v = v / 100 if "Trump − Biden" in str(r.get("issue")) else v
            assert any(f in r["extrait"] for f in (f"{v:g}", f"{v:.2f}", f"{v:.3f}")) or f"{abs(r['bas']):g}" in r["extrait"], r


def test_synthese_complete():
    assert json.loads(litterature.SYNTHESE.to_json(orient="records"))
    assert litterature.SYNTHESE.notna().all().all()
