"""Les cinq questions du rapport. Chaque fonction rend un tableau ; aucune ne dessine."""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from . import config, litterature


# --- Outils -----------------------------------------------------------------------------------------
def indicatrices(t: pd.DataFrame, minimum: int = 6) -> pd.DataFrame:
    """Variables 0/1 pour chaque modalité assez fréquente, la première servant de référence."""
    x = pd.get_dummies(t.astype("string").fillna("inconnu"), drop_first=True).astype(float)
    return x.loc[:, (x.sum() >= minimum)]


def regression(y: pd.Series, x: pd.DataFrame, poids=None, grappes=None) -> pd.DataFrame:
    """Moindres carrés avec erreurs robustes : HC1, ou par grappes si « grappes » est donné.

    Écrite ici pour que le dépôt tienne sans statsmodels, et vérifiée contre lui dans les tests.
    """
    garde = y.notna() & x.notna().all(axis=1)
    y_, X = y[garde].to_numpy(float), np.column_stack([np.ones(garde.sum()), x[garde].to_numpy(float)])
    w = np.ones(len(y_)) if poids is None else np.asarray(poids[garde], float)
    r = np.sqrt(w)[:, None]
    inverse = np.linalg.pinv((X * r).T @ (X * r))
    beta = inverse @ (X.T @ (w * y_))
    score = X * (w * (y_ - X @ beta))[:, None]
    n, k = X.shape[0], np.linalg.matrix_rank(X)
    if grappes is None:
        coeur, ajust, ddl = score, n / (n - k), n - k
    else:
        code = pd.factorize(grappes[garde])[0]
        g = code.max() + 1
        coeur = np.zeros((g, X.shape[1]))
        np.add.at(coeur, code, score)
        ajust, ddl = g / (g - 1) * (n - 1) / (n - k), g - 1
    es = np.sqrt(np.clip(np.diag(inverse @ (coeur.T @ coeur) @ inverse), 0, None) * ajust)
    marge = stats.t.ppf(0.975, ddl) * es
    t = pd.DataFrame({"effet": beta, "es": es, "bas": beta - marge, "haut": beta + marge,
                      "p": 2 * stats.t.sf(np.abs(beta) / np.where(es > 0, es, np.nan), ddl), "n": n}, index=["constante", *x.columns])
    return t.iloc[1:]


def benjamini_hochberg(p: pd.Series) -> pd.Series:
    """Valeurs q : la part de fausses alertes attendue si l'on retient tout ce qui est au moins aussi net."""
    o = p.sort_values(ascending=False)
    q = (o * len(p) / np.arange(len(p), 0, -1)).cummin().clip(upper=1)
    return q.reindex(p.index)


def detectable(es: float, puissance: float = 0.80) -> float:
    """Plus petit effet réel qu'on verrait quatre fois sur cinq avec cette erreur-type."""
    return (stats.norm.ppf(0.975) + stats.norm.ppf(puissance)) * es


# --- 1. Quitter Facebook quatre semaines ---------------------------------------------------------------
def retenus(fb: pd.DataFrame) -> pd.DataFrame:
    return fb[fb["statut"] == "retenu"]


def covariables(fb: pd.DataFrame) -> pd.DataFrame:
    x = indicatrices(fb[["camp", "origine", "etudes"]])
    return x.assign(minutes_avant=np.log(fb["minutes_avant"]))


def effets_facebook(fb: pd.DataFrame, ajuster: bool = True) -> pd.DataFrame:
    """Effet du tirage au sort sur chaque critère, dans son unité et en écarts-types du groupe témoin."""
    s = retenus(fb)
    x = s[["quitte"]].astype(float)
    x = x.join(covariables(s)) if ajuster else x
    lignes = []
    for c, (libelle, famille) in config.CRITERES.items():
        r = regression(s[c], x).loc["quitte"]
        temoin = s.loc[s["quitte"] == 0, c]
        lignes.append({"critere": c, "libelle": libelle, "famille": famille, "temoin": temoin.mean(), **r.to_dict(),
                       **{f"{k}_et": r[k] / temoin.std() for k in ("effet", "bas", "haut", "es")}})
    t = pd.DataFrame(lignes)
    # L'usage de Facebook est la manipulation elle-même : il ne compte pas parmi les tests.
    juges = t["famille"] != "usage"
    t["q"] = benjamini_hochberg(t.loc[juges, "p"]).reindex(t.index)
    t["detectable"] = t["es"].map(detectable)
    t["detectable_et"] = t["es_et"].map(detectable)
    return t


