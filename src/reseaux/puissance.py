"""Puissance annoncée au § 7 du protocole : python -m reseaux.puissance.

Le protocole donne ces chiffres, mais le script n'a été versionné qu'après la relecture : sa date n'est pas vérifiable. Il ne lit que les enquêtes de 2023. On tire
des synthèses fictives de trois échantillons de 1 080 personnes, autour des estimations de 2023, de deux façons :
« homogène », trois échantillons de même vrai lien (la moyenne de 2023) ; « hétérogène », trois pays tirés parmi les cinq.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from . import config
from . import specificite as sp

PERSONNES = 1080
TIRAGES = 4000
SEUIL_HOLM = 2.4           # |z| demandé à H1-H5 : proche du seuil de Holm d'une famille de cinq dont la plupart des tests sont nets
MARGE = 0.30


def puissance(enq: pd.DataFrame, tirages: int = TIRAGES, graine: int = 1, k: int = 3) -> pd.DataFrame:
    """Part des tirages où chaque hypothèse serait confirmée. H1 à H5 : seuil seul, sans la règle de concordance entre pays."""
    r = np.random.default_rng(graine)
    noms = {"populisme": ("H1", "H3", "H5", "H7"), "complot": ("H2", None, "H4", "H6")}
    lignes = []
    for c in sp.CRITERES:
        B, V = [], []
        for _, t in enq.groupby("pays", sort=False):
            _, inf = sp.coefficients(t, c)
            cols = [inf["conditionnel", sp.RESEAUX], inf["descriptif", sp.RESEAUX], *(inf["conditionnel", o] for o in sp.AUTRES)]
            B.append([b for b, _ in cols])
            i = np.array([i for _, i in cols])
            V.append(i @ i.T * len(t) / PERSONNES)
        B, V = np.array(B), np.mean(V, axis=0)
        sans = [0, *range(2, 10)]                                  # sans le lien descriptif
        W = V[np.ix_(sans, sans)]
        E = np.c_[np.ones(8), -np.eye(8)]
        m = np.r_[1, -np.ones(8) / 8]
        es_ecarts, es_moyenne = np.sqrt(np.diag(E @ W @ E.T) / k), np.sqrt(m @ W @ m / k)
        for heterogene in (False, True):
            z = {"cond": 0, "desc": 0, "moyenne": 0, "tous": 0, "proche": 0}
            for _ in range(tirages):
                vrai = B[r.integers(0, len(B), k)].mean(axis=0) if heterogene else B.mean(axis=0)
                x = vrai + r.multivariate_normal(np.zeros(10), V / k)
                d = x[0] - x[2:]
                tous = bool((d / es_ecarts > 1.96).all())
                j = np.argmin(d / es_ecarts)
                z["cond"] += x[0] / np.sqrt(V[0, 0] / k) > SEUIL_HOLM
                z["desc"] += -x[1] / np.sqrt(V[1, 1] / k) > SEUIL_HOLM
                z["moyenne"] += d.mean() / es_moyenne > SEUIL_HOLM
                z["tous"] += tous
                z["proche"] += not tous and d[j] + 1.645 * es_ecarts[j] < MARGE
            cond, desc, moyenne, stricte = noms[c]
            for h, cle in ((cond, "cond"), (desc, "desc"), (moyenne, "moyenne"), (stricte, "proche" if stricte == "H7" else "tous")):
                if h:
                    lignes.append({"hypothese": h, "pays": "hétérogène" if heterogene else "homogène", "puissance": z[cle] / tirages})
    return pd.DataFrame(lignes).sort_values(["hypothese", "pays"], ignore_index=True)


if __name__ == "__main__":
    print(puissance(pd.read_parquet(config.PROCESSED / "enquetes.parquet")).to_string())
