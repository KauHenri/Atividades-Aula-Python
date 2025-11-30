def prim_alg(n):
    if n < 10:
        return n
    else:
        return prim_alg(n // 10)

n = int(input("Digite um número natural: "))
print("")
print("Resultado: ")
print(f"O primeiro algarismo é {prim_alg(n)}")