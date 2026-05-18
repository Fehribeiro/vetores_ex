notas = []
while len(notas) < 4:

    notas.append(float(input("Insira uma nota")))

print(f"{sum(notas) / len(notas)} é a média do aluno!")
