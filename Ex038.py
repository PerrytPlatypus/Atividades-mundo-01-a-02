#Exercício Python 038: Escreva um programa que leia dois números inteiros e compare-os. 
#mostrando na tela uma mensagem:

# – O primeiro valor é maior

# – O segundo valor é maior

# – Não existe valor maior, os dois são iguais

n1 = int(input("Escolha um número: "))
n2 = int(input("Escolha um segundo número: "))
if n1 > n2:
    print(f"Com os dois números apresentados, o {n1} sendo o primeiro número é o maior!!")
elif n2 > n1:
    print(f"Com os dois números apresentados, o {n2} sendo o segundo número é o maior!!")
else:
    print("Os dois números são identicos!!")