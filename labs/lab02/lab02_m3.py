def recebeInteiro(msg):
    while True:
        ans = input(msg)
        try:
            return int(ans)
        except ValueError:
            print("Não entendi, insira um número inteiro.")

def mdc(a, b):
    while a != b:
        if a > b:
            a = a - b
        else:
            b = b - a
    return a

num1 = recebeInteiro("Informe o primeiro número inteiro positivo: ")
num2 = recebeInteiro("Informe o segundo número inteiro positivo: ")
resultado = mdc(num1, num2)

print("")
print("Resultado:")
print(f"O MDC de {num1} e {num2} é: {resultado}")