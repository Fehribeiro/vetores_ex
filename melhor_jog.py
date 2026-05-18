votos = [0] * 24

while True:
    jogador = int(input("Número do jogador (0=fim): "))

    if jogador == 0:
        break

    if jogador < 1 or jogador > 23:
        print("Informe um valor entre 1 e 23 ou 0 para sair!")
    else:
        votos[jogador] += 1

total = sum(votos)

def percentual(votos_jogador, total_votos):
    return (votos_jogador / total_votos) * 100

print("\nResultado da votação:")
print(f"Foram computados {total} votos.\n")

print("Jogador   Votos   %")

maior = max(votos)
melhor = votos.index(maior)

for i in range(1, 24):
    if votos[i] > 0:
        print(f"{i}         {votos[i]}      {percentual(votos[i], total):.1f}%")

print(f"\nO melhor jogador foi o número {melhor}, com {maior} votos, correspondendo a {percentual(maior, total):.1f}% do total.")