#Exercício Python 53: Crie um programa que leia uma frase qualquer e diga se ela é um 
#palíndromo,desconsiderando os espaços. Exemplos de palíndromos:

#APÓS A SOPA, A SACADA DA CASA, A TORRE DA DERROTA, O LOBO AMA O BOLO, 
#ANOTARAM A DATA DA MARATONA.

print("="*15)
print("DESCOBRIDOR DE PALINDROMO")
print("="*15)
frase = str(input("Digite uma frase:"))
palavras = frase.split()
frases = ''.join(palavras)
inverso = ''
for caractere in range(len(palavras), -1, -1, -1):
    if frase == caractere:
        print("Sua frase é um palindromo")
    else:
        print("A frase não é um palindromo")