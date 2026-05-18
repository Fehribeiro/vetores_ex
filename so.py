sistemas = ["Windows Server", "Unix", "Linux", "Netware", "Mac OS", "Outro"]
votos = [0] * 6

while True:
    voto = int(input("Digite o voto (0 para sair): "))
    if voto == 0:
        break
    if 1 <= voto <= 6:
        votos[voto - 1] += 1
    else:
        print("Voto inválido!")

total = sum(votos)

for i in range(6):
    porcentagem = (votos[i] / total) * 100
    print(f"{sistemas[i]:20} {votos[i]:5}   {porcentagem:.0f}%")

maior = max(votos)
indice = votos.index(maior)
porcentagem = (maior / total) * 100

print("Total de votos:", total)
print(f"O Sistema Operacional mais votado foi o {sistemas[indice]}, com {maior} votos, correspondendo a {porcentagem:.0f}% dos votos.")