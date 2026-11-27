#Exercício Python 57: Faça um programa que leia o sexo de uma pessoa, mas só aceite os valores
#‘M’ ou ‘F’. Caso esteja errado, peça a digitação novamente até ter um valor correto.
escolha =  str(input("Qual seu sexo [M/F]: ").strip().upper()[0])
while escolha not in "MmFf":
    escolha = str(input("<<<Dados inválidos>>>, informe seu sexo: ").strip().upper()[0])
print(f"Dados informados com sucesso, {escolha}")