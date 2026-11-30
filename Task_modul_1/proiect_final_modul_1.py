# Proiect final: Analiza datelor despre clienti si achizitii


def determina_status(suma_totala, numar_achizitii):
    """Returneaza statutul utilizatorului: VIP sau STANDARD."""
    if suma_totala > 100000 and numar_achizitii > 10:
        return "VIP"
    return "STANDARD"


def formateaza(suma):
    """Formateaza o suma in stil romanesc: 51.300,00"""
    return f"{suma:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


# 1. Introducerea si validarea numelui si prenumelui
while True:
    nume_complet = input("Introduceti numele si prenumele utilizatorului: ").strip()
    if " " in nume_complet:
        cuvinte = nume_complet.split()
        nume = cuvinte[0]
        prenume = " ".join(cuvinte[1:])
        break
    print("Numele nu a fost introdus corect. Introduceti numele si prenumele (cel putin doua cuvinte).")

# 2. Numarul de achizitii (trebuie sa fie pozitiv)
while True:
    numar_achizitii = int(input("Introduceti numarul de achizitii din ultimul an: "))
    if numar_achizitii > 0:
        break
    print("Numarul de achizitii trebuie sa fie un numar pozitiv.")

# 3. Introducerea sumelor, suma totala si numararea achizitiilor peste 10.000 lei
suma_totala = 0
achizitii_mari = 0
for i in range(1, numar_achizitii + 1):
    suma = float(input(f"Introduceti suma pentru achizitia {i}: "))
    suma_totala += suma
    if suma > 10000:
        achizitii_mari += 1

# 4. Statutul utilizatorului si reducerea
status = determina_status(suma_totala, numar_achizitii)
if status == "VIP":
    reducere = 0.10
else:
    reducere = 0.05

print(f"\nStimate {nume}, ati cheltuit in total {formateaza(suma_totala)} lei, "
      f"dintre care {achizitii_mari} achizitii au fost peste 10.000 de lei. "
      f"Utilizatorul {nume_complet} are statut de utilizator {status}.")

# 5. Pretul cu reducere pentru o noua achizitie
pret = float(input(f"\nStimate {nume}, introduceti pretul articolului pe care doriti sa-l cumparati: "))
pret_cu_reducere = pret - pret * reducere
print(f"Pretul articolului cu reducere ({int(reducere * 100)}%) este: {formateaza(pret_cu_reducere)} lei.")
