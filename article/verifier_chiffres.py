"""Écrit l'article à partir de ses modèles, ou vérifie ses chiffres.

    python article/verifier_chiffres.py            vérifie : 0 si tout concorde
    python article/verifier_chiffres.py --ecrire   réécrit manuscript.md et supplement.md

Dans article/modeles/*.md, chaque nombre calculé est une expression {{ … }} évaluée sur reports/article.json. Le contrôle :
1. rejoue les modèles et compare au texte publié, caractère par caractère ;
2. signale tout nombre décimal ou effectif à quatre chiffres tapé à la main, sauf ceux déclarés dans TAPES, avec leur raison.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pandas as pd

ICI = Path(__file__).resolve().parent
TEXTES = ("manuscript", "supplement")
T = {n: pd.DataFrame(t) for n, t in json.loads((ICI.parent / "reports" / "article.json").read_text(encoding="utf-8")).items()}
EXPLORATION, REPLICATION = ["France", "Espagne", "Pologne", "Brésil", "Argentine"], ["Italie", "Grèce", "Espagne 2022"]
PAYS = EXPLORATION + REPLICATION
EN = {"France": "France", "Espagne": "Spain 2023", "Pologne": "Poland", "Brésil": "Brazil", "Argentine": "Argentina", "Italie": "Italy", "Grèce": "Greece",
      "Espagne 2022": "Spain 2022", "Parlement": "Parliament", "Justice": "Justice system", "Police": "Police", "Responsables politiques": "Politicians",
      "Partis politiques": "Political parties", "Union européenne": "European Union", "Scientifiques": "Scientists", "Médias traditionnels": "Traditional media",
      "Réseaux sociaux": "Social media", "moyenne des huit autres": "Mean of the eight", "moyenne des non politiques": "Mean of the five non-political",
      "populisme": "Populist attitudes", "complot": "Conspiracy beliefs", "exploration": "Exploration", "replication": "Replication", "ensemble": "All eight",
      "principal": "Main analysis", "sans poids": "Unweighted", "à tendance égale à dire oui": "Adjusted for agreement tendency",
      "à position gauche-droite égale": "Adjusted for left-right position", "sans réponses en ligne droite": "Without straight-lining on trust",
      "populisme sans « politiciens immoraux »": "Without the item on immoral politicians", "populisme selon Akkerman": "Eight-item second scale",
      "moins de 45 ans": "Under 45", "45 ans et plus": "45 and over", "configural": "Configural", "charges": "Equal loadings", "constantes": "Equal intercepts",
      "trois facteurs": "three factors", "quatre facteurs": "four factors", "confirmée": "confirmed", "infirmée": "refuted"}
# Nombres tapés à la main : ils viennent du protocole, du plan de sondage ou d'une convention, pas d'un calcul.
TAPES = {"0.05": "seuil", "0.30": "marge du protocole, § 6", "0.010": "seuil usuel du ΔCFI",
         "4.0": "licence CC BY 4.0", "1,000": "tirages", "4,000": "tirages de puissance.py", "1,080": "personnes par échantillon, puissance.py", "2.4": "seuil de puissance.py", "0.001": "seuil d'affichage", "200,000": "taille simulée", "3,246": "effectif des fichiers bruts, contrôlé dans tests/test_article_texte.py"}


# --- Lecture et mise en forme --------------------------------------------------------------------------------
def ligne(table: str, **filtres) -> pd.Series:
    t = T[table]
    for c, v in filtres.items():
        t = t[t[c] == v]
    if len(t) != 1:
        raise LookupError(f"{table} {filtres} : {len(t)} lignes")
    return t.iloc[0]


def n(x: float, d: int = 2, signe: bool = False) -> str:
    x = round(float(x), d) + 0.0
    return ("+" if signe and x > 0 else "") + f"{x:,.{d}f}".replace("-", "−")


def p(x: float) -> str:
    return "p < 0.001" if x < 0.001 else f"p = {x:.3f}"


def ic(l: pd.Series, commun: bool = False, signe: bool = True) -> str:
    e, b, h = ("commun", "commun_bas", "commun_haut") if commun else ("effet", "bas", "haut")
    return f"{n(l[e], 2, signe)} [{n(l[b])}, {n(l[h])}]"


def S(critere: str, quantite: str, phase: str = "ensemble", commun: bool = False) -> str:
    """Synthèse du lien des réseaux."""
    return ic(ligne("matrice_synthese", critere=critere, quantite=quantite, phase=phase, libelle="Réseaux sociaux"), commun)


def O(critere: str, objet: str, phase: str = "ensemble") -> str:
    """Synthèse conditionnelle d'un autre objet."""
    return ic(ligne("matrice_synthese", critere=critere, quantite="conditionnel", phase=phase, libelle=objet))


