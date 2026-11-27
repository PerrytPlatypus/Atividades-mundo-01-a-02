#Exercício Python 44: Elabore um programa que calcule o valor a ser pago por um produto, 
#considerando o seu preço normal e condição de pagamento:

# – à vista dinheiro/cheque: 10% de desconto

# – à vista no cartão: 5% de desconto

# – em até 2x no cartão: preço formal 

# – 3x ou mais no cartão: 20% de juros
print("-="*15)
print("[ 1 ] Iphone\nR$ 4.500,00\n-----\n[ 2 ] Notebook\nR$4.000,00\n-----\n[ 3 ] Sua Mâe / The Game\nR$10.000,00")
print("-="*15)
produto = int(input("Escolha um produto para ser comprado (1, 2 ou 3): "))
if produto == 1 or produto == 2 or produto == 3:
        if produto == 1:
            pagamento = int(input("Escolha a forma de pagamento: "))
            print("Formas de Pagamentos:")
            print("[ 1 ] Dinheiro/Cheque (10% OFF)\n[ 2 ] Cartão a vista (5% OFF)\n[ 3 ] Cartão em até 2x (Preço formal )\n[ 4 ] Cartão até 3x (20% juros)")
            if pagamento == 1:
                qual01 = ("Iphone")
                produto1 = 4500
                desconto01 = produto1 * (10/100)
                preco_final01 = pagamento - desconto01
                print(f"Segundo sua Escolha de produto {qual01}, a escolha de pagamento o prduto com sua redução de preço de 10% foi de {produto1} para R${preco_final01:.2f}")
            elif pagamento == 2:
                qual01 = ("Iphone")
                produto1 = 4500
                desconto02 = produto1 * (5/100)
                preco_final02 = pagamento - desconto02
                print(f"Segundo sua Escolha de produto {qual01}, a escolha de pagamento o prduto com sua redução de preço de 05% foi de {produto1} para R${preco_final02:.2f}") 
            elif pagamento == 3:
                qual01 = ("Iphone")
                produto1 = 4500
                print(f"Segundo sua Escolha de produto {qual01}, a escolha de pagamento o prduto não possui desconto o preço permanece R${produto1:.2f}") 
            elif pagamento == 4:
                qual01 = ("Iphone")
                produto1 = 4500
                taxa = 0.20 # 20%
                tempo = 3 # (3 meses)
                juros = produto1 * taxa * tempo
                montante = produto1 + juros
                parcela = montante / 3
                print(f"Segundo sua Escolha de produto {qual01}, a escolha de pagamento possui um agravante de 20% de juros por conta da parcela, seu preço por mês ficará R${parcela:.2f}")
        elif produto == 2:
                qual02 = ("Notebook")
                produto2 = 4000
                pagamento = int(input("Escolha a forma de pagamento: "))
                print("Formas de Pagamentos:")
                print("[ 1 ] Dinheiro/Cheque (10% OFF)\n[ 2 ] Cartão a vista (5% OFF)\n[ 3 ] Cartão em até 2x (Preço formal )\n[ 4 ] Cartão até 3x (20% juros)")
        if pagamento == 1:
                qual01 = ("Notebook")
                produto1 = 4000
                desconto01 = produto1 * (10/100)
                preco_final01 = pagamento - desconto01
                print(f"Segundo sua Escolha de produto {qual01}, a escolha de pagamento o prduto com sua redução de preço de 10% foi de {produto1} para R${preco_final01:.2f}")
        elif pagamento == 2:
                qual01 = ("Notebook")
                produto1 = 4000
                desconto02 = produto1 * (5/100)
                preco_final02 = pagamento - desconto02
                print(f"Segundo sua Escolha de produto {qual01}, a escolha de pagamento o prduto com sua redução de preço de 05% foi de {produto1} para R${preco_final02:.2f}") 
        elif pagamento == 3:
                qual01 = ("Notebook")
                produto1 = 4000
                print(f"Segundo sua Escolha de produto {qual01}, a escolha de pagamento o prduto não possui desconto o preço permanece R${produto1:.2f}") 
        elif pagamento == 4:
                qual01 = ("Notebook")
                produto1 = 4000
                taxa = 0.20 # 20%
                tempo = 3 # (3 meses)
                juros = produto1 * taxa * tempo
                montante = produto1 + juros
                parcela = montante / 3
                print(f"Segundo sua Escolha de produto {qual01}, a escolha de pagamento possui um agravante de 20% de juros por conta da parcela, seu preço por mês ficará R${parcela:.2f}")
        elif produto == 3:
                qual03 = ("Sua Mâe / The Game")
                produto3 = 10000
                pagamento = int(input("Escolha a forma de pagamento: "))
                print("Formas de Pagamentos:")
                print("[ 1 ] Dinheiro/Cheque (10% OFF)\n[ 2 ] Cartão a vista (5% OFF)\n[ 3 ] Cartão em até 2x (Preço formal )\n[ 4 ] Cartão até 3x (20% juros)")
        if pagamento == 1:
            qual01 = ("Sua Mâe / The Game")
            produto1 = 10000
            desconto01 = produto1 * (10/100)
            preco_final01 = pagamento - desconto01
            print(f"Segundo sua Escolha de produto {qual01}, a escolha de pagamento o prduto com sua redução de preço de 10% foi de {produto1} para R${preco_final01:.2f}")
        elif pagamento == 2:
            qual01 = ("Sua Mâe / The Game")
            produto1 = 10000
            desconto02 = produto1 * (5/100)
            preco_final02 = produto1 - desconto02
            print(f"Segundo sua Escolha de produto {qual01}, a escolha de pagamento o prduto com sua redução de preço de 05% foi de {produto1} para R${preco_final02:.2f}") 
        elif pagamento == 3:
            qual01 = ("Sua Mâe / The Game")
            produto1 = 10000
            print(f"Segundo sua Escolha de produto {qual01}, a escolha de pagamento o prduto não possui desconto o preço permanece R${produto1:.2f}") 
        elif pagamento == 4:
            qual01 = ("Sua Mâe / The Game")
            produto1 = 10000
            taxa = 0.20 # 20%
            tempo = 3 # (3 meses)
            juros = produto1 * taxa * tempo
            montante = produto1 + juros
            parcela = montante / 3
            print(f"Segundo sua Escolha de produto {qual01}, a escolha de pagamento possui um agravante de 20% de juros por conta da parcela, seu preço por mês ficará R${parcela:.2f}")
else:
    print("Escolha um número possível (1, 2 ou 3)!!")
    