pos0 = float(input("Informe a posição inicial [m]: "))
v0 = float(input("Informe a velocidade inicial [m/s]: "))
a = float(input("Informe a aceleração [m/s²]: "))

def posicao(t, pos0, v0, a):
    return pos0 + v0 * t + 0.5 * a * t**2

print("")
print("Resultado:")

for t in range(11):
    pos = posicao(t, pos0, v0, a)
    print(f"Tempo: {t}s, Posição: {pos:.1f} m")