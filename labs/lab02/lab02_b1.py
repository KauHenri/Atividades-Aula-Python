def soma(a, b, c):
    return a + b + c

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
print(f"A soma de {a}, {b} e {c} é {soma(a, b, c)}")