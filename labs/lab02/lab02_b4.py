def fatorial(a):
    if a == 0:
        return 1
    else:
        return a * fatorial(a - 1)
    
def recebeInteiro(msg):
    while True:
        ans = input(msg)
        try:
            return int(ans)
        except ValueError:
            print("Não entendi, insira um número inteiro.")

a = recebeInteiro("Informe um número: ")
print("")
print("Resultado:")
print(f"O fatorial de {a} é {fatorial(a)}")