"""Checkpoint 5 : compter les années bissextiles, for et range (étape 3). Fichier fourni : ne pas modifier."""


def _annees(out: str) -> list[str]:
    """Les années affichées : le dernier mot de chaque ligne, sauf la ligne du total."""
    lignes = out.strip().splitlines()[:-1]
    return [ligne.split()[-1] for ligne in lignes if ligne.split()]


def test_leap_years_from_1990_to_2030(run_script):
    out = run_script("leap_years.py", "1990\n2030\n")
    annees = _annees(out)
    assert annees[:1] == ["1992"] and annees[-1:] == ["2028"], "la liste doit aller de 1992 à 2028"
    assert "10 années bissextiles de 1990 à 2030" in out


def test_last_year_is_included(run_script):
    out = run_script("leap_years.py", "1896\n1904\n")
    assert "1904" in _annees(out), "la dernière année doit être testée (fin comprise)"
    assert "2 années bissextiles de 1896 à 1904" in out, "1900 n'est pas bissextile"
