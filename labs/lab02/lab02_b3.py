def media(a,b,c):
    return (a+b+c)/3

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
print(f"A média de {a}, {b} e {c} é {media(a, b, c)}")