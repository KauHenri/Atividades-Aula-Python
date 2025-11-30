import easygui as eg

# Solicita ao usuário para selecionar um arquivo para abrir
file_path = eg.fileopenbox(title="Selecione um arquivo para abrir")

# Verifica se um arquivo foi selecionado
if file_path:
    # Abre o arquivo em modo de leitura e exibe o conteúdo
    with open(file_path, 'r') as file:
        content = file.read()
        print("Conteúdo do arquivo:")
        print(content)
else:
    print("Nenhum arquivo foi selecionado.")