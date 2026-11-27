print("-"*15)
print("LOJINHA DO CRL, AQUI ATÉ SEU CU TEM VALOR")
print("-"*15)

total_preço = contagem = menor = cont = 0


while True:
    produto = str(input("Escolha o nome do produto:"))
    preço = int(input("Qual o valor do produto: R$"))
    cont += 1
    total_preço += preço
    if preço > 1000:
        contagem += 1
    if cont == 1:
        menor = preço
    else:
        if preço < menor:
            menor = preço
    escolha = ' '
    while escolha not in 'SN':
        escolha = str(input("Continuar[S/N]?")).strip().upper()[0]
    if escolha == 'N':
        break
print(f'{'Fim do Programa':-^40}')
print(f'Suas compras deram num total R${total_preço:.2f}') 
print(f'As compras que custaram mais de R$1000,00 foram {contagem}')
print(f'O produto mais barato custa R${menor:.2f} com sua identificação sendo ')