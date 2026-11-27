from random import randint
from time import sleep
# Exercício Python 45: Crie um programa que faça o computador jogar Jokenpô com você.

palavras = ["Pedra", "Papel", "Tesoura"]
sorteada = randint(1, 3)

print('''Escolhas suas opções:
[ 1 ] Pedra
[ 2 ] Papel
[ 3 ] Tesoura''')
escolha = int(input("Escolha entre pedra, papel, e tesoura: "))

print("JO")
sleep(1)
print("KEN")
sleep(1)
print("PÓ")
sleep(1)

print("-="*15)
print(f"A escolha do computador foi {palavras[sorteada]}\nA sua escolha foi {palavras[escolha]}")
print("-="*15)

if sorteada == 1:
    if escolha == 1:
        print("EMPATE")
    elif escolha == 2:
        print("O JOGADOR GANHOU")
    elif escolha == 3:
        print("O COMPUTADOR GANHOU")
elif sorteada == 2:
    if escolha == 1:
        print("O COMPUTADOR GANHOU")
    elif escolha == 2:
        print("EMPATE")
    elif escolha == 3:
        print("O JOGADOR GANHOU")
elif sorteada == 3:
    if escolha == 1:
        print ("O JOGADOR GANHOU")
    elif escolha == 2:
        print("O COMPUTADOR GANHOU")
    elif escolha == 3:
        print("EMPATE")