# duel.py : bonus B2, le nombre mystère à deux joueurs, avec un score
# Compléter les ___ (fiche, bonus B2 ; notions R18 et R19).
import random


def tour(nom, secret):
    """Un joueur propose un nombre ; rend True s'il a trouvé le secret."""
    proposition = int(input(f"{nom}, proposition : "))
    if proposition < secret:
        print(___)                              # 1. le message « trop petit »
    elif proposition > secret:
        print("Trop grand")
    else:
        print(f"{nom} a trouvé {secret} !")
        return ___                              # 2. il a trouvé
    return False


def manche(joueur_1, joueur_2):
    """Les deux joueurs proposent chacun leur tour sur le même secret ; rend le nom du gagnant."""
    secret = random.randint(1, 100)
    while True:
        if tour(joueur_1, secret):
            return joueur_1
        if ___:                                 # 3. le tour du joueur 2
            return joueur_2


score_1 = 0
score_2 = 0
for numero in range(1, 4):
    print(f"Manche {numero}")
    gagnant = manche("Joueur 1", "Joueur 2")
    if gagnant == "Joueur 1":
        score_1 = score_1 + 1
    else:
        score_2 = ___                           # 4. un point de plus
    print(f"Score : Joueur 1 {score_1} - Joueur 2 {score_2}")

if ___:                                         # 5. le joueur 1 a plus de points
    print("Joueur 1 gagne le duel")
else:
    print("Joueur 2 gagne le duel")
