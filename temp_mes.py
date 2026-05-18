meses = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
temperaturas = []

for i in range(12):
    temp = float(input(f"Digite a temperatura média de {meses[i]}: "))
    temperaturas.append(temp)

media = sum(temperaturas) / 12

print(f"\nMédia anual: {media:.2f}")

print("Temperaturas acima da média:")

for i in range(12):
    if temperaturas[i] > media:
        print(f"{meses[i]}: {temperaturas[i]}°")