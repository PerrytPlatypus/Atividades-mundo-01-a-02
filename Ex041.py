from datetime import date
# Exercício Python 041: A Confederação Nacional de Natação precisa de um programa 
# que leia o ano de nascimento de um atleta e mostre sua categoria, de acordo com a idade:

# – Até 9 anos: MIRIM

# – Até 14 anos: INFANTIL

# – Até 19 anos: JÚNIOR

# – Até 25 anos: SÊNIOR

# – Acima de 25 anos: MASTER

nascimento = int(input("Qual seu ano de nascimento para classifica-lo em sua categoria: "))

idade = date.today().year - nascimento

if idade <= 9:
    print("Você se classifica na categoria MIRIM.")
elif idade <= 14:
    print("Você se classifica na categoria INFANTIL")
elif idade <= 19:
    print("Você se classifica na categoria JÚNIOR")
elif idade <= 25:
    print("Você se classifica na categoria SÊNIOR")
else:
    print("Você se classifica na categoria MASTER")