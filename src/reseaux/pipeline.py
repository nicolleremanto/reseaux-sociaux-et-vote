"""Orchestration : python -m reseaux.pipeline [--etapes collecte tables …]."""

from __future__ import annotations

import argparse
import json
import sys
import time

import pandas as pd

from . import analyse, collect, config, litterature, parse, quality, robustesse

ETAPES = ["collecte", "tables", "qualite", "resultats", "robustesse", "figures"]
TABLES = ["facebook", "enquetes", "replication", "participants", "avis", "suivi", "scrutins"]


def charger(nom: str) -> pd.DataFrame:
    if nom == "facebook":
        return _facebook()
    chemin = config.PROCESSED / f"{nom}.parquet"
    if not chemin.exists():
        raise FileNotFoundError(f"{nom}.parquet absent : lancez « make pipeline »")
    return pd.read_parquet(chemin)


def _facebook() -> pd.DataFrame:
    """Seule table non versionnée : la licence des réponses individuelles n'est pas établie.

    Elle est reconstruite à la demande depuis la source publique (5 Mo), puis gardée hors du dépôt.
    """
    chemin = config.INTERIM / "facebook.parquet"
    if not chemin.exists():
        collect.facebook()
        _ecrire_facebook(parse.tables_facebook())
    return pd.read_parquet(chemin)


def _ecrire_facebook(t: pd.DataFrame) -> None:
    config.INTERIM.mkdir(parents=True, exist_ok=True)
    t = t.assign(id=range(len(t)))
    t.attrs = {}
    t.to_parquet(config.INTERIM / "facebook.parquet", compression="zstd", index=False)


def _articles() -> tuple[str, dict]:
    dossier = config.RAW / "articles"
    lire = lambda nom: (dossier / nom).read_text(encoding="utf-8")
    return lire("resumes.txt"), {p: lire(f"PMC{p}.xml") for p in litterature.pmcs()}


def charger_tout() -> dict:
    d = {n: charger(n) for n in TABLES}
    if (config.RAW / "articles" / "resumes.txt").exists():
        d["articles"] = _articles()
    else:      # les articles appartiennent à leurs éditeurs : seul le résultat du contrôle est versionné
        d["citations"] = pd.read_csv(config.PROCESSED / "citations.csv", dtype={"pmid": str, "pmc": str}, keep_default_na=False)
    return d


def anonymiser(toutes: dict) -> dict:
    """Remplace les identifiants d'origine par des numéros : la publication n'a pas besoin de lien vers la source."""
    numeros = {i: k for k, i in enumerate(sorted(toutes["participants"]["ParticipantID"].unique()))}
    sortie = dict(toutes)
    for nom, colonne in (("participants", "ParticipantID"), ("suivi", "ParticipantID"), ("avis", "id")):
        t = toutes[nom]
        for i in t[colonne].unique():
            numeros.setdefault(i, len(numeros))
        sortie[nom] = t.assign(**{colonne: t[colonne].map(numeros)})
    return sortie


def tables() -> None:
    config.PROCESSED.mkdir(parents=True, exist_ok=True)
    toutes = parse.tout()
    for nom, t in anonymiser(toutes).items():
        if nom == "facebook":
            _ecrire_facebook(t)
            (config.PROCESSED / "corrige_quiz.json").write_text(json.dumps(toutes["facebook"].attrs["corrige"], indent=1), encoding="utf-8")
            continue
        t.attrs = {}
        r = t.select_dtypes("float").columns
        t.assign(**t[r].round(6)).to_parquet(config.PROCESSED / f"{nom}.parquet", compression="zstd", index=False)
    litterature.verifier(*_articles()).to_csv(config.PROCESSED / "citations.csv", index=False)


