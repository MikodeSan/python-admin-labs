"""Checkpoint 3 : etat.py, le pont depuis etat.sh (étape 4). Fichier fourni : ne pas modifier."""
import re


def test_etat_prints_four_labelled_lines(run_script):
    lines = run_script("etat.py").strip().splitlines()
    assert [line.split(" : ")[0] for line in lines] == ["Machine", "Date", "Utilisateur", "Système"]


def test_etat_date_format(run_script):
    line = run_script("etat.py").splitlines()[1]
    assert re.fullmatch(r"Date : \d{2}/\d{2}/\d{4} \d{2}:\d{2}", line)
