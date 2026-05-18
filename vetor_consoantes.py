vetor = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l"]
vogais = "aeiouAEIOU"

consoante = []

for caractere in vetor:
    if caractere not in vogais:
        consoante.append(caractere)

print(len(consoante), " consoantes dentro do vetor")
print(consoante)
