"""Le lien « confiance dans les réseaux – attitudes » est-il propre aux réseaux ? Calculs de l'article.

Tous les coefficients valent pour dix points de confiance (de « pas du tout » à « totalement »), en écarts-types
de l'attitude dans l'échantillon. Trois quantités, trois questions :

* descriptif : ceux qui font confiance aux réseaux adhèrent-ils plus à l'attitude (âge, genre, études égaux) ?
* conditionnel : et à confiance moyenne égale dans les huit autres objets ?
* spécifique : le coefficient conditionnel des réseaux dépasse-t-il celui des autres objets, calculé pareil ?
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import optimize, stats

from . import analyse, config

RESEAUX = config.RESEAUX
OBJETS = list(config.CONFIANCES)
AUTRES = analyse.INSTITUTIONS
CRITERES = ("complot", "populisme")
POLITIQUES = ["Q15_111", "Q15_114", "Q15_115"]           # Parlement, responsables politiques, partis
NON_POLITIQUES = [c for c in AUTRES if c not in POLITIQUES]


# --- Moindres carrés et fonctions d'influence -----------------------------------------------------------
def ajuster(y, x: pd.DataFrame, poids=None) -> tuple[pd.Series, pd.DataFrame]:
    """Coefficients et fonction d'influence de chaque personne (somme des carrés = variance robuste HC1).

    Garder l'influence permet de comparer des coefficients de modèles *différents* estimés sur les mêmes gens :
    leur covariance est la somme des produits des influences.
    """
    X = np.column_stack([np.ones(len(x)), x.to_numpy(float)])
    y = np.asarray(y, float)
    w = np.ones(len(y)) if poids is None else np.asarray(poids, float)
    inverse = np.linalg.pinv(X.T @ (X * w[:, None]))
    beta = inverse @ (X.T @ (w * y))
    n, k = X.shape[0], np.linalg.matrix_rank(X)
    influence = (X * (w * (y - X @ beta))[:, None]) @ inverse * np.sqrt(n / (n - k))
    noms = ["constante", *x.columns]
    return pd.Series(beta, noms), pd.DataFrame(influence, columns=noms, index=x.index)


def resume(b: float, influence, ddl: float = np.inf) -> dict:
    es = float(np.sqrt((np.asarray(influence, float) ** 2).sum()))
    m = stats.t.ppf(0.975, ddl) * es
    return {"effet": float(b), "es": es, "bas": b - m, "haut": b + m, "p": float(2 * stats.t.sf(abs(b) / es, ddl))}


def holm(p: pd.Series) -> pd.Series:
    """Valeurs p corrigées par Holm : contrôle le risque d'une seule fausse alerte dans la famille."""
    o = p.sort_values()
    q = (o * (len(o) - np.arange(len(o)))).cummax().clip(upper=1)
    return q.reindex(p.index)


def _echelle(t: pd.DataFrame, critere: str) -> float:
    return 10 / t[critere].std()


def covariables(t: pd.DataFrame) -> pd.DataFrame:
    return analyse._demographie(t)


def _poids(t, pondere=True):
    return t["poids"] if pondere else None


# --- 1. Trois quantités, neuf objets --------------------------------------------------------------------
def coefficients(t: pd.DataFrame, critere: str, plus=(), pondere: bool = True) -> tuple[pd.DataFrame, dict]:
    """Pour un échantillon : descriptif, conditionnel et conjoint, pour les neuf objets, avec leurs influences."""
    base = covariables(t).join(t[list(plus)])
    k, w, y = _echelle(t, critere), _poids(t, pondere), t[critere]
    lignes, inf = [], {}
    b9, i9 = ajuster(y, t[OBJETS].join(base), w)
    for o in OBJETS:
        b1, i1 = ajuster(y, t[[o]].join(base), w)
        b2, i2 = ajuster(y, t[[o]].join(base).assign(autres=t[[c for c in OBJETS if c != o]].mean(axis=1)), w)
        for q, b, i in (("descriptif", b1, i1), ("conditionnel", b2, i2), ("conjoint", b9, i9)):
            inf[q, o] = (k * b[o], k * i[o].to_numpy())
            lignes.append({"quantite": q, "objet": o, "libelle": config.CONFIANCES[o], **resume(*inf[q, o])})
    return pd.DataFrame(lignes), inf


