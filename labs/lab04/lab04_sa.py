def comb(n, k):
    if k == 0 or k == n:
        return 1
    elif k == 1:
        return n
    else:
        return comb(n - 1, k - 1) * n // k

n = int(input("Informe quantidade total de elementos: "))
k = int(input("Informe quantidade de elementos a escolher: "))
print("")
print("Resultado: ")
print(f"De um total de {n} e escolhendo de {k} em {k}, temos {comb(n, k)} possibilidades diferentes.")
