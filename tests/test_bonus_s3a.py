"""Bonus de la séance 3a : ignorés (skipped) tant qu'ils ne sont pas commencés. Fichier fourni : ne pas modifier."""
from pathlib import Path

import pytest

from tests._robot import PROJECT, charger


def test_b1_ratio_un_demi_egale_dichotomie():
    robot = charger()
    if not hasattr(robot, "strategie_ratio"):
        pytest.skip("bonus B1 non commencé")
    for secret in range(1, 101):
        assert robot.strategie_ratio(secret, 0.5) == robot.strategie_dichotomie(secret)


def test_b1_ratio_nombre_d_or():
    robot = charger()
    if not hasattr(robot, "strategie_ratio"):
        pytest.skip("bonus B1 non commencé")
    pire = max(robot.strategie_ratio(s, 0.618) for s in range(1, 101))
    assert pire == 8, f"pire cas au ratio 0.618 : {pire} (8 attendu)"


def test_b2_duel(run_script):
    duel = PROJECT / "duel.py"
    code = [l.split("#")[0] for l in duel.read_text(encoding="utf-8").splitlines()] if duel.exists() else ["___"]
    if any("___" in l for l in code):
        pytest.skip("bonus B2 non commencé")
    propositions = "".join(f"{n}\n" for n in range(1, 101)) * 3
    out = run_script("duel.py", propositions)
    assert out.count("Score : Joueur 1") == 3, "trois manches, un score après chacune"
    assert "gagne le duel" in out


def test_b3_strategie_perso():
    robot = charger()
    if not hasattr(robot, "strategie_perso"):
        pytest.skip("bonus B3 non commencé")
    for secret in range(1, 101):
        essais = robot.strategie_perso(secret)
        assert isinstance(essais, int) and essais >= 1, f"secret {secret} : rendre un nombre d'essais"
