"""Chemins, sources et choix d'analyse. Tout ce qui se discute est ici, avec sa raison."""

from __future__ import annotations

from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
RAW, INTERIM, PROCESSED = (RACINE / "data" / d for d in ("raw", "interim", "processed"))
REPORTS = RACINE / "reports"
FIGURES = REPORTS / "figures"
GRAINE = 20260101

# --- Sources -------------------------------------------------------------------------------
FACEBOOK = "https://raw.githubusercontent.com/chrishwiggins/facebook-deactivation-welfare/ab7ab39509086bc846c3ccf16fd98c7e85fa969f/data/{nom}.csv"
ZENODO = "https://zenodo.org/api/records/{fiche}"
ENQUETES = {"France": 12706958, "Espagne": 12706315, "Pologne": 20560547, "Brésil": 20559913,
            "Argentine": 20557661}
REPLICATION = 20772797          # Italie, Grèce, Espagne 2022 : voir docs/protocole.md, déposé avant l'analyse
FICHIERS_REPLICATION = {"Italie": "ita", "Grèce": "grc", "Espagne 2022": "esp"}
REDDIT = 16109520
FICHIERS_REDDIT = ["pre_survey_anon", "post_surveys_anon", "discussions_anon"]
VPARTY = "https://raw.githubusercontent.com/vdeminstitute/vdemdata/f4dd26922e658442524dfd954bf14f7ebe622d5d/data/vparty.RData"
INTERNET = "https://ourworldindata.org/grapher/share-of-individuals-using-the-internet.csv"
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

# --- Expérience « quitter Facebook » (Allcott, Braghieri, Eichmeyer et Gentzkow, 2018) -------
# L'offre de 102 dollars a été tirée au sort pour tous, mais elle ne pouvait faire partir que ceux qui
# demandaient 102 dollars ou moins. Les autres l'ont refusée ou l'auraient refusée ; le fichier les range
# avec ceux qui sont restés sur Facebook : les garder dans la comparaison la fausse.
PRIX_MAXIMAL = 102
CAMP = {"Democrat (Strongly Democratic)": -3, "Democrat (Weakly Democratic)": -2,
        "Independent (Lean toward the Democratic Party)": -1, "Independent": 0,
        "Independent (Lean toward the Republican Party)": 1, "Republican (Weakly Republican)": 2,
        "Republican (Strongly Republican)": 3}
SUIVI = {"Not at all closely": 1, "Somewhat closely": 2, "Rather closely": 3, "Very closely": 4}
EVOLUTION = {"A lot less": -2, "A little less": -1, "Same": 0, "A little more": 1, "A lot more": 2}
SUJETS = ["trade", "race", "metoo", "kavanaugh", "immigration", "mueller", "gun", "media", "trump"]
QUESTIONS_ACTU = range(5, 20)
CONSENSUS = 0.80               # part des réponses assurées qui doivent concorder pour fixer un corrigé
MINUTES_MAX = 24 * 60

# Critères de jugement : clé -> (libellé, famille). L'ordre est celui de la figure.
CRITERES = {
    "minutes": ("Minutes par jour sur Facebook", "usage"),
    "suit_politique": ("Suit la politique", "information"),
    "suit_trump": ("Suit l'actualité de Trump", "information"),
    "actu_assurance": ("Ose répondre au quiz d'actualité", "information"),
    "actu_score": ("Score au quiz d'actualité", "information"),
    "vote": ("A voté", "vote"),
    "democrate": ("A voté démocrate", "vote"),
    "republicain": ("A voté républicain", "vote"),
    "conviction": ("Position de vote, de 0 à 100", "vote"),
    "polar_sujets": ("Écart entre camps sur neuf sujets", "opinions"),
    "polar_affective": ("Préfère son camp à l'autre", "opinions"),
    "note_trump": ("Note donnée à Trump", "opinions"),
}

# --- Enquêtes UNED de 2023 ---------------------------------------------------------------------
RESEAUX = "Q15_119"            # confiance dans les réseaux sociaux, de 0 à 10
CONFIANCES = {"Q15_111": "Parlement", "Q15_112": "Justice", "Q15_113": "Police", "Q15_114": "Responsables politiques",
              "Q15_115": "Partis politiques", "Q15_116": "Union européenne", "Q15_117": "Scientifiques",
              "Q15_118": "Médias traditionnels", "Q15_119": "Réseaux sociaux"}
COMPLOT = ["Q9_61", "Q9_62"]
ACCORD = [f"Q11_{i}" for i in range(75, 82)]     # sept phrases modérées et pluralistes, à l'opposé des phrases
                                                 # populistes : y dire oui aussi trahit une façon de répondre
POPULISME = ["Q11_68", "Q11_71", "Q11_72", "Q11_74"]
AKKERMAN = [f"Q12_{i}" for i in range(92, 100)]   # huit phrases que le codebook attribue à Akkerman et al. (2014) :
                                                  # une seconde échelle de populisme, analysée après coup
# Premier tour de 2022 : candidat -> bloc. Les blocs suivent la grille du ministère de l'Intérieur
# de façon simplifiée ; « autre » rassemble les scores trop faibles pour être lus à part.
VOTE_2022 = {1: "abstention", 2: "Macron", 3: "Le Pen", 4: "Mélenchon", 5: "Zemmour", 6: "Pécresse", 7: "Jadot",
             8: "autre", 9: "autre", 10: "autre", 11: "autre", 12: "autre", 13: "autre", 14: None, 15: None}
RESULTAT_2022 = {"Macron": 27.85, "Le Pen": 23.15, "Mélenchon": 21.95, "Zemmour": 7.07, "Pécresse": 4.78,
                 "Jadot": 4.63}   # % des suffrages exprimés, 1er tour, Conseil constitutionnel
NIVEAUX = {"aucune (0)": (0, 0), "faible (1-3)": (1, 3), "moyenne (4-6)": (4, 6), "forte (7-10)": (7, 10)}

# --- Expérience Reddit (Oswald, Schulz et Lorenz-Spreen, 2024) -----------------------------------
MIN_GROUPE = 10                # réponses nécessaires pour parler de l'opinion d'un groupe

# --- Pays ----------------------------------------------------------------------------------------
PAYS_DEPUIS = 1990
SEUIL_POPULISTE = 0.7          # score V-Party au-dessus duquel un parti est compté comme populiste
VOIX_CODEES_MIN = 50           # part des voix décrite par les experts, en % ; en dessous, scrutin écarté
LISTE_SANS_NOTE_MAX = 20       # un scrutin dont une liste de plus de 20 % n'a pas de note est écarté :
                               # les coalitions n'en ont pas, et la Hongrie de 2006 serait notée sans le Fidesz
AVANCE = 5                     # années : internet futur, qui ne peut pas agir sur le scrutin présent
OCCIDENT = 5                   # code V-Dem « Europe de l'Ouest et Amérique du Nord »