def ecarts(inf: dict, quantite: str = "conditionnel", item: str = RESEAUX) -> pd.DataFrame:
    """Réseaux moins chacun des huit autres objets, puis moins leur moyenne ; covariance prise en compte."""
    b0, i0 = inf[quantite, item]
    autres = [o for o in OBJETS if o != item]
    groupes = {**{o: [o] for o in autres}, "moyenne des huit autres": autres,
               "moyenne des non politiques": [o for o in autres if o in NON_POLITIQUES]}
    lignes = []
    for nom, liste in groupes.items():
        b = np.mean([inf[quantite, o][0] for o in liste])
        i = np.mean([inf[quantite, o][1] for o in liste], axis=0)
        lignes.append({"compare_a": nom, "libelle": config.CONFIANCES.get(nom, nom), **resume(b0 - b, i0 - i)})
    r = pd.DataFrame(lignes)
    un_a_un = r["compare_a"].isin(autres)
    r["p_holm"] = holm(r.loc[un_a_un, "p"]).reindex(r.index)
    return r


def matrice(enq: pd.DataFrame, plus=(), pondere: bool = True) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Neuf objets × deux critères × pays, et les écarts entre les réseaux et les autres objets."""
    m, e = [], []
    for (pays, t) in enq.groupby("pays", sort=False):
        for c in CRITERES:
            a, inf = coefficients(t, c, plus, pondere)
            m.append(a.assign(pays=pays, critere=c, n=len(t)))
            e += [ecarts(inf, q).assign(pays=pays, critere=c, quantite=q) for q in ("conditionnel", "conjoint")]
    m, e = pd.concat(m, ignore_index=True), pd.concat(e, ignore_index=True)
    m["q"] = m.groupby("quantite")["p"].transform(analyse.benjamini_hochberg)
    return m, e


# --- 2. Décomposition du changement de coefficient ------------------------------------------------------
def decomposition(t: pd.DataFrame, critere: str, pondere: bool = True) -> pd.DataFrame:
    """Descriptif − conjoint = somme, sur les huit autres objets, de (leur coefficient × leur lien avec les réseaux).

    C'est une identité des moindres carrés, pas une hypothèse. Intervalles par fonctions d'influence (méthode delta).
    """
    base, w, k = covariables(t), _poids(t, pondere), _echelle(t, critere)
    b1, i1 = ajuster(t[critere], t[[RESEAUX]].join(base), w)
    b9, i9 = ajuster(t[critere], t[OBJETS].join(base), w)
    lignes = [{"terme": "descriptif", **resume(k * b1[RESEAUX], k * i1[RESEAUX])},
              {"terme": "conjoint", **resume(k * b9[RESEAUX], k * i9[RESEAUX])}]
    parts = {}
    for o in AUTRES:
        d, j = ajuster(t[o], t[[RESEAUX]].join(base), w)
        parts[o] = (k * b9[o] * d[RESEAUX], k * (i9[o] * d[RESEAUX] + b9[o] * j[RESEAUX]).to_numpy())
        lignes.append({"terme": o, **resume(*parts[o])})
    for nom, liste in (("objets politiques", POLITIQUES), ("objets non politiques", NON_POLITIQUES), ("total", AUTRES)):
        lignes.append({"terme": nom, **resume(sum(parts[o][0] for o in liste), sum(parts[o][1] for o in liste))})
    return pd.DataFrame(lignes)


# --- 3. Suppression ou collision ------------------------------------------------------------------------
def correlations(t: pd.DataFrame, critere: str, pondere: bool = True) -> tuple[float, float, float]:
    """Corrélations réseaux-institutions, réseaux-attitude et institutions-attitude, à âge, genre et études égaux."""
    x = pd.DataFrame({"s": t[RESEAUX], "i": t[AUTRES].mean(axis=1), "y": t[critere]})
    base = covariables(t)
    X = np.column_stack([np.ones(len(t)), base])
    w = t["poids"].to_numpy(float) if pondere else np.ones(len(t))
    r = x.to_numpy(float) - X @ np.linalg.lstsq(X * np.sqrt(w)[:, None], x.to_numpy(float) * np.sqrt(w)[:, None], rcond=None)[0]
    c = (r * w[:, None]).T @ r
    d = np.sqrt(np.diag(c))
    c = c / np.outer(d, d)
    return c[0, 1], c[0, 2], c[1, 2]


def deux_mondes(si: float, sy: float, iy: float) -> dict:
    """Deux mécanismes opposés qui reproduisent *exactement* les trois mêmes corrélations.

    A. Suppression : la confiance dans les institutions précède ; le lien direct des réseaux est le coefficient ajusté.
    B. Collision : les réseaux agissent sur la confiance dans les institutions, qu'un facteur caché U influence aussi,
       en même temps que l'attitude. Les réseaux n'ont AUCUN effet direct ; leur seul effet passe par les institutions.
       Il vaut sy, d'où un effet des institutions sur l'attitude de c = sy / si.
    « force » est la corrélation partielle que U doit avoir avec chacun des deux (la même des deux côtés).
    B n'est crédible que si c est négatif ou nul : faire confiance aux institutions ne doit pas nourrir l'attitude.
    """
    ajuste = (sy - si * iy) / (1 - si ** 2)
    c = sy / si
    covariance = iy - c                                   # part du lien institutions-attitude due à U seul
    var_i, var_y = 1 - si ** 2, 1 - (c ** 2 + 2 * c * covariance)  # variances laissées par S dans I, et par c·I dans Y
    rho = covariance / np.sqrt(var_i * var_y) if var_y > 0 else np.nan
    return {"r_reseaux_institutions": si, "r_reseaux_attitude": sy, "r_institutions_attitude": iy, "ajuste_A": ajuste,
            "institutions_vers_attitude_B": c, "force_B": np.sqrt(abs(rho)), "sens_U": np.sign(rho),
            "B_possible": bool(abs(rho) <= 1), "B_credible": bool(abs(rho) <= 1 and c <= 0)}


def simuler_mondes(si: float, sy: float, iy: float, n: int = 200_000, graine: int = config.GRAINE) -> pd.DataFrame:
    """Vérification par tirage : les deux mondes donnent les mêmes coefficients, avec des effets directs opposés."""
    m = deux_mondes(si, sy, iy)
    r = np.random.default_rng(graine)
    s = r.normal(size=n)
    bruit = lambda v: r.normal(size=n) * np.sqrt(max(v, 0))
    # Monde A : une confiance générale commune G, puis un lien direct des réseaux vers l'attitude.
    g = r.normal(size=n)
    a = np.sqrt(abs(si))
    s_a, i_a = a * g + bruit(1 - a ** 2), np.sign(si) * a * g + bruit(1 - a ** 2)
    bi = (iy - si * sy) / (1 - si ** 2)
    y_a = m["ajuste_A"] * s_a + bi * i_a
    y_a = y_a + bruit(1 - y_a.var())
    # Monde B : aucun lien direct.
    c, f = m["institutions_vers_attitude_B"], m["force_B"]
    u = r.normal(size=n)
    ei, ey = np.sqrt(1 - si ** 2), np.sqrt(1 - (c ** 2 + 2 * c * (iy - c)))
    i_b = si * s + ei * (f * u + bruit(1 - f ** 2))
    y_b = c * i_b + ey * (m["sens_U"] * f * u + bruit(1 - f ** 2))
    lignes = []
    for monde, direct, S, I, Y in (("suppression", m["ajuste_A"], s_a, i_a, y_a), ("collision", 0.0, s, i_b, y_b)):
        lignes.append({"monde": monde, "effet_direct_vrai": direct, "coefficient_sans": np.polyfit(S, Y, 1)[0],
                       "coefficient_avec": np.linalg.lstsq(np.column_stack([S, I, np.ones(n)]), Y, rcond=None)[0][0]})
    return pd.DataFrame(lignes)


# --- 4. Facteur omis --------------------------------------------------------------------------------------
def valeur_robustesse(b: float, es: float, ddl: float, q: float = 1.0) -> float:
    """Part de variance résiduelle qu'un facteur omis devrait expliquer *des deux côtés* pour réduire b de q × 100 %."""
    f = q * abs(b / es) / np.sqrt(ddl)
    return float((np.sqrt(f ** 4 + 4 * f ** 2) - f ** 2) / 2)


