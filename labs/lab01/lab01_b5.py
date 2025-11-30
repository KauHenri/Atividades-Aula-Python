escolha = input("Deseja converter de Celsius ou Fahrenheit? (C/F): ")
if escolha == "C":
    celsius = float(input("Digite a temperatura em °C: "))
    fahrenheit = celsius * 9 / 5 + 32
    print("")
    print("Resultado:")
    print(f"A temperatura em Fahrenheit é {fahrenheit:.2f}")
elif escolha == "F":
    fahrenheit = float(input("Digite a temperatura em °F: "))
    celsius = (fahrenheit - 32) * 5 / 9
    print("")
    print("Resultado:")
    print(f"A temperatura em Celsius é {celsius:.2f}")