def ehPar(a):
    if a % 2 == 0:
        return True
    else:
        return False
    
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
if ehPar(a):
    print(f"{a} é par")
else:
    print(f"{a} é ímpar")