def facteur_omis(t: pd.DataFrame, critere: str, reperes=("droite", "interet", "accord")) -> pd.DataFrame:
    """Valeur de robustesse du lien conditionnel, et force de facteurs mesurés pour comparaison (R² partiels)."""
    base = covariables(t).assign(autres=t[AUTRES].mean(axis=1))
    X = lambda x: np.column_stack([np.ones(len(t)), x])
    w = np.sqrt(t["poids"].to_numpy(float))[:, None]
    def residu(v, x):
        A, v = X(x) * w, np.asarray(v, float)[:, None] * w
        return (v - A @ np.linalg.lstsq(A, v, rcond=None)[0]).ravel()
    s, y = residu(t[RESEAUX], base), residu(t[critere], base)
    b = (s @ y) / (s @ s)
    ddl = len(t) - np.linalg.matrix_rank(X(base)) - 1
    es = np.sqrt(((y - b * s) ** 2).sum() / ddl / (s @ s))
    r = {"critere": critere, "effet": b * _echelle(t, critere), "valeur_robustesse": valeur_robustesse(b, es, ddl)}
    for v in reperes:
        z = residu(t[v].fillna(t[v].median()), base)
        r[f"r2_{v}_reseaux"] = np.corrcoef(z, s)[0, 1] ** 2
        r[f"r2_{v}_attitude"] = np.corrcoef(z, y - b * s)[0, 1] ** 2
    return pd.DataFrame([r])


