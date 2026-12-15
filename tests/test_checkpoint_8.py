"""Checkpoint 8 : le meneur de jeu et la stratégie naïve (étape 3). Fichier fourni : ne pas modifier."""
from tests._robot import charger


def test_repondre_trois_cas():
    robot = charger()
    assert robot.repondre(50, 10) == "trop petit"
    assert robot.repondre(50, 90) == "trop grand"
    assert robot.repondre(50, 50) == "trouvé"


def test_repondre_rend_sans_afficher(capsys):
    robot = charger()
    resultat = robot.repondre(7, 3)
    assert capsys.readouterr().out == "", "repondre doit rendre (return) sa réponse, pas l'afficher (R18)"
    assert resultat == "trop petit"


def test_naive_compte_les_essais():
    robot = charger()
    assert robot.strategie_naive(1) == 1
    assert robot.strategie_naive(37) == 37
    assert robot.strategie_naive(100) == 100