def D(critere: str, contre: str, phase: str = "ensemble", commun: bool = False) -> str:
    """Réseaux moins un autre objet."""
    return ic(ligne("ecarts_synthese", critere=critere, quantite="conditionnel", phase=phase, libelle=contre), commun)


def V(variante: str, critere: str, quantite: str, phase: str = "ensemble", commun: bool = False) -> str:
    return ic(ligne("variantes_synthese", variante=variante, critere=critere, quantite=quantite, phase=phase), commun)


def H(h: str) -> str:
    l = ligne("verdicts", hypothese=h)
    return f"{n(l['effet'], 2, True)} [{n(l['bas'])}, {n(l['haut'])}]"


def M(pays: str, critere: str, quantite: str = "conditionnel", objet: str = "Réseaux sociaux") -> str:
    return ic(ligne("matrice", pays=pays, critere=critere, quantite=quantite, libelle=objet))


def E(pays: str, critere: str, contre: str) -> str:
    return ic(ligne("ecarts", pays=pays, critere=critere, quantite="conditionnel", libelle=contre))


def spec(critere: str, ajuste: bool, colonne: str) -> str:
    v = ligne("specifications_bilan", coupe="ensemble", critere=critere, ajuste=ajuste)[colonne]
    return n(v, 2, True) if colonne == "mediane" else f"{v:,.0f}" if colonne == "n" else f"{100 * v:.0f}%"


def bornes(table: str, colonne: str, d: int = 2, **filtres) -> str:
    t = T[table]
    for c, v in filtres.items():
        t = t[t[c] == v]
    return f"{n(t[colonne].min(), d)} to {n(t[colonne].max(), d)}"


def uniques(critere: str) -> list[str]:
    """Enquêtes où les réseaux dépassent chacun des huit autres objets, après correction de Holm."""
    e = T["ecarts"].query("critere == @critere and quantite == 'conditionnel'")
    e = e[e["compare_a"].str.startswith("Q15")]
    return [EN[k] for k in PAYS if ((e["pays"] == k) & (e["effet"] > 0) & (e["p_holm"] < 0.05)).sum() == 8]


def tableau(entetes: list[str], lignes: list[list[str]]) -> str:
    # Pandoc tire la largeur des colonnes du nombre de tirets : elle suit la plus longue cellule, plafonnée.
    tirets = [min(max(max(len(l[i]) for l in lignes), max(map(len, h.split()))) + 4, 30) for i, h in enumerate(entetes)]
    barre = ["-" * tirets[0]] + ["-" * t + ":" for t in tirets[1:]]
    return "\n".join("| " + " | ".join(l) + " |" for l in [entetes, barre, *lignes])


# --- Tableaux ------------------------------------------------------------------------------------------------
def t_echantillons() -> str:
    f = T["fiabilites"].set_index("pays")
    return tableau(["Sample", "n", "Mean age", "45 or over (%)", "Women (%)", "Trust in social media", "Trust in other objects", "Conspiracy", "Populism", "α conspiracy", "α populism", "α trust"],
                   [[EN[l["pays"]], n(l["n"], 0), "n/a" if pd.isna(l["age"]) else n(l["age"], 1), n(l["plus_de_45"], 0), n(l["femmes"], 0), n(l["reseaux"], 1), n(l["autres"], 1), n(l["complot"], 1), n(l["populisme"], 1),
                     *(n(f.loc[l["pays"], f"alpha_{k}"]) for k in ("complot", "populisme", "confiance"))] for _, l in T["description"].iterrows()])


