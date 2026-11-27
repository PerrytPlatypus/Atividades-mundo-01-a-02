# Crie um programa que leia vários números inteiros pelo teclado. O programa só vai parar quando 
# o usuário digitar o valor 999, que é a condição de parada. No final, mostre quantos números 
# foram digitados e qual foi a soma entre eles (desconsiderando o flag)

cont = 0
somatorio = 0
n = int(input("Digite valores [999 para sair]: "))
while n != 999:
    n = int(input("Digite valores [999 para sair]: "))
    somatorio += n
    cont += 1
print(f"O resultado final de suas escolhas mostra que vc digitou {cont} números, e sua soma sendo {somatorio - 999}")