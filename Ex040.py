# Exercício Python 040: Crie um programa que leia duas notas de um aluno e calcule sua média, 
# mostrando uma mensagem no final, de acordo com a média atingida:

# – Média abaixo de 5.0: REPROVADO

# – Média entre 5.0 e 6.9: RECUPERAÇÃO

# – Média 7.0 ou superior: APROVADO

nota1 = float(input("Qual foi a nota do seu primeiro bimestre: "))
nota2 = float(input("Qual foi a nota do seu segundo bimestre: "))

media = (nota1 + nota2) / 2

if media >= 7.0:
    print(f"Segundo sua nota {media:.1f} vc foi APROVADO, parabens!!")
elif media >= 5.0 and media <= 6.9:
    print(f"Segundo sua nota {media:.1f} vc está de RECUPERAÇÃO, prepare-se para a prova dia 13/99")
elif media < 5.0:
    print(f"Segundo sua nota {media:.1f} vc está REPROVADO, até o ano que vem na mesma sala kkkkkkkkkkkkkkkkkkkkkkk")