def separa(texto, caractere_separador=" "):
    return texto.split(caractere_separador)

def maiorPalavra(lista):
    return max(lista, key=len)

def menorPalavra(lista):
    return min(lista, key=len)

texto = input("Entre com palavras separadas por '|': \n")
lista_palavras = separa(texto, "|")
print()
print("Resultado:")
print("A maior palavra é:", maiorPalavra(lista_palavras))
print("A menor palavra é:", menorPalavra(lista_palavras))
