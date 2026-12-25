"""Tous les chiffres et toutes les tables de l'article : python -m reseaux.article.

Écrit reports/article.json, seule source des nombres du manuscrit (contrôlés par article/verifier_chiffres.py),
et article/tables/*.csv. Rien n'est tapé à la main.
"""

from __future__ import annotations

import json
import time

import numpy as np
import pandas as pd

from . import complements as co
from . import config, mesure, puissance
from . import confirmatoire as cf
from . import specificite as sp

SORTIE = config.REPORTS / "article.json"
TABLES = config.RACINE / "article" / "tables"
PHASES = {"exploration": list(config.ENQUETES), "replication": list(config.FICHIERS_REPLICATION)}
TIRAGES_LATENTS = 300


def charger() -> dict[str, pd.DataFrame]:
    e = pd.read_parquet(config.PROCESSED / "enquetes.parquet")
    r = pd.read_parquet(config.PROCESSED / "replication.parquet")
    r["interet"] = 0.0                      # question absente en 2022 : une constante, sans effet dans un modèle
    return {"exploration": e, "replication": r, "ensemble": pd.concat([e, r], ignore_index=True)}


def synthetiser(t: pd.DataFrame, cles: list[str]) -> pd.DataFrame:
    """Synthèses par phase et sur les huit échantillons."""
    lignes = []
    for phase, pays in {**PHASES, "ensemble": sum(PHASES.values(), [])}.items():
        for k, g in t[t["pays"].isin(pays)].groupby(cles, sort=False):
            lignes.append({"phase": phase, **dict(zip(cles, k if isinstance(k, tuple) else (k,))), **sp.synthese(g["effet"], g["es"]),
                           "positifs": int((g["effet"] > 0).sum()), "significatifs_pos": int(((g["effet"] > 0) & (g["p"] < .05)).sum()),
                           "significatifs_neg": int(((g["effet"] < 0) & (g["p"] < .05)).sum())})
    return pd.DataFrame(lignes)


def par_echantillon(enq: pd.DataFrame, f) -> pd.DataFrame:
    """Applique f(table, critère) à chaque échantillon et critère."""
    s = []
    for pays, t in enq.groupby("pays", sort=False):
        for c in sp.CRITERES:
            r = f(t, c)
            r = r if isinstance(r, pd.DataFrame) else pd.DataFrame([r])
            s.append(r.assign(pays=pays, critere=c))
    return pd.concat(s, ignore_index=True)


def moins_de_45(t: pd.DataFrame) -> pd.Series:
    """D'après l'âge en 2023, d'après les tranches fournies (1 à 3 : 18 à 44 ans) en 2022, où l'âge n'est qu'un rang."""
    tranche = t["tranche"] if "tranche" in t else pd.Series(np.nan, t.index)
    return (t["age"] < 45).where(tranche.isna(), tranche.between(1, 3))


def description(enq: pd.DataFrame) -> pd.DataFrame:
    lignes = []
    for pays, t in enq.groupby("pays", sort=False):
        w = t["poids"]
        m = lambda v: float(np.average(v, weights=w))
        # L'âge de 2022 est un rang, pas un nombre d'années : pas d'âge moyen, mais la part des 45 ans et plus d'après les tranches.
        lignes.append({"pays": pays, "n": len(t), "age": np.nan if pays in PHASES["replication"] else m(t["age"]), "plus_de_45": 100 * m(~moins_de_45(t)), "femmes": 100 * m(t["genre"] == 2), "effectif_efficace": w.sum() ** 2 / (w ** 2).sum(),
                       "ligne_droite": 100 * (t[sp.OBJETS].nunique(axis=1) == 1).mean(), "reseaux": m(t[sp.RESEAUX]), "autres": m(t[sp.AUTRES].mean(axis=1)),
                       "scientifiques": m(t["Q15_117"]), "complot": m(t["complot"]), "populisme": m(t["populisme"]),
                       "et_complot": t["complot"].std(), "et_populisme": t["populisme"].std(),
                       "r_reseaux_autres": t[sp.RESEAUX].corr(t[sp.AUTRES].mean(axis=1)), "r_criteres": t["complot"].corr(t["populisme"])})
    return pd.DataFrame(lignes)


