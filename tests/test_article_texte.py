"""Le texte publié ne contient que des nombres recalculés, et ne cite que des références présentes."""

import importlib.util

from reseaux import config


def charger(nom):
    s = importlib.util.spec_from_file_location(nom, config.RACINE / "article" / f"{nom}.py")
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def test_chiffres_du_manuscrit():
    assert charger("verifier_chiffres").verifier() == []


def test_un_chiffre_retouche_est_vu(tmp_path, monkeypatch):
    v = charger("verifier_chiffres")
    (tmp_path / "modeles").mkdir()
    for nom in v.TEXTES:
        (tmp_path / "modeles" / f"{nom}.md").write_text("vrai : {{ n(1.234) }}", encoding="utf-8")
        (tmp_path / f"{nom}.md").write_text("vrai : 1.23", encoding="utf-8")
    monkeypatch.setattr(v, "ICI", tmp_path)
    assert v.verifier() == []
    (tmp_path / "manuscript.md").write_text("vrai : 1.33", encoding="utf-8")
    (tmp_path / "modeles" / "supplement.md").write_text("vrai : {{ n(1.234) }}, et 0.77", encoding="utf-8")
    assert len(v.verifier()) == 3


def test_effectifs_annonces():
    """27 personnes écartées sur 3 246 : les 3 219 restantes sont celles de la table."""
    v = charger("verifier_chiffres")
    d = v.T["description"].set_index("pays")["n"]
    assert d[v.REPLICATION].sum() == 3246 - 27 and d[v.EXPLORATION].sum() == 7494


def test_citations_presentes():
    r = charger("references")
    assert r.cites() == set(r.lire())


def test_figures_de_l_article(tmp_path):
    """Chaque figure se dessine dans les deux langues à partir des tables versionnées."""
    import matplotlib.pyplot as plt

    from reseaux import viz_article

    for f in (viz_article.signe, viz_article.placebos, viz_article.ecarts, viz_article.courbe, viz_article.mondes):
        for langue in ("fr", "en"):
            f(langue=langue)
            plt.close("all")
