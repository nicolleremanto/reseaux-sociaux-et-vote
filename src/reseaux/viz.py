"""Les figures du rapport. Le titre énonce la conclusion, le sous-titre la mesure."""

from __future__ import annotations

import textwrap

import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.ticker
import numpy as np
import pandas as pd

from . import analyse, config, litterature

BLEU, ORANGE, VERT, JAUNE, ROSE = "#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"
GRIS, ENCRE, ENCRE2 = "#b8b8b8", "#191919", "#666666"
ALLCOTT = "Données : Allcott, Braghieri, Eichmeyer et Gentzkow (2020). Calculs de l'auteur."
UNED = "Données : enquêtes UNED 2023 (Zenodo). Calculs de l'auteur."
REDDIT = "Données : Oswald, Schulz et Lorenz-Spreen (2024), Zenodo. Calculs de l'auteur."
VPARTY = "Données : V-Party (V-Dem) et Union internationale des télécommunications, via Our World in Data. Calculs de l'auteur."


def _virgule(formateur):
    if getattr(formateur, "virgule", False):
        return formateur

    def avec_virgule(self, x, pos=None):
        return formateur(self, x, pos).replace(".", ",")
    avec_virgule.virgule = True
    return avec_virgule


def style() -> None:
    # Virgule décimale sur les axes, sans dépendre d'une locale française installée.
    mpl.ticker.ScalarFormatter.__call__ = _virgule(mpl.ticker.ScalarFormatter.__call__)
    mpl.rcParams.update({
        "figure.dpi": 110, "savefig.dpi": 160, "savefig.bbox": "tight", "font.size": 10,
        "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#cccccc",
        "axes.grid": True, "axes.axisbelow": True, "grid.color": "#ececec", "grid.linewidth": 0.8,
        "xtick.color": ENCRE2, "ytick.color": ENCRE2, "text.color": ENCRE,
        "axes.labelcolor": ENCRE2, "legend.frameon": False, "figure.facecolor": "white"})


def _fr(x: float, d: int = 1) -> str:
    return f"{x:.{d}f}".replace(".", ",").replace("-", "−")


def _habiller(fig, titre: str, sous_titre: str, source: str) -> None:
    """Titre, sous-titre et source placés en points : ils ne chevauchent jamais les axes."""
    largeur = int(fig.get_figwidth() * 13.5)
    haut = fig.get_figheight() * 72
    sous = textwrap.wrap(sous_titre, largeur)
    if len(sous) > 1 and len(sous[-1]) < 0.35 * largeur:      # pas de mot isolé sur la dernière ligne
        sous = textwrap.wrap(sous_titre, int(0.8 * largeur))
    y = haut + 14 * len(sous) + 12
    fig.text(0.01, y / haut, titre, fontsize=13, fontweight="bold", va="bottom")
    fig.text(0.01, (y - 5) / haut, "\n".join(sous), fontsize=9.5, color=ENCRE2, va="top")
    fig.text(0.01, -10 / haut, source, fontsize=7.5, color="#888888", va="top")


def _signe(x: float, d: int = 1) -> str:
    return ("+" if round(x, d) > 0 else "") + _fr(x + 0.0, d)


def _foret(ax, y, t, couleur, etiquette=None, colonnes=("effet", "bas", "haut"), d=1, texte=True, marge=0.09):
    """Effets et intervalles à 95 % ; le trait vertical à 0 signifie « aucun effet »."""
    e, bas, haut = (t[c].to_numpy(float) for c in colonnes)
    ax.hlines(y, bas, haut, color=couleur, lw=2)
    ax.scatter(e, y, s=46, color=couleur, edgecolor="white", zorder=3, label=etiquette)
    if texte:
        for v, h, yy in zip(e, np.where(np.isnan(haut), e, haut), y):
            if np.isnan(v):
                continue
            large = marge * np.ptp(ax.get_xlim())
            h = 0.0 if -large < h < 0 else h      # ne pas écrire sur le trait du zéro
            ax.annotate(_signe(v, d), (h, yy), xytext=(6, 0), textcoords="offset points", va="center", fontsize=8.5, color=ENCRE)


def _lignes(ax, y, noms):
    ax.axvline(0, color=ENCRE2, lw=1, zorder=0)
    ax.set_yticks(y, noms, color=ENCRE)
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="y", visible=False)


# --- 1. L'expérience Facebook ------------------------------------------------------------------------
FAMILLES = {"information": BLEU, "vote": ORANGE, "opinions": VERT}