def t_verdicts() -> str:
    dit = {"H1": "Populism, conditional > 0", "H2": "Conspiracy, conditional > 0", "H3": "Populism, descriptive < 0", "H4": "Conspiracy, above the mean of the eight",
           "H5": "Populism, above the mean of the eight", "H6": "Conspiracy, above each of the eight", "H7": "Populism, *not* above each of the eight"}
    proche = {"H6": " (police)", "H7": " (scientists)"}
    s = []
    for h, texte in dit.items():
        l = ligne("verdicts", hypothese=h)
        c, q = l["critere"], l["quantite"]
        hk = (ligne("matrice_synthese", critere=c, quantite=q, phase="replication", libelle="Réseaux sociaux") if h in ("H1", "H2", "H3") else
              ligne("ecarts_synthese", critere=c, quantite="conditionnel", phase="replication", libelle={"H6": "Police", "H7": "Scientifiques"}.get(h, "moyenne des huit autres")))
        s.append([f"{h}. {texte}", H(h) + proche.get(h, ""), p(l["p"] if pd.isna(l["p_holm"]) else l["p_holm"]).replace("p < ", "< ").replace("p = ", ""),
                  f"[{n(hk['bas'])}, {n(hk['haut'])}]", EN[l["verdict"]]])
    return tableau(["Prediction", "Estimate [95% CI]", "p", "Hartung-Knapp 95% CI", "Verdict"], s)


def t_par_echantillon(critere: str) -> str:
    return tableau(["Sample", "Descriptive", "Conditional", "Joint", "Minus mean of the eight", "Closest or higher object", "Contrast with it"],
                   [[EN[k], M(k, critere, "descriptif"), M(k, critere), M(k, critere, "conjoint"), E(k, critere, "moyenne des huit autres"), *_proche(k, critere)] for k in PAYS])


def _proche(pays: str, critere: str) -> list[str]:
    e = T["ecarts"].query("pays == @pays and critere == @critere and quantite == 'conditionnel'")
    l = e[e["compare_a"].str.startswith("Q15")].sort_values("effet").iloc[0]
    return [EN[l["libelle"]], f"{ic(l)}, Holm {p(l['p_holm'])}"]


def t_matrice(critere: str) -> str:
    a = T["matrice"].query("critere == @critere and quantite == 'conditionnel'")
    s = T["matrice_synthese"].query("critere == @critere and quantite == 'conditionnel' and phase == 'ensemble'").sort_values("effet", ascending=False)
    return tableau(["Object", *(EN[k] for k in PAYS), "All eight [95% CI]"],
                   [[EN[l["libelle"]], *(n(a[(a["pays"] == k) & (a["objet"] == l["objet"])]["effet"].item(), 2, True) for k in PAYS), ic(l)] for _, l in s.iterrows()])


def t_ecarts(critere: str) -> str:
    s = T["ecarts_synthese"].query("critere == @critere and quantite == 'conditionnel'")
    return tableau(["Social media minus…", "Exploration", "Replication", "All eight, random effects", "I² (%)"],
                   [[EN[k], ic(s[(s["libelle"] == k) & (s["phase"] == "exploration")].iloc[0], True), ic(s[(s["libelle"] == k) & (s["phase"] == "replication")].iloc[0], True),
                     ic(l := s[(s["libelle"] == k) & (s["phase"] == "ensemble")].iloc[0]), n(l["i2"], 0)] for k in s["libelle"].unique()])


def t_variantes(critere: str) -> str:
    noms = [k for k in T["variantes_synthese"]["variante"].unique() if critere == "populisme" or "populisme" not in k]
    proche = "écart : Scientifiques" if critere == "populisme" else "écart : Police"
    return tableau(["Variant", "Descriptive", "Conditional", "Minus mean of the eight", "Minus scientists" if critere == "populisme" else "Minus police", "Same, replication only"],
                   [[EN[k], *(V(k, critere, q) for q in ("descriptif", "conditionnel", "écart : moyenne des huit autres", proche)), V(k, critere, proche, "replication", True)] for k in noms])


def t_invariance() -> str:
    return tableau(["Samples, structure, constraint", "χ²", "df", "CFI", "ΔCFI", "RMSEA", "SRMR"],
                   [[f"{EN[l['phase']]}, {EN[l['structure']]}: {EN[l['modele']].lower()}", n(l["chi2"], 0), n(l["ddl"], 0), n(l["cfi"], 3), "" if pd.isna(l["delta_cfi"]) else n(l["delta_cfi"], 3),
                     n(l["rmsea"], 3), n(l["srmr"], 3)] for _, l in T["invariance"].iterrows()])


