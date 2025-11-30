def coletar_dados_cidades():
    cidades = {}

    while True:
        nome_cidade = input("Digite o nome da cidade (ou 'sair' para finalizar): ")
        if nome_cidade.lower() == "sair":
            break

        try:
            populacao = int(input(f"Digite a população de {nome_cidade}: "))
            cidades[nome_cidade] = populacao
        except ValueError:
            print("Por favor, insira um número válido para a população.")

    return cidades

def exibir_cidades(cidades):
    print()
    print("Resultado:")
    print("Cidades e suas populações:")
    for cidade, populacao in cidades.items():
        print(f"- {cidade}: {populacao}")

cidades = coletar_dados_cidades()
exibir_cidades(cidades)
