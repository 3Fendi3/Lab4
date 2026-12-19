import random

a = int(input("podaj poczatek przedzialu: "))
b = int(input("podaj koniec przedzialu: "))

if (a<=0 or b<a):
    print("przedzial musi byc dodatni i poczatek mniejszy od konca")
else:
    lista = []
    for i in range(10):
        lista.append(random.randint(a,b))
    krotka = tuple(lista)
    print(krotka)

    iloczyn = 1
    for x in krotka:
        iloczyn = iloczyn*x

    srednia = iloczyn**(1/len(krotka))
    print("srednia geometryczna: " + str(round(srednia,2)))
