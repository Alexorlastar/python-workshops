import random
import socket

cases = [f"{l}{c}" for l in "ABCDE" for c in "12345"]
bateaux = set(random.sample(cases, 3))

with socket.socket() as srv:
    srv.bind(("127.0.0.1", 6789))
    srv.listen(1)
    print("Serveur prêt sur 127.0.0.1:6789...")
    conn, _ = srv.accept()
    with conn:
        while bateaux:
            tir = conn.recv(1024).decode().strip().upper()
            if not tir:
                break
            if tir in bateaux:
                bateaux.remove(tir)
                rep = "GAGNE" if not bateaux else "TOUCHE"
            else:
                rep = "A L'EAU"
            conn.send(rep.encode())