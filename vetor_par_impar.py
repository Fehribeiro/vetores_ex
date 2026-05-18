inteiros = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30]

par = []
impar = []

for i in inteiros:
    if i % 2 == 0:
        par.append(i)
    else:
        impar.append(i)
print(inteiros)
print(f" Os numeros pares vetor foram: {par}")
print(f" Os numeros impares vetor foram: {impar}")