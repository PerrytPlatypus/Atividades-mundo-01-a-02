#Exercício Python 43: Desenvolva uma lógica que leia o peso e a altura de uma pessoa, 
#calcule seu Índice de Massa Corporal (IMC) e mostre seu status, de acordo com a tabela abaixo:

# – IMC abaixo de 18,5: Abaixo do Peso

# – Entre 18,5 e 25: Peso Ideal

# – 25 até 30: Sobrepeso

# – 30 até 40: Obesidade

# – Acima de 40: Obesidade Mórbida

# CALCULO DE IMC:   (peso/[altura X altura])

peso = float(input("Qual seu peso (Em Kilogramas): (KG)"))
altura = float(input("Qual seu altura (especifique metros e centímetros): "))

calculo  = peso / (altura * altura)

if calculo < 18.5:
    print(f"Seu IMC é de {calculo}")
    print("Você está abaixo do seu IMC mínimo CUIDADO")
elif 18.5 <= calculo <= 25:
    print(f"Seu IMC é de {calculo}")
    print("Você está no IMC ideal, parabéns")
elif 25 <= calculo <= 30:
    print(f"Seu IMC é de {calculo}")
    print("Você está em sobrepeso, com um pouco de cuidado chegará ao valor ideal")
elif 30 <= calculo <= 40:
    print(f"Seu IMC é de {calculo}")
    print("Você está obeso CUIDADO, você preciso melhorar sua alimentação")
else:
    print(f"Seu IMC é de {calculo}")
    print("Você está muito acima do peso (obesidade mórbida), é preciso urgentemente um tratamento com um médico nutricionista")
