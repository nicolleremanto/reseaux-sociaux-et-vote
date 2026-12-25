"""Figures de l'article, en anglais (article/figures) et en français (reports/figures) : python -m reseaux.viz_article.

Elles lisent article/tables, écrites par reseaux.article : aucune estimation n'est faite ici.
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import FancyArrowPatch
from matplotlib.ticker import FuncFormatter, MultipleLocator

from . import article, config, viz
from . import specificite as sp
from .viz import BLEU, ENCRE2, GRIS, ORANGE, VERT

SORTIES = {"en": config.RACINE / "article" / "figures", "fr": config.FIGURES}
SOURCE = {"fr": "Données : Olivas Osuna et al., 2022 et 2023 (Zenodo).",
          "en": "Data: Olivas Osuna et al., 2022 and 2023 surveys (Zenodo)."}
EN = {"France": "France", "Espagne": "Spain 2023", "Pologne": "Poland", "Brésil": "Brazil", "Argentine": "Argentina", "Italie": "Italy", "Grèce": "Greece",
      "Espagne 2022": "Spain 2022", "Parlement": "Parliament", "Justice": "Justice system", "Police": "Police", "Responsables politiques": "Politicians",
      "Partis politiques": "Political parties", "Union européenne": "European Union", "Scientifiques": "Scientists", "Médias traditionnels": "Traditional media",
      "Réseaux sociaux": "Social media", "moyenne des huit autres": "Mean of the eight", "populisme": "Populist attitudes", "complot": "Conspiracy beliefs"}
FR = {"Espagne": "Espagne 2023", "populisme": "Attitudes populistes", "complot": "Croyance aux complots", "moyenne des huit autres": "Moyenne des huit"}
CRITERES = ("populisme", "complot")


def nom(mot: str, langue: str) -> str:
    return (EN if langue == "en" else FR).get(mot, mot)


def lire(table: str) -> pd.DataFrame:
    return pd.read_csv(article.TABLES / f"{table}.csv")


def _axe(ax, langue: str, y: bool = False) -> None:
    f = FuncFormatter(lambda v, _: f"{v:.1f}".replace("-", "−") if langue == "en" else viz._fr(v, 1))
    (ax.yaxis if y else ax.xaxis).set_major_formatter(f)


def _points(ax, y, t: pd.DataFrame, couleur: str, etiquette=None, colonnes=("effet", "bas", "haut"), marque="o", taille=38) -> None:
    e, bas, haut = (t[c].to_numpy(float) for c in colonnes)
    ax.hlines(y, bas, haut, color=couleur, lw=1.8, zorder=2)
    ax.scatter(e, y, s=taille, color=couleur, marker=marque, edgecolor="white", lw=0.7, zorder=3, label=etiquette)


def _rangees(ax, y, noms, gras=()) -> None:
    ax.axvline(0, color="#777777", lw=1, zorder=1)
    ax.set_yticks(list(y), noms)
    ax.grid(axis="y", visible=False)
    for l, n in zip(ax.get_yticklabels(), noms):
        l.set_color("#191919")
        if n in gras:
            l.set_fontweight("bold")


def _finir(fig, langue: str, titre: str, sous_titre: str):
    viz._habiller(fig, titre, sous_titre, SOURCE[langue])
    return fig


def signe(langue: str = "fr"):
    """Le lien des réseaux, avant et après prise en compte de la confiance dans le reste."""
    en = langue == "en"
    m, s = lire("matrice"), lire("matrice_synthese")
    m, s = (t[t["objet"] == sp.RESEAUX] for t in (m, s))
    rangees = [*article.PHASES["exploration"], *article.PHASES["replication"], "ensemble"]
    y = np.array([11, 10, 9, 8, 7, 5.2, 4.2, 3.2, 1.2])
    noms = [nom(p, langue) for p in rangees[:-1]] + ["All eight samples" if en else "Les huit ensemble"]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.9), layout="constrained", sharey=True, sharex=True)
    textes = (("descriptif", GRIS, 0.16, "descriptive: same age, gender, education" if en else "descriptif : à âge, genre et études égaux"),
              ("conditionnel", BLEU, -0.16, "conditional: and same trust in everything else" if en else "conditionnel : et à confiance égale dans le reste"))
    for ax, c in zip(axes, CRITERES):
        for q, couleur, dec, mot in textes:
            a = m[(m["critere"] == c) & (m["quantite"] == q)].set_index("pays").loc[rangees[:-1]]
            b = s[(s["critere"] == c) & (s["quantite"] == q) & (s["phase"] == "ensemble")]
            _points(ax, y[:-1] + dec, a, couleur, mot)
            _points(ax, y[-1:] + dec, b, couleur, marque="D", taille=52)
        _rangees(ax, y, noms, gras=noms[-1:])
        _axe(ax, langue)
        ax.set_title(nom(c, langue), loc="left", fontsize=11)
        ax.set_xlabel("SD difference between trust of 0 and 10 in social media" if en else "écart entre une confiance de 0 et de 10 (en écarts-types)")
    for texte, h in (("exploration", 11.75), ("replication" if en else "réplication", 5.95)):
        axes[0].text(0.0, h, texte, transform=axes[0].get_yaxis_transform(), fontsize=8.5, color=ENCRE2, style="italic", va="center")
    axes[0].set_ylim(0.5, 12.2)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="outside lower right", ncols=2, fontsize=9)
    return _finir(fig, langue, "The link rises in every sample once other trust is held constant" if en else
                  "À confiance égale dans le reste, le lien remonte dans les huit enquêtes",
                  "Trust in social media and two attitudes; bars are 95% intervals, diamonds random-effects averages (Hartung-Knapp)" if en else
                  "Confiance dans les réseaux sociaux et deux attitudes ; traits : intervalles à 95 % ; losanges : moyenne à effets aléatoires")


def placebos(langue: str = "fr"):
    """Le même calcul conditionnel pour les neuf objets de confiance."""
    en = langue == "en"
    m, s = lire("matrice").query("quantite == 'conditionnel'"), lire("matrice_synthese").query("quantite == 'conditionnel' and phase == 'ensemble'")
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 4.3), layout="constrained", sharex=True)
    for ax, c in zip(axes, CRITERES):
        g = s[s["critere"] == c].sort_values("effet").reset_index(drop=True)
        for i, l in g.iterrows():
            couleur = BLEU if l["objet"] == sp.RESEAUX else "#8c8c8c"
            v = m[(m["critere"] == c) & (m["objet"] == l["objet"])]["effet"]
            ax.scatter(v, np.full(len(v), i - 0.24), s=13, color=couleur, alpha=0.45, lw=0, zorder=2)
            _points(ax, [i], g.loc[[i]], couleur, taille=54)
        _rangees(ax, range(len(g)), [nom(l, langue) for l in g["libelle"]], gras=[nom("Réseaux sociaux", langue)])
        _axe(ax, langue)
        ax.set_title(nom(c, langue), loc="left", fontsize=11)
        ax.set_xlabel("conditional link (SD per ten trust points)" if en else "lien conditionnel (écarts-types pour dix points de confiance)")
    return _finir(fig, langue, "Social media top both lists, but not always alone" if en else "Les réseaux sociaux arrivent en tête, mais pas toujours seuls",
                  "The same regression for nine objects of trust. Large dots: average of eight samples and 95% interval; small dots: each sample" if en else
                  "Le même calcul pour neuf objets de confiance. Gros points : moyenne des huit enquêtes et intervalle à 95 % ; petits points : chaque enquête")


def ecarts(langue: str = "fr"):
    """Lien des réseaux moins lien de chaque autre objet, exploration contre réplication."""
    en = langue == "en"
    s = lire("ecarts_synthese").query("quantite == 'conditionnel'")
    s = s[s["compare_a"].isin(sp.AUTRES)]
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 4.3), layout="constrained", sharex=True)
    mots = (("exploration", GRIS, 0.17, "exploration, five samples" if en else "exploration, cinq enquêtes"),
            ("replication", BLEU, -0.17, "replication, three samples" if en else "réplication, trois enquêtes"))
    for ax, c in zip(axes, CRITERES):
        ordre = s[(s["critere"] == c) & (s["phase"] == "replication")].sort_values("commun")["libelle"].tolist()
        for phase, couleur, dec, mot in mots:
            g = s[(s["critere"] == c) & (s["phase"] == phase)].set_index("libelle").loc[ordre]
            _points(ax, np.arange(8) + dec, g, couleur, mot, ("commun", "commun_bas", "commun_haut"))
        _rangees(ax, range(8), [nom(l, langue) for l in ordre])
        ax.xaxis.set_major_locator(MultipleLocator(0.5))
        _axe(ax, langue)
        ax.set_title(nom(c, langue), loc="left", fontsize=11)
        ax.set_xlabel("social media minus this object (SD per ten points)" if en else "réseaux sociaux moins cet objet (écarts-types pour dix points)")
    fig.legend(*axes[0].get_legend_handles_labels(), loc="outside lower right", ncols=2, fontsize=9)
    return _finir(fig, langue, "One rival is close each time: scientists for populism, police for conspiracies" if en else
                  "Un rival de près à chaque fois : les scientifiques, puis la police",
                  "Difference between conditional links; precision-weighted averages of these samples and 95% intervals" if en else
                  "Différence entre liens conditionnels ; moyennes de ces enquêtes, pondérées par leur précision, et intervalles à 95 %")


def courbe(langue: str = "fr"):
    """Toutes les façons raisonnables de faire le calcul, rangées par résultat."""
    en = langue == "en"
    t = lire("specifications")
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.9), layout="constrained", sharey=True)
    for ax, c in zip(axes, CRITERES):
        for ajuste, couleur, mot in ((False, GRIS, "without trust in other objects" if en else "sans la confiance dans le reste"),
                                     (True, BLEU, "with it" if en else "en la prenant en compte")):
            g = t[(t["critere"] == c) & ((t["institutions"] != "aucune") == ajuste)].sort_values("effet")
            x = np.linspace(0, 100, len(g))
            ax.scatter(x, g["effet"], s=9, color=couleur, lw=0)
            ax.scatter([], [], s=30, color=couleur, label=mot)
            ax.text(0.03, 0.93 if ajuste else 0.86, f"{len(g):,} {'specifications' if en else 'calculs'}".replace(",", "," if en else "\u202f"),
                    transform=ax.transAxes, color=couleur if ajuste else "#777777", fontsize=9)
        ax.axhline(0, color="#777777", lw=1)
        _axe(ax, langue, y=True)
        ax.set_title(nom(c, langue), loc="left", fontsize=11)
        ax.set_xlabel("specifications, from lowest to highest estimate (%)" if en else "calculs, du résultat le plus bas au plus haut (%)")
    axes[0].set_ylabel("SD per ten trust points" if en else "écarts-types pour dix points")
    fig.legend(*axes[0].get_legend_handles_labels(), loc="outside lower right", ncols=2, fontsize=9)
    return _finir(fig, langue, "The estimates depend most on whether other trust is held constant" if en else "Le résultat dépend surtout d'un choix : tenir compte ou non du reste de la confiance",
                  "Every combination of sample, outcome item, covariates, weights and exclusions" if en else
                  "Toutes les combinaisons d'enquête, de question, de covariables, de poids et d'exclusions")


def decomposition(langue: str = "fr"):
    """D'où vient le changement de coefficient."""
    en = langue == "en"
    d = lire("decomposition")
    pays = sum(article.PHASES.values(), [])
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.0), layout="constrained", sharey=True, sharex=True)
    for ax, c in zip(axes, CRITERES):
        for terme, couleur, dec, mot in (("objets politiques", ORANGE, 0.17, "parliament, parties, politicians" if en else "Parlement, partis, responsables politiques"),
                                         ("objets non politiques", VERT, -0.17, "the other five objects" if en else "les cinq autres objets")):
            g = d[(d["critere"] == c) & (d["terme"] == terme)].set_index("pays").loc[pays]
            _points(ax, np.arange(8)[::-1] + dec, g, couleur, mot)
        _rangees(ax, np.arange(8)[::-1], [nom(p, langue) for p in pays])
        _axe(ax, langue)
        ax.set_title(nom(c, langue), loc="left", fontsize=11)
        ax.set_xlabel("contribution to descriptive minus joint coefficient (SD)" if en else "part de l'écart entre lien descriptif et lien conjoint")
    fig.legend(*axes[0].get_legend_handles_labels(), loc="outside lower right", ncols=2, fontsize=9)
    return _finir(fig, langue, "Political trust is the larger part of the change for populism, except in Spain 2022" if en else "Pour le populisme, la confiance politique compte le plus, sauf en Espagne en 2022",
                  "Exact decomposition when the eight other trust items enter together; 95% intervals" if en else
                  "Décomposition exacte quand les huit autres confiances entrent ensemble ; intervalles à 95 %")


