"""Checkpoint 7 : comptes.py, le pont depuis comptes.sh (étape 5). Fichier fourni : ne pas modifier."""
import getpass


def test_usage_without_argument(run_script):
    out = run_script("comptes.py", code=1)
    assert out.startswith("Usage"), "sans compte, le script affiche l'usage et s'arrête (code 1)"


def test_missing_account(run_script):
    out = run_script("comptes.py", args=("compte-absent-m23",))
    assert "compte-absent-m23 : absent" in out


def test_existing_account(run_script):
    moi = getpass.getuser()
    out = run_script("comptes.py", args=(moi,))
    assert f"{moi} : existe" in out, "le compte de la session doit exister"
