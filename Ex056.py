# 1. Lista vazia para guardar os dados
lista_itens = []
genero = ["Homem", "Mulher"]
media = 0
somaidade = 0
# 3. Laço de repetição para coletar os dados de cada item
for i in range( ):
    # Pedindo as 3 variáveis
    print(f"Candidato {i}")
    print("-"*5)
    nome = str(input("Digite seu Nome: "))
    idade = int(input("Digite sua Idade: "))
    print("="*5)
    sexo = int(input("[1 Homem]\n[2 Mulher]\nDigite seu Sexo: "))
    media_certa = media/4 # media idade

    somaidade += idade

    item = {
        "Nome": nome,
        "Idade": idade,
        "Sexo": genero[sexo - 1]
    }
    lista_itens.append(item)

homens = [variavel for variavel in lista_itens if variavel["Sexo"] == "Homem"]
mulheres_menores_20 = [variavel for variavel in lista_itens if variavel["Sexo"] == "Mulher" and variavel["Idade"] < 20]

if homens:
    homem_mais_velho = max(homens, key=lambda p: p["Idade"])
    media_homens = sum(p["Idade"] for p in homens) / len(homens)
    print(f"A média de idade dos homens é {media_homens:.2f}")
    print(f"O homem mais velho é {homem_mais_velho['Nome']}, com {homem_mais_velho['Idade']} anos")
    print(f"Mulheres com menos de 20 anos: {len(mulheres_menores_20)}")
else:
    print("Nenhum homem cadastrado.")