def separa(texto, caractere_separador=" "):
    return texto.split(caractere_separador)

def junta(lista, aglutinador=" "):
    return aglutinador.join(lista)

def soLetrasNumerosEspacos(texto):
    return ''.join(c for c in texto if c.isalnum() or c == ' ')

def trocaOrdemCadaDuasPalavras(lista):
    for i in range(1, len(lista), 2):
        lista[i - 1], lista[i] = lista[i], lista[i - 1]
    return lista

texto = input("Entre com uma frase: ")
texto_limpo = soLetrasNumerosEspacos(texto).upper()
lista = separa(texto_limpo)
frase_final = junta(trocaOrdemCadaDuasPalavras(lista))
print()
print("Resultado:")
print("A frase fica:", frase_final)
