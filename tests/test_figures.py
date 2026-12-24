from reseaux import analyse, viz


def test_figures_principales(jeu):
    viz.style()
    e = analyse.effets_facebook(jeu["facebook"])
    for f in (viz.effets_facebook(e), viz.croyance(jeu["facebook"], e), viz.vote_en_points(analyse.vote_en_points(jeu["facebook"])),
              viz.concentration(jeu["participants"]), viz.publiees(), viz.tendances(jeu["scrutins"])):
        f.canvas.draw()


def test_virgule_decimale():
    assert viz._fr(-1.25, 2) == "−1,25" and viz._signe(0.4) == "+0,4" and viz._signe(-0.0) == "0,0"
