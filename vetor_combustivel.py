modelos = []
consumos = []

for i in range(5):
    modelo = input(f"Nome do veículo {i+1}: ")
    consumo = float(input("Km por litro: "))

    modelos.append(modelo)
    consumos.append(consumo)

maior = max(consumos)
indice = consumos.index(maior)

print("Relatório Final")

for i in range(5):
    litros = 1000 / consumos[i]
    custo = litros * 2.25

    print(f"{i+1} - {modelos[i]} - {consumos[i]:.1f} - {litros:.1f} litros - R$ {custo:.2f}")

print(f"\nO menor consumo é do {modelos[indice]}.")