idades = []
alturas = []

for i in range(30):
    idade = int(input(f"Idade do aluno {i+1}: "))
    altura = float(input(f"Altura do aluno {i+1}: "))

    idades.append(idade)
    alturas.append(altura)

media = sum(alturas) / 30

contador = 0

for i in range(30):
    if idades[i] > 13 and alturas[i] < media:
        contador += 1

print("Quantidade de alunos:", contador)