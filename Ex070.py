# Exercício Python 70: Crie um programa que leia o nome e o preço de vários produtos. 
# O programa deverá perguntar se o usuário vai continuar ou não. No final, mostre:

#   A) qual é o total gasto na compra.

#   B) quantos produtos custam mais de R$1000.

#   C) qual é o nome do produto mais barato.

print("-"*15)
print("LOJINHA DO CRL, AQUI ATÉ SEU CU TEM VALOR")
print("-"*15)
itens = 0
total = 0.0
total_barato = 0
lista_nomes = ["notebook", "TV LGK1000", "Dildo de ouro", "V-PASS", "Arbustos"]
lista_preço = [1000, 999, 100000, 120, 10]
lista_barata = []
menor_valor = None


while True:
    escolha = int(input(
        "(Digite 0 para terminar a compra)\n"
        "[ 1 ] notebook R$1.000,00\n"
        "[ 2 ] TV LGK1000 R$ 999,00\n"
        "[ 3 ] Dildo de ouro R$ 100.000,00\n"
        "[ 4 ] V-PASS R$ 120,00\n"
        "[ 5 ] Arbustos R$ 10,00\n"
        "Que você deseja levar:"))
    
    itens += 1
    print("="*15)
    if escolha == 0:
        print(f"Suas compras deram um total de R$ {total:.2f}, e {itens} itens foram comprados.")
        print(f"O item mais barato comprado é {escolha}")
        break
    if menor_valor is not None:
            print(f"O produto mais barato comprado foi: {lista_nomes} (R$ {menor_valor:.2f}).")
            break
    elif 1 <= escolha <= 5:
        preco_item = lista_preço[escolha - 1]
        total += preco_item
        itens += 1
        if preco_item < 1000:
            total_barato += 1
            lista_barata.append(preco_item)
        print(f"Item adicionado! (Subtotal: R$ {total:.2f})")
    else:
        print("Opção inválida! Escolha um número de 1 a 5.")