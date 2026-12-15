"""Checkpoint 6 : devine le nombre, while et random (étape 4). Fichier fourni : ne pas modifier."""
import re


def _essais(out: str) -> int:
    trouve = re.search(r"Trouvé en (\d+) essais", out)
    assert trouve, "la dernière ligne doit être « Trouvé en N essais ! »"
    return int(trouve.group(1))


def test_guess_counting_up(run_script):
    propositions = "".join(f"{n}\n" for n in range(1, 101))
    out = run_script("guess_number.py", propositions)
    essais = _essais(out)
    assert 1 <= essais <= 100, "le secret doit être entre 1 et 100"
    assert out.count("Trop petit") == essais - 1, "chaque proposition trop petite dit « Trop petit »"
    assert "Trop grand" not in out


def test_guess_counting_down(run_script):
    propositions = "".join(f"{n}\n" for n in range(100, 0, -1))
    out = run_script("guess_number.py", propositions)
    essais = _essais(out)
    assert out.count("Trop grand") == essais - 1, "chaque proposition trop grande dit « Trop grand »"
    assert "Trop petit" not in out


def test_secret_changes(run_script):
    propositions = "".join(f"{n}\n" for n in range(1, 101))
    secrets = {_essais(run_script("guess_number.py", propositions)) for _ in range(5)}
    assert len(secrets) > 1, "le secret doit être tiré au hasard à chaque partie (R16)"