# --- 5. Interaction et formes non linéaires --------------------------------------------------------------
def interaction(t: pd.DataFrame, critere: str, pondere: bool = True) -> pd.DataFrame:
    """Lien des réseaux selon la confiance dans les institutions : aux niveaux 2, 4 et 6 sur 10, et par point."""
    base, w, k = covariables(t), _poids(t, pondere), _echelle(t, critere)
    inst = t[AUTRES].mean(axis=1)
    lignes = []
    x = t[[RESEAUX]].join(base).assign(autres=inst, produit=t[RESEAUX] * inst)
    b, i = ajuster(t[critere], x, w)
    for niveau in (2, 4, 6):
        lignes.append({"terme": f"institutions à {niveau}", **resume(k * (b[RESEAUX] + niveau * b["produit"]), k * (i[RESEAUX] + niveau * i["produit"]))})
    lignes.append({"terme": "par point d'institutions", **resume(k * b["produit"], k * i["produit"])})
    return pd.DataFrame(lignes)


def interaction_placebo(t: pd.DataFrame, critere: str, pondere: bool = True) -> tuple[pd.DataFrame, dict]:
    """Le produit « objet × confiance moyenne dans les huit autres », pour chacun des neuf objets.

    Si l'attitude dépend de façon courbe de la confiance en général, tous les objets auront un produit positif, sans rien
    de propre aux réseaux. « courbe » ajoute le carré des deux variables, qui absorbe l'essentiel de cette part commune.
    """
    base, w, k = covariables(t), _poids(t, pondere), _echelle(t, critere)
    lignes, inf = [], {}
    for o in OBJETS:
        a = t[[c for c in OBJETS if c != o]].mean(axis=1)
        x = t[[o]].join(base).assign(autres=a, produit=t[o] * a)
        for modele, z in (("simple", x), ("courbe", x.assign(o2=t[o] ** 2, a2=a ** 2))):
            b, i = ajuster(t[critere], z, w)
            inf[modele, o] = (k * b["produit"], k * i["produit"].to_numpy())
            lignes.append({"modele": modele, "objet": o, "libelle": config.CONFIANCES[o], **resume(*inf[modele, o])})
    return pd.DataFrame(lignes), inf


def courbure(t: pd.DataFrame, critere: str, pondere: bool = True) -> dict:
    """Test joint : le carré de la confiance (réseaux et institutions) améliore-t-il le modèle ? Et la pente à 2, 5, 8."""
    base, k = covariables(t), _echelle(t, critere)
    inst = t[AUTRES].mean(axis=1)
    x = t[[RESEAUX]].join(base).assign(autres=inst, reseaux2=t[RESEAUX] ** 2, autres2=inst ** 2)
    b, i = ajuster(t[critere], x, _poids(t, pondere))
    v = ["reseaux2", "autres2"]
    chi2 = float(b[v] @ np.linalg.solve(i[v].T @ i[v], b[v]))
    pentes = {f"pente_{s}": k * (b[RESEAUX] + 2 * s * b["reseaux2"]) for s in (2, 5, 8)}
    return {"p_courbure": float(stats.chi2.sf(chi2, 2)), "p_reseaux2": resume(b["reseaux2"], i["reseaux2"])["p"], **pentes}


