#Exercício Python 31: Desenvolva um programa que pergunte a distância de uma viagem em Km. 
# Calcule o preço da passagem, cobrando R$0,50 por Km para viagens de até 200Km e 
# R$0,45 parta viagens mais longas.

print("-=-"*50)
print("PAGAMENTO DE PEDÁGIO E VISTORIA DE PREÇO, digite a respostas em KM")
print("-=-"*50)

km = int(input("Qual a distância do seu destino: ""KM"))
if km < 200:
    pagamento01 = km * 0.50
    print(f"Seu pedágio é R${pagamento01:.2f} por conta da sua distância Valor por KM (R$0,50)")
else:
    pagamento02 = km * 0.45
    print(f"Seu pedágio é R${pagamento02:.2f} por conta da sua distância. Valor por KM (R$0,45)")