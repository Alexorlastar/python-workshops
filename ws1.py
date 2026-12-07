import random

secret = random.randint(1, 100)
essais = 0

while True:
    saisie = input("Devine le nombre (1-100) : ")
    if not saisie.isdigit():
        continue

    choix = int(saisie)
    essais += 1

    if choix < secret:
        print("C'est plus !")
    elif choix > secret:
        print("C'est moins !")
    else:
        print(f"C'est gagné en {essais} essais !")
        break