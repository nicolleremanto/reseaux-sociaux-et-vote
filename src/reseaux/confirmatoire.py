"""Les tests annoncés dans docs/protocole.md, et rien d'autre. Écrit et testé avant tout calcul sur la réplication.

Synthèse des trois échantillons : moyenne pondérée par la précision (« effet commun »). Elle ne parle que de ces trois
échantillons ; la généralisation à d'autres pays relève de l'intervalle de Hartung-Knapp, rapporté à part.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from . import config
from . import specificite as sp

ITEMS_REPLICATION = {"complot": ["social_views1.3", "social_views1.4"],
                     "populisme": ["pol_ideas1.1", "pol_ideas1.4", "pol_ideas1.5", "pol_ideas1.7"],
                     "accord": [f"pol_ideas1.{i}" for i in range(8, 15)]}
SEUIL = 0.05
MARGE = 0.30        # écart-type : en dessous, un avantage des réseaux sur l'objet le plus proche est dit petit
CONFIRMEE, INFIRMEE, INDECISE = "confirmée", "infirmée", "non confirmée"

# Nom, critère, quantité, sens prédit.
PRINCIPALES = [("H1", "populisme", "conditionnel", 1), ("H2", "complot", "conditionnel", 1), ("H3", "populisme", "descriptif", -1),
               ("H4", "complot", "écart à la moyenne des huit", 1), ("H5", "populisme", "écart à la moyenne des huit", 1)]


def replication(d: pd.DataFrame, pays: str) -> pd.DataFrame:
    """Un fichier 2022 → la même table que les enquêtes de 2023. Seules les réponses complètes sont gardées."""
    borne = lambda c, bas, haut: pd.to_numeric(d[c], errors="coerce").where(lambda v: v.between(bas, haut))
    s = pd.DataFrame({"pays": pays, "age": borne("age_yrs", 18, 110), "genre": d["gender"], "etudes": d["education"], "poids": 1.0,
                      "droite": borne("lrscale", 0, 10)})
    for i, c in enumerate(config.CONFIANCES, 1):
        s[c] = borne(f"trust{i}", 0, 10)
    for nom, cibles in (("complot", config.COMPLOT), ("populisme", config.POPULISME)):
        for origine, cible in zip(ITEMS_REPLICATION[nom], cibles):
            s[cible] = borne(origine, 1, 5)
        s[nom] = s[cibles].mean(axis=1, skipna=False)
    s["accord"] = pd.concat([borne(c, 1, 5) for c in ITEMS_REPLICATION["accord"]], axis=1).mean(axis=1)
    s["interet"] = np.nan                 # question absente en 2022
    necessaires = ["age", "genre", "etudes", *config.CONFIANCES, "complot", "populisme"]
    return s.dropna(subset=necessaires).reset_index(drop=True)


def _commun(effets, es) -> dict:
    f = 1 / np.asarray(es, float) ** 2
    m, s = (f * np.asarray(effets, float)).sum() / f.sum(), f.sum() ** -0.5
    return {"effet": m, "es": s, "bas": m - 1.96 * s, "haut": m + 1.96 * s, "p": float(2 * stats.norm.sf(abs(m) / s))}


def estimations(enq: pd.DataFrame) -> pd.DataFrame:
    """Par échantillon : les cinq quantités principales et les huit écarts un à un."""
    lignes = []
    for pays, t in enq.groupby("pays", sort=False):
        for c in sp.CRITERES:
            a, inf = sp.coefficients(t, c)
            a = a[a["objet"] == sp.RESEAUX].set_index("quantite")
            e = sp.ecarts(inf).set_index("compare_a")
            for q in ("descriptif", "conditionnel"):
                lignes.append({"pays": pays, "critere": c, "quantite": q, **a.loc[q, ["effet", "es", "p"]]})
            for o in [*sp.AUTRES, "moyenne des huit autres"]:
                q = "écart à la moyenne des huit" if o not in sp.AUTRES else f"écart : {config.CONFIANCES[o]}"
                lignes.append({"pays": pays, "critere": c, "quantite": q, **e.loc[o, ["effet", "es", "p"]]})
    return pd.DataFrame(lignes)


def verdicts(enq: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Applique les règles du protocole. Rend le verdict de H1 à H7 et les estimations par échantillon."""
    est = estimations(enq)
    lignes = []
    for nom, c, q, sens in PRINCIPALES:
        g = est[(est["critere"] == c) & (est["quantite"] == q)]
        r = _commun(g["effet"], g["es"])
        lignes.append({"hypothese": nom, "critere": c, "quantite": q, "sens": sens, **r,
                       "echantillons_dans_le_sens": int((np.sign(g["effet"]) == sens).sum()),
                       "echantillons_contraires": int(((np.sign(g["effet"]) == -sens) & (g["p"] < SEUIL)).sum()), "echantillons": len(g)})
    v = pd.DataFrame(lignes)
    v["p_holm"] = sp.holm(v["p"])
    bon = np.sign(v["effet"]) == v["sens"]
    v["verdict"] = np.select([bon & (v["p_holm"] < SEUIL) & (v["echantillons_dans_le_sens"] * 3 >= 2 * v["echantillons"]) & (v["echantillons_contraires"] == 0),
                              ~bon & (v["p"] < SEUIL)], [CONFIRMEE, INFIRMEE], INDECISE)
    for nom, c, stricte in (("H6", "complot", True), ("H7", "populisme", False)):
        g = est[(est["critere"] == c) & est["quantite"].str.startswith("écart :")]
        r = {q: _commun(k["effet"], k["es"]) for q, k in g.groupby("quantite", sort=False)}
        faible = max(r, key=lambda q: r[q]["p"] if r[q]["effet"] > 0 else 2 - r[q]["p"])      # l'objet le moins dépassé
        toutes = all(x["effet"] > 0 and x["p"] < SEUIL for x in r.values())
        borne = r[faible]["effet"] + 1.645 * r[faible]["es"]
        if stricte:
            verdict = CONFIRMEE if toutes else INFIRMEE if borne < MARGE else INDECISE
        else:
            verdict = INFIRMEE if toutes else CONFIRMEE if borne < MARGE else INDECISE
        v = pd.concat([v, pd.DataFrame([{"hypothese": nom, "critere": c, "quantite": faible, "sens": 1 if stricte else 0, **r[faible],
                                         "borne_haute_90": borne, "echantillons": g["pays"].nunique(), "verdict": verdict}])], ignore_index=True)
    return v, est
