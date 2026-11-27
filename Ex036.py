#Exercício Python 36: Escreva um programa para aprovar o empréstimo bancário para a 
#compra de uma casa. Pergunte o valor da casa, o salário do comprador e em quantos anos ele 
#vai pagar. A prestação mensal não pode exceder 30% do salário ou então o empréstimo será negado.

print("-=-"*50)
print("VERIFICAÇÃO DE IMPRESTIMO")
print("-=-"*50)

valor_casa = float(input("Qual o valor da sua casa: R$ "))
salario = float(input("Qual seu salário: R$ "))
anos  = int(input("Em quantos anos planejas pagar totalmente a casa: "))

emprestimo = valor_casa/anos
reducao = emprestimo/(0.30)
if salario < reducao:
    print(f"Seu empréstimo para sua casa de R${valor_casa}, foi RECUSADO pelo seu salário ser inferior a 30% para seu pagamento")
elif salario >= reducao:
    print(f"Seu empréstimo para sua casa de R${valor_casa}, foi ACEITO pelo seu salário ser superior aos 30% para seu pagamento neste tempo")