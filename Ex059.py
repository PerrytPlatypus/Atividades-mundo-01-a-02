lista_digitos = []

escolha01 = int(input("Digite um valor para realizar operações matemáticas: "))
escolha02 = int(input("Digite outro valor para suas operações: "))

menu = ("\n[ 1 ] somar\n[ 2 ] multiplicar\n[ 3 ] maior\n"
        "[ 4 ] novos números\n[ 5 ] sair do programa\n\nopção: ")

operacao = int(input(f"Escolha a operação:{menu}"))

while operacao != 5:
    if operacao == 1:
        soma = escolha01 + escolha02 + sum(lista_digitos)
        print(f"Resultado da soma: {soma}")
    elif operacao == 2:
        multiplica = escolha01 * escolha02
        for n in lista_digitos:
            multiplica *= n
        print(f"Resultado da multiplicação: {multiplica}")
    elif operacao == 3:
        maior = max(escolha01, escolha02, *lista_digitos)
        print(f"O maior número é: {maior}")
    elif operacao == 4:
        escolha03 = int(input("Digite outro valor para suas operações: "))
        lista_digitos.append(escolha03)
        print(f"Número adicionado. Lista atual: {[escolha01, escolha02] + lista_digitos}")
    else:
        print("Opção inválida! Digite um número entre 1 e 5.")

    operacao = int(input(f"Escolha a operação:{menu}"))

print("Ok até mais!!")