"""Checkpoint 9 : la stratégie par dichotomie (étape 4). Fichier fourni : ne pas modifier."""
from tests._robot import charger


def test_dichotomie_trouve_toujours_en_7_essais_au_plus():
    robot = charger()
    for secret in range(1, 101):
        essais = robot.strategie_dichotomie(secret)
        assert 1 <= essais <= 7, f"secret {secret} : {essais} essais (7 au plus attendus)"


def test_dichotomie_commence_au_milieu():
    robot = charger()
    trouves_du_premier_coup = [s for s in range(1, 101) if robot.strategie_dichotomie(s) == 1]
    assert trouves_du_premier_coup in ([50], [51]), "le premier essai doit être le milieu, 50 (ou 51)"
