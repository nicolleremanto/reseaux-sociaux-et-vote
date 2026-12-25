"""Téléchargement des sources brutes. Un fichier déjà présent n'est pas redemandé."""

from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

import requests

from . import config, litterature

ENTETE = {"User-Agent": "reseaux-sociaux-et-vote (projet d'analyse de donnees ouvertes)"}


def _demander(url: str, essais: int = 5, **params) -> bytes:
    for i in range(essais):
        try:
            r = requests.get(url, params=params or None, timeout=120, headers=ENTETE)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if i == essais - 1:
                raise
            time.sleep(2 ** i)
    raise AssertionError("inatteignable")


def telecharger(url: str, chemin: Path, **params) -> Path:
    if chemin.exists() and chemin.stat().st_size:
        return chemin
    chemin.parent.mkdir(parents=True, exist_ok=True)
    partiel = chemin.with_suffix(chemin.suffix + ".part")
    partiel.write_bytes(_demander(url, **params))
    partiel.rename(chemin)
    return chemin


def choisir_sav(fiche: dict) -> str:
    """Le nom du fichier SPSS d'une fiche Zenodo : il change d'un pays à l'autre."""
    noms = [f["key"] for f in fiche["files"] if f["key"].lower().endswith(".sav")]
    if len(noms) != 1:
        raise ValueError(f"un fichier .sav attendu, {len(noms)} trouvé(s)")
    return noms[0]


def enquetes() -> None:
    for pays, fiche in config.ENQUETES.items():
        chemin = config.RAW / "enquetes" / f"{pays}.sav"
        if not chemin.exists():
            url = config.ZENODO.format(fiche=fiche)
            nom = choisir_sav(json.loads(_demander(url)))
            telecharger(f"{url}/files/{requests.utils.quote(nom)}/content", chemin)


def replication() -> None:
    for nom in [*config.FICHIERS_REPLICATION.values(), "df_south"]:
        telecharger(f"{config.ZENODO.format(fiche=config.REPLICATION)}/files/{nom}.csv/content", config.RAW / "replication" / f"{nom}.csv")


def articles() -> None:
    """Résumés PubMed et textes intégraux en accès libre : ils servent à vérifier les citations."""
    dossier = config.RAW / "articles"
    telecharger(f"{config.EUTILS}/efetch.fcgi", dossier / "resumes.txt", db="pubmed", rettype="abstract",
                retmode="text", id=",".join(litterature.pmids()))
    for pmc in litterature.pmcs():
        telecharger(f"{config.EUTILS}/efetch.fcgi", dossier / f"PMC{pmc}.xml", db="pmc", rettype="xml", id=pmc)
        time.sleep(0.4)        # NCBI demande au plus trois requêtes par seconde


def facebook() -> None:
    """Version figée (commit) : les deux fichiers ne peuvent pas changer sans que l'adresse change."""
    for nom in ("endline", "baseline_slim"):
        telecharger(config.FACEBOOK.format(nom=nom), config.RAW / "facebook" / f"{nom}.csv")
    prevenir(empreintes(config.RAW / "facebook"))


def sources_modifiees(ancien: dict, nouveau: dict) -> list[str]:
    return sorted(f for f in ancien if f in nouveau and ancien[f]["sha256"] != nouveau[f]["sha256"])


def prevenir(m: dict) -> None:
    """Signale les fichiers bruts qui ne sont plus ceux de l'analyse de référence."""
    reference = config.PROCESSED / "manifeste.json"
    if reference.exists():
        for f in sources_modifiees(json.loads(reference.read_text(encoding="utf-8")), m):
            print(f"Attention : {f} a changé depuis l'analyse de référence, les résultats peuvent différer.")


def empreintes(dossier: Path) -> dict:
    return {str(f.relative_to(config.RAW)): {"octets": f.stat().st_size, "sha256": hashlib.sha256(f.read_bytes()).hexdigest()}
            for f in sorted(dossier.rglob("*")) if f.is_file() and f.suffix != ".part"}


def manifeste() -> None:
    """Empreinte de chaque fichier brut : elle dit si une source a changé depuis cette analyse."""
    m = empreintes(config.RAW)
    config.PROCESSED.mkdir(parents=True, exist_ok=True)
    prevenir(m)
    (config.PROCESSED / "manifeste.json").write_text(json.dumps(m, indent=1, ensure_ascii=False), encoding="utf-8")


def collecter() -> None:
    facebook()
    enquetes()
    replication()
    for nom in config.FICHIERS_REDDIT:
        telecharger(f"{config.ZENODO.format(fiche=config.REDDIT)}/files/{nom}.csv/content",
                    config.RAW / "reddit" / f"{nom}.csv")
    telecharger(config.VPARTY, config.RAW / "pays" / "vparty.RData")
    telecharger(config.INTERNET, config.RAW / "pays" / "internet.csv")
    articles()
    manifeste()
