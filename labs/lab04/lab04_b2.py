def div(m, n):
    if m < n:
        return 0
    else:
        return 1 + div(m - n, n)

m = int(input("Informe o dividendo: "))
n = int(input("Informe o divisor: "))
print("")
print("Resultado: ")
print(f"O resultado da divisão inteira de {m} por {n} é {div(m, n)}")
