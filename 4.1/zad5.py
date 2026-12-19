def bmi(waga, wzrost):
    wynik = waga/(wzrost*wzrost)
    print("twoje bmi: " + str(round(wynik,2)))
    if (wynik<18.5):
        print("niedowaga")
    elif (wynik<25):
        print("pozadana masa ciala")
    elif (wynik<30):
        print("nadwaga")
    elif (wynik<35):
        print("otylosc I stopnia")
    elif (wynik<40):
        print("otylosc II stopnia")
    else:
        print("otylosc III stopnia")
    return wynik

waga = float(input("podaj wage w kg: "))
wzrost = float(input("podaj wzrost w metrach: "))

a = bmi(waga, wzrost)
