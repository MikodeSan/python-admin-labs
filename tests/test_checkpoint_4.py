"""Checkpoint 4 : année bissextile, if / elif / else (étape 2). Fichier fourni : ne pas modifier."""
import pytest


@pytest.mark.parametrize(
    "annee, attendu",
    [
        ("2024", "2024 est bissextile"),
        ("2023", "2023 n'est pas bissextile"),
        ("1900", "1900 n'est pas bissextile"),
        ("2000", "2000 est bissextile"),
    ],
)
def test_leap_year(run_script, annee, attendu):
    out = run_script("leap_year.py", f"{annee}\n")
    assert attendu in out, f"pour {annee}, la sortie attendue est « {attendu} »"
