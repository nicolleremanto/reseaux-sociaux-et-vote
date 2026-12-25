"""Analyses demandées en relecture : fragilité de H6 et H7, incertitude de la collision, facteur unique, Espagne réunie.

Toutes sont postérieures à la réplication, donc exploratoires. Aucune ne change les verdicts du protocole.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import optimize

from . import config
from . import confirmatoire as cf
from . import specificite as sp


# --- Fragilité des tests du protocole -----------------------------------------------------------------------
def retrait(est: pd.DataFrame, v: pd.DataFrame) -> pd.DataFrame:
    """H1 à H7 sans un des échantillons. Pour H6 et H7, l'objet comparé reste celui du verdict ; « tous » dit si les
    huit écarts restent positifs et significatifs."""
    lignes = []
    for h in v.itertuples():
        for sans in ["aucun", *est["pays"].unique()]:
            g = est[(est["critere"] == h.critere) & (est["pays"] != sans)]
            un = g[g["quantite"] == h.quantite]
            s = sp.synthese(un["effet"], un["es"])
            l = {"hypothese": h.hypothese, "critere": h.critere, "quantite": h.quantite, "sans": sans, **cf._commun(un["effet"], un["es"]), "i2": s["i2"]}
            if h.hypothese in ("H6", "H7"):
                r = {q: cf._commun(k["effet"], k["es"]) for q, k in g[g["quantite"].str.startswith("écart :")].groupby("quantite", sort=False)}
                l["nets"] = sum(x["effet"] > 0 and x["p"] < cf.SEUIL for x in r.values())
                l["moins_net"] = max(r, key=lambda q: r[q]["p"] if r[q]["effet"] > 0 else 2 - r[q]["p"]).removeprefix("écart : ")
            lignes.append(l)
    return pd.DataFrame(lignes)


def holm_sept(v: pd.DataFrame) -> pd.DataFrame:
    """Correction de Holm sur les sept tests, plus sévère que celle du protocole (cinq tests, H6 et H7 à part)."""
    return v[["hypothese", "p"]].assign(p_holm_sept=sp.holm(v["p"]))


# --- Collision : ce que les données excluent vraiment -------------------------------------------------------
def effet_requis(t: pd.DataFrame, critere: str, tirages: int = 1000, graine: int = config.GRAINE) -> dict:
    """Effet que la confiance dans les autres objets devrait avoir sur l'attitude si les réseaux n'avaient aucun lien direct.

    En corrélations : r(réseaux, attitude) / r(réseaux, autres), à covariables égales. Intervalle par rééchantillonnage des personnes.
    Il exclut le monde B (sous la restriction de signe) seulement s'il est tout entier au-dessus de zéro.
    """
    r = np.random.default_rng(graine)
    Z = np.column_stack([np.ones(len(t)), sp.covariables(t), t[sp.RESEAUX], t[sp.AUTRES].mean(axis=1), t[critere]]).astype(float)
    w, q = t["poids"].to_numpy(float), Z.shape[1] - 3
    def corr(poids):
        M = (Z * poids[:, None]).T @ Z
        C = M[q:, q:] - M[q:, :q] @ np.linalg.pinv(M[:q, :q]) @ M[:q, q:]          # covariances à covariables égales
        d = np.sqrt(np.diag(C))
        return C / np.outer(d, d)
    def lire(R):
        m = sp.deux_mondes(R[0, 1], R[0, 2], R[1, 2])
        return m["institutions_vers_attitude_B"], m["force_B"]
    c, f = lire(corr(w))
    b = np.array([lire(corr(w * np.bincount(r.integers(0, len(t), len(t)), minlength=len(t)))) for _ in range(tirages)])
    bas, haut = np.nanpercentile(b, [2.5, 97.5], axis=0)
    return {"requis": c, "requis_bas": bas[0], "requis_haut": haut[0], "force": f, "force_bas": bas[1], "force_haut": haut[1],
            "exclu": bool(bas[0] > 0), "statut": "exclu" if bas[0] > 0 else "douteux" if c > 0 else "compatible"}


# --- Un facteur unique de confiance produirait-il ce lien ? -------------------------------------------------
def facteurs(R: np.ndarray, k: int) -> np.ndarray:
    """Corrélations reproduites par k facteurs communs, au maximum de vraisemblance."""
    p = len(R)
    def f(x):
        d = np.exp(-x / 2)
        val, vec = np.linalg.eigh(R * np.outer(d, d))
        petits, V = val[:p - k], vec[:, :p - k]
        # dérivée de Σ(λ − log λ) sur les petites valeurs propres, par rapport au log des unicités
        return (petits - np.log(petits) - 1).sum(), -(V ** 2) @ (petits - 1)
    x0 = np.log(1 / np.diag(np.linalg.inv(R)))
    r = optimize.minimize(f, x0, jac=True, method="L-BFGS-B", bounds=[(np.log(0.005), 0.0)] * p, options={"maxiter": 2000})
    psi = np.exp(r.x)
    val, vec = np.linalg.eigh(R / np.sqrt(np.outer(psi, psi)))
    L = np.sqrt(psi)[:, None] * vec[:, -k:] * np.sqrt(np.clip(val[-k:] - 1, 0, None))
    S = L @ L.T
    np.fill_diagonal(S, 1.0)
    return S


def lien_implique(t: pd.DataFrame, critere: str) -> dict:
    """Lien conditionnel des réseaux si les neuf confiances et l'attitude n'avaient qu'un (ou deux) facteur commun.

    Tout est pris à covariables égales, avec les poids. « observe » redonne exactement le lien conditionnel des moindres carrés.
    """
    X = np.column_stack([np.ones(len(t)), sp.covariables(t)])
    A = t[[*sp.OBJETS, critere]].to_numpy(float)
    w = np.sqrt(t["poids"].to_numpy(float))[:, None]
    E = A * w - X * w @ np.linalg.lstsq(X * w, A * w, rcond=None)[0]
    C = E.T @ E / len(t)
    d = np.sqrt(np.diag(C))
    R = C / np.outer(d, d)
    B = np.zeros((3, 10))
    B[0, sp.OBJETS.index(sp.RESEAUX)] = 1
    B[1, [sp.OBJETS.index(o) for o in sp.AUTRES]] = 1 / len(sp.AUTRES)
    B[2, 9] = 1
    def lien(corr):
        V = B @ (corr * np.outer(d, d)) @ B.T
        return sp._echelle(t, critere) * np.linalg.solve(V[:2, :2], V[:2, 2])[0]
    r = {"observe": lien(R)}
    for k, nom in ((1, "un_facteur"), (2, "deux_facteurs")):
        F = facteurs(R, k)
        r[nom], r[f"residu_{nom}"] = lien(F), float(np.sqrt(((R - F)[np.triu_indices(10, 1)] ** 2).mean()))
    return r


# --- Sept pays plutôt que huit échantillons -----------------------------------------------------------------
def espagne_reunie(m: pd.DataFrame, e: pd.DataFrame) -> pd.DataFrame:
    """Synthèses où les deux enquêtes espagnoles ne comptent que pour un pays (moyenne pondérée par la précision)."""
    a = pd.concat([m[m["objet"] == sp.RESEAUX], e[e["quantite"] == "conditionnel"].assign(quantite=lambda d: "écart : " + d["libelle"])])
    lignes = []
    for (c, q), g in a.groupby(["critere", "quantite"], sort=False):
        es = g["pays"].str.startswith("Espagne")
        u = cf._commun(g.loc[es, "effet"], g.loc[es, "es"])
        lignes.append({"critere": c, "quantite": q, **sp.synthese([*g.loc[~es, "effet"], u["effet"]], [*g.loc[~es, "es"], u["es"]])})
    return pd.DataFrame(lignes)
