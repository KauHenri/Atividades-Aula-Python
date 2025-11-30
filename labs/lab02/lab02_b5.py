def maximo(a,b,c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c

def recebeInteiro(msg):
    while True:
        ans = input(msg)
        try:
            return int(ans)
        except ValueError:
            print("Não entendi, insira um número inteiro.")

a = recebeInteiro("Informe o primeiro número: ")
b = recebeInteiro("Informe o segundo número: ")
c = recebeInteiro("Informe o terceiro número: ")

print("")
print("Resultado:")
print(f"O máximo de {a}, {b} e {c} é {maximo(a, b, c)}")
