def ler_vendas(arquivo):
    vendas = {}
    try:
        with open(arquivo, 'r', encoding='utf-8') as file:
            for linha in file:
                produto, quantidade = linha.strip().split(',')
                quantidade = int(quantidade)
                if produto in vendas:
                    vendas[produto] += quantidade
                else:
                    vendas[produto] = quantidade
    except FileNotFoundError:
        print("Arquivo não encontrado.")
    except ValueError:
        print("Erro ao processar os dados do arquivo.")
    return vendas

def produto_mais_vendido(vendas):
    if not vendas:
        return None, 0
    produto, quantidade = max(vendas.items(), key=lambda item: item[1])
    return produto, quantidade

vendas = ler_vendas('vendas.txt')
produto, quantidade = produto_mais_vendido(vendas)

print("Resultado:")
print("Vendas por produto:", vendas)
if produto:
    print(f"Produto mais vendido: {produto} com {quantidade} vendas.")
else:
    print("Nenhum produto encontrado.")