def t_mondes() -> str:
    f, r = (T[k].set_index(["pays", "critere"]) for k in ("facteur_omis", "requis"))
    dit = {"compatible": "yes", "douteux": "undecided", "exclu": "no"}
    iv = lambda l, c: (lambda q: f"{n(q[c], 2, c == 'requis')} [{n(q[c + '_bas'])}, {n(q[c + '_haut'])}]")(r.loc[(l["pays"], l["critere"])])
    return tableau(["Sample, outcome", "r(SM, trust)", "r(SM, Y)", "r(trust, Y)", "Trust effect needed in B", "Hidden correlation needed", "Sign-compatible", "Robustness value", "Largest benchmark R²"],
                   [[f"{EN[l['pays']]}, {EN[l['critere']].lower()}", *(n(l[c]) for c in ("r_reseaux_institutions", "r_reseaux_attitude", "r_institutions_attitude")), iv(l, "requis"), iv(l, "force"),
                     dit[r.loc[(l["pays"], l["critere"]), "statut"]], n(f.loc[(l["pays"], l["critere"]), "valeur_robustesse"], 3), n(f.loc[(l["pays"], l["critere"]), [c for c in f if c.startswith("r2_")]].max(), 3)]
                    for _, l in T["mondes"].iterrows()])


def t_produits(critere: str) -> str:
    s = T["produits_synthese"].query("critere == @critere")
    f = lambda k, m, ph: s[(s["libelle"] == k) & (s["modele"] == m) & (s["phase"] == ph)].iloc[0]
    g = lambda l: f"{n(l['effet'], 2, True)} [{n(l['bas'])}, {n(l['haut'])}]"
    return tableau(["Object", "Product only, all eight", "With squares, all eight", "Product only, replication", "With squares, replication"],
                   [[EN[k], g(f(k, "simple", "ensemble")), g(f(k, "courbe", "ensemble")), ic(f(k, "simple", "replication"), True), ic(f(k, "courbe", "replication"), True)] for k in s["libelle"].unique()])


def t_latent() -> str:
    return tableau(["Outcome, quantity", "Exploration", "Replication", "All eight"],
                   [[f"{EN[c]}, {'descriptive' if q == 'descriptif' else 'conditional'}", *(ic(ligne("latent_synthese", critere=c, quantite=q, phase=ph)) for ph in ("exploration", "replication", "ensemble"))]
                    for c in ("populisme", "complot") for q in ("descriptif", "conditionnel")])


def t_decomposition() -> str:
    return tableau(["Outcome, block", "Exploration", "Replication", "All eight"],
                   [[f"{EN[c]}, {m}", *(ic(ligne("decomposition_synthese", critere=c, terme=q, phase=ph)) for ph in ("exploration", "replication", "ensemble"))]
                    for c in ("populisme", "complot") for q, m in (("total", "total change"), ("objets politiques", "parliament, parties, politicians"), ("objets non politiques", "five other objects"))])


def t_specifications() -> str:
    b = T["specifications_bilan"].query("coupe == 'institutions'")
    nom = {"aucune": "none", "moyenne des huit": "mean of the eight", "huit séparées": "eight separate items", "trois politiques": "mean of the three political", "cinq non politiques": "mean of the five non-political"}
    return tableau(["Outcome, trust adjustment", "Specifications", "Median", "Range", "Positive (%)", "Positive, p < 0.05 (%)", "Negative, p < 0.05 (%)"],
                   [[f"{EN[l['critere']]}, {nom[l['institutions']]}", n(l["n"], 0), n(l["mediane"], 2, True), f"{n(l['minimum'])} to {n(l['maximum'])}",
                     *(n(100 * l[c], 0) for c in ("positifs", "sig_pos", "sig_neg"))] for _, l in b.iterrows()])


