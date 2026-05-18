defeitos = [0, 0, 0, 0]

while True:
    codigo = int(input("Número de identificação do mouse (0 encerra): "))
    if codigo == 0:
        break
    print("1- necessita da esfera")
    print("2- necessita de limpeza")
    print("3- necessita troca do cabo ou conector")
    print("4- quebrado ou inutilizado")

    tipo = int(input("Digite o tipo de defeito: "))
    if 1 <= tipo <= 4:
        defeitos[tipo - 1] += 1

total = sum(defeitos)

print(f"Quantidade de mouses: {total}")
print("Situação                        Quantidade   Percentual")

for i in range(4):
    percentual = (defeitos[i] / total) * 100

    print(f"{i+1}                              {defeitos[i]}          {percentual:.0f}%")