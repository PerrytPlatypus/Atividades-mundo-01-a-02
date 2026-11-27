#Exercício Python 29: Escreva um programa que leia a velocidade de um carro. 
#Se ele ultrapassar 80Km/h, mostre uma mensagem dizendo que ele foi multado. 
#A multa vai custar R$7,00 por cada Km acima do limite.

velocidade = int(input("Digite sua velocidade em KM:"))
multa = (velocidade - 80) * 7
if velocidade > 80:
    print("Sua multa terá peso por cada km acima da velocidade")
    print(f"Sua multa altumante está em R${multa:.2f}")
else:
    print("Fique tranquilo você está dentro do limite de velocidade!!")