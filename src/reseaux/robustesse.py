"""La conclusion survit-elle à d'autres choix, tout aussi défendables ? Et le modèle voit-il quelque chose ?"""

from __future__ import annotations

import numpy as np
import pandas as pd

from . import analyse, config

JUGES = ["vote", "democrate", "republicain", "conviction", "suit_politique", "suit_trump", "actu_score", "polar_sujets",
         "polar_affective"]


def facebook(fb: pd.DataFrame) -> pd.DataFrame:
    variantes = {
        "modèle principal": (fb, True),
        "sans ajustement": (fb, False),
        "gros utilisateurs (plus d'une heure par jour)": (fb[fb["minutes_avant"] > 60], True),
        "démocrates": (fb[fb["camp"] < 0], True),
        "républicains": (fb[fb["camp"] > 0], True),
        "prix demandé d'au moins 50 dollars": (fb[fb["prix"] >= 50], True),
        "minutes avant l'expérience connues et plausibles": (fb[fb["minutes_avant"] <= 480], True),
    }
    t = pd.concat([analyse.effets_facebook(d, a).assign(variante=nom) for nom, (d, a) in variantes.items()], ignore_index=True)
    return t[t["critere"].isin(JUGES)][["variante", "critere", "libelle", "effet", "bas", "haut", "effet_et", "p", "n"]].reset_index(drop=True)


def permutations(fb: pd.DataFrame, tirages: int = 2000, graine: int = config.GRAINE) -> pd.DataFrame:
    """On redistribue au hasard l'étiquette « a quitté Facebook » : à quelle fréquence fait-on aussi bien ?

    Le test ne suppose aucune loi. On retire d'abord l'effet des covariables (Freedman-Lane).
    """
    s = analyse.retenus(fb)
    rng = np.random.default_rng(graine)
    X = np.column_stack([np.ones(len(s)), analyse.covariables(s)])
    lignes = []
    for c in JUGES:
        k = s[c].notna().to_numpy()
        base, y = X[k], s.loc[k, c].to_numpy(float)
        q, _ = np.linalg.qr(base[:, np.abs(base).sum(axis=0) > 0])
        res = y - q @ (q.T @ y)
        g = s.loc[k, "quitte"].to_numpy(float)
        G = np.column_stack([g] + [rng.permutation(g) for _ in range(tirages)])
        G = G - q @ (q.T @ G)
        stat = np.abs(G.T @ res) / np.sqrt((G ** 2).sum(axis=0))
        lignes.append({"critere": c, "p_permutation": (1 + (stat[1:] >= stat[0] - 1e-12).sum()) / (1 + tirages)})
    return pd.DataFrame(lignes)


def injection(fb: pd.DataFrame, effets=(0, 1, 2, 4, 6, 8), repetitions: int = 2000, graine: int = config.GRAINE) -> pd.DataFrame:
    """Si quitter Facebook changeait vraiment le vote de x points, cette expérience le verrait-elle ?

    On rejoue le tirage au sort sur le groupe témoin rééchantillonné, et on convertit x points de votes démocrates.
    """
    s = analyse.retenus(fb)
    s = s[s["democrate"].notna()]
    x = analyse.covariables(s)
    base = np.column_stack([np.ones(len(s)), x])
    temoins = np.flatnonzero(s["quitte"] == 0)
    n, part = len(s), s["quitte"].mean()
    y0 = s["democrate"].to_numpy(float)
    rng = np.random.default_rng(graine)
    lignes = []
    for effet in effets:
        vus, estimes = 0, []
        for _ in range(repetitions):
            i = rng.choice(temoins, n)
            g = (rng.random(n) < part).astype(float)
            y = y0[i].copy()
            convertis = (y == 0) & (g == 1) & (rng.random(n) < effet / 100 / (1 - y0[temoins].mean() / 100))
            y[convertis] = 100
            X = np.column_stack([g, base[i]])
            inv = np.linalg.pinv(X.T @ X)
            b = inv @ (X.T @ y)
            e = X * (y - X @ b)[:, None]
            es = np.sqrt((inv[0] @ (e.T @ e) @ inv[0]) * n / (n - X.shape[1]))
            estimes.append(b[0])
            vus += abs(b[0]) > 1.96 * es
        lignes.append({"effet_reel": effet, "effet_retrouve": np.mean(estimes), "part_detectee": vus / repetitions, "simulations": repetitions})
    return pd.DataFrame(lignes)


