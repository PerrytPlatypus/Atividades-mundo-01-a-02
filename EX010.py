# Exercício Python 010: Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos dólares ela pode comprar.
dindin = float(input("Quanto dinheiro você possui na sua carteira? R$ "))
#while True:
    #itens = int(input("escolha um item para comprar em dolár ($)/euro (€):\n Opção 1: Iphone $450/€500 \n Opção 2: Notebook $2000/€2500\n Opção 3: Placa de Vídeo $3000/€2599\n Opção 4: Dildo de cavalo(45cm) $300/€200"))
    #if itens <= 4:
    #   break
#op1 = "Iphone", 450, 500
conversão_dolar = dindin / 5.24
conversão_euro = dindin / 6.06
print("")