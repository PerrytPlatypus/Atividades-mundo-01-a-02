from datetime import date
#Exercício Python 39: Faça um programa que leia o ano de nascimento de um jovem e informe, 
# de acordo com a sua idade, se ele ainda vai se alistar ao serviço militar, 
# se é a hora exata de se alistar ou se já passou do tempo do alistamento. 
# Seu programa também deverá mostrar o tempo que falta ou que passou do prazo.

ano = int(input("Qual seu ano de nascimento: "))
ano_atual = date.today().year
idade = ano - ano_atual
falta = ano_atual + idade
if ano < ano_atual:
        idade = ano - ano_atual
        falta = ano_atual + idade
elif idade < 18:
        print("Você deve se alistar. Prepare-se")
        print(f"Falta {falta:.3f} até seu alistamento")