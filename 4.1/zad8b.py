def maksimum(*args):
    najw = args[0]
    for a in args:
        print(a)
        if (a>najw):
            najw = a
    return najw

print("max: " + str(maksimum(4, 17, 2, 9)))
print("max: " + str(maksimum(3.5, -1, 8, 7.9, 0)))
