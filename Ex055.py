#Exercício Python 55: Faça um programa que leia o peso de cinco pessoas. 
# No final, mostre qual foi o maior e o menor peso lidos.
lista = []
for p in range(1, 6):
    pesos = int(input(f"Qual o peso da pessoa {p}? "))
    lista.append(pesos) 
# O .append() ADICIONA OS ELEMENTOS AO FINAL DE UMA LISTA, 
#(FAÇA UMA LISTA VAZIA PARA CRIAR UMA LISTA PARA FAZER SUAS COMPARAÇÕES)
print(f"Os pesos apresentados tem seu maior peso sendo {max(lista)}, e seu menor peso sendo {min(lista)}")