def comeca_nao_branco(texto):
    i = 0
    while i < len(texto) and texto[i] in (' ', '\t', '\n'):
        i += 1
    return texto[i:]

def limpa_brancos(texto):
    return comeca_nao_branco(comeca_nao_branco(texto)[::-1])[::-1]

texto = input("Entre com uma palavra ou frase com caracteres brancos no início e no final: ")
print()
print("Resultado:")
print("A frase limpa fica:", limpa_brancos(texto))
