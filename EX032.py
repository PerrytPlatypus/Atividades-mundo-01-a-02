from datetime import date
#Exercício Python 32: Faç
# a um programa que leia um ano qualquer e mostre se ele é bissexto.

print("-=-"*50)
print("DESCOBRIDOR DE ANO BISEXTO, coloque apenas números de 4 DIGITOS (0 para considerar o ano atual).")
print("-=-"*50)
ano = int(input("Digite o ano que deseja procurar (0 para considerar o ano atual):"))
ano_atual = date.today().year
if ano == 0:
    if ano_atual > 1000 and ano_atual % 4 == 0 and ano_atual % 100 == 0 and ano_atual % 400 == 0:
        print(f"O ano {ano_atual} é um ano bisexto!!")
    else:
        print(f"O ano {ano_atual} não é um ano bisexto!")
else:
    if ano_atual > 1000 and ano_atual % 4 == 0 and ano_atual % 100 == 0 and ano_atual % 400 == 0:
        print(f"O ano {ano} é um ano bisexto!!")
    else:
        print(f"O ano {ano} não é um ano bisexto!")