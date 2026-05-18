def converter_mb(bytes):
    return bytes / (1024 * 1024)

usuarios = []
espacos = []

arquivo = open("usuarios.txt", "r")

for linha in arquivo:
    partes = linha.split()

    nome = partes[0]
    bytes_usados = int(partes[1])

    usuarios.append(nome)
    espacos.append(bytes_usados)

arquivo.close()

total = 0

for espaco in espacos:
    total += converter_mb(espaco)

media = total / len(usuarios)

print("ACME Inc.       Uso do espaço em disco pelos usuários")
print("-" * 70)

print("Nr.  Usuário        Espaço utilizado     % do uso\n")

for i in range(len(usuarios)):
    mb = converter_mb(espacos[i])
    percentual = (mb / total) * 100

    print(f"{i+1:<4}{usuarios[i]:15}{mb:10.2f} MB        {percentual:6.2f}%")

print(f"\nEspaço total ocupado: {total:.2f} MB")
print(f"Espaço médio ocupado: {media:.2f} MB")