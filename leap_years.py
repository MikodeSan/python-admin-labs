# leap_years.py : lister et compter les années bissextiles entre deux années
# Compléter les ___ (fiche, E3.2 ; notions R12 et R14).

debut = int(input("Première année : "))
fin = int(input("Dernière année : "))

nombre = 0                                # compteur, à 0 avant la boucle
for annee in range(___):                  # 1. de debut à fin, fin comprise
    if ___:                               # 2. bissextile : la règle en une seule condition (and, or)
        print(annee)
        nombre = ___                      # 3. une année bissextile de plus

print(f"{nombre} années bissextiles de {debut} à {fin}")
