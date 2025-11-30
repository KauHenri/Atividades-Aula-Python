def separa(texto, caractere_separador=" "):
    partes = []
    palavra = ""
    for c in texto:
        if c == caractere_separador:
            partes.append(palavra)
            palavra = ""
        else:
            palavra += c
    partes.append(palavra)
    return partes

def junta(lista, aglutinador=", "):
    return aglutinador.join(lista)

texto = input("Entre com palavras separadas por '|': \n")
palavras = separa(texto, "|")
print()
print("Resultado:")
print("A lista de palavras fica:", palavras)
print("As palavras são:", junta(palavras))