# --- 6. Synthèse à effets aléatoires ----------------------------------------------------------------------
def synthese(effets, es) -> dict:
    """Effets aléatoires : variance entre études par Paule-Mandel, intervalle de Hartung-Knapp (loi de Student, k − 1).

    La variance de Hartung-Knapp n'est pas laissée sous sa valeur classique quand les études sont anormalement d'accord.
    « commun » est la moyenne pondérée par la précision : elle ne parle que des échantillons étudiés.
    """
    y, v = np.asarray(effets, float), np.asarray(es, float) ** 2
    k = len(y)
    def q(t2):
        w = 1 / (v + t2)
        return (w * (y - (w * y).sum() / w.sum()) ** 2).sum()
    q0 = q(0.0)
    tau2 = 0.0 if q0 <= k - 1 else optimize.brentq(lambda t2: q(t2) - (k - 1), 0, 100 * (y.var() + v.max()) + 1)
    w = 1 / (v + tau2)
    m = (w * y).sum() / w.sum()
    s = np.sqrt(max(q(tau2) / (k - 1), 1.0) / w.sum())
    t = stats.t.ppf(0.975, k - 1)
    f = 1 / v
    mc, sc = (f * y).sum() / f.sum(), f.sum() ** -0.5
    prediction = stats.t.ppf(0.975, max(k - 2, 1)) * np.sqrt(tau2 + s ** 2)
    return {"k": k, "effet": m, "es": s, "bas": m - t * s, "haut": m + t * s, "p": float(2 * stats.t.sf(abs(m) / s, k - 1)),
            "tau": np.sqrt(tau2), "i2": 100 * max(0.0, (q0 - k + 1) / q0) if q0 > 0 else 0.0, "p_heterogeneite": float(stats.chi2.sf(q0, k - 1)),
            "pred_bas": m - prediction, "pred_haut": m + prediction,
            "commun": mc, "commun_es": sc, "commun_bas": mc - 1.96 * sc, "commun_haut": mc + 1.96 * sc, "commun_p": float(2 * stats.norm.sf(abs(mc) / sc))}


# --- 7. Courbe de spécifications ----------------------------------------------------------------------------
def specifications(enq: pd.DataFrame) -> pd.DataFrame:
    """Tous les choix défendables croisés : ajustement × covariables × poids × mesure × réponses en ligne droite."""
    institutions = {"aucune": None, "moyenne des huit": "moyenne", "huit séparées": "separees",
                    "trois politiques": POLITIQUES, "cinq non politiques": NON_POLITIQUES}
    plus = {"âge, genre, études": [], "+ dire oui": ["accord"], "+ politique": ["droite", "interet"], "+ tout": ["accord", "droite", "interet"]}
    mesures = {"complot": {"moyenne": config.COMPLOT, **{c: [c] for c in config.COMPLOT}},
               "populisme": {"moyenne": config.POPULISME, **{c: [c] for c in config.POPULISME}}}
    lignes = []
    for pays, t in enq.groupby("pays", sort=False):
        t = t.assign(interet=t["interet"].fillna(t["interet"].median()))
        droit = t[OBJETS].nunique(axis=1) == 1
        for sous, g in (("tous", t), ("sans réponses en ligne droite", t[~droit])):
            base = covariables(g)
            for critere, defs in mesures.items():
                for mesure, items in defs.items():
                    y = g[items].mean(axis=1)
                    for ni, inst in institutions.items():
                        x0 = g[[RESEAUX]].join(base)
                        if inst == "moyenne":
                            x0 = x0.assign(autres=g[AUTRES].mean(axis=1))
                        elif inst == "separees":
                            x0 = x0.join(g[AUTRES])
                        elif inst is not None:
                            x0 = x0.assign(autres=g[inst].mean(axis=1))
                        for np_, cov in plus.items():
                            for w in (True, False):
                                b, i = ajuster(y, x0.join(g[cov]), _poids(g, w))
                                k = 10 / y.std()
                                lignes.append({"pays": pays, "critere": critere, "mesure": mesure, "institutions": ni, "covariables": np_,
                                               "poids": w, "echantillon": sous, **resume(k * b[RESEAUX], k * i[RESEAUX])})
    return pd.DataFrame(lignes)
