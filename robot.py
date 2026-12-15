# robot.py : un robot qui joue au nombre mystère (1 à 100), avec plusieurs stratégies
# Compléter les ___ (fiche, étapes 3 et 4 ; notions R18 et R19).


def repondre(secret, proposition):
    """Le meneur de jeu : rend "trop petit", "trop grand" ou "trouvé"."""
    if proposition < secret:
        return ___                              # 1. la réponse quand la proposition est trop petite
    elif ___:                                   # 2. la condition « trop grand »
        return "trop grand"
    else:
        return "trouvé"


def strategie_naive(secret):
    """Propose 1, puis 2, puis 3... ; rend le nombre d'essais."""
    essais = 0
    for proposition in range(1, 101):
        essais = essais + 1
        if ___ == "trouvé":                     # 3. demander au meneur de jeu (appel de fonction)
            return ___                          # 4. rendre le nombre d'essais
    return essais


def strategie_dichotomie(secret):
    """Propose toujours le milieu de ce qui reste possible ; rend le nombre d'essais."""
    bas = 1
    haut = 100
    essais = 0
    reponse = ""
    while reponse != "trouvé":
        proposition = ___                       # 5. le milieu de bas et haut (quotient entier)
        essais = essais + 1
        reponse = repondre(secret, proposition)
        if reponse == "trop petit":
            bas = ___                           # 6. le secret est au-dessus de la proposition
        elif reponse == "trop grand":
            haut = ___                          # 7. le secret est en dessous
    return essais
