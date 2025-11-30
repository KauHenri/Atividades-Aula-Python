def soma_divisores(n, i=1):
    if i == n:
        return 0
    elif n % i == 0:
        return i + soma_divisores(n, i + 1)
    else:
        return soma_divisores(n, i + 1)

def num_perf(n):
    return soma_divisores(n) == n

n = int(input("Qual o número para teste: "))
print("")
print("Resultado: ")
if num_perf(n):
    print(f"O número {n} é perfeito.")
else:
    print(f"O número {n} NÃO é perfeito.")