def effets_facebook(e: pd.DataFrame):
    e = e[e["famille"] != "usage"].reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(9, 5), layout="constrained")
    ax.set_xlim(-0.36, 0.36)
    y = np.arange(len(e))[::-1]
    for f, c in FAMILLES.items():
        k = (e["famille"] == f).to_numpy()
        _foret(ax, y[k], e[k], c, f, ("effet_et", "bas_et", "haut_et"), 2)
    _lignes(ax, y, [n + ("  *" if q < 0.05 else "") for n, q in zip(e["libelle"], e["q"])])
    ax.set(xlabel="effet de quatre semaines sans Facebook (en écarts-types)", xlim=(-0.36, 0.36))
    ax.legend(loc="lower right")
    _habiller(fig, "Sans Facebook, on suit moins la politique ; le vote ne bouge pas de façon visible",
              f"{int(e['n'].max())} Américains tirés au sort, automne 2018 ; traits : intervalles à 95 % ; "
              "* : reste net après correction pour onze tests", ALLCOTT)
    return fig


def vote_en_points(t: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(9.5, 5.9), layout="constrained")
    ax.set_xlim(-7, 7)
    y = np.arange(len(t))[::-1]
    for k, c, mot in ((t["ici"].to_numpy(bool), BLEU, "notre calcul"), (~t["ici"].to_numpy(bool), GRIS, "études publiées")):
        _foret(ax, y[k], t[k], c, mot)
    for r, yy in zip(t.itertuples(), y):
        if np.isnan(r.effet):
            ax.annotate("pas plus de ±1,6", (r.haut, yy), xytext=(6, 0), textcoords="offset points", va="center", fontsize=8.5)
    _lignes(ax, y, [f"{a}\n{b}" for a, b in zip(t["etude"], t["issue"])])
    ax.tick_params(axis="y", labelsize=8.5)
    ax.set(xlabel="effet, en points de pourcentage", xlim=(-7, 7))
    ax.legend(loc="upper right")
    _habiller(fig, "Sur le vote, des effets petits, dont un seul indice sérieux d'influence sur le choix",
              "Traits : intervalles à 95 %, sauf Twitter 2016, à 90 % et sans tirage au sort. L'écart Trump − Biden compte double : "
              "un électeur qui change de camp le déplace de deux voix", "Sources : docs/sources.md ; données d'Allcott et al. (2020). Calculs de l'auteur.")
    return fig


def puissance(t: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(7.5, 3.8), layout="constrained")
    ax.plot(t["effet_reel"], 100 * t["part_detectee"], color=BLEU, lw=2, marker="o", ms=8, mec="white")
    for r in t.itertuples():
        ax.annotate(f"{100 * r.part_detectee:.0f} %", (r.effet_reel, 100 * r.part_detectee), xytext=(-6, 7),
                    textcoords="offset points", ha="right", fontsize=9)
    ax.set(xlabel="effet réel sur le vote démocrate (points)", ylabel="simulations où on le voit (%)", ylim=(0, 108), xlim=(-0.6, 8.4))
    _habiller(fig, "Un effet de deux points, qui peut faire basculer une élection, resterait invisible ici",
              f"Tirage au sort rejoué {int(t['simulations'].iloc[0])} fois pour chaque effet introduit, avec l'effectif et le modèle réels", ALLCOTT)
    return fig


def croyance(fb: pd.DataFrame, e: pd.DataFrame):
    s = analyse.retenus(fb)["croit_polarise"].dropna()
    part = 100 * s.round().value_counts(normalize=True).reindex(range(11), fill_value=0)
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 3.6), layout="constrained", width_ratios=[1.2, 1])
    a.bar(part.index, part, color=[ORANGE if i > 5 else GRIS for i in part.index], width=0.8)
    a.set_xticks([0, 5, 10], ["0\npas du tout", "5", "10\nénormément"])
    a.set_ylabel("participants (%)")
    a.grid(axis="x", visible=False)
    a.set_title("« Facebook rend les gens plus polarisés »", loc="left", fontsize=10.5)
    k = e[e["critere"].isin(["polar_sujets", "polar_affective"])]
    _foret(b, np.array([1, 0]), k, BLEU, None, ("effet_et", "bas_et", "haut_et"), 2)
    _lignes(b, [1, 0], ["écart sur\nles sujets", "préférence\npour son camp"])
    b.set(xlim=(-0.5, 0.5), ylim=(-0.6, 1.6), xlabel="effet de l'arrêt (en écarts-types)")
    b.set_title("ce que l'arrêt a changé", loc="left", fontsize=10.5)
    _habiller(fig, "Presque tout le monde croit que Facebook polarise ; quatre semaines sans lui changent peu",
              "À gauche, l'opinion des participants. À droite, l'effet mesuré sur eux-mêmes, avec son intervalle à 95 %", ALLCOTT)
    return fig


