# etat.py : l'état de la machine en quatre lignes, traduction de etat.sh (TP 5 du M22)
# Compléter les ___ (fiche, E4.1 ; notion R10).
import getpass
import platform
from datetime import datetime

machine = platform.node()                      # etat.sh : serveur=$(hostname)
maintenant = datetime.now()                    # etat.sh : maintenant=$(date '+%d/%m/%Y %H:%M')
utilisateur = ___                              # etat.sh : whoami
systeme = ___                                  # etat.sh : uname -s

print(f"Machine : {machine}")
print(f"Date : {maintenant:%d/%m/%Y %H:%M}")
print(___)                                     # Utilisateur : ...
print(___)                                     # Système : ...
