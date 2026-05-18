while True:
    nome = input("Nome do atleta: ")

    if nome == "":
        break

    saltos = []

    for i in range(5):
        salto = float(input(f"{i+1}º salto: "))
        saltos.append(salto)

    media = sum(saltos) / 5

    print("\nResultado final:")
    print("Atleta:", nome)

    print("Saltos:", end=" ")
    for i in range(5):
        if i < 4:
            print(saltos[i], end=" - ")
        else:
            print(saltos[i])

    print(f"Média dos saltos: {media:.1f} m\n")