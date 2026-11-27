#Exercício Python 63: Escreva um programa que 
#leia um número N inteiro qualquer e mostre 
#na tela os N primeiros elementos de uma 
#Sequência de Fibonacci. 

#Exemplo:

# 0 – 1 – 1 – 2 – 3 – 5 – 8

cont = 3
t1 = 0
t2 = 1
print("Febonacci")
print("-="*10)

n = int(input("Digite a enésima posição requerida: "))
print(f"{t1} -> {t2} -> ",end = " ")
while  cont <= n:
    t3 = t1 + t2
    print(f"{t3} -> ",end = " ")
    t1 = t2
    t2 = t3
    cont += 1
print("FIM")