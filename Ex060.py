from math import factorial
#Exercício Python 060: Faça um programa que leia um número qualquer e mostre o seu fatorial. 

#Exemplo:

# 5! = 5 x 4 x 3 x 2 x 1 = 120

#Aula Anterior

n = int(input("Digite um número para seu fatorial: "))
fac = factorial(n)
print(f"O fatorial do seu número {n}, é: {fac}")