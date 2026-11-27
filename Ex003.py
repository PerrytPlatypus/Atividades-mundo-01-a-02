#Exercício Python 003: Crie um programa que leia dois números e mostre a soma entre eles.
n1 = int(input("Digite um valor: "))
n2 = int(input("Digite outro valor: "))
if (n1 + n2) % 2 == 0:
    print(f"O resultado do seu cálculo sendo {n1 + n2}, é par")
else:
    print(f"O resultado do seu cálculo sendo {n1 + n2}, é impar")