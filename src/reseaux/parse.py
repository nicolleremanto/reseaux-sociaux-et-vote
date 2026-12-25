"""Des fichiers d'origine aux tables d'analyse : une ligne par personne, par avis ou par scrutin."""

from __future__ import annotations

import warnings

import numpy as np
import pandas as pd

from . import config


# --- 1. Facebook -----------------------------------------------------------------------------------
def corrige(reponses: pd.DataFrame) -> pd.Series:
    """Le corrigé du quiz n'est pas publié : on le déduit du groupe resté sur Facebook.

    Une question reçoit une réponse « juste » si au moins 80 % des personnes qui osent répondre donnent
    la même. Les autres questions sont écartées du score.
    """
    cle = {}
    for q in reponses:
        v = reponses.loc[reponses[q].isin(["True", "False"]), q].value_counts(normalize=True)
        if len(v) and v.iloc[0] >= config.CONSENSUS:
            cle[q] = v.index[0]
    return pd.Series(cle, dtype=object)


def facebook(fin: pd.DataFrame, debut: pd.DataFrame) -> pd.DataFrame:
    """Une ligne par participant, avec le motif d'exclusion éventuel et les douze critères."""
    t = fin.merge(debut[["ID", "repdem", "race", "educ_prescreen", "fb_minutes_prescreen"]].drop_duplicates("ID"),
                  left_on="id", right_on="ID", how="left")
    prix = pd.to_numeric(t["wta1"], errors="coerce").clip(upper=10_000)
    statut = np.select(
        [t["lowqual"] != 0, ~(prix <= config.PRIX_MAXIMAL),
         (t["t"] == 0) & (t["first_4weeks_num"] != 0)],
        ["réponses peu fiables", "aurait refusé 102 dollars", "offre incohérente avec le groupe"], "retenu")
    camp = t["repdem"].map(config.CAMP)
    s = pd.DataFrame({"id": t["id"], "statut": statut, "quitte": t["t"].astype(int), "prix": prix, "camp": camp,
                      "origine": t["race"], "etudes": t["educ_prescreen"],
                      "minutes_avant": pd.to_numeric(t["fb_minutes_prescreen"], errors="coerce").clip(upper=config.MINUTES_MAX)})
    s["offre"] = pd.to_numeric(t["first_4weeks_num"], errors="coerce")
    s["minutes"] = pd.to_numeric(t["fb_minutes"], errors="coerce").clip(upper=config.MINUTES_MAX)
    s["suit_politique"] = t["follow_politics"].map(config.SUIVI)
    s["suit_trump"] = t["follow_trump"].map(config.SUIVI)
    quiz = t[[f"news_knowledge_{i}" for i in config.QUESTIONS_ACTU]].astype(object)
    quiz = quiz.map(lambda v: {True: "True", False: "False"}.get(v, v) if isinstance(v, bool) else v)
    s["actu_assurance"] = (100 * (quiz != "Unsure").mean(axis=1)).where(quiz.notna().all(axis=1))
    temoin = (s["statut"] == "retenu") & (s["quitte"] == 0)
    cle = corrige(quiz[temoin])
    s["actu_score"] = (100 * (quiz[cle.index] == cle).mean(axis=1)).where(quiz.notna().all(axis=1))
    s["vote"] = 100 * t["vote1"].map({"Yes": 1.0, "No": 0.0})
    votant = t["vote1"].map({"Yes": 1.0, "No": 0.0})
    for c, mot in (("democrate", "Democratic candidate"), ("republicain", "Republican candidate")):
        s[c] = (100.0 * ((t["vote2"] == mot) & (votant == 1))).where(votant.notna() & t["vote2"].notna())
    s["conviction"] = pd.to_numeric(t["vote3_1"], errors="coerce")
    # Opinions : chaque sujet orienté dans le sens républicain - démocrate observé chez les témoins.
    cote = np.sign(camp)
    z = t[[f"attitude_{x}_1" for x in config.SUJETS]].apply(pd.to_numeric, errors="coerce")
    z = (z - z[temoin].mean()) / z[temoin].std()
    sens = np.sign(z[temoin & (cote > 0)].mean() - z[temoin & (cote < 0)].mean())
    s["polar_sujets"] = (z * sens).mean(axis=1) * cote.where(cote != 0)
    d, r = t["pol_feeling_1"], t["pol_feeling_2"]
    s["polar_affective"] = np.select([cote < 0, cote > 0], [d - r, r - d], np.nan)
    s["note_trump"] = pd.to_numeric(t["attitude_trump_1"], errors="coerce")
    s["croit_polarise"] = pd.to_numeric(t["fb_polarize_1"], errors="coerce")
    s.attrs["corrige"] = cle.to_dict()
    return s


