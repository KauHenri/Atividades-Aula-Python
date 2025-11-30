import os

def contar_linhas_palavras(nome_arquivo):
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            linhas = arquivo.readlines()
            total_linhas = len(linhas)
            total_palavras = sum(len(linha.split()) for linha in linhas)
            
            print()
            print(f"Resultado:")
            print(f"O arquivo '{nome_arquivo}' possui {total_linhas} linhas e {total_palavras} palavras.")
    except FileNotFoundError:
        print(f"Resultado:")
        print(f"O arquivo '{nome_arquivo}' não existe.")

nome_arquivo = input("Digite o nome do arquivo: ")
contar_linhas_palavras(f'{nome_arquivo}')
