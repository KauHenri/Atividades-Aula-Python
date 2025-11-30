def coleta_dados():
    pessoas = {}
    while True:
        nome = input("Digite o nome (ou 'sair' para finalizar): ")
        if nome.lower() == 'sair':
            break
        try:
            idade = int(input(f"Digite a idade de {nome}: "))
            pessoas[nome] = idade
        except ValueError:
            print("Por favor, insira uma idade válida.")
    return pessoas

def filtra_maiores_de_idade(pessoas):
    return {nome: idade for nome, idade in pessoas.items() if idade > 18}

pessoas = coleta_dados()
maiores_de_idade = filtra_maiores_de_idade(pessoas)

print()
print("Resultado:")
print("Todas as pessoas:")
print(pessoas)
print()
print("Pessoas com mais de 18 anos:")
print(maiores_de_idade)
