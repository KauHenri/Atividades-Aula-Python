nota = float(input("Digite sua nota (entre 0 e 100): "))
print("")
print("Resultado:")

if nota >= 90:
    conceito = "A"
elif nota >= 75 and nota < 90:
    conceito = "B"
elif nota >= 60 and nota < 75:
    conceito = "C"
elif nota >= 40 and nota < 60:
    conceito = "D"
else:
    conceito = "F"

print(f"A nota {nota} traduz-se para o conceito '{conceito}'")