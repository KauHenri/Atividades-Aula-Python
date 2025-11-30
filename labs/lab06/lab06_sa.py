def ler_funcionarios(arquivo):
    funcionarios = {}
    try:
        with open(arquivo, 'r', encoding='utf-8') as file:
            for linha in file:
                nome, cargo, salario = linha.strip().split(',')
                salario = float(salario)
                if cargo in funcionarios:
                    funcionarios[cargo].append((nome, salario))
                else:
                    funcionarios[cargo] = [(nome, salario)]
    except FileNotFoundError:
        print("Arquivo não encontrado.")
    except ValueError:
        print("Erro ao processar os dados do arquivo.")
    return funcionarios

def maior_salario_por_cargo(funcionarios):
    maiores_salarios = {}
    for cargo, lista_funcionarios in funcionarios.items():
        maior_salario = max(lista_funcionarios, key=lambda x: x[1])
        maiores_salarios[cargo] = maior_salario
    return maiores_salarios

funcionarios = ler_funcionarios('funcionarios.txt')
maiores_salarios = maior_salario_por_cargo(funcionarios)

print("Resultado:")
print("Funcionários por cargo:")
print(funcionarios)
print("\nFuncionário com maior salário em cada cargo:")
for cargo, (nome, salario) in maiores_salarios.items():
    print(f"- {cargo}: {nome}, R$ {salario:.2f}")
