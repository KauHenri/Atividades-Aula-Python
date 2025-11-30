def ler_produtos(nome_arquivo):
    produtos = {}
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                try:
                    nome, preco = linha.strip().split(',')
                    produtos[nome] = float(preco)
                except ValueError:
                    print(f"Erro ao processar a linha: {linha.strip()}")
    except FileNotFoundError:
        print(f"Erro: O arquivo '{nome_arquivo}' não foi encontrado.")
    return produtos

def calcular_total(produtos):
    return sum(produtos.values())

nome_arquivo = 'produtos.txt'

produtos = ler_produtos(nome_arquivo)

if produtos:
    print("Produtos e seus preços:")
    print(produtos)
    print()
    total = calcular_total(produtos)
    print(f"Total gasto com os produtos: {total}")
