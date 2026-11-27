# Exercício Python 008: Escreva um programa que leia um valor em metros e o exiba convertido em centímetros e milímetros.
metragem = int(input("Digite o número (EM METROS) para fazer a conversão: "))
km = metragem / 1000
c = metragem * 100
mm = metragem * 1000
print(f"A conversão do valor {metragem}\nSerá em Kilometros {km}KM\nCentímetros {c}c\nMilímetros {mm}mm")