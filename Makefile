# Raccourcis du projet. « make » seul affiche l'aide.
.DEFAULT_GOAL := aide
.PHONY: aide installation pipeline rapide qualite figures tests rapport article

PYTHON ?= python
export PYTHONPATH := $(CURDIR)/src$(if $(PYTHONPATH),:$(PYTHONPATH))
PIPELINE := $(PYTHON) -m reseaux.pipeline

aide:                     ## affiche cette aide
	@grep -E '^[a-z-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
	 awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-12s\033[0m %s\n", $$1, $$2}'

installation:             ## installe les dépendances
	$(PYTHON) -m pip install -r requirements.txt

pipeline:                 ## chaîne complète, du téléchargement aux figures
	$(PIPELINE)

rapide:                   ## résultats et figures depuis les tables versionnées
	$(PIPELINE) --etapes qualite resultats figures

qualite:                  ## contrôles de qualité des tables
	$(PIPELINE) --etapes qualite

figures:                  ## régénère uniquement les figures
	$(PIPELINE) --etapes figures

tests:                    ## suite de tests
	$(PYTHON) -m pytest -q

article:                  ## tables, figures, texte et .docx de l'article (environ cinq minutes)
	OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 $(PYTHON) -m reseaux.article      # plus rapide sans fils concurrents
	$(PYTHON) -m reseaux.viz_article
	$(PYTHON) article/verifier_chiffres.py --ecrire
	cd article && for t in manuscript supplement; do pandoc $$t.md --citeproc --reference-doc=modeles/reference.docx -o $$t.docx; done

rapport:                  ## exécute le notebook de bout en bout
	jupyter nbconvert --to notebook --execute --inplace notebooks/rapport.ipynb \
	  --ExecutePreprocessor.timeout=900