def t_retrait() -> str:
    dit = {"aucun": "None (all three)", **{k: f"{EN[k]}" for k in REPLICATION}}
    t = T["retrait"]
    return tableau(["Sample left out", "H6, minus police", "p", "I² (%)", "Contrasts > 0 at p < 0.05", "H7, minus scientists", "p", "I² (%)", "Contrasts > 0 at p < 0.05"],
                   [[dit[k], *(x for h in ("H6", "H7") for l in [t[(t["hypothese"] == h) & (t["sans"] == k)].iloc[0]]
                               for x in (ic(l), p(l["p"]).replace("p = ", "").replace("p ", ""), n(l["i2"], 0), f"{l['nets']:.0f} of 8"))] for k in dit])


def t_conjoint() -> str:
    s = T["ecarts_synthese"].query("quantite == 'conjoint' and phase == 'replication'")
    s = s[s["compare_a"].str.startswith("Q15")]
    f = lambda c, k: s[(s["critere"] == c) & (s["libelle"] == k)].iloc[0]
    q = lambda l: p(l["commun_p"]).replace("p = ", "").replace("p ", "")
    return tableau(["Social media minus…", "Conspiracy beliefs", "p", "Populist attitudes", "p"],
                   [[EN[k], ic(f("complot", k), True), q(f("complot", k)), ic(f("populisme", k), True), q(f("populisme", k))] for k in s["libelle"].unique()])


def t_facteur() -> str:
    t = T["facteur_unique"].set_index(["critere", "pays"])
    return tableau(["Sample", *(f"{o}: {m}" for o in ("Populism", "Conspiracy") for m in ("observed", "one factor", "two factors"))],
                   [[EN[k], *(n(t.loc[(c, k), m], 2, True) for c in ("populisme", "complot") for m in ("observe", "un_facteur", "deux_facteurs"))] for k in PAYS])


def t_sept_pays() -> str:
    q = {"descriptif": "descriptive", "conditionnel": "conditional", "écart : moyenne des huit autres": "minus mean of the eight"}
    return tableau(["Outcome, quantity", "Eight samples", "Seven countries", "Prediction interval, seven countries"],
                   [[f"{EN[c]}, {m}", huit(c, k), ic(l := ligne("sept_pays", critere=c, quantite=k)), f"{n(l['pred_bas'])} to {n(l['pred_haut'])}"]
                    for c, proche in (("populisme", "écart : Scientifiques"), ("complot", "écart : Police"))
                    for k, m in {**q, proche: "minus " + ("scientists" if c == "populisme" else "police")}.items()])


def huit(critere: str, quantite: str) -> str:
    return D(critere, quantite.removeprefix("écart : ")) if quantite.startswith("écart") else S(critere, quantite)


def t_puissance() -> str:
    t = T["puissance"]
    return tableau(["Prediction", "Same true link in the three samples (%)", "Links differ as much as in 2023 (%)"],
                   [[h, *(n(100 * ligne("puissance", hypothese=h, pays=k)["puissance"], 0) for k in ("homogène", "hétérogène"))] for h in t["hypothese"].unique()])


# --- Petites formules du manuscrit ---------------------------------------------------------------------------
def R(h: str, sans: str) -> str:
    """Estimation d'une hypothèse sans un des échantillons."""
    l = ligne("retrait", hypothese=h, sans=sans)
    return f"{ic(l)}, {p(l['p'])}"


def C(critere: str, contre: str) -> str:
    """Écart entre réseaux et un objet quand les neuf confiances sont dans la même régression ; réplication."""
    l = ligne("ecarts_synthese", critere=critere, quantite="conjoint", phase="replication", libelle=contre)
    return f"{ic(l, True)}, {p(l['commun_p'])}"


def nets(critere: str) -> list[str]:
    """Enquêtes où le lien descriptif est négatif et le conditionnel positif, zéro exclu des deux intervalles."""
    m = T["matrice"].query("critere == @critere and libelle == 'Réseaux sociaux'").set_index(["pays", "quantite"])
    return [EN[k] for k in PAYS if m.loc[(k, "descriptif"), "haut"] < 0 < m.loc[(k, "conditionnel"), "bas"]]


def touchent_zero(critere: str) -> list[str]:
    m = T["matrice"].query("critere == @critere and libelle == 'Réseaux sociaux' and quantite == 'conditionnel'").set_index("pays")
    return [EN[k] for k in PAYS if m.loc[k, "bas"] <= 0]


