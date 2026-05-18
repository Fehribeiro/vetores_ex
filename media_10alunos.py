medias = []

while len(medias) < 10:
    m1 = float(input('Insira a nota n° 1')) 
    m2 = float(input('Insira a nota n° 2')) 
    m3 = float(input('Insira a nota n° 3')) 
    m4 = float(input('Insira a nota n° 4'))   

    media = (m1+m2+m3+m4)/4

    print(media, "é a média do aluno")

    medias.append(media)

for i in medias:
    if i >= 7:
        print(i, "foi a media do aluno")
    