"""Charge robot.py, le script de l'apprenti, pour les tests. Fichier fourni : ne pas modifier."""
import importlib
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent


def charger():
    """Rend le module robot, relu à chaque appel (le fichier a pu changer)."""
    if str(PROJECT) not in sys.path:
        sys.path.insert(0, str(PROJECT))
    if "robot" in sys.modules:
        return importlib.reload(sys.modules["robot"])
    return importlib.import_module("robot")
