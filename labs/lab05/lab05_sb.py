import unidecode

def soLetrasNumerosEspacosSemDiacriticos(texto):
    texto_sem_diacriticos = unidecode.unidecode(texto)
    return ''.join(c.upper() if c.isalnum() or c == ' ' else '' for c in texto_sem_diacriticos)

def cifraCesar(mensagem, deslocamento):
    nova_mensagem = ""
    for c in mensagem:
        if c.isalpha():
            nova_mensagem += chr((ord(c) - 65 + deslocamento + 1) % 26 + 65)
        elif c.isdigit():
            nova_mensagem += chr((ord(c) - 48 + deslocamento + 1) % 10 + 48)
        else:
            nova_mensagem += c
    return nova_mensagem

texto = input("Entre com uma frase: ")
deslocamento = int(input("Valor do deslocamento (inteiro positivo ou negativo, max.abs.5): "))
texto_limpo = soLetrasNumerosEspacosSemDiacriticos(texto)
print()
print("Resultado:")
print("A mensagem:", texto_limpo)
print("Foi criptografada como:", cifraCesar(texto_limpo, deslocamento))
