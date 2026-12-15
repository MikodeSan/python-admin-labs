# comptes.py : dire si chaque compte donné existe sur la machine, traduction de comptes.sh
# Usage : python comptes.py <compte> [<compte>...]
# Compléter les ___ (fiche, E5.1 ; notion R17).
import platform
import subprocess
import sys

if ___:                                   # 1. aucun compte donné (comptes.sh : [ $# -eq 0 ])
    print("Usage : python comptes.py <compte> [<compte>...]")
    sys.exit(1)                           # comptes.sh : exit 1

for compte in sys.argv[1:]:               # comptes.sh : for c in "$@"
    if platform.system() == "Windows":
        commande = ["net", "user", compte]          # Windows : net user <compte>
    else:
        commande = ["id", compte]                   # macOS et Linux : id <compte>
    resultat = subprocess.run(commande, capture_output=True)   # lance la commande, garde ce qu'elle affiche
    if ___:                               # 2. la commande a réussi (comptes.sh : if id "$c" ...)
        print(f"{compte} : existe")
    else:
        print(f"{compte} : absent")
