#Exercício Python 007: Desenvolva um programa que leia as duas notas de um aluno, calcule e mostre a sua média.
n1 = int(input("Digite sua primeira nota: "))
n2 = float(input("Digite sua segunda nota: "))
notas = (n1 + n2) / 2
if notas >= 7:
    print(f"APROVADO, sua nota sendo {notas}, encontra-se maior ou igual a 7")
else:
    print(f"REPROVADO, sua nota sendo {notas}, encontra-se inferior a 7")