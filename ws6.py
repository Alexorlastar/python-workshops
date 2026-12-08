import random
import threading

n = 4
nombres = [random.randint(1, 100) for _ in range(1_000_000)]
resultats: list[int] = []
sem = threading.Semaphore(1)


def ajouter_morceau(morceau: list[int]) -> None:
    somme_carres = sum(x * x for x in morceau)
    with sem:
        resultats.append(somme_carres)


q, r = divmod(len(nombres), n)
threads = [
    threading.Thread(
        target=ajouter_morceau,
        args=(nombres[i * q + min(i, r) : (i + 1) * q + min(i + 1, r)],),
    )
    for i in range(n)
]

for t in threads:
    t.start()
for t in threads:
    t.join()

print(f"Total : {sum(resultats)}")

# treading ne gagne pas de temps alors que multiprocessing divise le temps de calcul car le thread n'execute qu'un processus et python empêche le multithreading alors que le multi processing démarre plusieurs intérpréteur python