def resultats(d: dict) -> dict:
    """Tous les chiffres du rapport, dans un seul fichier JSON."""
    fb, enq, part, avis, scr = (d[k] for k in ("facebook", "enquetes", "participants", "avis", "scrutins"))
    lignes = lambda t: t.to_dict("records")
    g, parle = analyse.perception(avis), analyse.inscrits(part)
    return {
        "facebook": {"statuts": fb.groupby(["statut", "quitte"]).size().rename("n").reset_index().to_dict("records"),
                     "effets": lignes(analyse.effets_facebook(fb)), "equilibre": lignes(analyse.equilibre(fb)),
                     "offre": lignes(analyse.effet_offre(fb)),
                     "fichier_entier": lignes(analyse.piege(fb)),
                     "croyance": {"moyenne": analyse.retenus(fb)["croit_polarise"].mean(),
                                  "part_6_ou_plus": 100 * (analyse.retenus(fb)["croit_polarise"].dropna() >= 6).mean()}},
        "enquetes": {"effectifs": enq["pays"].value_counts().to_dict(),
                     "liens": lignes(pd.concat([analyse.liens_confiance(enq, c) for c in ("complot", "populisme")])),
                     "objets": lignes(analyse.tous_les_objets(enq)), "vote": lignes(analyse.vote_selon_confiance(enq)),
                     "lien_vote": lignes(analyse.lien_vote(enq)),
                     "contre_urnes": analyse.sondage_contre_urnes(enq).to_dict("index")},
        "reddit": {"participants": len(part), "inscrits": len(parle), "ecrivent": int((parle["commentaires"] > 0).sum()),
                   "commentaires": int(parle["commentaires"].sum()), "part_1": analyse.part_du_sommet(part, 1),
                   "part_10": analyse.part_du_sommet(part, 10), "toxiques": int(parle["toxiques"].sum()),
                   "auteurs_toxiques": int((parle["toxiques"] > 0).sum()), "parleurs": lignes(analyse.parleurs(part)),
                   "perception": {"groupes": len(g), "correlation": g["reel"].corr(g["percu"]), "ecart_moyen": (g["percu"] - g["reel"]).mean()},
                   "projection": analyse.projection(avis).to_dict("index"), "polarisation": analyse.polarisation_reddit(d["suivi"])},
        "pays": {"effets": lignes(pd.concat([analyse.effet_internet(scr, c) for c in ("score", "part_populiste")])),
                 "scrutins": len(scr), "pays": int(scr["code"].nunique())},
    }


def main(arguments=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--etapes", nargs="+", choices=ETAPES, default=ETAPES)
    etapes = parser.parse_args(arguments).etapes
    d = None
    for etape in [e for e in ETAPES if e in etapes]:
        debut = time.perf_counter()
        if etape in ("qualite", "resultats", "robustesse") and d is None:
            d = charger_tout()
        if etape == "collecte":
            collect.collecter()
        elif etape == "tables":
            tables()
        elif etape == "qualite":
            bilan = quality.controler_tout(d)
            bilan.to_csv(config.PROCESSED / "controles_qualite.csv", index=False)
            print(bilan.to_string(index=False))
            if (bilan["statut"] == quality.ECHEC).any():
                print("Un contrôle a échoué : la suite est interrompue.", file=sys.stderr)
                return 1
        elif etape == "resultats":
            config.REPORTS.mkdir(exist_ok=True)
            (config.REPORTS / "resultats.json").write_text(json.dumps(resultats(d), indent=1, ensure_ascii=False, default=float), encoding="utf-8")
        elif etape == "robustesse":
            for nom, t in {"sensibilite_facebook": robustesse.facebook(d["facebook"]), "permutations": robustesse.permutations(d["facebook"]),
                           "injection": robustesse.injection(d["facebook"]), "sensibilite_pays": robustesse.pays(d["scrutins"]),
                           "sensibilite_enquetes": robustesse.enquetes(d["enquetes"]),
                           "sensibilite_vote_france": robustesse.vote_france(d["enquetes"])}.items():
                t.round(5).to_csv(config.PROCESSED / f"{nom}.csv", index=False)
        elif etape == "figures":
            from . import viz, viz_article
            viz.tout()
            viz_article.tout(("fr",))      # les anglaises se font avec « make article »
        print(f"[{etape}] {time.perf_counter() - debut:.1f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
