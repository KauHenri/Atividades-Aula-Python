from math import cos, pi

def graus_para_radianos(graus):
    return graus * (pi / 180)

def calcular_alturas(hipotenusa, angulo_graus):
    angulo_rad = graus_para_radianos(angulo_graus)
    alturaCO = hipotenusa * cos(angulo_rad)
    alturaCA = hipotenusa * cos(pi / 2 - angulo_rad)
    alturaH = (alturaCO * alturaCA) / hipotenusa
    return alturaCO, alturaCA, alturaH

def altura_maxima(alturas):
    return max(alturas)

hipotenusa = float(input("Informe o tamanho da hipotenusa: "))
angulo_graus = float(input("Informe o ângulo (em graus) entre a hipotenusa e o cateto 1: "))

alturas = calcular_alturas(hipotenusa, angulo_graus)

altura_max = altura_maxima(alturas)

print("")
print("Resultado:")
print(f"O triangulo retângulo de hipotenusa {hipotenusa} e ângulo {angulo_graus}° tem as seguintes alturas:")
print(f"- {alturas[2]:.2f} com base na hipotenusa.")
print(f"- {alturas[0]:.2f} com base no cateto 2.")
print(f"- {alturas[1]:.2f} com base no cateto 1.")
print(f"A altura máxima é {altura_max:.2f}.")