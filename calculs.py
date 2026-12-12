def moyenne(valeurs):
    if len(valeurs) == 0:
        raise ValueError("moyenne() d'une liste vide")
    return sum(valeurs) / len(valeurs)