def variantes(enq: pd.DataFrame) -> pd.DataFrame:
    """Les cinq quantités principales sous d'autres réglages, avec leurs synthèses."""
    jeune = moins_de_45(enq)
    connu = enq["tranche"].ne(0) if "tranche" in enq else pd.Series(True, enq.index)       # 0 : tranche manquante
    droit = enq[sp.OBJETS].nunique(axis=1) == 1
    sans_politiciens = enq.assign(populisme=enq[[c for c in config.POPULISME if c != "Q11_74"]].mean(axis=1))
    jeux = {"principal": (enq, (), True), "sans poids": (enq, (), False), "à tendance égale à dire oui": (enq, ("accord",), True),
            "à position gauche-droite égale": (enq, ("droite",), True), "sans réponses en ligne droite": (enq[~droit], (), True),
            "populisme sans « politiciens immoraux »": (sans_politiciens, (), True),
            "populisme selon Akkerman": (enq.assign(populisme=enq["akkerman"]).dropna(subset=["populisme"]), (), True),
            "moins de 45 ans": (enq[jeune & connu], (), True), "45 ans et plus": (enq[~jeune & connu], (), True)}
    s = []
    for nom, (t, plus, w) in jeux.items():
        m, e = sp.matrice(t, plus, w)
        m = m[(m["objet"] == sp.RESEAUX) & (m["quantite"] != "conjoint")]
        e = e[e["quantite"] == "conditionnel"].assign(quantite=lambda d: "écart : " + d["libelle"])
        s.append(pd.concat([m, e])[["pays", "critere", "quantite", "effet", "es", "bas", "haut", "p"]].assign(variante=nom))
    return pd.concat(s, ignore_index=True)


def tranches(rep: pd.DataFrame) -> pd.DataFrame:
    """Réplication refaite avec les tranches d'âge à la place du rang d'âge."""
    d = pd.get_dummies(rep["tranche"].astype(str), prefix="tranche", drop_first=True).astype(float)
    t = rep.assign(age=0.0).join(d)
    m, e = sp.matrice(t, list(d))
    m = m[(m["objet"] == sp.RESEAUX) & (m["quantite"] != "conjoint")]
    e = e[e["quantite"] == "conditionnel"].assign(quantite=lambda x: "écart : " + x["libelle"])
    return pd.concat([m, e])[["pays", "critere", "quantite", "effet", "es", "bas", "haut", "p"]]


def reechantillonner(enq: pd.DataFrame, tirages: int = 1000) -> pd.DataFrame:
    """Contre-épreuve des erreurs-types : on rééchantillonne les personnes, et on refait tout."""
    rng = np.random.default_rng(config.GRAINE)
    def f(t, c):
        t = t.reset_index(drop=True)
        base = sp.covariables(t).assign(autres=t[sp.AUTRES].mean(axis=1))
        X = np.column_stack([np.ones(len(t)), t[sp.RESEAUX], base])
        y, w = t[c].to_numpy(float), t["poids"].to_numpy(float)
        b = []
        for _ in range(tirages):
            i = rng.integers(0, len(t), len(t))
            r = np.sqrt(w[i])[:, None]
            b.append([np.linalg.lstsq(X[i][:, k] * r, y[i] * r[:, 0], rcond=None)[0][1] for k in (slice(None, -1), slice(None))])
        b = 10 * np.array(b) / t[c].std()
        return pd.DataFrame({"quantite": ["descriptif", "conditionnel"], "es_tirages": b.std(axis=0), "bas": np.percentile(b, 2.5, axis=0), "haut": np.percentile(b, 97.5, axis=0)})
    return par_echantillon(enq, f)


