def contar_frutas(nome_arquivo):
    contagem_frutas = {}
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                fruta = linha.strip().lower()  
                if fruta: 
                    if fruta in contagem_frutas:
                        contagem_frutas[fruta] += 1
                    else:
                        contagem_frutas[fruta] = 1
    except FileNotFoundError:
        print(f"Erro: O arquivo '{nome_arquivo}' não foi encontrado.")
    return contagem_frutas

nome_arquivo = 'frutas.txt'
resultado = contar_frutas(nome_arquivo)

print("Contagem de cada fruta:")
print(resultado)
