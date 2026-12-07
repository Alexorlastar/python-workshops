import socket

with socket.socket() as cli:
    cli.connect(("127.0.0.1", 6789))
    while True:
        tir = input("Case (A1-E5) : ").strip().upper()
        cli.send(tir.encode())
        rep = cli.recv(1024).decode()
        print("Résultat :", rep)
        if rep == "GAGNE":
            break