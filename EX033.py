# Exercício Python 33: Faça um programa que leia três números e mostre qual é o maior e qual é o menor.
import math
from time import sleep
#Exercício Python 33: Faça um programa que leia três números e mostre qual é o maior e qual é o menor.
n1 = int(input("Digite um número para descobrir quem é o maior:"))
n2 = int(input("Digite outro número para comparar:"))
n3 = int(input("Digite mais um número:"))

print("PROCESSANDO...")
sleep(3)

maior = max(n1,n2,n3)
menor = min(n1,n2,n3)
meio = (n1+n2+n3)-(maior+menor)
print(f"The classification for your numbers is {maior}, {meio}, {menor} ")
print(f"Esse é o maior número: {maior}")
print(f"Esse é o meior termo dos três valores: {meio}")
print(f"Esse é o menor número: {menor}")