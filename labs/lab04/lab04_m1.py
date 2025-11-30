def soma_digitos(n):
    if n == 0:
        return 0
    else:
        return (n % 10) + soma_digitos(n // 10)

def conta_digitos(n):
    if n == 0:
        return 0
    else:
        return 1 + conta_digitos(n // 10)

def media_digitos(n):
    return soma_digitos(n) / conta_digitos(n)

n = int(input("Informe um número natural: "))
print("")
print("Resultado: ")
print(f"A média dos seus dígitos é {media_digitos(n)}")
