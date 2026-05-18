salarios = []
abonos = []

while True:
    salario = float(input("Salário: "))

    if salario == 0:
        break

    abono = salario * 0.2

    if abono < 100:
        abono = 100

    salarios.append(salario)
    abonos.append(abono)

print("Salário    - Abono")

for i in range(len(salarios)):
    print(f"R$ {salarios[i]:8.2f} - R$ {abonos[i]:8.2f}")

print(f"\nForam processados {len(salarios)} colaboradores")

print(f"Total gasto com abonos: R$ {sum(abonos):.2f}")

contador = 0

for a in abonos:
    if a == 100:
        contador += 1

print(f"Valor mínimo pago a {contador} colaboradores")
print(f"Maior valor de abono pago: R$ {max(abonos):.2f}")