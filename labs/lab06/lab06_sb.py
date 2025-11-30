def ler_estoque(nome_arquivo):
    estoque = {}
    with open(nome_arquivo, 'r') as file:
        for linha in file:
            produto, categoria, quantidade = linha.strip().split(',')
            quantidade = int(quantidade)
            if categoria not in estoque:
                estoque[categoria] = {}
            estoque[categoria][produto] = quantidade
    return estoque

def calcular_total_por_categoria(estoque):
    totais = {categoria: sum(produtos.values()) for categoria, produtos in estoque.items()}
    return totais

def produto_menor_estoque_por_categoria(estoque):
    menores_estoques = {}
    for categoria, produtos in estoque.items():
        produto_menor = min(produtos, key=produtos.get)
        menores_estoques[categoria] = (produto_menor, produtos[produto_menor])
    return menores_estoques

estoque = ler_estoque('estoque.txt')
totais_por_categoria = calcular_total_por_categoria(estoque)
menor_estoque = produto_menor_estoque_por_categoria(estoque)

print("Resultado:")
print("\nEstoque por categoria:", estoque)
print("\nTotal de itens por categoria:", totais_por_categoria)
print("Produto com menor estoque em cada categoria:", menor_estoque)
