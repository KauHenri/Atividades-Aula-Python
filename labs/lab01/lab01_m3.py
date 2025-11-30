while True:
    num = int(input("Informe o número inteiro não negativo para o cálculo do fatorial: "))
    if num < 0:
        print("Número inválido.")
    else:
        print("")
        print("Resultado:")
        i = 1
        fat = 1
        while i <= num:
            fat *= i
            i += 1
        print(f"{num}! = {fat}")
        break