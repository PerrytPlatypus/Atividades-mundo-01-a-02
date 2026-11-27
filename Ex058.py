#Exercício Python 58: Melhore o jogo do DESAFIO 28 onde o computador vai “pensar”
#em um número entre 0 e 10. Só que agora o jogador vai tentar adivinhar até acertar, 
#mostrando no final quantos palpites foram necessários para vencer.

import random
from time import sleep

randomizador = random.randint(0, 5)
print("-=-"*50)
print("ESTAREI ESCOLHNEDO UM NÚMERO ENTRE 0 E 5, ADIVINHE QUAL É:")
print("-=-"*50)
escolha = int(input("Adivinhe o número que eu estou pensando: ").strip())
print("PROCESSANDO...")
sleep(3)
while escolha != randomizador:
    continuar = str(input(f"ERROU!!\nSeu número: {escolha}\nMeu número: {randomizador}\n vamos jogar de novo? ").strip().upper())
    if continuar == "S":
        randomizador = random.randint(0, 5)
        escolha = int(input("Adivinhe o número que eu estou pensando: ").strip())
    else: 
        print("Blz então até a próxima")
        break
print(f"Para bens você acertou o número!!\nSeu número {escolha}\nEscolha do randomizador {randomizador}")