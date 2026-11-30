# Validarea comenzii
 
while True:
    # 1. Numarul de produse (Intre 1 și 50)
    numar_produse = int(input("Introduceti numarul de produse din comanda: "))
    if numar_produse < 1 or numar_produse > 50:
        print("Eroare: Numar de produse invalid.")
        continue
 
    # 2. Pretul comenzii (mai mare decat 0)
    pret = float(input("Introduceti pretul comenzii: "))
    if pret <= 0:
        print("Eroare: Pretul trebuie sa fie mai mare decat 0.")
        continue
 
    # 3. Statusul platii
    status_plata = input("Introduceti statusul platii (platit / neplatit / in asteptare): ").strip().lower()
    if status_plata == "platit":
        print(f"Numar de produse: {numar_produse}, pret: {pret}, status plata: {status_plata}")
        break
    elif status_plata == "neplatit" or status_plata == "in asteptare":
        print("Comanda nu este platita, nu poate fi procesata.")
        continue
    else:
        print("Eroare: Status de plata necunoscut.")
        continue