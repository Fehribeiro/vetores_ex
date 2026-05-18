notas = []

while True:
    nota = float(input("Digite uma nota (-1 para encerrar): "))

    if nota == -1:
        break

    notas.append(nota)

print("Quantidade de valores lidos:", len(notas))
print("Valores na ordem digitada:")
for n in notas:
    print(n, end=" ")

print("Valores na ordem inversa:")
for i in range(len(notas)-1, -1, -1):
    print(notas[i])

soma = sum(notas)
media = soma / len(notas)

print("\nSoma:", soma)
print("Média:", media)

acima_media = 0
abaixo_sete = 0

for n in notas:
    if n > media:
        acima_media += 1

    if n < 7:
        abaixo_sete += 1

print("Quantidade acima da média:", acima_media)
print("Quantidade abaixo de 7:", abaixo_sete)

print("Programa encerrado.")