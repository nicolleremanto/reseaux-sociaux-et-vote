"""Un contrôle qui ne se déclenche jamais ne contrôle rien : chacun est essayé sur une anomalie."""

import numpy as np
import pandas as pd
import pytest

from reseaux import litterature, quality
from reseaux.quality import OK


def test_unicite():
    t = pd.DataFrame({"a": [1, 2]})
    assert quality.unicite(t, ["a"], "x")["statut"] == OK
    assert quality.unicite(t.assign(a=1), ["a"], "x")["statut"] == quality.ECHEC


def test_bornes():
    t = pd.DataFrame({"a": [1, 10]})
    assert quality.bornes(t, {"a": (0, 10)}, "x")["statut"] == OK
    assert quality.bornes(t, {"a": (0, 5)}, "x")["statut"] == quality.ECHEC


@pytest.mark.parametrize("controle, table, abime", [
    ("manipulation", "facebook", lambda t: t.assign(minutes=80.0 + t["id"] % 3)),
    ("equilibre", "facebook", lambda t: t.assign(camp=3 * t["quitte"])),
    ("reponses_manquantes", "facebook", lambda t: t.assign(vote=t["vote"].mask((t["quitte"] == 1) & (t["id"] % 4 == 0)))),
    ("quiz", "facebook", lambda t: t.assign(actu_score=100 - t["actu_score"])),
    ("camps", "facebook", lambda t: t.assign(camp=-t["camp"])),
    ("echantillon_penche", "facebook", lambda t: t.assign(camp=-2)),
    ("urnes", "enquetes", lambda t: t.assign(vote_2022=t["vote_2022"].replace("Macron", "Le Pen"))),
    ("poids", "enquetes", lambda t: t.assign(poids=np.where(t["pays"] == "France", 3.0, 1.0))),
    ("memes_questions", "enquetes", lambda t: t.assign(Q15_111=t["Q15_111"].where(t["pays"] != "Pologne", 10 - t["Q15_111"]))),
    ("absents_bavards", "participants", lambda t: t.assign(on_reddit=0)),
    ("internet_progresse", "scrutins", lambda t: t.assign(internet=100 - t["internet"])),
    ("listes_sans_note", "scrutins", lambda t: t.assign(liste_sans_note=52.7)),
    ("pays_reperes", "scrutins", lambda t: t.assign(score=100 - t["score"])),
])
def test_controles(jeu, controle, table, abime):
    f = getattr(quality, controle)
    t = jeu[table]
    if controle == "echantillon_penche":
        t = t.assign(camp=np.where(t["id"] % 2, 2, -2))
    assert f(t)["statut"] == OK
    assert f(abime(t))["statut"] != OK


def test_citations(monkeypatch):
    """Sans les articles, un extrait retouché ne doit pas profiter du contrôle passé."""
    v = litterature.extraits().assign(trouve=True)
    assert quality.citations(None, v)["statut"] == OK
    assert quality.citations(("rien", {}))["statut"] == quality.ECHEC
    retouche = litterature.CONSTATS.copy()
    retouche.loc[0, "extrait"] += " or so"
    monkeypatch.setattr(litterature, "CONSTATS", retouche)
    assert quality.citations(None, v)["statut"] == quality.ECHEC


def test_controler_tout(jeu):
    bilan = quality.controler_tout({**jeu, "citations": litterature.extraits().assign(trouve=True)})
    assert len(bilan) == 22 and (bilan["statut"] != quality.ECHEC).all(), bilan[bilan["statut"] == quality.ECHEC]
