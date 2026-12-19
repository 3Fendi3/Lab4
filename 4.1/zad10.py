def wspolne(a, b):
    return list(set(a) & set(b))

print(wspolne([1, 2, 3, 4, 5], [4, 5, 6, 7]))
print(wspolne("python", "kotlin"))
print(wspolne((10, 20, 30), [30, 40, 10]))