def produits(langue: str = "fr"):
    """L'interaction avec la confiance dans le reste, pour les neuf objets."""
    en = langue == "en"
    s = lire("produits_synthese").query("phase == 'ensemble'")
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 4.3), layout="constrained", sharex=True)
    for ax, c in zip(axes, CRITERES):
        ordre = s[(s["critere"] == c) & (s["modele"] == "simple")].sort_values("effet")["libelle"].tolist()
        for modele, couleur, dec, mot in (("simple", GRIS, 0.17, "product only" if en else "produit seul"),
                                          ("courbe", BLEU, -0.17, "with squared terms" if en else "avec les carrés")):
            _points(ax, np.arange(9) + dec, s[(s["critere"] == c) & (s["modele"] == modele)].set_index("libelle").loc[ordre], couleur, mot)
        _rangees(ax, range(9), [nom(l, langue) for l in ordre], gras=[nom("Réseaux sociaux", langue)])
        _axe(ax, langue)
        ax.set_title(nom(c, langue), loc="left", fontsize=11)
        ax.set_xlabel("change in link per point of other trust (SD)" if en else "variation du lien par point de confiance dans le reste")
    fig.legend(*axes[0].get_legend_handles_labels(), loc="outside lower right", ncols=2, fontsize=9)
    return _finir(fig, langue, "Most objects of trust show the same raw interaction with general trust" if en else "La plupart des objets de confiance montrent la même interaction brute",
                  "Product of each object with the mean of the other eight; averages of eight samples, 95% random-effects intervals" if en else
                  "Produit de chaque objet par la moyenne des huit autres ; moyennes des huit enquêtes, intervalles à 95 % à effets aléatoires")