def interactions(enq: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Produits pour les neuf objets, et écart entre celui des réseaux et la moyenne des huit autres."""
    m, e = [], []
    for pays, t in enq.groupby("pays", sort=False):
        for c in sp.CRITERES:
            a, inf = sp.interaction_placebo(t, c)
            m.append(a.assign(pays=pays, critere=c))
            for modele in ("simple", "courbe"):
                b, i = (np.mean([inf[modele, o][k] for o in sp.AUTRES], axis=0) for k in (0, 1))
                e.append({"pays": pays, "critere": c, "modele": modele, **sp.resume(inf[modele, sp.RESEAUX][0] - b, inf[modele, sp.RESEAUX][1] - i)})
    return pd.concat(m, ignore_index=True), pd.DataFrame(e)


def rangs(m: pd.DataFrame) -> pd.DataFrame:
    """Rang des réseaux parmi les neuf objets (1 = lien le plus positif), et l'objet en tête."""
    a = m[m["quantite"] == "conditionnel"]
    s = []
    for (pays, c), g in a.groupby(["pays", "critere"], sort=False):
        g = g.sort_values("effet", ascending=False).reset_index(drop=True)
        s.append({"pays": pays, "critere": c, "rang_reseaux": int(g.index[g["objet"] == sp.RESEAUX][0]) + 1, "en_tete": g["libelle"][0], "second": g["libelle"][1]})
    return pd.DataFrame(s)


def calculer(d: dict[str, pd.DataFrame], tirages_latents: int = TIRAGES_LATENTS, tirages: int = 1000) -> dict[str, pd.DataFrame]:
    enq = d["ensemble"]
    m, e = sp.matrice(enq)
    v, est = cf.verdicts(d["replication"])
    inter, inter_ecarts = interactions(enq)
    var, tr = variantes(enq), tranches(d["replication"])
    spec = sp.specifications(enq)
    deco = par_echantillon(enq, sp.decomposition)
    monde = par_echantillon(enq, lambda t, c: {**sp.deux_mondes(*sp.correlations(t, c))})
    T = {
        "puissance": puissance.puissance(d["exploration"], max(tirages * 4, 40)), "retrait": co.retrait(est, v), "holm_sept": co.holm_sept(v),
        "requis": par_echantillon(enq, lambda t, c: co.effet_requis(t, c, tirages)), "facteur_unique": par_echantillon(enq, co.lien_implique),
        "sept_pays": co.espagne_reunie(m, e),
        "description": description(enq), "fiabilites": mesure.fiabilites(enq), "matrice": m, "ecarts": e, "rangs": rangs(m),
        "matrice_synthese": synthetiser(m, ["critere", "quantite", "objet", "libelle"]),
        "ecarts_synthese": synthetiser(e, ["critere", "quantite", "compare_a", "libelle"]),
        "verdicts": v, "decomposition": deco, "decomposition_synthese": synthetiser(deco, ["critere", "terme"]),
        "mondes": monde, "simulation": pd.concat([sp.simuler_mondes(*x).assign(pays=p, critere=c) for p, c, *x in
                                                  monde[["pays", "critere", "r_reseaux_institutions", "r_reseaux_attitude", "r_institutions_attitude"]].itertuples(index=False)], ignore_index=True),
        "facteur_omis": par_echantillon(enq, lambda t, c: sp.facteur_omis(t, c, ("droite", "accord")).drop(columns="critere")),
        "interaction": par_echantillon(enq, sp.interaction), "courbure": par_echantillon(enq, sp.courbure),
        "produits": inter, "produits_synthese": synthetiser(inter, ["critere", "modele", "objet", "libelle"]),
        "produits_ecarts_synthese": synthetiser(inter_ecarts, ["critere", "modele"]),
        "variantes": var, "variantes_synthese": synthetiser(var, ["variante", "critere", "quantite"]),
        "tranches_synthese": synthetiser(tr, ["critere", "quantite"]).query("phase == 'replication'"),
        "specifications": spec, "reechantillonnage": reechantillonner(enq, tirages),
        "invariance": pd.concat([mesure.invariance(t, f, l).assign(phase=p, structure=s) for p, t in d.items() for s, f, l in (
            ("trois facteurs", mesure.FACTEURS, mesure.LIENS_RESIDUELS),
            ("quatre facteurs", {"complot": config.COMPLOT, "populisme": config.POPULISME, "politique": sp.POLITIQUES, "autre": sp.NON_POLITIQUES}, ()))], ignore_index=True),
        "latent": pd.concat([mesure.lien_latent(t.reset_index(drop=True), sp.covariables(t).reset_index(drop=True), tirages_latents).assign(pays=p) for p, t in enq.groupby("pays", sort=False)], ignore_index=True),
    }
    T["latent_synthese"] = synthetiser(T["latent"].assign(p=1.0), ["critere", "quantite"])
    s = spec.assign(positif=spec["effet"] > 0, sig_pos=(spec["effet"] > 0) & (spec["p"] < .05), sig_neg=(spec["effet"] < 0) & (spec["p"] < .05),
                    phase=np.where(spec["pays"].isin(PHASES["replication"]), "replication", "exploration"), ajuste=spec["institutions"] != "aucune")
    f = lambda cles: s.groupby(cles, sort=False).agg(n=("effet", "size"), mediane=("effet", "median"), minimum=("effet", "min"), maximum=("effet", "max"),
                                                     positifs=("positif", "mean"), sig_pos=("sig_pos", "mean"), sig_neg=("sig_neg", "mean")).reset_index()
    T["specifications_bilan"] = pd.concat([f(["critere", "ajuste"]).assign(coupe="ensemble"), f(["critere", "institutions"]).assign(coupe="institutions"),
                                           f(["phase", "critere", "ajuste"]).assign(coupe="phase"), f(["critere", "ajuste", "mesure"]).assign(coupe="mesure")], ignore_index=True)
    return T


def ecrire(T: dict[str, pd.DataFrame]) -> None:
    TABLES.mkdir(parents=True, exist_ok=True)
    for nom, t in T.items():
        t.round(5).to_csv(TABLES / f"{nom}.csv", index=False)
    lourdes = {"specifications"}
    config.REPORTS.mkdir(exist_ok=True)
    SORTIE.write_text(json.dumps({n: json.loads(t.round(5).to_json(orient="records", force_ascii=False)) for n, t in T.items() if n not in lourdes},
                                 indent=0, ensure_ascii=False), encoding="utf-8")


def main() -> None:
    debut = time.perf_counter()
    ecrire(calculer(charger()))
    print(f"[article] {time.perf_counter() - debut:.0f} s")


if __name__ == "__main__":
    main()
