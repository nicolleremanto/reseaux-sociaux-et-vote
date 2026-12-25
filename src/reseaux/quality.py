"""Contrôles de qualité : une erreur de données donne un tableau plausible et faux."""

from __future__ import annotations

import pandas as pd

from . import analyse, config, litterature

OK, ALERTE, ECHEC = "ok", "alerte", "echec"


def _controle(nom, constat, statut, commentaire="") -> dict:
    return {"contrôle": nom, "constat": constat, "statut": statut, "commentaire": commentaire}


def unicite(t: pd.DataFrame, cles: list[str], nom: str) -> dict:
    d = int(t.duplicated(cles).sum())
    return _controle(f"unicité {nom}", f"{len(t)} lignes, {d} doublon(s)", OK if d == 0 else ECHEC)


def bornes(t: pd.DataFrame, limites: dict[str, tuple[float, float]], nom: str) -> dict:
    hors = {c: int((~t[c].dropna().between(a, b)).sum()) for c, (a, b) in limites.items()}
    n = sum(hors.values())
    return _controle(f"valeurs dans leur échelle, {nom}", f"{n} hors bornes sur {len(limites)} variables",
                     OK if n == 0 else ECHEC, ", ".join(c for c, k in hors.items() if k))


# --- Facebook ----------------------------------------------------------------------------------------
def manipulation(fb: pd.DataFrame) -> dict:
    """Témoin positif : si quitter Facebook ne réduit pas le temps passé, rien d'autre n'a de sens."""
    r = analyse.effets_facebook(fb).set_index("critere").loc["minutes"]
    return _controle("témoin positif : le temps passé sur Facebook chute", f"{r['effet']:.0f} minutes par jour, sur {r['temoin']:.0f}",
                     OK if r["haut"] < -0.5 * r["temoin"] else ECHEC)


def equilibre(fb: pd.DataFrame) -> dict:
    e = analyse.equilibre(fb)
    pire = e.loc[e["ecart_et"].abs().idxmax()]
    return _controle("groupes tirés au sort semblables au départ", f"écart maximal {pire['ecart_et']:+.2f} écart-type ({pire['variable']})",
                     OK if abs(pire["ecart_et"]) < 0.10 else ALERTE if abs(pire["ecart_et"]) < 0.20 else ECHEC)


def reponses_manquantes(fb: pd.DataFrame) -> dict:
    s = analyse.retenus(fb)
    m = 100 * s["vote"].isna().groupby(s["quitte"]).mean()
    ecart = abs(m.get(1, 0) - m.get(0, 0))
    return _controle("réponses manquantes semblables dans les deux groupes", f"{m.get(0, 0):.1f} % et {m.get(1, 0):.1f} %",
                     OK if ecart < 2 else ECHEC)


def quiz(fb: pd.DataFrame) -> dict:
    """Le corrigé est déduit : il doit au moins donner de meilleures notes à ceux qui suivent la politique."""
    s = analyse.retenus(fb)
    r = s["actu_score"].corr(s["suit_politique"])
    return _controle("corrigé du quiz plausible", f"corrélation {r:.2f} avec l'intérêt pour la politique",
                     OK if r > 0.15 else ALERTE if r > 0 else ECHEC, "corrigé absent des fichiers publics, reconstitué")


def camps(fb: pd.DataFrame) -> dict:
    s = analyse.retenus(fb)
    m = s.groupby(s["camp"] > 0)[["democrate", "republicain"]].mean()
    juste = m.loc[False, "democrate"] > m.loc[False, "republicain"] and m.loc[True, "republicain"] > m.loc[True, "democrate"]
    return _controle("camp déclaré et vote concordent", f"{m.loc[True, 'republicain']:.0f} % des républicains votent républicain",
                     OK if juste else ECHEC)


def echantillon_penche(fb: pd.DataFrame) -> dict:
    c = analyse.retenus(fb)["camp"]
    d = 100 * (c < 0).mean()
    return _controle("équilibre politique de l'échantillon", f"{d:.0f} % proches des démocrates", OK if 40 <= d <= 60 else ALERTE,
                     "échantillon recruté en ligne, pas représentatif des États-Unis")


# --- Enquêtes ----------------------------------------------------------------------------------------
def urnes(enq: pd.DataFrame) -> dict:
    e = analyse.sondage_contre_urnes(enq)
    pire = e["ecart"].abs().idxmax()
    return _controle("vote déclaré contre résultats de 2022", f"écart maximal {e.loc[pire, 'ecart']:+.1f} points ({pire})",
                     OK if e["ecart"].abs().max() < 4 else ALERTE if e["ecart"].abs().max() < 8 else ECHEC)


def poids(enq: pd.DataFrame) -> dict:
    m = enq.groupby("pays")["poids"].agg(["mean", "max"])
    bon = m["mean"].between(0.95, 1.05).all() and (enq["poids"] > 0).all()
    return _controle("poids de sondage", f"moyenne {m['mean'].min():.2f} à {m['mean'].max():.2f}, maximum {m['max'].max():.1f}", OK if bon else ECHEC)


