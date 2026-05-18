vetor1 = []
vetor2 = []
vetor3 = []

print("Vetor 1")
for i in range(10):
    vetor1.append(int(input("Digite um número: ")))

print("\nVetor 2")
for i in range(10):
    vetor2.append(int(input("Digite um número: ")))

for i in range(10):
    vetor3.append(vetor1[i])
    vetor3.append(vetor2[i])

print("Vetor intercalado:")
print(vetor3)


v1 = []
v2 = []
v3 = []
v4 = []

print("Vetor 1")
for i in range(10):
    v1.append(int(input("Digite um número: ")))

print("Vetor 2")
for i in range(10):
    v2.append(int(input("Digite um número: ")))

print("Vetor 3")
for i in range(10):
    v3.append(int(input("Digite um número: ")))

for i in range(10):
    v4.append(v1[i])
    v4.append(v2[i])
    v4.append(v3[i])

print("Vetor intercalado:")
print(v4)