# --- 2. Enquêtes ------------------------------------------------------------------------------------
def enquete(d: pd.DataFrame, pays: str) -> pd.DataFrame:
    """Les cinq questionnaires ont les mêmes questions mais pas la même casse ni les mêmes codes d'études."""
    d = d.rename(columns={c: c.lower() for c in d if not c.startswith("Q")}).rename(columns={"q16_1": "Q16"})
    etudes = next(c for c in d if c.startswith("education"))
    borne = lambda c, haut: pd.to_numeric(d[c], errors="coerce").where(lambda v: v.between(0, haut))
    s = pd.DataFrame({"pays": pays, "age": borne("age", 110), "genre": d["gender"], "etudes": d[etudes],
                      "poids": d["weight"], "droite": borne("Q16", 10), "interet": d["Q1"]})
    for c in config.CONFIANCES:
        s[c] = borne(c, 10)
    s["complot"] = pd.concat([borne(c, 5) for c in config.COMPLOT], axis=1).mean(axis=1, skipna=False)
    s["populisme"] = pd.concat([borne(c, 5) for c in config.POPULISME], axis=1).mean(axis=1, skipna=False)
    s["accord"] = pd.concat([borne(c, 5) for c in config.ACCORD], axis=1).mean(axis=1)
    for c in config.COMPLOT + config.POPULISME:      # question par question : nécessaire pour juger la mesure
        s[c] = borne(c, 5)
    s["akkerman"] = pd.concat([borne(c, 5) for c in config.AKKERMAN], axis=1).mean(axis=1, skipna=False)
    s["democratie"] = borne("Q14_107", 10)
    s["vote_2022"] = d["Q18_FR"].map(config.VOTE_2022) if "Q18_FR" in d else None
    return s


def replication() -> pd.DataFrame:
    """Italie, Grèce, Espagne 2022. Deux particularités absentes du codebook, à déclarer comme écarts au protocole :

    * l'âge n'est pas en années : c'est le rang de l'âge saisi, propre à chaque fichier. On ajoute 17 (le plus jeune a
      18 ans), ce qui ne change aucun lien ; quelques saisies atypiques y ont un rang faux. « tranche », fiable,
      sert donc de contre-épreuve ;
    * 99 au genre ou aux études n'est pas une réponse prévue : personne écartée, comme toute valeur hors échelle.
    """
    from . import confirmatoire

    s = []
    for pays, nom in config.FICHIERS_REPLICATION.items():
        d = pd.read_csv(config.RAW / "replication" / f"{nom}.csv")
        d = d.assign(age_yrs=d["age_yrs"] + 17, gender=d["gender"].where(d["gender"].isin([1, 2])), education=d["education"].where(d["education"].between(1, 5)))
        t = confirmatoire.replication(d, pays)
        # Même filtre, donc mêmes lignes : la colonne ajoutée emprunte la place de la position gauche-droite, qui n'exclut personne.
        ajouter = lambda v: confirmatoire.replication(d.assign(lrscale=v), pays)["droite"]
        t["tranche"] = ajouter(d["age_groups"].fillna(0)).astype(int)
        phrases = d[[f"pol_ideas2.{i}" for i in range(9, 17)]]
        t["akkerman"] = ajouter(phrases.where((phrases >= 1) & (phrases <= 5)).mean(axis=1, skipna=False))
        s.append(t)
    return pd.concat(s, ignore_index=True)


# --- 3. Reddit -----------------------------------------------------------------------------------------
def participants(avant: pd.DataFrame, fils: pd.DataFrame) -> pd.DataFrame:
    s = avant[["ParticipantID", "subreddit", "condition", "on_reddit", "age", "leftright", "polinterest",
               "affective_polarization", "comments_online", "social_media", "pol_cynicism", "efficacy"]].copy()
    opinions = avant[[c for c in avant if c.startswith("issue_attitudes")]]
    s["extremite"] = (opinions - opinions.stack().median()).abs().mean(axis=1)
    s["eloignement_centre"] = (s["leftright"] - 6).abs()
    s["commentaires"] = s["ParticipantID"].map(fils.groupby("ParticipantID").size()).fillna(0).astype(int)
    s["toxiques"] = s["ParticipantID"].map(fils[fils["comment_toxicity"] > 0.5].groupby("ParticipantID").size()).fillna(0).astype(int)
    return s