def statuts(critere: str, *lesquels: str) -> list[str]:
    r = T["requis"].query("critere == @critere").set_index("pays")
    return [EN[k] for k in PAYS if r.loc[k, "statut"] in lesquels]


def requis(pays: str, critere: str) -> str:
    l = ligne("requis", pays=pays, critere=critere)
    return f"{n(l['requis'], 2, True)} [{n(l['requis_bas'])}, {n(l['requis_haut'])}]"


def pred(critere: str, quantite: str = "conditionnel") -> str:
    l = ligne("matrice_synthese", critere=critere, quantite=quantite, phase="ensemble", libelle="Réseaux sociaux")
    return f"{n(l['pred_bas'])} to {n(l['pred_haut'])}"


def pw(*h: str) -> str:
    t = T["puissance"]
    v = 100 * t[t["hypothese"].isin(h)]["puissance"]
    return f"{v.min():.0f}%" if len(h) > 1 else f"{v.min():.0f}% to {v.max():.0f}%"


def et(noms: list[str]) -> str:
    return noms[0] if len(noms) == 1 else ", ".join(noms[:-1]) + " and " + noms[-1]


# --- Petites formules du supplément ---------------------------------------------------------------------------
def bornes_boot() -> str:
    m = T["reechantillonnage"].merge(T["matrice"].query("libelle == 'Réseaux sociaux'")[["pays", "critere", "quantite", "es"]], on=["pays", "critere", "quantite"])
    r = m["es_tirages"] / m["es"]
    return f"{n(r.min())} to {n(r.max())}"


def tr(critere: str, quantite: str) -> str:
    return ic(ligne("tranches_synthese", critere=critere, quantite=quantite), True)


def prod(critere: str) -> str:
    return ic(ligne("produits_synthese", critere=critere, modele="simple", phase="replication", libelle="Réseaux sociaux"), True)


def nprod(critere: str) -> int:
    t = T["produits_synthese"].query("critere == @critere and modele == 'simple' and phase == 'replication' and libelle != 'Réseaux sociaux'")
    return int((t["commun"] > 0).sum())


def dec(terme: str) -> str:
    return ic(ligne("decomposition_synthese", critere="populisme", terme=terme, phase="replication"))


def item(nom: str) -> str:
    return f"{100 * ligne('specifications_bilan', coupe='mesure', mesure=nom, ajuste=True)['positifs']:.0f}%"


# --- Rédaction et contrôle -----------------------------------------------------------------------------------
def rediger(nom: str) -> str:
    modele = (ICI / "modeles" / f"{nom}.md").read_text(encoding="utf-8")
    return re.sub(r"\{\{(.+?)\}\}", lambda m: str(eval(m[1].strip(), globals())), modele, flags=re.S)


def tapes(nom: str) -> list[str]:
    """Décimales et milliers écrits à la main dans un modèle, hors expressions, liens, citations et liste TAPES."""
    t = (ICI / "modeles" / f"{nom}.md").read_text(encoding="utf-8")
    t = re.sub(r"\{\{.+?\}\}|https?://\S+|\[@[^\]]+\]|`[^`]+`", " ", t, flags=re.S)
    return [x for x in re.findall(r"(?<![\w.])\d+\.\d+|(?<!\d)\d{1,3},\d{3}(?!\d)", t) if x not in TAPES]


def verifier() -> list[str]:
    s = []
    for nom in TEXTES:
        publie = ICI / f"{nom}.md"
        if not publie.exists() or publie.read_text(encoding="utf-8") != rediger(nom):
            s.append(f"{nom}.md ne correspond plus à son modèle et à article.json : relancer avec --ecrire")
        s += [f"{nom} : nombre tapé à la main, {x}" for x in tapes(nom)]
    return s


if __name__ == "__main__":
    if "--ecrire" in sys.argv:
        for nom in TEXTES:
            (ICI / f"{nom}.md").write_text(rediger(nom), encoding="utf-8")
    erreurs = verifier()
    expressions = sum(len(re.findall(r"\{\{", (ICI / "modeles" / f"{t}.md").read_text(encoding="utf-8"))) for t in TEXTES)
    print("\n".join(erreurs) or f"{expressions} expressions recalculées, aucune divergence, aucun nombre tapé à la main hors liste")
    sys.exit(bool(erreurs))
