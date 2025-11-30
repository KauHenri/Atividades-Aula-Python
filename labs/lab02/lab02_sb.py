from math import cos, sin, radians, degrees, acos, asin

def converteGR(graus):
    return radians(graus)

def converteRG(rad):
    return degrees(rad)

def leiCossenos(a, b, angulo_oposto_c):
    angulo_oposto_c = converteGR(angulo_oposto_c)
    return (a**2 + b**2 - 2*a*b*cos(angulo_oposto_c))**0.5

def leiSenos(a, angulo_oposto_a, angulo_oposto_x):
    angulo_oposto_a = converteGR(angulo_oposto_a)
    angulo_oposto_x = converteGR(angulo_oposto_x)
    return a * sin(angulo_oposto_x) / sin(angulo_oposto_a)

def leiSenos_angulo(x, y, angulo_oposto_x):
    angulo_oposto_x = converteGR(angulo_oposto_x)
    return converteRG(asin(y * sin(angulo_oposto_x) / x))

def terceiroAnguloGraus(theta, phi):
    return 180 - (theta + phi)

opcao = int(input("Escolha uma opção:\n1. Dois lados e o ângulo entre eles\n2. Dois ângulos e o lado entre eles\n"))

if opcao == 1:
    A = float(input("Informe o tamanho do lado A: "))
    B = float(input("Informe o tamanho do lado B: "))
    theta = float(input("Informe o ângulo A-B (em graus): "))
    
    C = leiCossenos(A, B, theta)
    
    angulo_A = leiSenos_angulo(C, A, theta)
    angulo_B = leiSenos_angulo(C, B, theta)
    
    print("")
    print("Resultado:")
    print("O triângulo tem:")
    print(f"- Lados A = {A:.2f}, B = {B:.2f}, C = {C:.2f}")
    print(f"Ângulos A-B = {theta:.2f}°, A-C = {angulo_B:.2f}°, B-C = {angulo_A:.2f}°.")

elif opcao == 2:
    angulo_AB = float(input("Informe o ângulo A-B (em graus): "))
    angulo_AC = float(input("Informe o ângulo A-C (em graus): "))
    A = float(input("Informe o tamanho do lado entre os ângulos A-B e A-C: "))
    
    angulo_BC = terceiroAnguloGraus(angulo_AB, angulo_AC)
    
    B = leiSenos(A, angulo_AB, angulo_BC)
    C = leiSenos(A, angulo_AC, angulo_BC)
    
    print("")
    print("Resultado:")
    print("O triângulo tem:")
    print(f"- Lados A = {A:.2f}, B = {B:.2f}, C = {C:.2f}")
    print(f"Ângulos A-B = {angulo_AB:.2f}°, A-C = {angulo_AC:.2f}°, B-C = {angulo_BC:.2f}°.")

else:
    print("Opção inválida.")