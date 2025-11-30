def ler_notas_arquivo(nome_arquivo):
    notas = {}
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if linha: 
                    nome, nota = linha.split(',')
                    notas[nome] = float(nota)
    except FileNotFoundError:
        print(f"Erro: O arquivo '{nome_arquivo}' não foi encontrado.")
    except ValueError:
        print("Erro: Formato de linha incorreto no arquivo.")
    return notas

nome_arquivo = 'alunos.txt'
resultado = ler_notas_arquivo(nome_arquivo)

print("Resultado:")
print("Notas dos alunos:")
print(resultado)
