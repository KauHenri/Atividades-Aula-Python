from random import randint

def rola_dado():
    return randint(1,6)

def pontos(soma, dados):
        if any(dados.count(dado) == 3 for dado in dados):
            pontuacao = soma * 3
        elif any(dados.count(dado) == 2 for dado in dados):
             pontuacao = soma * 2
        else:
             pontuacao = soma
        return pontuacao

placar_jogador = 0
placar_pc = 0

loop = True
while loop:
    soma_jogador = 0
    soma_pc = 0

    dado_jogador = []
    for i in range(3):
        dado = rola_dado()
        dado_jogador.append(dado)
        soma_jogador += dado

    dado_pc = []
    for i in range(3):
        dado = rola_dado()
        dado_pc.append(dado)
        soma_pc += dado

    pontuacao_jogador = pontos(soma_jogador, dado_jogador)
    pontuacao_pc = pontos(soma_pc, dado_pc)

    print(f"Computador: {' '.join(map(str, dado_pc))} - pontos: {pontuacao_pc}")
    print(f"Jogador: {' '.join(map(str, dado_jogador))} - pontos: {pontuacao_jogador}")

    if pontuacao_jogador > pontuacao_pc:
        print("Jogador venceu!")
        placar_jogador += 1
    elif pontuacao_jogador < pontuacao_pc:
        print("Computador venceu!")
        placar_pc += 1
    else:
        print("Empate!")
    
    print(f"Placar: Computador {placar_pc} X Jogador {placar_jogador}")

    continuar = input("Continuar? [S/n] ")
    print("")
    
    if continuar.lower() not in ['s', '']:
         loop = False
