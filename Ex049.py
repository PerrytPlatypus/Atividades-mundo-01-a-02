#Exercício Python 49: Refaça o DESAFIO 9, mostrando a tabuada de um número que o usuário 
#escolher, só que agora utilizando um laço for.
n = int(input("Escolha um número para apresentar sua taboada: "))
for c in range (1, 11):
    print(f"{n} X {c} = {n*c}")