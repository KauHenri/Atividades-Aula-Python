nome = input("Digite seu nome: ")
print("")
print(":: Adivinhe o número (de 0 a 99) ::")
 
tentativas = 0
num = hash(nome) % 100
while True:
    tentativas += 1
    chute = int(input("Digite seu chute: "))
    if chute == num:
        print(f"Acertou o número {num} em {tentativas} tentativas!")
        break
    elif chute < num:
        print("É maior")
    else:
        print("É menor")