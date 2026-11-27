#Exercício Python 35: Desenvolva um programa que leia o comprimento de três retas e 
# diga ao usuário se elas podem ou não formar um triângulo.
print("-=-"*50)
print("Criador de Triângulo")
print("-=-"*50)

meta1 = float(input("Digite a primeira reta (em cm): "))
meta2 = float(input("Digite a segunda reta (em cm): "))
meta3 = float(input("Digite a terceira reta (em cm): "))

if meta1 < meta2 + meta3 and meta2 < meta1 + meta3 and meta3 < meta2 + meta1:
    print("-"*20)
    print("Isso é um triângulo!!")
    if meta1 == meta2 == meta3:
        print("-"*20)
        print("Seu triângulo é Equilátero (todos os lados iguais)")
        print("-"*20)
    else:
        print("-"*20)
        print("Não é um triângulo Equilátero (todos os lados iguais)")
        print("-"*20)
        if meta1 != meta2 != meta3:
            print("-"*20)
            print("Seu triângulo é um escaleno (todos os lados diferentes)")
            print("-"*20)
        else:
            print("-"*20)
            print("Seu triângulo é isoceles (todos os lados iguais)")
            print("-"*20)
else:
    print("-"*20) 
    print("Isso não é um triângulo")
    print("-"*20)