def effet_offre(fb: pd.DataFrame) -> pd.DataFrame:
    """L'offre de 102 dollars a été tirée au sort pour tout le monde : deux vérifications gratuites.

    Sur tous, l'effet de l'offre est dilué mais ne dépend d'aucune exclusion. Chez ceux qui demandaient
    davantage, l'offre n'a fait partir personne : elle ne doit avoir aucun effet (témoin négatif).
    """
    s = fb[(fb["statut"] != "réponses peu fiables") & fb["offre"].isin([0, config.PRIX_MAXIMAL])]
    s = s.assign(offert=(s["offre"] > 0) * 1.0)
    lignes = []
    for groupe, g in (("tout le monde", s), ("refusaient 102 dollars (témoin négatif)", s[s["statut"] == "aurait refusé 102 dollars"])):
        x = g[["offert"]].join(covariables(g))
        for c in ("minutes", "suit_politique", "actu_score", "vote", "democrate", "republicain", "polar_sujets"):
            r = regression(g[c], x).loc["offert"]
            lignes.append({"groupe": groupe, "critere": c, "libelle": config.CRITERES[c][0], **r[["effet", "bas", "haut", "p"]].to_dict(),
                           "n": int(r["n"])})
    return pd.DataFrame(lignes)


def equilibre(fb: pd.DataFrame) -> pd.DataFrame:
    """Avant l'expérience, les deux groupes se ressemblent-ils ? Sinon, le tirage n'en est plus un."""
    s = retenus(fb)
    x = pd.DataFrame({"camp politique (-3 à 3)": s["camp"], "minutes par jour avant": s["minutes_avant"],
                      "prix demandé": s["prix"], "blanc": (s["origine"].astype("string").str.startswith("White")) * 1.0,
                      "diplômé du supérieur": s["etudes"].astype("string").str.contains("degree \\(|Graduate|Bachelor") * 1.0})
    lignes = []
    for c in x:
        r = regression(x[c], s[["quitte"]].astype(float)).loc["quitte"]
        lignes.append({"variable": c, "temoin": x.loc[s["quitte"] == 0, c].mean(), "ecart_et": r["effet"] / x[c].std(), "p": r["p"]})
    return pd.DataFrame(lignes)


def piege(fb: pd.DataFrame) -> pd.DataFrame:
    """Ce qu'on aurait conclu en gardant tout le fichier."""
    tous = fb.assign(statut=np.where(fb["statut"] == "réponses peu fiables", fb["statut"], "retenu"))
    a, b = effets_facebook(fb), effets_facebook(tous)
    return pd.DataFrame({"libelle": a["libelle"], "bon échantillon": a["effet_et"], "fichier entier": b["effet_et"],
                         "p bon": a["p"], "p entier": b["p"], "n bon": a["n"].astype(int), "n entier": b["n"].astype(int)})


# --- 2. Sondages : faire confiance aux réseaux ------------------------------------------------------------
INSTITUTIONS = [c for c in config.CONFIANCES if c != config.RESEAUX]
SPECIFICATIONS = ["sans ajustement", "+ âge, genre, études", "+ confiance dans les institutions"]


def _demographie(t: pd.DataFrame) -> pd.DataFrame:
    return indicatrices(t[["genre", "etudes"]]).assign(age=t["age"] / 10, age2=(t["age"] / 10) ** 2)


def liens_confiance(enq: pd.DataFrame, critere: str, item: str = config.RESEAUX, plus: tuple[str, ...] = ()) -> pd.DataFrame:
    """Lien entre la confiance dans un objet et une attitude, pour 10 points, en écarts-types."""
    lignes = []
    for pays, t in enq.groupby("pays", sort=False):
        autres = t[[c for c in config.CONFIANCES if c != item]].mean(axis=1)
        demo = _demographie(t).join(t[list(plus)])
        blocs = [t[[item]], t[[item]].join(demo), t[[item]].join(demo).assign(autres=autres)]
        for nom, x in zip(SPECIFICATIONS, blocs):
            r = regression(t[critere], x, t["poids"]).loc[item]
            lignes.append({"pays": pays, "critere": critere, "item": item, "specification": nom,
                           **{k: 10 * r[k] / t[critere].std() for k in ("effet", "bas", "haut", "es")}, "p": r["p"], "n": int(r["n"])})
    return pd.DataFrame(lignes)


