def quadrados(n):
    if n == 0:
        return []
    else:
        return quadrados(n - 1) + [n**2]

n = int(input("Quantidade desejada dos primeiros quadrados naturais: "))
print("")
print("Resultado: ")
print(f"Os primeiros {n} quadrados são {quadrados(n)}")
