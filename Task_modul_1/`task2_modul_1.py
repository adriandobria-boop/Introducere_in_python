 #Analiza avansată și filtrarea numărului de clienți săptămânal

# 1. Introducerea datelor
clienți_luni = int(input("Introduceți numărul de clienți de luni: "))
clienți_marți = int(input("Introduceți numărul de clienți de marți: "))
clienți_miercuri = int(input("Introduceți numărul de clienți de miercuri: "))
clienți_joi = int(input("Introduceți numărul de clienți de joi: "))
clienți_vineri = int(input("Introduceți numărul de clienți de vineri: "))
clienți_sâmbătă = int(input("Introduceți numărul de clienți de sâmbătă: "))
clienți_duminică = int(input("Introduceți numărul de clienți de duminică: "))

# 2-4. Calculul totalurilor
clienți_zile_lucrătoare = clienți_luni + clienți_marți + clienți_miercuri \
                           + clienți_joi + clienți_vineri
clienți_zile_weekend = clienți_sâmbătă + clienți_duminică
clienți_total = clienți_zile_lucrătoare + clienți_zile_weekend

print("\n--- Rezultate ---")
print("Numărul total de clienți pe săptămână:", clienți_total)
print("Numărul total de clienți în zilele lucrătoare (luni - vineri):", clienți_zile_lucrătoare)
print("Numărul total de clienți în weekend (sâmbătă și duminică):", clienți_zile_weekend)

# 5. Comparația duminică - sâmbătă (if pe o singură linie)
print("Duminică a fost o zi de vânzări mai bună decât sâmbătă") if clienți_duminică > clienți_sâmbătă \
else print("Sâmbătă a fost o zi de vânzări mai bună decât duminică, \
sau au fost înregistrați același număr de clienți")

# 6. Zile lucrătoare vs. weekend (if-else)
if clienți_zile_lucrătoare > clienți_zile_weekend:
    print("Zilele lucrătoare au avut mai mulți clienți decât weekendul")
else:
    print("Zilele lucrătoare nu au avut mai mulți clienți decât weekendul, sau au avut același număr de clienți")

# 7. Verificarea pragului de 100 de clienți în weekend (elif, and, or)
if clienți_sâmbătă > 100 and clienți_duminică > 100:
    print("Ambele zile de weekend au avut mai mult de 100 de clienți")
elif clienți_sâmbătă > 100 or clienți_duminică > 100:
    print("Doar o zi de weekend a avut mai mult de 100 de clienți")
else:
    print("Nici o zi de weekend nu a avut mai mult de 100 de clienți")