def tous_les_objets(enq: pd.DataFrame, critere: str = "complot") -> pd.DataFrame:
    """Comparaison : les réseaux sociaux sont-ils un cas à part, ou toute confiance fait-elle pareil ?"""
    t = pd.concat([liens_confiance(enq, critere, c) for c in config.CONFIANCES], ignore_index=True)
    return t[t["specification"] == SPECIFICATIONS[-1]].assign(objet=lambda d: d["item"].map(config.CONFIANCES)).reset_index(drop=True)


def _part(oui: pd.Series, poids: pd.Series) -> tuple[float, float, float]:
    """Proportion pondérée ; l'effectif efficace de Kish tient compte des poids inégaux."""
    p, n = np.average(oui, weights=poids), poids.sum() ** 2 / (poids ** 2).sum()
    c = stats.binomtest(int(round(p * n)), int(round(n))).proportion_ci(method="wilson")
    return 100 * p, 100 * c.low, 100 * c.high


BLOCS_VOTE = {"Macron": ["Macron"], "droite radicale": ["Le Pen", "Zemmour"], "Le Pen": ["Le Pen"], "Zemmour": ["Zemmour"],
              "Mélenchon": ["Mélenchon"]}


def vote_selon_confiance(enq: pd.DataFrame) -> pd.DataFrame:
    """Vote déclaré au premier tour de 2022 selon la confiance dans les réseaux sociaux."""
    f = enq[(enq["pays"] == "France") & enq["vote_2022"].notna() & (enq["vote_2022"] != "abstention")]
    lignes = []
    for niveau, (a, b) in config.NIVEAUX.items():
        g = f[f[config.RESEAUX].between(a, b)]
        for bloc, noms in BLOCS_VOTE.items():
            p, bas, haut = _part(g["vote_2022"].isin(noms), g["poids"])
            lignes.append({"niveau": niveau, "bloc": bloc, "part": p, "bas": bas, "haut": haut, "n": len(g)})
    return pd.DataFrame(lignes)


def lien_vote(enq: pd.DataFrame) -> pd.DataFrame:
    """Écart de vote, en points, entre une confiance de 0 et de 10, à âge, genre et études égaux."""
    f = enq[(enq["pays"] == "France") & enq["vote_2022"].notna()]
    x = f[[config.RESEAUX]].join(_demographie(f))
    x_inst = x.assign(autres=f[INSTITUTIONS].mean(axis=1))
    votants = f["vote_2022"] != "abstention"
    lignes = []
    for bloc, noms in {**BLOCS_VOTE, "abstention": ["abstention"]}.items():
        k = pd.Series(True, index=f.index) if bloc == "abstention" else votants
        for spec, z in ((SPECIFICATIONS[1], x), (SPECIFICATIONS[2], x_inst)):
            r = regression(100.0 * f.loc[k, "vote_2022"].isin(noms), z[k], f.loc[k, "poids"]).loc[config.RESEAUX]
            lignes.append({"bloc": bloc, "specification": spec, **{c: 10 * r[c] for c in ("effet", "bas", "haut")},
                           "p": r["p"], "n": int(r["n"])})
    return pd.DataFrame(lignes)


def sondage_contre_urnes(enq: pd.DataFrame) -> pd.DataFrame:
    f = enq[(enq["pays"] == "France") & enq["vote_2022"].notna() & (enq["vote_2022"] != "abstention")]
    s = 100 * f.groupby("vote_2022")["poids"].sum() / f["poids"].sum()
    return pd.DataFrame({"sondage": s, "urnes": pd.Series(config.RESULTAT_2022)}).dropna().assign(ecart=lambda d: d["sondage"] - d["urnes"])


# --- 3. Qui parle, qui se tait --------------------------------------------------------------------------------
PROFIL = {"leftright": "position gauche-droite", "eloignement_centre": "éloignement du centre",
          "extremite": "opinions tranchées", "polinterest": "intérêt pour la politique",
          "affective_polarization": "polarisation affective", "pol_cynicism": "cynisme politique", "age": "âge",
          "comments_online": "commentait déjà avant"}


def inscrits(part: pd.DataFrame) -> pd.DataFrame:
    """Les silencieux qui n'ont jamais rejoint le groupe ne sont pas des silencieux : ils sont absents."""
    return part[part["on_reddit"] == 1]


def concentration(part: pd.DataFrame) -> pd.DataFrame:
    n = np.sort(inscrits(part)["commentaires"].to_numpy())[::-1]
    return pd.DataFrame({"part_personnes": 100 * np.arange(len(n) + 1) / len(n),
                         "part_messages": 100 * np.concatenate([[0], n.cumsum()]) / n.sum()})


def part_du_sommet(part: pd.DataFrame, sommet: float) -> float:
    c = concentration(part)
    return float(np.interp(sommet, c["part_personnes"], c["part_messages"]))


