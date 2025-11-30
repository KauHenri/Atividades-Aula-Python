def num_it(n):
    if n == 1:
        return 0
    elif n % 2 == 0:
        return 1 + num_it(n // 2)
    else:
        return 1 + num_it(3 * n + 1)

n = int(input("Informe o início da sequência de Collatz: "))
k = num_it(n)
print("")
print(f"Resultado: {k} aplicações")