def mondes(langue: str = "fr"):
    """Deux histoires causales qui produisent les mêmes corrélations, et ce que la seconde exige."""
    en = langue == "en"
    t = lire("requis")
    pays = sum(article.PHASES.values(), [])
    fig, axes = plt.subplots(1, 3, figsize=(11.5, 3.9), layout="constrained", width_ratios=[1, 1, 1.35])
    noeuds = {"S": (0.12, 0.25), "T": (0.5, 0.85), "Y": (0.88, 0.25), "U": (0.92, 0.88)}
    lettres = {"S": "social\nmedia" if en else "réseaux", "T": "other\ntrust" if en else "reste de la\nconfiance", "Y": "attitude", "U": "hidden\nfactor" if en else "facteur\ncaché"}
    dessins = ((("A. Suppression", [("T", "S"), ("T", "Y"), ("S", "Y")], "STY"), ("B. Collision", [("S", "T"), ("U", "T"), ("U", "Y"), ("T", "Y")], "STYU")))
    for ax, (titre, fleches, visibles) in zip(axes, dessins):
        ax.set(xlim=(0, 1.1), ylim=(0.02, 1.08))
        ax.axis("off")
        ax.set_title(titre, loc="left", fontsize=11)
        for a, b in fleches:
            ax.add_patch(FancyArrowPatch(noeuds[a], noeuds[b], arrowstyle="-|>", mutation_scale=13, shrinkA=24, shrinkB=24, lw=1.6,
                                         color=BLEU if (a, b) == ("S", "Y") else ORANGE if a == "U" else "#777777"))
        for n in visibles:
            ax.text(*noeuds[n], lettres[n], ha="center", va="center", fontsize=9, color=ORANGE if n == "U" else "#191919", bbox={"fc": "white", "ec": "none", "pad": 1})
    axes[0].text(0.5, 0.12, "adjusted link is the direct link" if en else "le lien ajusté est le lien direct", ha="center", fontsize=8.5, color=ENCRE2)
    axes[1].text(0.5, 0.12, "no direct link at all" if en else "aucun lien direct", ha="center", fontsize=8.5, color=ENCRE2)
    ax = axes[2]
    ax.axvline(0, color="#777777", lw=1, zorder=1)
    y = np.arange(8)[::-1]
    for c, couleur, dec in (("populisme", BLEU, 0.16), ("complot", ORANGE, -0.16)):
        _points(ax, y + dec, t[t["critere"] == c].set_index("pays").loc[pays], couleur, nom(c, langue), ("requis", "requis_bas", "requis_haut"))
    ax.set_yticks(y, [nom(p, langue) for p in pays])
    ax.grid(axis="y", visible=False)
    ax.axvspan(0, 0.5, color=GRIS, alpha=0.18, lw=0, zorder=0)
    ax.set_xlim(-0.7, 0.5)
    ax.text(0.485, 7.55, "implausible" if en else "peu plausible", ha="right", va="center", fontsize=8.5, color=ENCRE2, style="italic")
    ax.set_ylim(-0.5, 7.9)
    _axe(ax, langue)
    ax.set_xlabel("effect of other trust on the attitude (standardised)" if en else "effet du reste de la confiance sur l'attitude (standardisé)", fontsize=9)
    ax.set_title("Effect that B requires" if en else "Effet que B exige", loc="left", fontsize=11)
    ax.legend(fontsize=8.5, loc="lower left", bbox_to_anchor=(0, -0.42), ncols=2)
    return _finir(fig, langue, "Two causal stories fit the same correlations; only France clearly rules one out, for conspiracies" if en else
                  "Deux histoires causales donnent les mêmes corrélations ; seule la France en exclut une, pour les complots",
                  "Right: how other trust would have to act on the attitude if social media had no direct link; bars are 95% bootstrap intervals" if en else
                  "À droite : l'effet que le reste de la confiance devrait avoir si les réseaux n'avaient aucun lien direct ; traits : intervalles à 95 %")


FIGURES = {"signe": (signe, "figure1_sign", "07_signe"), "placebos": (placebos, "figure2_placebos", "08_objets_de_confiance"),
           "ecarts": (ecarts, "figure3_contrasts", "14_ecarts"), "courbe": (courbe, "figure4_specifications", "15_specifications"),
           "mondes": (mondes, "figureS1_two_worlds", "16_deux_mondes"), "decomposition": (decomposition, "figureS2_decomposition", None),
           "produits": (produits, "figureS3_interactions", None)}


def tout(langues=("en", "fr")) -> None:
    viz.style()
    for langue in langues:
        SORTIES[langue].mkdir(parents=True, exist_ok=True)
        for f, anglais, francais in FIGURES.values():
            fichier = anglais if langue == "en" else francais
            if fichier:
                fig = f(langue)
                fig.savefig(SORTIES[langue] / f"{fichier}.png", dpi=220 if langue == "en" else 160)
                plt.close(fig)


if __name__ == "__main__":
    tout()
