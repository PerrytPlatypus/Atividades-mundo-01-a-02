#Exercício Python 30: Crie um programa que leia um número inteiro 
#e mostre na tela se ele é PAR ou ÍMPAR.
print("-=-"*50)
print("DESCOBRIDOR DE PAR OU ÍMPAR (apenas digite o número e eu direi se é ímpar ou par)")
print("-=-"*50)
n = int(input("Digite um número: "))
if n/2 == 0:
    print(f"O número escolhido {n} é PAR")
else:
    print(f"O número escolhido {n} é ÍMPAR")