QUESTIONS_REDDIT = ("1", "29", "30", "31", "32")


def avis(apres: pd.DataFrame) -> pd.DataFrame:
    """Une ligne par personne, semaine et sujet : son avis, et ce qu'elle croit être celui du groupe."""
    t = pd.concat([pd.DataFrame({"id": apres["ParticipantID"], "groupe": apres["subreddit"], "semaine": apres["survey_week"],
                                 "sujet": apres[f"topic_{i}"].str.strip(), "moi": apres[f"issues_self_c1_{q}"],
                                 "autres": apres[f"issues_others_c1_{q}"]})
                   for i, q in enumerate(QUESTIONS_REDDIT, 1)], ignore_index=True)
    return t[t["sujet"].fillna("").str.len() > 3].dropna(ignore_index=True)


def suivi(avant: pd.DataFrame, apres: pd.DataFrame) -> pd.DataFrame:
    """Polarisation affective avant et après quatre semaines de discussion."""
    f = apres.loc[apres["survey_week"] == apres["survey_week"].max(), ["ParticipantID", "affective_polarization"]]
    return avant[["ParticipantID", "condition", "affective_polarization"]].merge(
        f, on="ParticipantID", suffixes=("_avant", "_apres")).dropna(ignore_index=True)


# --- 4. Pays --------------------------------------------------------------------------------------------
def scrutins(partis: pd.DataFrame, internet: pd.DataFrame) -> pd.DataFrame:
    """Une ligne par élection : score populiste moyen des voix, part des partis populistes, accès à internet."""
    net = internet.iloc[:, 1:4].set_axis(["code", "annee", "internet"], axis=1).dropna()
    votes = partis.dropna(subset=["v2pavote"])
    sans_note = votes[votes["v2xpa_popul"].isna()].groupby(["country_text_id", "year"])["v2pavote"].max()
    p = votes.dropna(subset=["v2xpa_popul"])
    p = p.assign(annee=p["year"].astype(int), points=p["v2pavote"] * p["v2xpa_popul"],
                 voix_pop=p["v2pavote"].where(p["v2xpa_popul"] >= config.SEUIL_POPULISTE, 0.0))
    g = p.groupby(["country_text_id", "country_name", "annee"]).agg(
        voix=("v2pavote", "sum"), points=("points", "sum"), voix_pop=("voix_pop", "sum"),
        partis=("points", "size"), region=("e_regionpol_6C", "first")).reset_index().rename(
        columns={"country_text_id": "code", "country_name": "pays"})
    g["score"] = 100 * g["points"] / g["voix"]
    g["part_populiste"] = 100 * g["voix_pop"] / g["voix"]
    g["liste_sans_note"] = [sans_note.get((c, a), 0.0) for c, a in zip(g["code"], g["annee"])]
    s = g.merge(net, on=["code", "annee"], how="left")
    futur = net.assign(annee=net["annee"] - config.AVANCE).rename(columns={"internet": "internet_futur"})
    s = s.merge(futur, on=["code", "annee"], how="left")
    s = s[(s["annee"] >= config.PAYS_DEPUIS) & s["internet"].notna() & (s["voix"] >= config.VOIX_CODEES_MIN)
          & (s["liste_sans_note"] <= config.LISTE_SANS_NOTE_MAX)]
    s = s[s.groupby("code")["annee"].transform("size") >= 3]
    return s.drop(columns=["points", "voix_pop"]).reset_index(drop=True)


def tables_facebook() -> pd.DataFrame:
    return facebook(*(pd.read_csv(config.RAW / "facebook" / f"{n}.csv", low_memory=False) for n in ("endline", "baseline_slim")))


def tout() -> dict[str, pd.DataFrame]:
    import pyreadstat
    import rdata

    lire = lambda *c: pd.read_csv(config.RAW.joinpath(*c), low_memory=False)
    avant, apres, fils = (lire("reddit", f"{n}.csv") for n in config.FICHIERS_REDDIT)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")      # classes R sans équivalent, sans effet sur les valeurs
        partis = next(iter(rdata.read_rda(config.RAW / "pays" / "vparty.RData").values()))
    return {
        "facebook": tables_facebook(),
        "enquetes": pd.concat([enquete(pyreadstat.read_sav(config.RAW / "enquetes" / f"{p}.sav")[0], p)
                               for p in config.ENQUETES], ignore_index=True),
        "replication": replication(), "participants": participants(avant, fils), "avis": avis(apres), "suivi": suivi(avant, apres),
        "scrutins": scrutins(partis, lire("pays", "internet.csv")),
    }
