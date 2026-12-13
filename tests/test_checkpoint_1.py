"""Checkpoint 1 : le poste (étape 1). Fichier fourni : ne pas modifier."""
import sys


def test_python_is_recent_enough():
    version = sys.version.split()[0]
    assert sys.version_info >= (3, 13), f"Python {version} : installer 3.13 ou plus (R1)"


def test_running_inside_the_project_venv():
    assert sys.prefix != sys.base_prefix, "pytest tourne hors du venv : activer .venv (R2)"
