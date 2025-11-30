peso = float(input("Digite seu peso (em kg): "))
altura = float(input("Digite sua altura (em metros): "))

imc = peso / (altura ** 2)
print(f"Seu IMC é {imc:.2f}")

if imc > 30:
    print("Atenção! Índice indica obesidade.")
elif imc < 16.4:
    print("Atenção! Índice indica magreza.")