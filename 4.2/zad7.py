import datetime

miesiace = ["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca", "sierpnia", "wrzesnia", "pazdziernika", "listopada", "grudnia"]

dzis = datetime.date.today()
lab = datetime.date(2026, 12, 5)
kolokwium = datetime.date(2024, 12, 17)

print("dzisiaj jest " + str(dzis.day) + " " + miesiace[dzis.month-1] + " " + str(dzis.year))

a = (dzis-lab).days
print("od ostatnich laboratoriow (" + str(lab.day) + " " + miesiace[lab.month-1] + " " + str(lab.year) + ") minelo " + str(a) + " dni")

b = (kolokwium-dzis).days
if (b>0):
    print("do kolokwium (" + str(kolokwium.day) + " " + miesiace[kolokwium.month-1] + " " + str(kolokwium.year) + ") zostalo " + str(b) + " dni")
elif (b==0):
    print("kolokwium jest dzisiaj!")
else:
    print("kolokwium (" + str(kolokwium.day) + " " + miesiace[kolokwium.month-1] + " " + str(kolokwium.year) + ") bylo " + str(-b) + " dni temu")
