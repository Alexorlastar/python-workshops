def recherche_dichotomique(liste: list[int], cible: int) -> tuple[int, int]:
    gauche, droite = 0, len(liste) - 1
    etapes = 0

    while gauche <= droite:
        etapes += 1
        milieu = (gauche + droite) // 2
        if liste[milieu] == cible:
            return {"position": milieu, "nb étapes": etapes}
        if liste[milieu] < cible:
            gauche = milieu + 1
        else:
            droite = milieu - 1

    return {"position": -1, "nb étapes": etapes}


nombres = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print(recherche_dichotomique(nombres, 23))  # (5, 3)
print(recherche_dichotomique(nombres, 42))  # (-1, 4)