import time

a = int(input("ile sekund odliczac: "))

while (a>0):
    print("zostalo " + str(a) + " s")
    time.sleep(1)
    a -=1

print("koniec czasu!")
