#Exercício Python 52: Faça um programa que leia um número inteiro e diga se ele 
# é ou não um número primo.

num  = int(input("Digite um número e direi se ele é um número primo: "))
contador = 0
for c in range(0, num + 1): # O +1 é pq o python conta um número antes do requerido (10 ele vai até o 9)
    if num % c == 0:
        print("\033[33m", end = " ")
        contador += 1
    else:
        print("\033[31m", end = " ")
        print(f"{c}", end=" ")
print(f"\nO número {num} foi divisível {c} vezes", end = " ")
if contador == 2:
        print("Ele é PRIMO")
else:
     print("Ele não é PRIMO")

#Passo a passo para testar um número
# Tire a raiz quadrada aproximada do número para saber até onde testar.
# Teste apenas as divisões pelos números primos menores que essa raiz.
# Use as regras de divisibilidade para ir mais rápido 
# ( por exemplo: 
#   por 2 se for par; 
#   por 3 se a soma dos algarismos for divisível por 3; 
#   por 5 se terminar em 0 ou 5)