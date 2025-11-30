def maiusculas(s):
    resposta = ""
    for c in s:
        if ord("a") <= ord(c) <= ord("z"):
            resposta += chr(ord(c) - ord("a") + ord("A"))
        else:
            resposta += c
    return resposta

def minusculas(s):
    resposta = ""
    for c in s:
        if ord("A") <= ord(c) <= ord("Z"):
            resposta += chr(ord(c) - ord("A") + ord("a"))
        else:
            resposta += c
    return resposta

texto = input("Entre com uma palavra ou frase, sem acentos ou cedilha: ")

print()
print("Resultado:")
print("A frase em maiúsculas fica:", maiusculas(texto))
print("A frase em minúsculas fica:", minusculas(texto))