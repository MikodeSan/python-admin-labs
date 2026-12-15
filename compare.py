# compare.py : compare les stratégies du robot sur les 100 secrets possibles
# Compléter les ___ (fiche, étape 5 ; notion R20).
from robot import strategie_dichotomie, strategie_naive

total_naive = 0
pire_naive = 0
total_dicho = 0
pire_dicho = 0
for secret in range(1, 101):
    n = strategie_naive(secret)
    d = ___                                     # 1. les essais de la dichotomie pour ce secret
    total_naive = total_naive + n
    total_dicho = ___                           # 2. cumuler les essais de la dichotomie
    if n > pire_naive:
        pire_naive = n
    if ___:                                     # 3. un pire cas plus grand pour la dichotomie
        pire_dicho = d

print(f"Naïve : moyenne {total_naive / 100} essais, pire cas {pire_naive}")
print(f"Dichotomie : moyenne {___} essais, pire cas {pire_dicho}")   # 4. la moyenne