def memes_questions(enq: pd.DataFrame, nom: str = "les cinq pays") -> dict:
    """Si une question était inversée dans un pays, la confiance entre institutions n'irait plus ensemble."""
    r = {p: t[["Q15_111", "Q15_114", "Q15_115"]].corr().to_numpy()[0, 1:].min() for p, t in enq.groupby("pays")}
    pire = min(r, key=r.get)
    return _controle(f"échelles de même sens dans {nom}", f"corrélation minimale {r[pire]:.2f} ({pire})", OK if r[pire] > 0.4 else ECHEC)


# --- Reddit ------------------------------------------------------------------------------------------
def absents_bavards(part: pd.DataFrame) -> dict:
    n = int(((part["on_reddit"] == 0) & (part["commentaires"] > 0)).sum())
    return _controle("commentaires de personnes non inscrites", f"{n} personne(s)", OK if n == 0 else ALERTE if n <= 10 else ECHEC,
                     "écartées de l'analyse de qui parle")


# --- Pays --------------------------------------------------------------------------------------------
def internet_progresse(scr: pd.DataFrame) -> dict:
    g = scr.sort_values("annee").groupby("code")["internet"].agg(["first", "last"])
    n = int((g["last"] < g["first"]).sum())
    return _controle("l'accès à internet progresse partout", f"{n} pays en recul sur {len(g)}", OK if n == 0 else ALERTE if n < 5 else ECHEC)


def listes_sans_note(scr: pd.DataFrame) -> dict:
    """Une coalition sans note fausse le score du scrutin : la Hongrie paraissait peu populiste."""
    m = scr["liste_sans_note"].max()
    return _controle("aucune grande liste sans note d'expert", f"la plus grande : {m:.0f} % des voix",
                     OK if m <= config.LISTE_SANS_NOTE_MAX else ECHEC)


REPERES = {"BOL": 1, "VEN": 1, "DEU": -1, "SWE": -1, "NLD": -1}


def pays_reperes(scr: pd.DataFrame) -> dict:
    """Le score populiste range-t-il du bon côté cinq pays que tout le monde connaît ?"""
    m = scr[scr["annee"] >= 2000].groupby("code")["score"].mean()
    connus = [c for c in REPERES if c in m.index]
    justes = sum((m[c] - m.median()) * REPERES[c] > 0 for c in connus)
    return _controle("score populiste de pays repères", f"{justes} justes sur {len(REPERES)}", OK if justes == len(REPERES) else ECHEC,
                     "Bolivie et Venezuela au-dessus de la médiane depuis 2000 ; Allemagne, Suède et Pays-Bas en dessous")


# --- Citations -----------------------------------------------------------------------------------------
def citations(articles: tuple[str, dict] | None, versionnees: pd.DataFrame | None = None) -> dict:
    v = litterature.relire(versionnees) if articles is None else litterature.verifier(*articles)
    absents = v[~v["trouve"]]
    return _controle("extraits d'études retrouvés mot pour mot", f"{int(v['trouve'].sum())} sur {len(v)}",
                     OK if absents.empty else ECHEC, ", ".join(absents["source"]))


def controler_tout(d: dict) -> pd.DataFrame:
    fb, enq, rep, part, avis, scr = (d[k] for k in ("facebook", "enquetes", "replication", "participants", "avis", "scrutins"))
    echelles = {**{c: (0, 10) for c in config.CONFIANCES}, "complot": (1, 5), "populisme": (1, 5), "age": (18, 110)}
    return pd.DataFrame([
        unicite(fb, ["id"], "des participants (Facebook)"), unicite(part, ["ParticipantID"], "des participants (Reddit)"),
        unicite(avis, ["id", "semaine", "sujet"], "des avis"), unicite(scr, ["code", "annee"], "des scrutins"),
        bornes(fb, {"minutes": (0, 1440), "conviction": (0, 100), "note_trump": (0, 10), "polar_affective": (-100, 100)}, "Facebook"),
        bornes(enq, echelles, "enquêtes"), bornes(rep, echelles, "réplication"), memes_questions(rep, "la réplication"),
        bornes(avis, {"moi": (1, 6), "autres": (1, 6)}, "Reddit"),
        bornes(scr, {"score": (0, 100), "internet": (0, 100), "voix": (50, 101)}, "pays"),
        manipulation(fb), equilibre(fb), reponses_manquantes(fb), quiz(fb), camps(fb), echantillon_penche(fb),
        urnes(enq), poids(enq), memes_questions(enq), absents_bavards(part), internet_progresse(scr), listes_sans_note(scr),
        pays_reperes(scr),
        citations(d.get("articles"), d.get("citations")),
    ])
