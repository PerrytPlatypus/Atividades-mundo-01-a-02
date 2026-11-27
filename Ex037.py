#Exercício Python 37: Escreva um programa em Python que leia um número inteiro qualquer e peça 
# para o usuário escolher qual será a base de conversão: 1 para binário, 2 para octal e 3 para 
# hexadecimal.

numero = int(input("Escolha um número para fazer sua conversão:"))
print("[ 1 ] BINÁRIO\n[ 2 ] OCTAL\n[ 3 ] HEXADECIMAL")
while True:
    try:
        op = int(input("Opcão: "))
        if op == 1:
            bi = bin(numero)[2:]
            print(f"Binário: {bi}")
            break
        elif op == 2:
            oc = oct(numero)[2:]
            print(f"Octal: {oc}")
            break
        elif op == 3:
            hexa = hex(numero)[2:]
            print(f"Hexadecimal: {hexa}")
            break
        else: 
            print("Opção inválida!, digite uma opção possível (1, 2, 3)")
            print("Tente novamente!!")    
    except ValueError:
        print("Opção inválida!, digite um número inteiro")
        print("Tente novamente!!")