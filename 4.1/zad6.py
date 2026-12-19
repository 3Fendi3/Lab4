def pole_trojkata(a, b, c):
    if (a<=0 or b<=0 or c<=0):
        print("boki musza byc wieksze od 0")
        return None
    if (a+b<=c or a+c<=b or b+c<=a):
        print("z takich bokow nie da sie zrobic trojkata")
        return None
    s = (a+b+c)/2
    pole = (s*(s-a)*(s-b)*(s-c))**0.5
    return pole

try:
    a = float(input("podaj bok a: "))
    b = float(input("podaj bok b: "))
    c = float(input("podaj bok c: "))
    p = pole_trojkata(a, b, c)
    if (p!=None):
        print("pole trojkata: " + str(round(p,2)))
except ValueError:
    print("to nie jest liczba!")
