def vogais_em_asteriscos(texto):
    vogais = 'aeiouAEIOU'
    resposta = []
    for c in texto:
        if c in vogais:
            resposta.append('*')
        else:
            resposta.append(c)
    return ''.join(resposta)

texto = input("Entre com uma palavra ou frase, sem acentos ou cedilha: ")
print()
print("Resultado:")
print("A string termina assim:", vogais_em_asteriscos(texto))