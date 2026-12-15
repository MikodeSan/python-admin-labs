"""Checkpoint 10 : comparer les stratégies (étape 5). Fichier fourni : ne pas modifier."""


def test_compare_naive(run_script):
    out = run_script("compare.py")
    assert "Naïve : moyenne 50.5 essais, pire cas 100" in out


def test_compare_dichotomie(run_script):
    out = run_script("compare.py")
    ligne = [l for l in out.splitlines() if l.startswith("Dichotomie")]
    assert ligne, "une ligne doit commencer par « Dichotomie »"
    assert "pire cas 7" in ligne[0]
    assert "moyenne 5.8" in ligne[0] or "moyenne 5.81" in ligne[0]
