#Faça um programa que mostre a tabuada de vários números, um de cada vez, para cada valor digitado
#pelo usuário. O programa será interrompido quando o número solicitado for negativo.
cont = 0

n = int(input("Digite um número para mostrar sua taboada [Digite um número negativo de qualuqer origem para terminar]: "))
while True:
    if n >= 0:
        print(f"""------- TABOADA -------\n {n} X 1 = {n*1}\n {n} X 2 = {n*2}\n {n} X 3 = {n*3}\n {n} X 4 = {n*4}\n {n} X 5 = {n*5}\n {n} X 6 = {n*6}\n {n} X 7 = {n*7}\n {n} X 8 = {n*8}\n {n} X 9 = {n*9}\n {n} X 10 = {n*10}""")
        n = int(input("Quer continuar a taboada digite outro número [Digite um número negativo de qualuqer origem para terminar]: "))
        cont += 1
    if n < 0:
        print(f"O programa foi encerado, você fez {cont} taboadas!!")
        break
