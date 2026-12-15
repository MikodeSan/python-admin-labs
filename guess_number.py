# guess_number.py : deviner le nombre choisi au hasard par l'ordinateur
# Compléter les ___ (fiche, E4.2 ; notions R13, R15 et R16).
import random

secret = ___                              # 1. un entier au hasard entre 1 et 100
essais = 0
proposition = 0                           # 0 n'est jamais le secret : la boucle démarre

print("J'ai choisi un nombre entre 1 et 100.")
while ___:                                # 2. tant que la proposition n'est pas le secret
    proposition = int(input("Proposition : "))
    essais = ___                          # 3. un essai de plus
    if ___:                               # 4. trop petit
        print("Trop petit")
    elif ___:                             # 5. trop grand
        print("Trop grand")

print(f"Trouvé en {essais} essais !")
