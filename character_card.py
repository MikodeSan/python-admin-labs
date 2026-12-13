# character_card.py : la carte d'identité d'un personnage de jeu de rôle
# Compléter les ___ (fiche, E3.2 ; notion R9).

nom = input("Nom du personnage : ")
classe = input("Classe (mage, guerrier, voleur...) : ")
age = input("Âge : ")                 # attention : input() rend toujours du texte

nom = ___                             # 1. le nom avec une majuscule (R9)
age = ___                             # 2. l'âge converti en nombre entier

print(f"Nom : {nom}")
print(f"Classe : ___")                # 3. la classe
print(f"Âge : ___ ans")               # 4. l'âge
print(f"Dans 10 ans : ___ ans")       # 5. l'âge dans 10 ans, calculé
