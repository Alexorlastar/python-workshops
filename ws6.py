import threading

nombres = list(range(1, 1_000_001))
total = 0
sem = threading.Semaphore(1)


def ajouter_morceau(morceau: list[int]) -> None:
    global total
    somme_locale = sum(morceau)
    with sem:
        total += somme_locale


taille = len(nombres) // 4
threads = [
    threading.Thread(target=ajouter_morceau, args=(nombres[i : i + taille],))
    for i in range(0, len(nombres), taille)
]

for t in threads:
    t.start()
for t in threads:
    t.join()

print(f"Total : {total}")