faixas = [0] * 9

while True:
    vendas = float(input("Digite o valor das vendas (-1 para sair): "))

    if vendas == -1:
        break

    salario = 200 + (vendas * 0.09)

    indice = int((salario - 200) // 100)

    if indice >= 8:
        indice = 8

    faixas[indice] += 1

print("\nQuantidade de vendedores por faixa salarial:")

print("$200 - $299:", faixas[0])
print("$300 - $399:", faixas[1])
print("$400 - $499:", faixas[2])
print("$500 - $599:", faixas[3])
print("$600 - $699:", faixas[4])
print("$700 - $799:", faixas[5])
print("$800 - $899:", faixas[6])
print("$900 - $999:", faixas[7])
print("$1000 em diante:", faixas[8])