def substitui_letras(texto, de, para):
    resposta = []
    for s in texto:
        if s.lower() == de.lower():
            resposta.append(para)
        else:
            resposta.append(s)
    return ''.join(resposta).upper()

texto = input("Entre com uma palavra ou frase: ")
de = input("Entre com a letra a ser substituída: ")
para = input("Entre com a letra que substitui: ")
print()
print("Resultado:")
print("Após substituição, fica:", substitui_letras(texto, de, para))