def parleurs(part: pd.DataFrame) -> pd.DataFrame:
    t = inscrits(part)
    parle = (t["commentaires"] > 0).astype(float).to_frame("parle")
    lignes = [{"variable": v, "libelle": nom, **regression((t[v] - t[v].mean()) / t[v].std(), parle).loc["parle"].to_dict()}
              for v, nom in PROFIL.items()]
    r = pd.DataFrame(lignes)
    r["q"] = benjamini_hochberg(r["p"])
    return r


def perception(avis: pd.DataFrame) -> pd.DataFrame:
    """Opinion moyenne du groupe, et ce que ses membres croient qu'elle est."""
    g = avis.groupby(["groupe", "semaine", "sujet"]).agg(reel=("moi", "mean"), percu=("autres", "mean"), n=("moi", "size"))
    return g[g["n"] >= config.MIN_GROUPE].reset_index()


def projection(avis: pd.DataFrame) -> pd.DataFrame:
    """À sujet égal, ce qu'on prête aux autres suit-il leur opinion réelle, ou la sienne ?

    L'opinion réelle est la moyenne du groupe *sans* la personne : sinon elle compterait des deux côtés.
    Erreurs par groupe, l'unité où les discussions diffèrent ; il n'y en a que six, d'où des intervalles larges.
    """
    g = avis.groupby(["groupe", "semaine", "sujet"])["moi"]
    n = g.transform("size")
    x = pd.DataFrame({"opinion réelle du groupe": (g.transform("sum") - avis["moi"]) / (n - 1), "sa propre opinion": avis["moi"]})
    k = n >= config.MIN_GROUPE
    r = regression(avis.loc[k, "autres"], x[k].join(indicatrices(avis.loc[k, ["sujet"]])), grappes=avis.loc[k, "groupe"])
    return r.loc[x.columns]


def polarisation_reddit(suivi: pd.DataFrame) -> dict:
    d = suivi["affective_polarization_apres"] - suivi["affective_polarization_avant"]
    es = d.std() / np.sqrt(len(d))
    return {"n": len(d), "variation": d.mean(), "bas": d.mean() - 1.96 * es, "haut": d.mean() + 1.96 * es}


# --- 4. Pays -----------------------------------------------------------------------------------------------------
MODELES = ["entre pays et années", "+ années", "+ pays", "+ pays et années"]


def _sans_moyenne(t: pd.DataFrame, colonnes, effets) -> pd.DataFrame:
    """Retire les effets fixes par indicatrices : exact même quand les pays n'ont pas les mêmes scrutins."""
    if not effets:
        return t[colonnes]
    d = pd.concat([pd.get_dummies(t[e]).astype(float) for e in effets], axis=1).to_numpy()
    v = t[colonnes].to_numpy(float)
    return pd.DataFrame(v - d @ np.linalg.lstsq(d, v, rcond=None)[0], index=t.index, columns=colonnes)


def effet_internet(scr: pd.DataFrame, critere: str = "score", variable: str = "internet") -> pd.DataFrame:
    """Effet de dix points d'accès à internet, erreurs groupées par pays."""
    t = scr.dropna(subset=[critere, variable])
    lignes = []
    for nom, effets in zip(MODELES, ([], ["annee"], ["code"], ["code", "annee"])):
        z = _sans_moyenne(t, [critere, variable], effets)
        r = regression(z[critere], z[[variable]], grappes=t["code"]).loc[variable]
        lignes.append({"modele": nom, "critere": critere, "variable": variable,
                       **{c: 10 * r[c] for c in ("effet", "bas", "haut", "es")}, "p": r["p"], "n": int(r["n"]), "pays": t["code"].nunique()})
    return pd.DataFrame(lignes)


# --- 5. Études publiées ---------------------------------------------------------------------------------------------
def vote_en_points(fb: pd.DataFrame) -> pd.DataFrame:
    """Nos effets sur le vote à côté des études publiées, tous en points de pourcentage."""
    e = effets_facebook(fb).set_index("critere").loc[["vote", "democrate", "republicain"]]
    ici = pd.DataFrame({"etude": "Quitter Facebook, 2018 (notre calcul)", "issue": ["participation", "vote démocrate", "vote républicain"],
                        "effet": e["effet"].to_numpy(), "bas": e["bas"].to_numpy(), "haut": e["haut"].to_numpy(), "ici": True})
    return pd.concat([ici, litterature.VOTE[["etude", "issue", "effet", "bas", "haut"]].assign(ici=False)], ignore_index=True)
