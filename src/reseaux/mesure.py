"""Les questions mesurent-elles la même chose, et la même chose partout ? Fiabilité et analyse factorielle.

Maximum de vraisemblance gaussien, à un ou plusieurs groupes, écrit ici pour ne pas ajouter de dépendance ;
vérifié contre statsmodels et contre des données fabriquées dans les tests.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import optimize, stats

from . import config

INSTITUTIONS = [c for c in config.CONFIANCES if c != config.RESEAUX]
# Trois facteurs ; les réseaux sont gardés à part, comme variable observée.
FACTEURS = {"complot": config.COMPLOT, "populisme": config.POPULISME, "confiance": INSTITUTIONS}
# Partis et responsables politiques : presque la même question, d'où un lien résiduel permis d'avance.
LIENS_RESIDUELS = (("Q15_114", "Q15_115"),)


def alpha(x: pd.DataFrame) -> float:
    k = x.shape[1]
    return k / (k - 1) * (1 - x.var().sum() / x.sum(axis=1).var())


def moments(x: pd.DataFrame, poids=None) -> tuple[np.ndarray, np.ndarray, int]:
    w = np.ones(len(x)) if poids is None else np.asarray(poids, float)
    w = w / w.sum()
    v = x.to_numpy(float)
    m = w @ v
    return m, ((v - m) * w[:, None]).T @ (v - m), len(x)


class Modele:
    """Σ = ΛΦΛ' + Θ, μ = ν + Λα. Premier item de chaque facteur : charge 1. « egal » : configural, charges, constantes."""

    def __init__(self, facteurs: dict[str, list[str]], liens=(), egal: str = "configural", observees=()):
        self.facteurs = {**facteurs, **{v: [v] for v in observees}}
        self.items = [i for f in self.facteurs.values() for i in f]
        self.noms = list(self.facteurs)
        self.observees = set(observees)
        p, q = len(self.items), len(self.noms)
        rang = {i: k for k, i in enumerate(self.items)}
        self.fixes = [(rang[f[0]], j) for j, f in enumerate(self.facteurs.values())]
        self.libres = [(rang[i], j) for j, f in enumerate(self.facteurs.values()) for i in f[1:]]
        self.theta_libre = [k for k, i in enumerate(self.items) if i not in self.observees]
        self.liens = [(rang[a], rang[b]) for a, b in liens if a in rang and b in rang]
        self.tril = np.tril_indices(q)
        self.p, self.q, self.egal = p, q, egal

    # Paramètres par groupe : charges, Φ (Cholesky), log-variances résiduelles, covariances résiduelles.
    def _taille(self):
        return len(self.libres), len(self.tril[0]), len(self.theta_libre), len(self.liens)

    def _matrices(self, charges, reste):
        _, b, c, d = self._taille()
        L = np.zeros((self.p, self.q))
        for i, j in self.fixes:
            L[i, j] = 1
        for v, (i, j) in zip(charges, self.libres):
            L[i, j] = v
        C = np.zeros((self.q, self.q))
        C[self.tril] = reste[:b]
        T = np.zeros((self.p, self.p))
        T[self.theta_libre, self.theta_libre] = np.exp(reste[b:b + c])
        for v, (i, j) in zip(reste[b + c:], self.liens):
            T[i, j] = T[j, i] = v
        return L, C, T

    def ajuster(self, donnees: list[tuple[np.ndarray, np.ndarray, int]], depart=None) -> "Resultat":
        G, N = len(donnees), sum(n for *_, n in donnees)
        a, b, c, d = self._taille()
        communes = self.egal != "configural"
        scalaire = self.egal == "constantes"
        nr = b + c + d
        nl = a if communes else a * G
        tailles = nl + nr * G
        n_moy = self.p + self.q * (G - 1) if scalaire else 0
        def eclater(x):
            for g in range(G):
                yield x[:a] if communes else x[g * a:(g + 1) * a], x[nl + g * nr: nl + (g + 1) * nr]
        def objectif(x):
            f, grad = 0.0, np.zeros_like(x)
            nu = x[tailles:tailles + self.p]
            for g, ((ch, re), (m, S, n)) in enumerate(zip(eclater(x), donnees)):
                L, C, T = self._matrices(ch, re)
                Phi = C @ C.T
                Sig = L @ Phi @ L.T + T
                try:
                    cho = np.linalg.cholesky(Sig)
                except np.linalg.LinAlgError:
                    return 1e10, grad
                inv = np.linalg.inv(Sig)
                e, al = None, np.zeros(self.q)
                M = S
                if scalaire:
                    if g:
                        al = x[tailles + self.p + (g - 1) * self.q: tailles + self.p + g * self.q]
                    e = m - nu - L @ al
                    M = S + np.outer(e, e)
                w = n / N
                f += w * (2 * np.log(np.diag(cho)).sum() + (inv * M).sum() - np.linalg.slogdet(S)[1] - self.p)
                D = w * (inv - inv @ M @ inv)            # dérivée par rapport à Σ
                gL = 2 * D @ L @ Phi
                if scalaire:
                    v = -2 * w * inv @ e
                    gL = gL + np.outer(v, al)
                    grad[tailles:tailles + self.p] += v
                    if g:
                        grad[tailles + self.p + (g - 1) * self.q: tailles + self.p + g * self.q] += L.T @ v
                debut = 0 if communes else g * a
                grad[debut:debut + a] += [gL[i, j] for i, j in self.libres]
                r = nl + g * nr
                grad[r:r + b] += (2 * L.T @ D @ L @ C)[self.tril]
                grad[r + b:r + b + c] += np.diag(D)[self.theta_libre] * np.diag(T)[self.theta_libre]
                grad[r + b + c:r + nr] += [2 * D[i, j] for i, j in self.liens]
            return f, grad
        if depart is None:
            departs = []
            for m, S, n in donnees:
                sd2 = np.diag(S)
                C = np.zeros((self.q, self.q))
                for j, nom in enumerate(self.noms):
                    i = self.fixes[j][0]
                    C[j, j] = np.sqrt(sd2[i] * (1.0 if nom in self.observees else 0.5))
                departs.append(np.concatenate([C[self.tril], np.log(0.5 * sd2[self.theta_libre]), np.zeros(d)]))
            depart = np.concatenate([np.ones(nl), *departs, *([donnees[0][0], np.zeros(self.q * (G - 1))] if scalaire else [])])
        r = optimize.minimize(objectif, depart, jac=True, method="L-BFGS-B", options={"maxiter": 5000, "maxfun": 20000, "ftol": 1e-13, "gtol": 1e-7})
        mats = [self._matrices(ch, re) for ch, re in eclater(r.x)]
        moy = [None] * G
        if scalaire:
            nu = r.x[tailles:tailles + self.p]
            moy = [nu + L @ (r.x[tailles + self.p + (g - 1) * self.q: tailles + self.p + g * self.q] if g else np.zeros(self.q)) for g, (L, *_) in enumerate(mats)]
        observes = G * (self.p * (self.p + 1) // 2) + (G * self.p if scalaire else 0)
        return Resultat(self, mats, moy, donnees, float(r.fun), observes - (tailles + n_moy), bool(r.success), r.x)


class Resultat:
    def __init__(self, modele, matrices, moyennes, donnees, f, ddl, converge, x):
        self.modele, self.matrices, self.moyennes, self.donnees = modele, matrices, moyennes, donnees
        self.f, self.ddl, self.converge, self.x = f, ddl, converge, x

    def phi(self, g: int = 0) -> pd.DataFrame:
        C = self.matrices[g][1]
        return pd.DataFrame(C @ C.T, self.modele.noms, self.modele.noms)

    def charges(self, g: int = 0) -> pd.Series:
        """Charges standardisées."""
        L, C, T = self.matrices[g]
        S = L @ C @ C.T @ L.T + T
        sd = np.sqrt(np.diag(C @ C.T))
        return pd.Series({i: L[k, j] * sd[j] / np.sqrt(S[k, k]) for j, f in enumerate(self.modele.facteurs.values())
                          for k, i in enumerate(self.modele.items) if i in f})

    def indices(self) -> dict:
        N, G = sum(n for *_, n in self.donnees), len(self.donnees)
        chi2 = N * self.f
        nul, ddl0 = 0.0, G * self.modele.p * (self.modele.p - 1) // 2
        for m, S, n in self.donnees:
            nul += n * (np.log(np.diag(S)).sum() - np.linalg.slogdet(S)[1])
        srmr = []
        for (L, C, T), (m, S, n) in zip(self.matrices, self.donnees):
            Sig, d = L @ C @ C.T @ L.T + T, np.sqrt(np.diag(S))
            e = (S / np.outer(d, d) - Sig / np.outer(d, d))[np.tril_indices(self.modele.p)]
            srmr.append(n / N * np.sqrt((e ** 2).mean()))
        return {"chi2": chi2, "ddl": self.ddl, "p": float(stats.chi2.sf(chi2, self.ddl)),
                "cfi": 1 - max(chi2 - self.ddl, 0) / max(nul - ddl0, chi2 - self.ddl, 1e-9),
                "rmsea": np.sqrt(G) * np.sqrt(max(chi2 - self.ddl, 0) / (self.ddl * N)) if self.ddl else 0.0, "srmr": sum(srmr),
                "converge": self.converge}


def invariance(enq: pd.DataFrame, facteurs=None, liens=LIENS_RESIDUELS, groupe: str = "pays") -> pd.DataFrame:
    """Même structure, mêmes charges, mêmes constantes ? Les charges égales suffisent pour comparer des liens."""
    facteurs = facteurs or FACTEURS
    lignes = []
    for egal in ("configural", "charges", "constantes"):
        m = Modele(facteurs, liens, egal)
        d = [moments(t[m.items], t["poids"]) for _, t in enq.groupby(groupe, sort=False)]
        lignes.append({"modele": egal, **m.ajuster(d).indices()})
    r = pd.DataFrame(lignes)
    return r.assign(delta_cfi=r["cfi"].diff(), delta_rmsea=r["rmsea"].diff())


def fiabilites(enq: pd.DataFrame) -> pd.DataFrame:
    lignes = []
    for pays, t in enq.groupby("pays", sort=False):
        r = Modele(FACTEURS, LIENS_RESIDUELS)
        a = r.ajuster([moments(t[r.items], t["poids"])])
        ch = a.charges()
        lignes.append({"pays": pays, **{f"alpha_{f}": alpha(t[i]) for f, i in FACTEURS.items()},
                       "r_items_complot": t[config.COMPLOT].corr().iloc[0, 1], **{f"charge_{i}": ch[i] for i in r.items},
                       **{k: v for k, v in a.indices().items() if k in ("cfi", "rmsea", "srmr")}})
    return pd.DataFrame(lignes)


def _residus(t: pd.DataFrame, colonnes, base: pd.DataFrame, w: np.ndarray) -> pd.DataFrame:
    X, r = np.column_stack([np.ones(len(t)), base]), np.sqrt(w)[:, None]
    v = t[colonnes].to_numpy(float)
    return pd.DataFrame(v - X @ np.linalg.lstsq(X * r, v * r, rcond=None)[0], columns=colonnes)


def lien_latent(t: pd.DataFrame, base: pd.DataFrame, tirages: int = 0, graine: int = config.GRAINE, item: str = config.RESEAUX) -> pd.DataFrame:
    """Lien des réseaux avec chaque attitude latente, sans puis avec la confiance générale latente.

    Corrige l'erreur de mesure des attitudes et de la confiance générale, pas celle de l'unique question sur les réseaux.
    Unité : écarts-types de l'attitude latente (à âge, genre et études égaux) pour dix points de confiance.
    """
    autres = [c for c in config.CONFIANCES if c != item]
    m = Modele({**{k: v for k, v in FACTEURS.items() if k != "confiance"}, "confiance": autres}, LIENS_RESIDUELS, observees=(item,))
    def estimer(i, depart=None):
        g = t.iloc[i]
        w = g["poids"].to_numpy(float)
        x = _residus(g, m.items, base.iloc[i], w)
        r = m.ajuster([moments(x, w)], depart)
        P = r.phi()
        s = []
        for y in ("complot", "populisme"):
            k = 10 / np.sqrt(P.loc[y, y])
            X = [item, "confiance"]
            s += [k * P.loc[item, y] / P.loc[item, item], k * np.linalg.solve(P.loc[X, X], P.loc[X, y])[0]]
        return np.array(s), r
    n = len(t)
    b, r = estimer(np.arange(n))
    rng = np.random.default_rng(graine)
    e = np.array([estimer(rng.integers(0, n, n), r.x)[0] for _ in range(tirages)]) if tirages else np.full((2, 4), np.nan)
    cles = [(y, q) for y in ("complot", "populisme") for q in ("descriptif", "conditionnel")]
    return pd.DataFrame([{"critere": y, "quantite": q, "effet": b[k], "es": e[:, k].std(ddof=1), "bas": np.percentile(e[:, k], 2.5), "haut": np.percentile(e[:, k], 97.5)}
                         for k, (y, q) in enumerate(cles)])
