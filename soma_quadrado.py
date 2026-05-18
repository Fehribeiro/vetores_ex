A = []
soma = 0

for i in range(10):
    num = int(input(f"Digite o {i+1}º número: "))
    A.append(num)

for numero in A:
    soma += numero ** 2

print("Soma dos quadrados:", soma)