def potega(a, n):
    if (n==0):
        return 1
    else:
        return a*potega(a, n-1)

a = float(input("podaj liczbe a: "))
n = int(input("podaj stopien n: "))

if (n<0):
    print("stopien musi byc wiekszy lub rowny 0")
else:
    print(str(a) + " do potegi " + str(n) + " = " + str(potega(a, n)))