THEMES = ["connaissance de l'actualité", "distinguer le vrai du faux", "participation politique", "polarisation affective",
          "polarisation sur les sujets", "hostilité envers l'autre groupe"]


def publiees():
    t = litterature.EFFETS.assign(rang=lambda d: d["issue"].map(THEMES.index)).sort_values("rang", kind="stable").reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(9, 6.6), layout="constrained")
    y = -(np.arange(len(t)) + 1.25 * t["rang"].to_numpy())
    ax.set_xlim(-0.55, 0.55)
    _foret(ax, y, t, BLEU, d=2)
    for rang, theme in enumerate(THEMES):
        haut = y[(t["rang"] == rang).to_numpy()].max()
        ax.annotate(theme, (0, haut + 0.95), xycoords=("axes fraction", "data"), xytext=(-6, 0), textcoords="offset points",
                    ha="right", va="center", fontweight="bold", fontsize=9.5, annotation_clip=False)
    vide = t["effet"].isna().to_numpy()
    ax.annotate("pas plus de ±0,04", (0.04, y[vide][0]), xytext=(6, 0), textcoords="offset points", va="center", fontsize=8.5)
    _lignes(ax, y, t["etude"])
    ax.set(xlabel="effet de l'arrêt de la plateforme (en écarts-types)", ylim=(y.min() - 0.7, 1.6))
    _habiller(fig, "Résultat le mieux répété : sans Facebook, on connaît moins bien l'actualité",
              "Expériences publiées où des volontaires ferment leur compte ; traits : intervalles à 95 %, quand l'article les donne",
              "Sources : docs/sources.md.")
    return fig


# --- 2. Les sondages ------------------------------------------------------------------------------------
def vote_france(t: pd.DataFrame):
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.6), layout="constrained", sharey=True)
    niveaux = list(config.NIVEAUX)
    for ax, (bloc, c) in zip(axes, zip(("Macron", "droite radicale", "Mélenchon"), (JAUNE, BLEU, ORANGE))):
        g = t[t["bloc"] == bloc].set_index("niveau").loc[niveaux]
        x = np.arange(len(niveaux))
        ax.vlines(x, g["bas"], g["haut"], color=c, lw=2)
        ax.scatter(x, g["part"], s=60, color=c, edgecolor="white", zorder=3)
        for i, v in zip(x, g["part"]):
            ax.annotate(f"{v:.0f}", (i, v), xytext=(7, 0), textcoords="offset points", va="center", fontsize=9)
        ax.set_xticks(x, [n.replace(" (", "\n(") for n in niveaux], fontsize=8.5)
        ax.set_title({"droite radicale": "Le Pen ou Zemmour"}.get(bloc, bloc), loc="left", fontsize=11)
        ax.set(ylim=(0, 55), xlim=(-0.4, 3.6))
        ax.grid(axis="x", visible=False)
    axes[0].set_ylabel("vote déclaré, 1er tour 2022 (%)")
    axes[1].set_xlabel("confiance dans les réseaux sociaux (0 à 10)")
    _habiller(fig, "En France, la confiance dans les réseaux sociaux ne prédit pas, seule, un vote radical",
              f"{int(t.groupby('niveau')['n'].first().sum())} votants déclarés, enquête de 2023 ; traits : intervalles à 95 %", UNED)
    return fig


def inversion(liens: pd.DataFrame):
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 3.9), layout="constrained", sharey=True)
    pays = ["France", "Espagne", "Brésil", "Pologne", "Argentine"]
    for ax, (critere, titre) in zip(axes, (("complot", "croire aux complots"), ("populisme", "attitudes populistes"))):
        for spec, c, dec, mot in ((analyse.SPECIFICATIONS[1], GRIS, 0.15, "à âge, genre et études égaux"),
                                  (analyse.SPECIFICATIONS[2], BLEU, -0.15, "et à confiance égale dans les institutions")):
            ax.set_xlim(-0.8, 1.6)
            g = liens[(liens["critere"] == critere) & (liens["specification"] == spec)].set_index("pays").loc[pays]
            _foret(ax, np.arange(5)[::-1] + dec, g, c, mot, d=2, marge=0.16)
        _lignes(ax, np.arange(5)[::-1], pays)
        ax.set_title(titre, loc="left", fontsize=11)
        ax.set(xlabel="écart entre une confiance de 0 et de 10 (en écarts-types)", xlim=(-0.8, 1.6))
    fig.legend(*axes[0].get_legend_handles_labels(), loc="outside lower right", ncols=2, fontsize=9)
    _habiller(fig, "Le lien apparaît, ou change de sens, quand on compare à confiance égale dans les institutions",
              "Lien entre la confiance dans les réseaux sociaux et deux attitudes, dans cinq enquêtes de 2023 ; traits : intervalles à 95 %", UNED)
    return fig


