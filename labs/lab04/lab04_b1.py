def soma_nat(n):
    if n == 0:
        return 0
    else:
        return n + soma_nat(n - 1)

n = int(input("Informe até qual número natural você quer somar: "))
print("")
print("Resultado: ")
print(f"A soma dos números naturais até {n} é: {soma_nat(n)}")
