def contar_frequencia_letras(palavra):
    frequencia = {}
    for letra in palavra:
        if letra in frequencia:
            frequencia[letra] += 1
        else:
            frequencia[letra] = 1
    return frequencia

palavra = input("Digite uma palavra: ").lower()
resultado = contar_frequencia_letras(palavra)

print()
print("Resultado:")
print("Frequência de cada letra:")
print(resultado)
