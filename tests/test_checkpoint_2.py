"""Checkpoint 2 : la carte de personnage (étape 3). Fichier fourni : ne pas modifier."""


def test_card_shows_name_and_class(run_script):
    out = run_script("character_card.py", "Zelda\nmage\n17\n")
    assert "Nom : Zelda" in out
    assert "Classe : mage" in out


def test_card_computes_age_in_ten_years(run_script):
    out = run_script("character_card.py", "Zelda\nmage\n17\n")
    assert "Âge : 17 ans" in out
    assert "Dans 10 ans : 27 ans" in out


def test_card_name_is_capitalised(run_script):
    out = run_script("character_card.py", "zelda\nmage\n17\n")
    assert "Nom : Zelda" in out


def test_card_age_is_computed_not_written(run_script):
    out = run_script("character_card.py", "Link\nguerrier\n40\n")
    assert "Dans 10 ans : 50 ans" in out
