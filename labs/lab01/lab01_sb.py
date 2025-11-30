num = int(input("Informe um número inteiro para verificar se é perfeito: "))
print("")
print("Resultado:")

soma = 0
i = 1
while i < num:
    if num % i == 0:
        print(f"- Divisor: {i}")
        soma += i
    i += 1
if soma == num:
    print(f"O número {num} é perfeito, sendo igual à soma de seus divisores próprios!")	
else:
    print(f"O número {num} não é igual à soma de seus divisores próprios ({soma}).")