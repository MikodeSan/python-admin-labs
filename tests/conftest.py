"""Outils des checkpoints et journal des tests. Fichier fourni : ne pas modifier."""
import getpass
import hashlib
import os
import platform
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
JOURNAL = PROJECT / "trace" / "journal.txt"


@pytest.fixture
def run_script():
    """Lance un script du projet avec une entrée clavier simulée ; rend ce qu'il affiche."""

    def run(name: str, stdin: str = "", args: tuple = (), code: int = 0) -> str:
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        result = subprocess.run(
            [sys.executable, name, *args],
            cwd=PROJECT,
            input=stdin.encode("utf-8"),
            capture_output=True,
            env=env,
            timeout=10,
        )
        out = result.stdout.decode("utf-8")
        err = result.stderr.decode("utf-8")
        if code == 0:
            assert result.returncode == 0, f"{name} s'est arrêté sur une erreur (R6) :\n{err}"
        else:
            assert result.returncode == code, (
                f"{name} devait s'arrêter avec le code {code}, il a rendu {result.returncode} :\n{err}"
            )
        return out

    return run


def _poste() -> str:
    """Empreinte courte et anonyme du poste : ni nom de machine ni nom de compte en clair."""
    try:
        compte = getpass.getuser()
    except Exception:
        compte = ""
    return hashlib.sha256(f"{platform.node()}|{compte}".encode("utf-8")).hexdigest()[:8]


def pytest_terminal_summary(terminalreporter):
    """Ajoute une ligne à trace/journal.txt à chaque lancement de pytest : la preuve du travail."""
    stats = terminalreporter.stats
    passed = len([r for r in stats.get("passed", []) if getattr(r, "when", "call") == "call"])
    failed = len([r for r in stats.get("failed", []) if getattr(r, "when", "call") == "call"])
    ligne = (f"{datetime.now():%Y-%m-%d %H:%M:%S} ; poste {_poste()} ; {platform.system()} ; "
             f"Python {sys.version.split()[0]} ; {passed} passed ; {failed} failed\n")
    try:
        JOURNAL.parent.mkdir(exist_ok=True)
        with JOURNAL.open("a", encoding="utf-8") as f:
            f.write(ligne)
    except OSError:
        pass
