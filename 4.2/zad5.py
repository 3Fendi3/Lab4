import random

liczby = list(range(1,50))
wynik = random.sample(liczby, 6)
wynik.sort()

print("wylosowane liczby: " + str(wynik))
