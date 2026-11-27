#Exercício Python 62: Melhore o DESAFIO 61, perguntando para o usuário se ele quer 
#mostrar mais alguns termos. O programa encerrará quando ele disser que 
#quer mostrar 0 termos.

print("Gerador de P.A.")
print("-="*10)
primeiro = int(input("Primeiro termo: ").strip())
razão = int(input("Razão da PA: ").strip())
termo = primeiro
cont = 1
total = 0
total_final = 0
while  cont <= 10:
    print(f"{termo} -> ",end = " ")
    termo += razão
    cont += 1
    total += 1


print("Pausa")

while True:
    escolha = str(input("\nQuer mais termos para apresentar? [S/N] ").upper().strip())
    if escolha == "S":
        termos = int(input("Quantos termos você quer ver a mais? "))
        cont2 = 1  # resetado a cada rodada
        while cont2 <= termos:
            print(f"{termo} ->", end=" ")
            termo += razão
            cont2 += 1
            total += 1
        print("Pausa")

    if escolha == "N":
        print("Nenhum termo adicional solicitado.")
        print(f"\nO progresso de PA foi terminado com {total} termos!!")
        break
