from collections import Counter

texte = "Python est un langage simple, lisible et puissant."
compteur = Counter(c for c in texte.lower() if c.isalpha())
max_val = max(compteur.values())

for lettre, nb in compteur.most_common():
    barre = "■" * round((nb / max_val) * 40)
    print(f"{lettre} | {barre:<40} ({nb})")