import unidecode

def reverte(texto):
    return texto[::-1]

def soLetrasNumerosMaiusculas(texto):
    texto_limpo = ''.join(c for c in unidecode.unidecode(texto).upper() if c.isalnum())
    return texto_limpo

def ehPalindromo(texto):
    texto_limpo = soLetrasNumerosMaiusculas(texto)
    return texto_limpo == reverte(texto_limpo)

texto = input("Entre com uma palavra ou frase: ")
print()
print("Resultado:")
if ehPalindromo(texto):
    print("A mensagem é um palíndromo!")
else:
    print("Não é um palíndromo.")
