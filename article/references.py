"""Construit et vérifie la bibliographie contre PubMed : python article/references.py [--verifier].

Chaque clé renvoie à un PMID dont le résumé a été ouvert. Titre, auteurs, revue, année et DOI viennent d'eutils, jamais
de la mémoire. --verifier relit references.bib, le compare à eutils et contrôle que tout ce qui est cité y figure.
"""

from __future__ import annotations

import re
import sys
import time
from pathlib import Path
from xml.etree import ElementTree as ET

import requests

ICI = Path(__file__).resolve().parent
URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
PMID = {
    "adamus2024": 38270221, "adamus2026": 41395808, "aickin1996": 8629727, "baldwin2022": 35025022, "coninck2021": 33935904, "enders2023use": 34248238,
    "hernan2023": 37286200, "hornsey2022": 35830765, "imhoff2022": 35039654, "inthout2014": 24548571, 
    "kang2016": 29795877, "lipsitch2010": 20335814, "lorenzspreen2023": 36344657, "mackinnon2000": 11523746,
    "manunta2027": 43229515, "mehl2025": 39934900, "papaioannou2023": 36208392, "penning2023": 37338976,
    "rover2015": 26573817, "short2025": 41164340, "stagnaro2026": 42332117, "uscinski2022": 36522383,
    "westfall2016": 27031707, "westreich2013": 23371353, "xiao2021": 33663279, "zwieten2022": 35662623, "cologna2025": 39833424}
DONNEES = {"olivas_fr": (12706958, "France"), "olivas_es": (12706315, "Spain"), "olivas_pl": (20560547, "Poland"), "olivas_br": (20559913, "Brazil"),
           "olivas_ar": (20557661, "Argentina"), "olivas_south": (20772797, "Italy, Greece and Spain")}


def notices(pmids) -> dict[int, dict]:
    r = requests.post(URL, data={"db": "pubmed", "id": ",".join(map(str, pmids)), "retmode": "xml"}, timeout=60)
    r.raise_for_status()
    s = {}
    for a in ET.fromstring(r.content).iter("PubmedArticle"):
        texte = lambda chemin: "".join(a.find(chemin).itertext()).strip() if a.find(chemin) is not None else ""
        auteurs = [f"{x.findtext('LastName')}, {x.findtext('ForeName') or x.findtext('Initials') or ''}".strip(", ")
                   for x in a.iterfind(".//AuthorList/Author") if x.findtext("LastName")]
        annee = texte(".//JournalIssue/PubDate/Year") or texte(".//JournalIssue/PubDate/MedlineDate")[:4]
        s[int(a.findtext(".//MedlineCitation/PMID"))] = {
            "title": texte(".//ArticleTitle").rstrip("."), "author": " and ".join(auteurs), "journal": texte(".//Journal/Title"), "year": annee,
            "volume": texte(".//JournalIssue/Volume"), "number": texte(".//JournalIssue/Issue"), "pages": texte(".//Pagination/MedlinePgn"),
            "doi": next((e.text for e in a.iterfind(".//Article/ELocationID") if e.get("EIdType") == "doi"),
                        next((e.text for e in a.iterfind("./PubmedData/ArticleIdList/ArticleId") if e.get("IdType") == "doi"), "")),
            "abstract": bool(a.find(".//Abstract/AbstractText") is not None)}
    return s


def ecrire() -> None:
    n = notices(PMID.values())
    blocs = []
    for cle, p in sorted(PMID.items()):
        champs = {k: v for k, v in n[p].items() if v and k != "abstract"}
        blocs.append(f"@article{{{cle},\n" + "".join(f"  {k} = {{{v}}},\n" for k, v in champs.items()) + f"  pmid = {{{p}}}\n}}\n")
    for cle in DONNEES:
        fiche, pays = DONNEES[cle]
        z = requests.get(f"https://zenodo.org/api/records/{fiche}", timeout=60).json()["metadata"]
        auteurs = " and ".join(c["name"] for c in z["creators"])
        blocs.append(f"@misc{{{cle},\n  title = {{{z['title']}}},\n  author = {{{auteurs}}},\n  year = {{{z['publication_date'][:4]}}},\n"
                     f"  publisher = {{Zenodo}},\n  note = {{Data set, licence {z['license']['id']}}},\n  doi = {{{z['doi']}}}\n}}\n")
        time.sleep(0.5)
    (ICI / "references.bib").write_text("\n".join(blocs), encoding="utf-8")
    print(len(blocs), "entrées écrites")


def lire() -> dict[str, dict]:
    t = (ICI / "references.bib").read_text(encoding="utf-8")
    return {m[1]: dict(re.findall(r"^  (\w+) = \{(.*)\},?$", m[2], re.M)) for m in re.finditer(r"@\w+\{(\w+),\n(.*?)\n\}", t, re.S)}


def cites() -> set[str]:
    return {c for f in ("manuscript.md", "supplement.md") if (ICI / f).exists() for c in re.findall(r"(?<![\w.])@([a-z]\w+)", (ICI / f).read_text(encoding="utf-8"))}


def verifier() -> int:
    bib, n = lire(), notices(PMID.values())
    erreurs = [f"{c} : {k} différent" for c, p in PMID.items() for k in ("title", "author", "year", "journal", "doi") if n[p][k] != bib[c].get(k, "")]
    erreurs += [f"{c} : pas de résumé dans PubMed" for c, p in PMID.items() if not n[p]["abstract"]]
    erreurs += [f"cité mais absent : {c}" for c in cites() - set(bib)] + [f"présent mais jamais cité : {c}" for c in set(bib) - cites()]
    print("\n".join(erreurs) or f"{len(PMID)} articles conformes à PubMed, {len(DONNEES)} jeux de données, tous cités")
    return bool(erreurs)


if __name__ == "__main__":
    sys.exit(verifier() if "--verifier" in sys.argv else ecrire())
