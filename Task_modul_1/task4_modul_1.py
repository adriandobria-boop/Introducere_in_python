# Verificarea numelor utilizatorilor


def numar_vocale(nume):
    """Returneaza numarul de vocale (mari și mici) din numele primit."""
    vocale = ["A", "E", "I", "O", "U", "a", "e", "i", "o", "u"]
    contor = 0
    for caracter in nume:
        if caracter in vocale:
            contor += 1
    return contor


while True:
    nume_client = input("Introduceti numele clientului: ")
    vocale_gasite = numar_vocale(nume_client)

    if vocale_gasite == 0:
        print(f"Numele „{nume_client}” nu contine nici o vocala. Programul se opreste.")
        break

    print(f"Numele „{nume_client}” contine {vocale_gasite} vocale.")
    continue
