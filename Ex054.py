from datetime import date
#Exercício Python 54: Crie um programa que leia o ano de nascimento de sete pessoas. 
#No final, mostre quantas pessoas ainda não atingiram a maioridade e quantas já são maiores.
atual = date.today().year
for c in range(1, 8):
 nasc = int(input(f"Em que ano a pessoa {c} nasceu? "))
 idade = atual - nasc
 if idade <= 18:
     print(f"Essa pessoa tem {idade} ano, e é menor de idade")
 else: 
     print(f"Essa pessoa tem {idade} ano, e é maior de idade")