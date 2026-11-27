import random
#Faça um programa que jogue par ou ímpar com o computador. O jogo só será interrompido 
#quando o jogador perder, mostrando o total de vitórias consecutivas que ele conquistou 
#no final do jogo.
cont = 0
lista = [ 1 , 2 ]

computador = random.choice(lista)
escolha = int(input("Escolha o [Par ( 1 ) ou Ímpar ( 2 )]: "))
while 1 or 2:
    if escolha == computador:
        print("Parabéns você ganhou, vamos jogar de novo")
        escolha = int(input("Escolha o [Par ( 1 ) ou Ímpar ( 2 )]: "))
        cont += 1
    if escolha != computador:
        print(f"Você perdeu, é uma pena! Parece que você venceu {cont} vezes até perder agora. FLW PERDERDOR DO CRL ")
        break