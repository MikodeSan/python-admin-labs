# leap_year.py : dire si une année est bissextile
# Règle : une année est bissextile si elle est divisible par 400, ou si elle est divisible
# par 4 sans l'être par 100. Compléter les ___ (fiche, E2.2 ; notions R12 et R13).

annee = int(input("Année : "))

if ___:                                   # 1. divisible par 400
    print(f"{annee} est bissextile")
elif ___:                                 # 2. divisible par 100 (et pas par 400)
    print(f"{annee} n'est pas bissextile")
elif ___:                                 # 3. divisible par 4 (et pas par 100)
    print(f"{annee} est bissextile")
else:                                     # 4. tous les autres cas
    print(f"{annee} n'est pas bissextile")
