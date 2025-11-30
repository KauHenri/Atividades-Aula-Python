A = float(input("Informe o lado A do triângulo: "))
B = float(input("Informe o lado B do triângulo: "))
C = float(input("Informe o lado C do triângulo: "))

print("")
print("Resultado:")

if A + B > C and A + C > B and B + C > A:
    if A == B == C:
        print("Triângulo equilátero")
    elif A == B or A == C or B == C:
        print("Triângulo isósceles")
    else:
        print("Triângulo escaleno")