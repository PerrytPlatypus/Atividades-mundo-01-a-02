# Exercício Python 34: Escreva um programa que pergunte o salário de um funcionário e calcule o 
# valor do seu aumento. Para salários superiores a R$1250,00, calcule um aumento de 10%. 
# Para os inferiores ou iguais, o aumento é de 15%.

salario = float(input("Digite seu salário: R$"))
if salario > 1250:
    sobra = salario/10
    novo = salario + sobra
    print(f"Segundo seu salário antigo R${salario:.2f}, seu reajuste de 10% ficará em R${novo:.2f} ")
if salario <= 1250:
    sobra2 = salario/15
    novo2 = salario + sobra2
    print(f"Segundo seu antigo salário R${salario:.2f}, seu reajuste de 15% ficará em R${novo2:.2f}")