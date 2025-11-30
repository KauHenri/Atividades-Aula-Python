dia = int(input("Informe o dia: "))
mes = int(input("Informe o mês: "))
ano = int(input("Informe o ano: "))

digitos = ano % 100 
resto19 = digitos % 19

if resto19 > 9:
    resto19 = resto19 - 19

resto30 = (resto19 * 11) % 30

if ano < 2001 and ano > 1900:
    resto30 = (resto30 - 4) % 30
elif ano > 2000 and ano < 2101:
    resto30 = (resto30 - 8) % 30

soma = resto30 + dia + mes

if mes == 1 or mes == 2:
    soma += 2

print("\nLua nova - 0, 1, 29 \nCrescente - de 2 a 6 \nQuarto crescente - 7 e 8 \nCrescente gibosa - de 9 a 13 \nCheia - de 14 a 16 \nMinguante gibosa - de 17 a 21 \nQuarto minguante - 22 e 23 \nMinguante - de 24 a 28\n")

print(f"O dia lunar é: {soma}")

if soma == 0 or soma == 1 or soma == 29:
    print("Lua nova")
elif soma >= 2 and soma <= 6:
    print("Crescente")
elif soma == 7 or soma == 8:
    print("Quarto crescente")
elif soma >= 9 and soma <= 13:
    print("Crescente gibosa")
elif soma >= 14 and soma <= 16:
    print("Cheia")
elif soma >= 17 and soma <= 21:
    print("Minguante gibosa")
elif soma == 22 or soma == 23:
    print("Quarto minguante")
elif soma >= 24 and soma <= 28:
    print("Minguante")