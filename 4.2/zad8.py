import keyword

slowa = ["for", "print", "break", "done", "bad"]

for a in slowa:
    if (keyword.iskeyword(a)):
        print(a + " - jest slowem kluczowym")
    else:
        print(a + " - nie jest slowem kluczowym")
