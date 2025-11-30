import random
from unidecode import unidecode

def calcular_magia(palavra):
    magia = sum(ord(char) for char in unidecode(palavra)) * len(palavra)
    return magia

def normalizar_magia(magia, min_magia, max_magia):
    return int(((magia - min_magia) / (max_magia - min_magia)) * 100)

def carregar_palavras(arquivo="puzzle_palavras.txt"):
    try:
        with open(arquivo, "r", encoding='utf-8') as f:
            palavras = [linha.strip() for linha in f if linha.strip()]
    except FileNotFoundError:
        print(f"Erro: arquivo {arquivo} não encontrado.")
        return []
    return palavras

def escolher_palavra(palavras):
    return random.choice(palavras)

def iniciar_jogo():
    palavras = carregar_palavras()
    if not palavras:
        return

    magias = {palavra: calcular_magia(palavra) for palavra in palavras}
    min_magia, max_magia = min(magias.values()), max(magias.values())
    
    jogar_novamente = True
    while jogar_novamente:
        palavra_secreta = escolher_palavra(palavras)
        magia_secreta = magias[palavra_secreta]
        magnitude_secreta = normalizar_magia(magia_secreta, min_magia, max_magia)
        
        print("--- Jogo das Palavras Mágicas ---")
        print("Tente adivinhar qual palavra foi escolhida entre as seguintes palavras disponíveis:\n")
        print(", ".join(palavras))
        print(f"\nDica: A magia da palavra escolhida está na magnitude {magnitude_secreta}.\n")

        tentativas = 0
        limite_tentativas = 10
        ultima_distancia = None

        while tentativas < limite_tentativas:
            palavra_usuario = input("Digite uma palavra: ").strip().lower()
            if palavra_usuario not in magias:
                print("Palavra inválida. Escolha uma das palavras da lista.")
                continue

            magia_usuario = magias[palavra_usuario]
            magnitude_usuario = normalizar_magia(magia_usuario, min_magia, max_magia)
            tentativas += 1

            if palavra_usuario == palavra_secreta:
                print(f"Acertou em {tentativas} tentativas! Parabéns!")
                break
            else:
                if tentativas == 1:
                    print(f"Palavra de magnitude {magnitude_usuario}, tente novamente.")
                else:
                    distancia_atual = abs(magia_secreta - magia_usuario)
                    if ultima_distancia is None:
                        ultima_distancia = distancia_atual
                        continue

                    if distancia_atual < ultima_distancia:
                        print("Mais perto! Tente novamente.")
                    else:
                        print("Mais longe! Tente novamente.")
                    ultima_distancia = distancia_atual

        else:
            print(f"Você atingiu o limite de tentativas. A palavra era '{palavra_secreta}'.")

        jogar_novamente = input("Deseja jogar novamente? [S/n]: ").strip().lower() != 'n'

iniciar_jogo()
