perguntas = [
    "Telefonou para a vítima? ",
    "Esteve no local do crime? ",
    "Mora perto da vítima? ",
    "Devia para a vítima? ",
    "Já trabalhou com a vítima? "
]

respostas_positivas = 0

for pergunta in perguntas:
    resposta = input(pergunta).lower()

    if resposta == "sim":
        respostas_positivas += 1

if respostas_positivas == 2:
    print("Suspeita")

elif respostas_positivas >= 3 and respostas_positivas <= 4:
    print("Cúmplice")

elif respostas_positivas == 5:
    print("Assassino")

else:
    print("Inocente")