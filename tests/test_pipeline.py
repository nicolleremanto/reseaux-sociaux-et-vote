import pandas as pd

from reseaux import pipeline


def test_anonymiser():
    """Les identifiants d'origine disparaissent, mais une même personne garde le même numéro d'une table à l'autre."""
    d = {"participants": pd.DataFrame({"ParticipantID": ["x9", "a1"]}), "suivi": pd.DataFrame({"ParticipantID": ["a1"]}),
         "avis": pd.DataFrame({"id": ["x9", "x9", "z"]}), "scrutins": pd.DataFrame({"code": ["FRA"]})}
    s = pipeline.anonymiser(d)
    assert s["participants"]["ParticipantID"].tolist() == [1, 0] and s["suivi"]["ParticipantID"].tolist() == [0]
    assert s["avis"]["id"].tolist() == [1, 1, 2]
    assert s["scrutins"].equals(d["scrutins"])
