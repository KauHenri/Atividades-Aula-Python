def dentroCirculo(x,y,r):
    if x**2 + y**2 <= r**2:
        return True
    else:
        return False

x = float(input("Informe x: "))
y = float(input("Informe y: "))
r = float(input("Informe r: "))

print("")
print("Resultado:")
if dentroCirculo(x,y,r):
    print(f"O ponto ({x},{y}) está dentro do círculo de raio {r} ou em sua circunferência")
else:
    print(f"O ponto ({x},{y}) está fora do círculo de raio {r}")
