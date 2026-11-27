#Exercício Python 51: Desenvolva um programa que leia o primeiro termo e a razão de uma PA. 
#No final, mostre os 10 primeiros termos dessa progressão.
print("="*15)
print("TABELA DE PA")
print("="*15)
n = int(input("Digite um valor: "))
razao = int(input("Digite a razão: "))
PA = n + (10 - 1) * razao
for c in range (n, PA + razao, razao):
    print(f"{PA}", end = "->")
print("ACABOU")