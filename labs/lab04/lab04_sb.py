from sys import setrecursionlimit

def aproxPi(n):
    setrecursionlimit(max(5000, 0.9*n))
    if n == 0:
        return 4
    else:
        return aproxPi(n - 1) + 4 * ((-1)**n / (2 * n + 1))
     
n = int(input("Informe limite superior da série (inteiro): "))
print("")
print("Resultado: ")
print(f"Para n={n}, a aproximação de π obtida é {aproxPi(n)}")