def objets(t: pd.DataFrame):
    g = t.pivot(index="objet", columns="pays", values="effet")
    g = g.loc[g.mean(axis=1).sort_values().index]
    fig, ax = plt.subplots(figsize=(8.5, 4.2), layout="constrained")
    for i, (nom, l) in enumerate(g.iterrows()):
        c = BLEU if nom == "Réseaux sociaux" else GRIS
        ax.hlines(i, l.min(), l.max(), color="#dddddd", lw=2.5, zorder=1)
        ax.scatter(l, [i] * len(l), s=40, color=c, edgecolor="white", zorder=3)
        ax.scatter([l.mean()], [i], marker="|", s=220, color=ENCRE, lw=2, zorder=4)
    ax.annotate("France", (g.loc["Réseaux sociaux", "France"], len(g) - 1), xytext=(0, -13), textcoords="offset points", ha="center", fontsize=8.5)
    _lignes(ax, range(len(g)), g.index)
    ax.set_xlabel("lien avec la croyance aux complots, à confiance égale dans tout le reste (en écarts-types)")
    _habiller(fig, "Les réseaux sociaux sont l'objet de confiance le plus lié aux complots, surtout en France",
              "Un point par pays, un trait noir pour la moyenne. À droite de zéro : plus on fait confiance, plus on croit aux complots", UNED)
    return fig


# --- 3. Qui parle ----------------------------------------------------------------------------------------
def concentration(part: pd.DataFrame):
    c = analyse.concentration(part)
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 3.9), layout="constrained")
    a.plot([0, 100], [0, 100], color=GRIS, lw=1.5)
    a.plot(c["part_personnes"], c["part_messages"], color=BLEU, lw=2)
    dix = analyse.part_du_sommet(part, 10)
    a.scatter([10], [dix], s=60, color=BLEU, edgecolor="white", zorder=3)
    a.annotate(f"10 % des inscrits\nécrivent {dix:.0f} % des messages", (10, dix), xytext=(46, 14), textcoords="data",
               fontsize=9, arrowprops={"arrowstyle": "-", "color": ENCRE2, "lw": 0.8})
    a.annotate("si tous écrivaient autant", (62, 60), xytext=(-4, -26), textcoords="offset points", color=ENCRE2, fontsize=9)
    a.set(xlabel="inscrits, du plus au moins bavard (%)", ylabel="messages écrits (%)", xlim=(0, 100), ylim=(0, 102))
    a.set_title("discussions politiques sur Reddit, 2024", loc="left", fontsize=10.5)
    k = litterature.CONCENTRATION
    noms = [*k["etude"], "Messages politiques, Reddit 2024"]
    v = [*k["part_exposition"], analyse.part_du_sommet(part, 1)]
    barres = b.barh(noms, v, color=[GRIS, GRIS, BLEU], height=0.6)
    b.bar_label(barres, labels=[f"{x:.0f} %" for x in v], padding=4, fontsize=9)
    b.invert_yaxis()
    b.set(xlim=(0, 100), xlabel="part du total due au 1 % le plus actif ou exposé (%)")
    b.grid(axis="y", visible=False)
    b.tick_params(axis="y", length=0, labelcolor=ENCRE)
    b.set_title("et ailleurs", loc="left", fontsize=10.5)
    _habiller(fig, "Une minorité parle, et une minorité encore plus petite reçoit la désinformation",
              f"À gauche et en bleu : {len(analyse.inscrits(part))} volontaires américains. En gris : études publiées sur ce que voient les utilisateurs",
              REDDIT + " Études : docs/sources.md.")
    return fig


def parleurs(t: pd.DataFrame):
    t = t.sort_values("effet", ascending=False)
    fig, ax = plt.subplots(figsize=(8, 3.8), layout="constrained")
    y = np.arange(len(t))[::-1]
    _foret(ax, y, t, BLEU, d=2)
    _lignes(ax, y, t["libelle"])
    ax.set(xlabel="écart entre ceux qui écrivent et les silencieux (en écarts-types)", xlim=(-0.5, 0.5))
    _habiller(fig, "Dans ce groupe, ceux qui écrivent ne sont pas visiblement plus extrêmes que les autres",
              f"{int(t['n'].max())} volontaires inscrits à des forums politiques créés pour l'étude ; traits : intervalles à 95 %", REDDIT)
    return fig


