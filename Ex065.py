#Crie um programa que leia vários números inteiros pelo teclado. No final da execução, 
#mostre a média entre todos os valores e qual foi o maior e o menor valores lidos. 
#O programa deve perguntar ao usuário se ele quer ou não continuar a digitar valores.

listas = []
somatorio = 0
cont = 0
maior = float('-inf')  # Inicializa com o menor valor possível
menor = float('+inf')
n = int(input("Digite valores [999 para sair]: "))
while True:
        if n > maior:
         maior = n
        n = int(input("Digite valores [999 para sair]: "))
        cont += 1
        somatorio += n
        media = somatorio/cont
        listasinhas = listas.append(n)
        if n > maior:
            maior = n
        if n < menor:
            menor = n
        if n == 999:
            break
print(f"O resultado final de suas escolhas mostra que vc digitou {cont} número, a média do números é {media}")
print(f"A média dos números é {media:.2f}, seus máximo e mínimos são respectivamente {maior} e {menor}")