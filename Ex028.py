import random
from time import sleep
# Exercício Python 28: Escreva um programa que faça o computador "pensar" em um número inteiro entre 0 e 5 e peça para o usuário tentar 
# descobrir qual foi o número escolhido pelo computador. O programa deverá escrever na tela se o usuário venceu ou perdeu.
randomizador = random.randint(0, 5)
print("-=-"*50)
print("ESTAREI ESCOLHNEDO UM NÚMERO ENTRE 0 E 5, ADIVINHE QUAL É:")
print("-=-"*50)
escolha = int(input("Adivinhe o número que eu estou pensando: "))
print("PROCESSANDO...")
sleep(3)
if escolha == randomizador:
    print("Para bens você acertou o número!!")
else:
    print(f"ERROU, o número \nSeu número: {escolha}\nMeu número: {randomizador}\n Mais sorte da próxima!!")