def perception(g: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(5.8, 5), layout="constrained")
    ax.plot([1, 6], [1, 6], color=GRIS, lw=1.5)
    ax.annotate("perception exacte", (1.15, 1.15), xytext=(10, -4), textcoords="offset points", ha="left", color=ENCRE2, fontsize=9)
    ax.scatter(g["reel"], g["percu"], s=36, color=BLEU, edgecolor="white", alpha=0.85)
    ax.set(xlabel="opinion moyenne réelle du groupe (1 : contre, 6 : pour)", ylabel="opinion moyenne prêtée au groupe", xlim=(1, 6), ylim=(1, 6), aspect="equal")
    _habiller(fig, "Les membres devinent bien ce que pense leur groupe",
              f"{len(g)} couples groupe et sujet, dans les forums créés pour l'étude", REDDIT)
    return fig


# --- 4. Les pays -------------------------------------------------------------------------------------------
def tendances(scr: pd.DataFrame):
    t = scr.assign(periode=scr["annee"] // 5 * 5).groupby("periode")[["internet", "score"]].mean()
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.3), layout="constrained")
    for ax, (c, titre, haut) in zip(axes, (("internet", "accès à internet (% des habitants)", 100), ("score", "score populiste moyen des voix (0 à 100)", 60))):
        ax.plot(t.index + 2, t[c], color=BLEU, lw=2, marker="o", ms=7, mec="white")
        for i in (0, -1):
            ax.annotate(_fr(t[c].iloc[i], 0), (t.index[i] + 2, t[c].iloc[i]), xytext=(0, 8), textcoords="offset points", ha="center", fontsize=9)
        ax.set_title(titre, loc="left", fontsize=10.5)
        ax.set(ylim=(0, haut))
        ax.grid(axis="x", visible=False)
    _habiller(fig, "Internet et le vote populiste ont monté ensemble, ce qui ne prouve rien",
              f"{len(scr)} élections dans {scr['code'].nunique()} pays, moyennes par période de cinq ans", VPARTY)
    return fig


def pays(t: pd.DataFrame, variantes: pd.DataFrame):
    temoin = variantes[variantes["variante"].str.startswith("témoin")]
    fig, ax = plt.subplots(figsize=(8.5, 3.6), layout="constrained")
    noms = ["comparer tout avec tout", "à année égale", "chaque pays avec lui-même", "chaque pays avec lui-même, à année égale"]
    _foret(ax, np.arange(5)[:0:-1], t[t["critere"] == "score"], BLEU)
    _foret(ax, np.array([0]), temoin, GRIS)
    _lignes(ax, range(5), ["témoin : l'internet de cinq ans plus tard", *noms[::-1]])
    ax.set(xlabel="points de score populiste pour 10 points d'accès à internet en plus", xlim=(-3, 2))
    _habiller(fig, "Internet nourrit-il le populisme ? La réponse dépend du calcul",
              f"{int(t['n'].iloc[0])} élections, {int(t['pays'].iloc[0])} pays, 1990-2019 ; seule la quatrième ligne neutralise à la fois "
              "les différences entre pays et la tendance mondiale ; traits : intervalles à 95 %", VPARTY)
    return fig


def tout() -> dict:
    from .pipeline import charger_tout

    style()
    d = charger_tout()
    fb, enq, part, avis, scr = (d[k] for k in ("facebook", "enquetes", "participants", "avis", "scrutins"))
    lire = lambda n: pd.read_csv(config.PROCESSED / f"{n}.csv")
    e = analyse.effets_facebook(fb)
    figures = {
        "01_effets_facebook": effets_facebook(e), "02_vote": vote_en_points(analyse.vote_en_points(fb)),
        "03_puissance": puissance(lire("injection")), "04_croyance": croyance(fb, e), "05_etudes_publiees": publiees(),
        "06_vote_france": vote_france(analyse.vote_selon_confiance(enq)),
        "07_inversion": inversion(pd.concat([analyse.liens_confiance(enq, c) for c in ("complot", "populisme")])),
        "08_objets_de_confiance": objets(analyse.tous_les_objets(enq)), "09_concentration": concentration(part),
        "10_parleurs": parleurs(analyse.parleurs(part)), "11_perception": perception(analyse.perception(avis)),
        "12_tendances": tendances(scr), "13_pays": pays(analyse.effet_internet(scr), lire("sensibilite_pays")),
    }
    config.FIGURES.mkdir(parents=True, exist_ok=True)
    for nom, f in figures.items():
        f.savefig(config.FIGURES / f"{nom}.png")
        plt.close(f)
    return figures