def pays(scr: pd.DataFrame) -> pd.DataFrame:
    """Le modèle à effets fixes de pays et d'années, sur d'autres échantillons, et avec l'internet du futur."""
    ouest = scr["region"] == config.OCCIDENT
    variantes = {
        "modèle principal": (scr, "score", "internet"),
        "part des partis populistes": (scr, "part_populiste", "internet"),
        "Europe de l'Ouest et Amérique du Nord": (scr[ouest], "score", "internet"),
        "reste du monde": (scr[~ouest], "score", "internet"),
        "depuis 2004 (naissance de Facebook)": (scr[scr["annee"] >= 2004], "score", "internet"),
        "au moins 80 % des voix décrites": (scr[scr["voix"] >= 80], "score", "internet"),
        "témoin : internet cinq ans plus tard": (scr, "score", "internet_futur"),
    }
    lignes = []
    for nom, (t, critere, variable) in variantes.items():
        t = t[t.groupby("code")["annee"].transform("size") >= 2]
        lignes.append(analyse.effet_internet(t, critere, variable).iloc[[-1]].assign(variante=nom))
    return pd.concat(lignes, ignore_index=True)


def enquetes(enq: pd.DataFrame) -> pd.DataFrame:
    """Même lien complots-réseaux, pays par pays, avec d'autres réglages."""
    ouvert = enq.assign(poids=1.0)
    variantes = {"modèle principal": enq, "sans pondération": ouvert, "moins de 40 ans": enq[enq["age"] < 40],
                 "40 ans et plus": enq[enq["age"] >= 40], "gauche (0-4)": enq[enq["droite"] <= 4], "droite (6-10)": enq[enq["droite"] >= 6],
                 "à tendance égale à dire oui": enq}
    t = pd.concat([analyse.liens_confiance(d, c, plus=["accord"] if "dire oui" in nom else []).assign(variante=nom) for nom, d in variantes.items() for c in ("complot", "populisme")],
                  ignore_index=True)
    return t[t["specification"] == analyse.SPECIFICATIONS[-1]].reset_index(drop=True)


def vote_france(enq: pd.DataFrame) -> pd.DataFrame:
    """Le lien réseaux-droite radicale, à confiance égale dans les institutions, sous d'autres réglages."""
    f = enq[(enq["pays"] == "France") & enq["vote_2022"].notna() & (enq["vote_2022"] != "abstention")]
    institutions = f[analyse.INSTITUTIONS].mean(axis=1)
    droite = f[["droite"]].assign(droite2=f["droite"] ** 2)
    variantes = {
        "Le Pen ou Zemmour": (["Le Pen", "Zemmour"], f.index, None),
        "Le Pen seule": (["Le Pen"], f.index, None),
        "Zemmour seul": (["Zemmour"], f.index, None),
        "à position gauche-droite égale": (["Le Pen", "Zemmour"], f.index, droite),
        "à tendance égale à dire oui": (["Le Pen", "Zemmour"], f.index, f[["accord"]]),
        "peu de confiance dans les institutions (moins de 4)": (["Le Pen", "Zemmour"], f.index[institutions < 4], None),
        "confiance dans les institutions de 4 ou plus": (["Le Pen", "Zemmour"], f.index[institutions >= 4], None),
        "sans pondération": (["Le Pen", "Zemmour"], f.index, None),
    }
    lignes = []
    for nom, (candidats, i, plus) in variantes.items():
        g = f.loc[i]
        x = g[[config.RESEAUX]].join(analyse._demographie(g)).assign(autres=institutions[i])
        x = x if plus is None else x.join(plus)
        r = analyse.regression(100.0 * g["vote_2022"].isin(candidats), x, None if nom == "sans pondération" else g["poids"]).loc[config.RESEAUX]
        lignes.append({"variante": nom, **{c: 10 * r[c] for c in ("effet", "bas", "haut")}, "p": r["p"], "n": int(r["n"])})
    return pd.DataFrame(lignes)
